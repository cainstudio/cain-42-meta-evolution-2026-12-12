"""RSI-SO-4 (isolated filename): predecessor vs successor improver.

Unique filenames are used to avoid concurrent research processes overwriting
the experimental code.  Every arm starts with an empty primitive library; the
only difference is the improver's operator vocabulary.
"""
from __future__ import annotations

import random
import statistics as st

from cain.ksr81r import domains as D
from cain.meta_v3 import newbench
from cain.meta_v3 import runner_v4 as R4
from cain.meta_v3.policy import FailureMemoryV3, MetaPolicyV3

BASE_OPS = ("SINGLE", "TWO_STAGE", "DUAL", "PIPE", "INVENT", "RANDOM")


def make_policy(arm: str, seed: int) -> MetaPolicyV3:
    if arm == "PREDECESSOR_BASE":
        mode, ops = "full", BASE_OPS
    elif arm == "SUCCESSOR_V5":
        mode, ops = "full", BASE_OPS + ("V5",)
    elif arm == "SUCCESSOR_V5V6":
        mode, ops = "full", BASE_OPS + ("V5", "V6")
    elif arm == "FROZEN_PREDECESSOR":
        mode, ops = "static", BASE_OPS
    elif arm == "COMPUTE_CONTROL":
        mode, ops = "random", ("SINGLE", "TWO_STAGE")
    else:
        raise ValueError(arm)
    mem = FailureMemoryV3()
    return MetaPolicyV3(mode=mode, operator_set=ops, memory=mem, seed=seed,
                        static_order=("SINGLE", "TWO_STAGE", "DUAL", "PIPE",
                                      "INVENT", "RANDOM"))


def run(arm: str, seed: int, gens: int = 5, budget: int = 1200) -> dict:
    policy = make_policy(arm, seed)
    library: list[dict] = []
    rows = []
    for gen in range(1, gens + 1):
        rng = random.Random(f"so4f|disc|{seed}|{gen}")
        ids = list(R4.DISCOVERY_IDS)
        rng.shuffle(ids)
        disc = [D.build_task_instance(tid, seed + gen * 100, f"so4f_disc_g{gen}")
                for tid in ids[:6]]
        for forced in ("nb_dev_window_span", "nb_dev_regime", "nb_dev_window_kth"):
            if not any(t["task_id"] == forced for t in disc):
                disc.append(D.build_task_instance(forced, seed + gen * 100,
                                                  f"so4f_disc_g{gen}"))
        state = {"library": library, "lib_sigs": set()}
        d_solved = d_ops = d_fp = 0
        for t in disc:
            r = R4.run_task(t, policy, state, budget, gen, update=True, explore=True)
            d_solved += int(r["solved"])
            d_ops += r["ops"]
            d_fp += r["false_positives"]
        library = state["library"]
        probe = [D.build_task_instance(tid, seed + 700000 + gen * 37,
                                       f"so4f_probe_g{gen}") for tid in R4.PROBE_IDS]
        p = R4.eval_policy(policy, probe, budget, gen)
        meta = policy.meta_update(gen)
        rows.append({"gen": gen, "disc_solve": d_solved / max(1, len(disc)),
                     "disc_ops": d_ops, "disc_fp": d_fp,
                     "process_solve": p["solve"], "process_ops": p["ops"],
                     "process_fp": p["false_positives"],
                     "library_size": len(library), "meta": meta})
    final = R4.eval_policy(policy, [newbench.build(tid, seed + 900000 + i)
                                    for i, tid in enumerate(R4.FINAL_IDS)],
                           budget, gens + 1)
    return {"arm": arm, "seed": seed, "gens": gens, "budget": budget,
            "final_process_solve": final["solve"],
            "final_process_ops": final["ops"],
            "final_process_fp": final["false_positives"],
            "trajectory": [r["process_solve"] for r in rows],
            "rows": rows, "library_size": len(library),
            "total_ops": sum(r["disc_ops"] + r["process_ops"] for r in rows) + final["ops"],
            "final_per_task": final["per_task"]}


def job(a):
    arm, seed = a
    try:
        return run(arm, seed)
    except Exception as e:  # noqa: BLE001
        return {"arm": arm, "seed": seed, "error": f"{type(e).__name__}: {e}"}
