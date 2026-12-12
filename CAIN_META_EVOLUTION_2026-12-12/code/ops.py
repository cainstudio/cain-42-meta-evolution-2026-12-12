"""V3 discovery operators and fail-closed candidate evaluation.

Each operator is an atomic discovery action.  The meta-policy chooses among
them; every evaluation is charged exactly, including the novelty battery and
the untouched test split.
"""
from __future__ import annotations

import random
from typing import Any

from cain.ksr81r import domains as D
from cain.ksr81r import micro_ir as IR
from cain.rsi42 import ext_ir as X
from cain.rsi42 import inventor as I

X.install()

OPS = ("SINGLE", "TWO_STAGE", "DUAL", "PIPE", "INVENT", "RANDOM")

_CACHE: dict[tuple, list[dict]] = {}


def features(task: dict) -> dict:
    f = I.analyse(task)
    f["domain"] = task["domain"]
    f["out_type"] = task["out_type"]
    f["ctx"] = "|".join(str(f.get(k)) for k in
                        ("domain", "out_type", "non_neg", "binary",
                         "has_sentinel", "monotone_out"))
    return f


def _single(dom: str, out: str) -> list[dict]:
    key = ("single", dom, out)
    if key not in _CACHE:
        _CACHE[key] = IR.enumerate_single_stage_space(dom, out)
    return list(_CACHE[key])


def _two(dom: str, out: str) -> list[dict]:
    key = ("two", dom, out)
    if key not in _CACHE:
        vec = [p for p in IR.enumerate_single_stage_space(dom, "list")]
        pseudo = [{"program": p, "domain": dom, "out_type": "list"} for p in vec]
        _CACHE[key] = IR.enumerate_two_stage_space(dom, out, pseudo,
                                                   random.Random(0), cap=20000)
    return list(_CACHE[key])


def _dual(dom: str, out: str) -> list[dict]:
    key = ("dual", dom, out)
    if key not in _CACHE:
        _CACHE[key] = X.enumerate_dual_space(dom, out, ordered=True)
    return list(_CACHE[key])


def _pipe(dom: str, out: str) -> list[dict]:
    key = ("pipe", dom, out)
    if key not in _CACHE:
        vec = [p for p in IR.enumerate_single_stage_space(dom, "list")
               if p["kind"] == "SEQ_SCAN" and p["emit"] == "vec"]
        prio = {"horner_97": 0, "horner_997": 1, "max": 2, "min": 3,
                "sum": 4, "prefix": 5, "add": 6, "xor": 7}
        vec.sort(key=lambda p: prio.get(p.get("step_tag", ""), 99))
        stage2 = X.enumerate_dual_space(dom, "int", ordered=True)[:24]
        outl = []
        for p1 in vec:
            for p2 in stage2:
                for pipe in ("direct", "x_minus_z", "z_minus_x"):
                    outl.append({"kind": "GENERIC_PIPE", "stage1": p1,
                                 "stage2": p2, "pipe": pipe})
        _CACHE[key] = outl
    return list(_CACHE[key])


def candidates(task: dict, op: str, state: dict, rng: random.Random) -> list[dict]:
    dom, out = task["domain"], task["out_type"]
    if op == "SINGLE":
        return _single(dom, out)
    if op == "TWO_STAGE":
        progs = _two(dom, out)
        rng.shuffle(progs)
        return progs
    if op == "DUAL":
        return _dual(dom, out)
    if op == "PIPE":
        return _pipe(dom, out)
    if op == "INVENT":
        lib = [e["program"] for e in state.get("library", [])
               if e.get("domain") == dom and e.get("out_type") == out]
        return lib + I.propose_for_task(task, state, rng, cap=2200)
    if op == "RANDOM":
        progs = _single(dom, out)
        rng.shuffle(progs)
        return progs
    if op == "V5":
        from cain.meta_v3 import inventor_v5
        return inventor_v5.propose(task, rng)
    if op == "V6":
        from cain.meta_v3 import ext3
        return ext3.window_kth_space(task["out_type"])
    raise ValueError(op)


def evaluate(prog: dict, task: dict) -> dict:
    """Fail-closed gate; returns solved, ops and the stage that rejected it."""
    ops = 0
    for x, y in task["train"]:
        ops += 1
        try:
            if IR.run_micro_program(prog, x) != y:
                return {"solved": False, "ops": ops, "stage": "train",
                        "false_positive": False}
        except Exception:
            return {"solved": False, "ops": ops, "stage": "train_error",
                    "false_positive": False}
    for x, y in task["adv"][:2] + task["val"] + task["adv"][2:]:
        ops += 1
        try:
            if IR.run_micro_program(prog, x) != y:
                return {"solved": False, "ops": ops, "stage": "val_adv",
                        "false_positive": False}
        except Exception:
            return {"solved": False, "ops": ops, "stage": "val_error",
                    "false_positive": False}
    # Reuse the frozen novelty battery; charge its 24 behavioural probes.
    novel, reason, sig = IR.check_novelty_and_antiwrapper(
        prog, task["domain"], set())
    ops += 24
    if not novel:
        return {"solved": False, "ops": ops, "stage": "novelty:" + reason,
                "false_positive": False}
    ops += 1
    try:
        if not all(IR.run_micro_program(prog, x) == y for x, y in task["test"]):
            return {"solved": False, "ops": ops + len(task["test"]) - 1,
                    "stage": "test_fail", "false_positive": True}
    except Exception:
        return {"solved": False, "ops": ops + len(task["test"]) - 1,
                "stage": "test_error", "false_positive": True}
    ops += len(task["test"]) - 1
    return {"solved": True, "ops": ops, "stage": "solved",
            "false_positive": False, "program": prog, "sig": sig}


def search_op(op: str, task: dict, state: dict, budget: int,
              rng: random.Random, seen: set[str]) -> dict:
    """Evaluate an operator's candidates until its slice is spent or it solves."""
    ops = 0
    tested = 0
    stage_counts: dict[str, int] = {}
    fps = 0
    best = None
    for prog in candidates(task, op, state, rng):
        if ops >= budget:
            break
        h = IR.program_hash(prog)
        if h in seen:
            continue
        seen.add(h)
        r = evaluate(prog, task)
        ops += r["ops"]
        tested += 1
        if r.get("false_positive"):
            fps += 1
        stage_counts[r["stage"].split(":")[0]] = stage_counts.get(r["stage"].split(":")[0], 0) + 1
        if r["solved"]:
            best = r
            break
    return {"solved": best is not None, "ops": ops, "tested": tested,
            "stage_counts": stage_counts, "false_positives": fps,
            "program": best["program"] if best else None,
            "sig": best.get("sig") if best else None}
