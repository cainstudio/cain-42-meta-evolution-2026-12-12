"""RSI-SO-2 runner: generational meta-discovery with hard probes.

The process endpoint is measured with an EMPTY primitive library and no
registry, using an exploit-only snapshot of the policy.  Object knowledge cannot
explain that score.  Discovery tasks are development instances; the final
endpoint is a held-out 5-family benchmark the policy never trains on.
"""
from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import random
import statistics as st
import sys
import time

sys.path.insert(0, "/root/cain-studio-platform")
from cain.ksr81r import domains as D
from cain.ksr81r import micro_ir as IR
from cain.meta_v3 import newbench
from cain.meta_v3 import ops as O
from cain.meta_v3 import inventor_v5
from cain.meta_v3 import ext3

ext3.install()
from cain.meta_v3.policy import FailureMemoryV3, MetaPolicyV3

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
OUT.mkdir(exist_ok=True)

BUDGET = 1200
GENS = 5

DISCOVERY_IDS = [
    "seq_max_drawdown", "seq_prefix_range_span", "seq_longest_above_half_rmax",
    "alg_poly_drawdown", "dyn_adaptive_cusum", "dyn_regime_switch_count",
    "grp_cc_span", "dyn_shock_persistence_max", "alg_clipped_rec_sum",
    "dyn_ewma_residual_abs", "seq_window_k_max_sum", "grp_far_nodes_max",
    "nb_dev_window_span", "nb_dev_regime", "nb_dev_window_kth",
]
PROBE_IDS = [
    "seq_max_drawdown", "seq_prefix_range_span", "alg_poly_drawdown",
    "dyn_adaptive_cusum", "dyn_regime_switch_count", "grp_cc_span",
    "dyn_shock_persistence_max", "dyn_ewma_residual_abs",
    "nb_dev_window_span", "nb_dev_regime", "nb_dev_window_kth",
]
FINAL_IDS = newbench.HELD_OUT_IDS


def make_policy(arm: str, seed: int) -> tuple[MetaPolicyV3, FailureMemoryV3]:
    ops = O.OPS
    mode = "full"
    contextual = True
    static = None
    if arm == "FULL_RECURSIVE_META_V3":
        mode = "full"
    elif arm == "FIRST_ORDER_STATIC_V3":
        mode = "static"
        static = ("SINGLE", "TWO_STAGE", "DUAL", "PIPE", "INVENT", "RANDOM")
    elif arm == "HUMAN_DESIGNED_META":
        mode = "static"
        ops = ("SINGLE", "TWO_STAGE")
        static = ("SINGLE", "TWO_STAGE")
    elif arm == "FROZEN_META_NO_UPDATES":
        mode = "frozen"
    elif arm == "NO_INHERITANCE":
        mode = "no_inheritance"
    elif arm == "NO_FAILURE_MEMORY":
        mode = "no_failure_memory"
        contextual = False
    elif arm == "NO_PRIMITIVE_INVENTION":
        ops = ("SINGLE", "TWO_STAGE", "RANDOM")
    elif arm == "NO_META_DIAGNOSIS":
        mode = "no_diag"
    elif arm == "RANDOM_META_UPDATES":
        mode = "random"
    elif arm == "COMPUTE_MATCHED_SEARCH_CONTROL":
        mode = "random"
        ops = ("SINGLE", "TWO_STAGE")
    elif arm == "NO_V5_EVOLUTION":
        mode = "full"
    elif arm == "V5_ALWAYS":
        mode = "full"
    else:
        raise ValueError(arm)
    mem = FailureMemoryV3(inherit=True, contextual=contextual)
    return MetaPolicyV3(mode=mode, operator_set=ops, memory=mem, seed=seed,
                        static_order=static), mem


def run_task(task: dict, policy: MetaPolicyV3, state: dict, budget: int,
             gen: int, update: bool, explore: bool) -> dict:
    feats = O.features(task)
    seen: set[str] = set()
    total_ops = 0
    trace = []
    solved = False
    fps = 0
    rng = random.Random(f"v3|{task['task_id']}|{gen}|{policy.rng.random()}")
    stalled = 0
    iterations = 0
    exhausted: set[str] = set()
    tried: set[str] = set()
    while total_ops < budget and not solved and iterations < 32:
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
                if tried:
                    tried.clear()
                    continue
                break
            op = ranking[0]
            slice_budget = max(120, int(remaining * 0.40))
        r = O.search_op(op, task, state, slice_budget, rng, seen)
        total_ops += r["ops"]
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
                state.setdefault("library", []).append({
                    "id": f"v3_g{gen}_{len(state.get('library', [])):03d}",
                    "domain": task["domain"], "out_type": task["out_type"],
                    "program": r["program"], "program_hash": IR.program_hash(r["program"]),
                    "behavioral_sig": r.get("sig"), "gen": gen,
                    "task_id": task["task_id"], "verified": True,
                })
    return {"solved": solved, "ops": total_ops, "trace": trace,
            "false_positives": fps}


def eval_policy(policy: MetaPolicyV3, tasks: list[dict], budget: int, gen: int) -> dict:
    solved, ops, fps = 0, 0, 0
    per = {}
    for t in tasks:
        stt = {"library": [], "lib_sigs": set()}
        r = run_task(t, policy, stt, budget, gen, update=False, explore=False)
        solved += int(r["solved"])
        ops += r["ops"]
        fps += r["false_positives"]
        per[t["task_id"]] = {"solved": r["solved"], "ops": r["ops"]}
    return {"solve": solved / max(1, len(tasks)), "ops": ops,
            "false_positives": fps, "per_task": per}


def run_arm(arm: str, seed: int, gens: int = GENS, budget: int = BUDGET,
            v5_trigger: int = 2, v6_trigger: int = 3, final: bool = True) -> dict:
    policy, mem = make_policy(arm, seed)
    library: list[dict] = []
    rows = []
    v5_unlocked = False
    v5_evidence = None
    v5_ops = 0
    v6_unlocked = False
    v6_evidence = None
    v5_arms = ("FULL_RECURSIVE_META_V3", "NO_FAILURE_MEMORY", "NO_META_DIAGNOSIS",
               "NO_INHERITANCE")
    recurring: dict[str, int] = {}
    if arm == "V5_ALWAYS":
        policy.operator_set = tuple(policy.operator_set) + ("V5",)
        v5_unlocked = True
        v5_evidence = {"trigger": "always", "gen": 0}
    for gen in range(1, gens + 1):
        if arm == "NO_INHERITANCE":
            policy, mem = make_policy(arm, seed + gen)
            library = []
            v5_unlocked = False
            v5_evidence = None
            v6_unlocked = False
            v6_evidence = None
            recurring = {}
        disc = []
        rng = random.Random(f"v3|disc|{seed}|{gen}")
        ids = list(DISCOVERY_IDS)
        rng.shuffle(ids)
        for tid in ids[:6]:
            disc.append(D.build_task_instance(tid, seed + gen * 100, f"v3_disc_g{gen}"))
        if not any(t["task_id"] == "nb_dev_window_span" for t in disc):
            disc.append(D.build_task_instance("nb_dev_window_span", seed + gen * 100,
                                              f"v3_disc_g{gen}"))
        if not any(t["task_id"] == "nb_dev_window_kth" for t in disc):
            disc.append(D.build_task_instance("nb_dev_window_kth", seed + gen * 100,
                                              f"v3_disc_g{gen}"))
        state = {"library": library, "lib_sigs": set()}
        d_solved = d_ops = d_fp = 0
        disc_results = []
        for t in disc:
            r = run_task(t, policy, state, budget, gen, update=True, explore=True)
            disc_results.append(r)
            d_solved += int(r["solved"])
            d_ops += r["ops"]
            d_fp += r["false_positives"]
        library = state["library"]
        # V5 mechanism evolution: after observed failures, try to invent a new
        # primitive family and, if verified, add a permanent discovery operator.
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
                                   "program_hash": ext3.program_hash(v5["program"]),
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
                                   "program_hash": ext3.program_hash(v6["program"]),
                                   "ops": v6["ops"], "gen": gen}
                    policy.operator_set = tuple(policy.operator_set) + ("V6",)
                    break
        probe = [D.build_task_instance(tid, seed + 700000 + gen * 37, f"v3_probe_g{gen}")
                 for tid in PROBE_IDS]
        p = eval_policy(policy, probe, budget, gen)
        meta = policy.meta_update(gen)
        rows.append({"gen": gen, "disc_solve": d_solved / 6.0, "disc_ops": d_ops,
                     "disc_fp": d_fp, "process_solve": p["solve"],
                     "process_ops": p["ops"], "process_fp": p["false_positives"],
                     "library_size": len(library), "meta": meta,
                     "v5_unlocked": v5_unlocked, "v5_evidence": v5_evidence,
                     "v6_unlocked": v6_unlocked, "v6_evidence": v6_evidence})
    if final:
        final = eval_policy(policy, [newbench.build(tid, seed + 900000 + i)
                                     for i, tid in enumerate(FINAL_IDS)],
                            budget, gens + 1)
    else:
        final = {"solve": 0.0, "ops": 0, "false_positives": 0, "per_task": {}}
    return {"arm": arm, "seed": seed, "gens": gens, "budget": budget,
            "final_process_solve": final["solve"], "final_process_ops": final["ops"],
            "final_process_fp": final["false_positives"],
            "trajectory": [r["process_solve"] for r in rows],
            "rows": rows, "library_size": len(library),
            "v5_unlocked": v5_unlocked, "v5_evidence": v5_evidence,
            "v6_unlocked": v6_unlocked, "v6_evidence": v6_evidence,
            "v5_ops": v5_ops,
            "total_ops": sum(r["disc_ops"] + r["process_ops"] for r in rows) + final["ops"] + v5_ops,
            "policy": policy.snapshot(), "final_per_task": final["per_task"]}


def pilot_threshold(seed: int) -> dict:
    """Run a small experiment to choose the failure-recurrence trigger."""
    scores = {}
    for t in (1, 2, 3):
        r = run_arm("FULL_RECURSIVE_META_V3", seed + t * 10000, gens=2,
                    v5_trigger=t, v6_trigger=t + 1, final=False)
        gain = r["rows"][-1]["process_solve"] - r["rows"][0]["process_solve"]
        ops = sum(x["disc_ops"] + x["process_ops"] for x in r["rows"])
        scores[t] = {"gain": gain, "ops": ops, "score": gain / max(1, ops)}
    best = max(scores, key=lambda t: scores[t]["score"])
    return {"chosen": best, "scores": scores}


def job(a):
    arm, seed = a
    try:
        return run_arm(arm, seed)
    except Exception as e:  # noqa: BLE001
        return {"arm": arm, "seed": seed, "error": f"{type(e).__name__}: {e}"}
