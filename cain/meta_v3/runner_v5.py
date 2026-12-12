"""RSI-SO-4 runner: a longer failure-directed mechanism ladder.

SO-2 acquired two mechanism families (V5, V6) and then plateaued.  SO-3 showed
that *when* to acquire them is not the bottleneck (adaptive timing lost and cost
3.6x).  SO-4 therefore tests *how many distinct mechanisms the system can
acquire in sequence*, with one acquisition per generation and a cooldown so each
generation's process endpoint is measured after the previous acquisition.

Ladder (order fixed by the design, timing driven by recurring failure):
    V5 WINDOW_SPAN/LATCH   -> V6 WINDOW_KTH
    -> V7 WINDOW_AGG_SUM   -> V8 CLIPPED_SCAN

The process endpoint remains the empty-library, exploit-only evaluation of the
frozen 5-family held-out benchmark.  Object knowledge cannot explain it.
"""
from __future__ import annotations

import random
import statistics as st
import sys

sys.path.insert(0, "/root/cain-studio-platform")
from cain.ksr81r import domains as D
from cain.ksr81r import micro_ir as IR
from cain.meta_v3 import newbench
from cain.meta_v3 import newbench2
from cain.meta_v3 import ops as O
from cain.meta_v3 import inventor_v5
from cain.meta_v3 import inventor_v7
from cain.meta_v3 import ext3
from cain.meta_v3 import runner_v4 as R4
from cain.meta_v3.policy import FailureMemoryV3, MetaPolicyV3

ext3.install()
inventor_v7.install_candidates()

BUDGET = 1200
GENS = 6

DISCOVERY_IDS = list(R4.DISCOVERY_IDS) + list(newbench2.DEV_IDS)
PROBE_IDS = list(R4.PROBE_IDS) + list(newbench2.DEV_IDS)
FINAL_IDS = newbench.HELD_OUT_IDS

ALWAYS_DISCOVERY = ["nb_dev_window_span", "nb_dev_window_kth",
                    "nb_dev_window_kmax", "nb_dev_clipped"]

FULL_LADDER = ("V5", "V6", "V7", "V8")


def make_policy(arm: str, seed: int):
    base_ops = O.OPS
    mode = "full"
    contextual = True
    static = None
    if arm in ("FULL_LADDER", "NO_V7", "NO_V8"):
        mode = "full"
    elif arm == "NO_EVOLUTION":
        mode = "full"
    elif arm == "FROZEN_META_NO_UPDATES":
        mode = "frozen"
    elif arm == "COMPUTE_MATCHED_SEARCH_CONTROL":
        mode = "random"
        base_ops = ("SINGLE", "TWO_STAGE")
    elif arm == "HUMAN_DESIGNED_META":
        mode = "static"
        base_ops = ("SINGLE", "TWO_STAGE")
        static = ("SINGLE", "TWO_STAGE")
    else:
        raise ValueError(arm)
    mem = FailureMemoryV3(inherit=True, contextual=contextual)
    return MetaPolicyV3(mode=mode, operator_set=base_ops, memory=mem, seed=seed,
                        static_order=static), mem


def _ladder_for(arm: str) -> tuple[str, ...]:
    if arm == "NO_V7":
        return ("V5", "V6", "V8")
    if arm == "NO_V8":
        return ("V5", "V6", "V7")
    if arm in ("FULL_LADDER",):
        return FULL_LADDER
    return ()


def _try_mechanism(mech: str, failed: list[dict]) -> dict:
    if mech == "V5":
        for t in failed:
            r = inventor_v5.synthesize(t, budget=400)
            if r["verified"]:
                return r
    elif mech == "V6":
        for t in failed:
            r = inventor_v5.synthesize_v6(t, budget=400)
            if r["verified"]:
                return r
    elif mech == "V7":
        for t in failed:
            if t["domain"] != "sequential":
                continue
            r = inventor_v7.synthesize_v7(t, budget=400)
            if r["verified"]:
                return r
    elif mech == "V8":
        for t in failed:
            if t["domain"] != "algebraic":
                continue
            r = inventor_v7.synthesize_v8(t, budget=400)
            if r["verified"]:
                return r
    return {"verified": False}


def run_arm(arm: str, seed: int, gens: int = GENS, budget: int = BUDGET,
            trigger: int = 2, final: bool = True) -> dict:
    policy, mem = make_policy(arm, seed)
    ladder = _ladder_for(arm)
    library: list[dict] = []
    rows = []
    recurring: dict[str, int] = {}
    unlocked: dict[str, dict] = {}
    mech_ops = 0
    last_unlock_gen = 0
    acquisitions: list[dict] = []

    for gen in range(1, gens + 1):
        disc = []
        rng = random.Random(f"v5|disc|{seed}|{gen}")
        ids = list(DISCOVERY_IDS)
        rng.shuffle(ids)
        for tid in ids[:6]:
            disc.append(D.build_task_instance(tid, seed + gen * 100, f"v5_disc_g{gen}"))
        for tid in ALWAYS_DISCOVERY:
            if not any(t["task_id"] == tid for t in disc):
                disc.append(D.build_task_instance(tid, seed + gen * 100, f"v5_disc_g{gen}"))

        state = {"library": library, "lib_sigs": set()}
        d_solved = d_ops = d_fp = 0
        disc_results = []
        for t in disc:
            r = R4.run_task(t, policy, state, budget, gen, update=True, explore=True)
            disc_results.append(r)
            d_solved += int(r["solved"])
            d_ops += r["ops"]
            d_fp += r["false_positives"]
        library = state["library"]

        for t, r in zip(disc, disc_results):
            if not r["solved"]:
                c = O.features(t)["ctx"]
                recurring[c] = recurring.get(c, 0) + 1

        # One acquisition attempt per generation, in ladder order, after a
        # one-generation cooldown from the previous successful acquisition.
        if ladder and gen > last_unlock_gen:
            next_mech = next((m for m in ladder if m not in unlocked), None)
            if next_mech is not None:
                failed = [t for t, r in zip(disc, disc_results)
                          if not r["solved"]
                          and recurring.get(O.features(t)["ctx"], 0) >= trigger]
                res = _try_mechanism(next_mech, failed)
                mech_ops += res.get("ops", 0)
                if res.get("verified"):
                    unlocked[next_mech] = {
                        "task_id": res["task_id"], "family": res["family"],
                        "program_hash": ext4_hash(res["program"]),
                        "ops": res["ops"], "gen": gen,
                    }
                    policy.operator_set = tuple(policy.operator_set) + (next_mech,)
                    last_unlock_gen = gen
                    acquisitions.append({"mechanism": next_mech, "gen": gen,
                                         "task_id": res["task_id"],
                                         "family": res["family"]})

        probe = [D.build_task_instance(tid, seed + 700000 + gen * 37, f"v5_probe_g{gen}")
                 for tid in PROBE_IDS]
        p = R4.eval_policy(policy, probe, budget, gen)
        meta = policy.meta_update(gen)
        rows.append({"gen": gen, "disc_solve": d_solved / max(1, len(disc)),
                     "disc_ops": d_ops, "disc_fp": d_fp,
                     "process_solve": p["solve"], "process_ops": p["ops"],
                     "process_fp": p["false_positives"],
                     "library_size": len(library), "meta": meta,
                     "operators": list(policy.operator_set),
                     "unlocked": sorted(unlocked)})

    if final:
        fin = R4.eval_policy(policy, [newbench.build(tid, seed + 900000 + i)
                                      for i, tid in enumerate(FINAL_IDS)],
                             budget, gens + 1)
    else:
        fin = {"solve": 0.0, "ops": 0, "false_positives": 0, "per_task": {}}

    return {
        "arm": arm, "seed": seed, "gens": gens, "budget": budget, "trigger": trigger,
        "final_process_solve": fin["solve"], "final_process_fp": fin["false_positives"],
        "trajectory": [r["process_solve"] for r in rows],
        "rows": rows, "library_size": len(library),
        "unlocked": unlocked, "acquisitions": acquisitions,
        "acquisition_gens": [a["gen"] for a in acquisitions],
        "operators": list(policy.operator_set),
        "mech_ops": mech_ops,
        "total_ops": (sum(r["disc_ops"] + r["process_ops"] for r in rows)
                      + fin["ops"] + mech_ops),
        "policy": policy.snapshot(),
        "final_per_task": fin["per_task"],
    }


def ext4_hash(prog):
    from cain.meta_v3 import ext4
    return ext4.program_hash(prog)


def summarize(rows: list[dict]) -> dict:
    by: dict[str, list[dict]] = {}
    for r in rows:
        if "error" not in r:
            by.setdefault(r["arm"], []).append(r)
    out = {}
    for a, rs in by.items():
        traj = [st.fmean(r["trajectory"][i] for r in rs) for i in range(len(rs[0]["trajectory"]))]
        out[a] = {
            "n": len(rs),
            "final_process_solve": round(st.fmean(r["final_process_solve"] for r in rs), 4),
            "trajectory_mean": [round(x, 4) for x in traj],
            "gen_gain": round(traj[-1] - traj[0], 4),
            "monotone_steps": sum(1 for i in range(1, len(traj)) if traj[i] >= traj[i - 1] - 1e-9),
            "acquisition_gens": sorted({g for r in rs for g in r.get("acquisition_gens", [])}),
            "mean_acquisitions": round(st.fmean(len(r.get("acquisitions", [])) for r in rs), 3),
            "total_ops": round(st.fmean(r["total_ops"] for r in rs), 1),
            "false_positives": sum(r["final_process_fp"] for r in rs),
        }
    return out
