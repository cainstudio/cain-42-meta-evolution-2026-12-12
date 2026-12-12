"""V7/V8 primitive families: WINDOW_AGG_SUM and CLIPPED_SCAN.

These are additive runtime kinds layered on top of ext3.  Historical files are
untouched: ext3.install() runs first, then this module wraps the already-patched
executor.

WINDOW_AGG_SUM emits an aggregate over sliding-window sums (the k-max-sum family
that WINDOW_SPAN / WINDOW_KTH cannot express).
CLIPPED_SCAN is a reflected/clipped running accumulator with an emitted total
(the clipped cumulative-sum family).
"""
from __future__ import annotations

import hashlib
import json

from cain.ksr81r import micro_ir as IR
from cain.meta_v3 import ext3


def _seq(inp):
    return IR._extract_seq_and_param(inp)


def run_window_sum(prog, inp):
    seq, p = _seq(inp)
    n = len(seq)
    if n == 0:
        return [] if prog.get("emit") == "vec" else 0
    wm = prog.get("win_mode", "const_3")
    if wm == "param_k":
        w = max(1, min(abs(p), n))
    elif wm == "const_2":
        w = min(2, n)
    elif wm == "const_4":
        w = min(4, n)
    else:
        w = min(3, n)
    out = [sum(seq[i:i + w]) for i in range(n - w + 1)]
    em = prog.get("emit", "max")
    if em == "vec":
        return out
    if em == "max":
        return max(out)
    if em == "min":
        return min(out)
    if em == "last":
        return out[-1]
    if em == "sum":
        return sum(out)
    raise ValueError(em)


def run_clipped_scan(prog, inp):
    vec, p = _seq(inp)
    floor = int(prog.get("floor", 0))
    sub = prog.get("sub", "p")
    s = 0
    tot = 0
    out = []
    for x in vec:
        s = max(floor, s + x - (p if sub == "p" else 0))
        tot += s
        out.append(s)
    em = prog.get("emit", "total")
    if em == "vec":
        return out
    if em == "last":
        return s
    if em == "max":
        return max(out) if out else 0
    return tot


_PREV = None
_INSTALLED = False


def install():
    global _PREV, _INSTALLED
    if _INSTALLED:
        return
    ext3.install()
    _PREV = IR.run_micro_program

    def run_micro_program(prog, inp, lib_map=None):
        k = prog.get("kind")
        if k == "WINDOW_AGG_SUM":
            return run_window_sum(prog, inp)
        if k == "CLIPPED_SCAN":
            return run_clipped_scan(prog, inp)
        return _PREV(prog, inp, lib_map)

    IR.run_micro_program = run_micro_program
    _INSTALLED = True


def window_sum_space(out_type: str) -> list[dict]:
    emits = ("vec",) if out_type == "list" else ("max", "min", "last", "sum")
    return [{"kind": "WINDOW_AGG_SUM", "win_mode": wm, "emit": em,
             "family_tag": "window_agg_sum", "step_tag": f"wsum_{wm}"}
            for wm in ("param_k", "const_2", "const_3", "const_4")
            for em in emits]


def clipped_scan_space(out_type: str) -> list[dict]:
    emits = ("vec",) if out_type == "list" else ("total", "last", "max")
    return [{"kind": "CLIPPED_SCAN", "floor": fl, "sub": sub, "emit": em,
             "family_tag": "clipped_scan", "step_tag": f"clip_{fl}_{sub}"}
            for fl in (0, 1)
            for sub in ("p", "zero")
            for em in emits]


def program_hash(prog):
    return hashlib.sha256(json.dumps(prog, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()[:16]
