"""V7/V8 inventors: failure-triggered synthesis of the new primitive families.

Autonomy boundary (disclosed, same as V5/V6): the *family schemas* are
human-designed; the system autonomously decides when a recurring failure
warrants attempting them, verifies a candidate on the failing task's full
train+val+adv+novelty+test gate, and inherits the resulting operator.
"""
from __future__ import annotations

from cain.meta_v3 import ext4
from cain.meta_v3 import ops as O

ext4.install()


def synthesize_v7(task: dict, budget: int = 400) -> dict:
    ops = 0
    tested = 0
    for p in ext4.window_sum_space(task["out_type"]):
        if ops >= budget:
            break
        r = O.evaluate(p, task)
        ops += r["ops"]
        tested += 1
        if r["solved"]:
            return {"verified": True, "program": p, "ops": ops, "tested": tested,
                    "family": "WINDOW_AGG_SUM", "task_id": task["task_id"]}
    return {"verified": False, "ops": ops, "tested": tested,
            "family": "WINDOW_AGG_SUM", "task_id": task["task_id"]}


def synthesize_v8(task: dict, budget: int = 400) -> dict:
    ops = 0
    tested = 0
    for p in ext4.clipped_scan_space(task["out_type"]):
        if ops >= budget:
            break
        r = O.evaluate(p, task)
        ops += r["ops"]
        tested += 1
        if r["solved"]:
            return {"verified": True, "program": p, "ops": ops, "tested": tested,
                    "family": "CLIPPED_SCAN", "task_id": task["task_id"]}
    return {"verified": False, "ops": ops, "tested": tested,
            "family": "CLIPPED_SCAN", "task_id": task["task_id"]}


_PATCHED = False


def install_candidates():
    """Teach ops.candidates about V7/V8 without editing the frozen module."""
    global _PATCHED
    if _PATCHED:
        return
    base = O.candidates

    def candidates(task, op, state, rng):
        if op == "V7":
            return ext4.window_sum_space(task["out_type"])
        if op == "V8":
            return ext4.clipped_scan_space(task["out_type"])
        return base(task, op, state, rng)

    O.candidates = candidates
    _PATCHED = True


install_candidates()
