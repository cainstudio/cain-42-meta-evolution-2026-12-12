"""RSI-SO-5 runner: yield-adaptive search-budget allocation with a retry pass.

SO-3 showed acquisition timing is not the bottleneck.  SO-4 diagnostics showed
that adding primitive families is not the bottleneck either: the residual
held-out failures are solved by the *base* SINGLE operator when it is given
enough operations (e.g. 641 ops), but the frozen slice policy abandons it after
220 ops.  The bottleneck is therefore search-budget allocation.

Treatment (`ADAPTIVE_RETRY`):
  * the first pass keeps the frozen 220-op SINGLE probe (parity),
  * each subsequent slice is sized by the inherited per-context success
    accuracy for that operator (cold start = 0.5),
  * when every operator has been tried without a solve, the best historical
    operator gets the remaining budget instead of the loop abandoning it.

Controls:
  * `FIXED_SLICE_FULL` keeps the frozen allocation rule,
  * `NO_RETRY` uses adaptive slices but never re-funds a tried operator,
  * `NO_V5_EVOLUTION`, `FROZEN_META_NO_UPDATES`, `COMPUTE_MATCHED_SEARCH_CONTROL`,
    `HUMAN_DESIGNED_META` are the SO-2 controls.
"""
from __future__ import annotations

import random
import statistics as st
import sys

sys.path.insert(0, "/root/cain-studio-platform")
from cain.ksr81r import domains as D
from cain.meta_v3 import newbench
from cain.meta_v3 import ops as O
from cain.meta_v3 import inventor_v5
from cain.meta_v3 import ext3
from cain.meta_v3 import runner_v4 as R4
from cain.meta_v3.policy import FailureMemoryV3, MetaPolicyV3

ext3.install()

BUDGET = 1200
GENS = 6
DISCOVERY_IDS = list(R4.DISCOVERY_IDS)
PROBE_IDS = list(R4.PROBE_IDS)
FINAL_IDS = newbench.HELD_OUT_IDS

ADAPTIVE_ARMS = ("ADAPTIVE_RETRY", "NO_RETRY", "FIXED_SLICE_FULL")


def make_policy(arm: str, seed: int):
    if arm in ADAPTIVE_ARMS:
        mem = FailureMemoryV3(inherit=True, contextual=True)
        return MetaPolicyV3(mode="full", operator_set=O.OPS, memory=mem, seed=seed), mem
    return R4.make_policy(arm, seed)


def _yield_score(mem: FailureMemoryV3, ctx: str, op: str) -> float:
    b = mem.stats.get(ctx, {}).get(op)
    if not b:
        return 0.5
    # Laplace-smoothed success rate, mildly discounted by operations spent.
    return (1.0 + b["s"]) / (2.0 + b["n"]) / max(1.0, b.get("ops", 0) ** 0.25)


def run_task(task: dict, policy: MetaPolicyV3, state: dict, budget: int,
             gen: int, update: bool, explore: bool,
             adaptive: bool = True, retry: bool = True) -> dict:
    feats = O.features(task)
    ctx = feats["ctx"]
    seen: set[str] = set()
    total_ops = 0
    trace = []
    solved = False
    fps = 0
    rng = random.Random(f"v6|{task['task_id']}|{gen}|{policy.rng.random()}")
    stalled = 0
    iterations = 0
    exhausted: set[str] = set()
    tried: set[str] = set()
    spent: dict[str, int] = {}
    while total_ops < budget and not solved and iterations < 48:
        iterations += 1
        remaining = budget - total_ops
        if (not explore and "SINGLE" in policy.operator_set
                and "SINGLE" not in tried and "SINGLE" not in exhausted):
            op = "SINGLE"
            slice_budget = min(220, remaining)
        else:
            ranking = [op for op in policy.rank(feats, explore=explore)
                       if op not in exhausted and op not in tried]
            if not ranking:
                if retry:
                    pool = [op for op in tried if op not in exhausted] or list(tried)
                    if not pool:
                        break
                    op = max(pool, key=lambda o: _yield_score(policy.memory, ctx, o))
                    slice_budget = max(120, remaining)
                elif tried:
                    tried.clear()
                    continue
                else:
                    break
            else:
                op = ranking[0]
                if adaptive:
                    acc = policy.memory.accuracy(ctx, op)
                    slice_budget = max(120, int(remaining * (0.40 + 0.40 * acc)))
                else:
                    slice_budget = max(120, int(remaining * 0.40))
        r = O.search_op(op, task, state, slice_budget, rng, seen)
        total_ops += r["ops"]
        spent[op] = spent.get(op, 0) + r["ops"]
        if not r["solved"]:
            tried.add(op)
        if r["ops"] == 0 and not r["solved"]:
            exhausted.add(op)
            stalled += 1
            if stalled >= len(policy.operator_set):
                break
        else:
            stalled = 0
        fps += r.get("false_positives", 0)
        trace.append({"operator": op, "solved": r["solved"], "ops": r["ops"],
                      "tested": r["tested"], "stages": r["stage_counts"]})
        if update:
            policy.update(feats, op, r, gen, task["task_id"])
        if r["solved"]:
            solved = True
            if r.get("program") is not None:
                from cain.ksr81r import micro_ir as IR
                state.setdefault("library", []).append({
                    "id": f"v6_g{gen}_{len(state.get('library', [])):03d}",
                    "domain": task["domain"], "out_type": task["out_type"],
                    "program": r["program"], "program_hash": IR.program_hash(r["program"]),
                    "behavioral_sig": r.get("sig"), "gen": gen,
                    "task_id": task["task_id"], "verified": True,
                })
    return {"solved": solved, "ops": total_ops, "trace": trace,
            "false_positives": fps}


def eval_policy(policy, tasks, budget, gen, adaptive=True, retry=True):
    solved, ops, fps = 0, 0, 0
    per = {}
    for t in tasks:
        stt = {"library": [], "lib_sigs": set()}
        r = run_task(t, policy, stt, budget, gen, update=False, explore=False,
                     adaptive=adaptive, retry=retry)
        solved += int(r["solved"])
        ops += r["ops"]
        fps += r["false_positives"]
        per[t["task_id"]] = {"solved": r["solved"], "ops": r["ops"]}
    return {"solve": solved / max(1, len(tasks)), "ops": ops,
            "false_positives": fps, "per_task": per}


def run_arm(arm: str, seed: int, gens: int = GENS, budget: int = BUDGET,
            v5_trigger: int = 2, v6_trigger: int = 3, final: bool = True) -> dict:
    adaptive = arm in ("ADAPTIVE_RETRY", "NO_RETRY")
    retry = arm in ("ADAPTIVE_RETRY",)
    policy, mem = make_policy(arm, seed)
    library: list[dict] = []
    rows = []
    v5_unlocked = False
    v5_evidence = None
    v6_unlocked = False
    v6_evidence = None
    v5_ops = 0
    v5_arms = ("ADAPTIVE_RETRY", "NO_RETRY", "FIXED_SLICE_FULL", "NO_V5_EVOLUTION")
    recurring: dict[str, int] = {}

    for gen in range(1, gens + 1):
        disc = []
        rng = random.Random(f"v6|disc|{seed}|{gen}")
        ids = list(DISCOVERY_IDS)
        rng.shuffle(ids)
        for tid in ids[:6]:
            disc.append(D.build_task_instance(tid, seed + gen * 100, f"v6_disc_g{gen}"))
        for tid in ("nb_dev_window_span", "nb_dev_window_kth"):
            if not any(t["task_id"] == tid for t in disc):
                disc.append(D.build_task_instance(tid, seed + gen * 100, f"v6_disc_g{gen}"))

        state = {"library": library, "lib_sigs": set()}
        d_solved = d_ops = d_fp = 0
        disc_results = []
        for t in disc:
            r = run_task(t, policy, state, budget, gen, update=True, explore=True,
                         adaptive=adaptive, retry=retry)
            disc_results.append(r)
            d_solved += int(r["solved"])
            d_ops += r["ops"]
            d_fp += r["false_positives"]
        library = state["library"]

        for t, r in zip(disc, disc_results):
            if not r["solved"]:
                c = O.features(t)["ctx"]
                recurring[c] = recurring.get(c, 0) + 1

        if arm in v5_arms and not v5_unlocked:
            failed = [t for t, r in zip(disc, disc_results)
                      if not r["solved"] and recurring.get(O.features(t)["ctx"], 0) >= v5_trigger]
            for ft in failed:
                v5 = inventor_v5.synthesize(ft, budget=400)
                if v5["verified"]:
                    v5_unlocked = True
                    v5_ops += v5["ops"]
                    v5_evidence = {"task_id": ft["task_id"], "family": v5["family"],
                                   "ops": v5["ops"], "gen": gen}
                    policy.operator_set = tuple(policy.operator_set) + ("V5",)
                    break
        if arm in v5_arms and v5_unlocked and not v6_unlocked:
            failed6 = [t for t, r in zip(disc, disc_results)
                       if not r["solved"] and recurring.get(O.features(t)["ctx"], 0) >= v6_trigger]
            for ft in failed6:
                v6 = inventor_v5.synthesize_v6(ft, budget=400)
                v5_ops += v6["ops"]
                if v6["verified"]:
                    v6_unlocked = True
                    v6_evidence = {"task_id": ft["task_id"], "family": v6["family"],
                                   "ops": v6["ops"], "gen": gen}
                    policy.operator_set = tuple(policy.operator_set) + ("V6",)
                    break

        probe = [D.build_task_instance(tid, seed + 700000 + gen * 37, f"v6_probe_g{gen}")
                 for tid in PROBE_IDS]
        p = eval_policy(policy, probe, budget, gen, adaptive=adaptive, retry=retry)
        meta = policy.meta_update(gen)
        rows.append({"gen": gen, "disc_solve": d_solved / max(1, len(disc)),
                     "disc_ops": d_ops, "disc_fp": d_fp,
                     "process_solve": p["solve"], "process_ops": p["ops"],
                     "process_fp": p["false_positives"],
                     "library_size": len(library), "meta": meta,
                     "v5_unlocked": v5_unlocked, "v6_unlocked": v6_unlocked})

    if final:
        fin = eval_policy(policy, [newbench.build(tid, seed + 900000 + i)
                                   for i, tid in enumerate(FINAL_IDS)],
                          budget, gens + 1, adaptive=adaptive, retry=retry)
    else:
        fin = {"solve": 0.0, "ops": 0, "false_positives": 0, "per_task": {}}

    return {
        "arm": arm, "seed": seed, "gens": gens, "budget": budget,
        "final_process_solve": fin["solve"], "final_process_fp": fin["false_positives"],
        "trajectory": [r["process_solve"] for r in rows],
        "rows": rows, "library_size": len(library),
        "v5_unlocked": v5_unlocked, "v5_evidence": v5_evidence,
        "v6_unlocked": v6_unlocked, "v6_evidence": v6_evidence,
        "v5_ops": v5_ops,
        "total_ops": (sum(r["disc_ops"] + r["process_ops"] for r in rows)
                      + fin["ops"] + v5_ops),
        "policy": policy.snapshot(), "final_per_task": fin["per_task"],
    }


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
            "total_ops": round(st.fmean(r["total_ops"] for r in rs), 1),
            "false_positives": sum(r["final_process_fp"] for r in rs),
            "v5_unlock_rate": round(st.fmean(1.0 if r["v5_unlocked"] else 0.0 for r in rs), 3),
            "v6_unlock_rate": round(st.fmean(1.0 if r["v6_unlocked"] else 0.0 for r in rs), 3),
        }
    return out
