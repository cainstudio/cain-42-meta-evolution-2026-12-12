"""CAIN_PRIMITIVE_INVENTOR_V5: semantic decomposition + new families."""
from __future__ import annotations

import random
from typing import Any

from cain.meta_v3 import ext3
from cain.meta_v3 import ops as O

ext3.install()


def propose(task: dict, rng: random.Random | None = None) -> list[dict]:
    progs = ext3.window_span_space(task["out_type"]) + ext3.latch_space(task["out_type"])
    if rng:
        rng.shuffle(progs)
    return progs


def synthesize_v6(task: dict, budget: int = 400) -> dict:
    ops = 0
    tested = 0
    for p in ext3.window_kth_space(task["out_type"]):
        if ops >= budget:
            break
        r = O.evaluate(p, task)
        ops += r["ops"]
        tested += 1
        if r["solved"]:
            return {"verified": True, "program": p, "ops": ops, "tested": tested,
                    "family": "WINDOW_KTH", "task_id": task["task_id"]}
    return {"verified": False, "ops": ops, "tested": tested,
            "family": "WINDOW_KTH", "task_id": task["task_id"]}


def synthesize(task: dict, budget: int = 400) -> dict:
    """Try the V5 families on a task; return the first externally valid primitive."""
    ops = 0
    tested = 0
    rejected = []
    for p in propose(task):
        if ops >= budget:
            break
        r = O.evaluate(p, task)
        ops += r["ops"]
        tested += 1
        if r["solved"]:
            return {"verified": True, "program": p, "ops": ops, "tested": tested,
                    "family": "WINDOW_SPAN", "task_id": task["task_id"],
                    "rejected": rejected}
        rejected.append({"program_hash": ext3.program_hash(p),
                         "stage": r["stage"]})
    return {"verified": False, "ops": ops, "tested": tested,
            "family": "WINDOW_SPAN", "task_id": task["task_id"],
            "rejected": rejected[:20]}
