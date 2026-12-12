"""V5 primitive families: WINDOW_SPAN and TRIPLE_SCAN.

WINDOW_SPAN computes max(window)-min(window); it is outside the frozen
WINDOW_REDUCE vocabulary (which only emits one aggregate).  TRIPLE_SCAN is a
three-register scan for tasks that need a running extremum plus two derived
states.  Both are additive runtime kinds; historical files are untouched.
"""
from __future__ import annotations

import hashlib
import json

from cain.ksr81r import micro_ir as IR


def _seq(inp):
    return IR._extract_seq_and_param(inp)


def run_window_span(prog, inp):
    seq, p = _seq(inp)
    n = len(seq)
    if n == 0:
        return [] if prog["emit"] == "vec" else 0
    wm = prog["win_mode"]
    if wm == "param_k":
        w = max(1, min(abs(p), n))
    elif wm == "const_2":
        w = min(2, n)
    elif wm == "const_3":
        w = min(3, n)
    elif wm == "const_4":
        w = min(4, n)
    else:
        w = min(3, n)
    out = [max(seq[i:i + w]) - min(seq[i:i + w]) for i in range(n - w + 1)]
    em = prog["emit"]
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


def _init(mode, seq):
    if mode == "const_0":
        return 0
    if mode == "const_1":
        return 1
    if mode == "first_x":
        return seq[0] if seq else 0
    if mode == "neg_inf":
        return -10 ** 9
    return 0


def run_triple_scan(prog, inp):
    seq, p = _seq(inp)
    if not seq:
        return [] if prog["emit"].startswith("vec") else 0
    a, b, c = (_init(prog["init_a"], seq), _init(prog["init_b"], seq),
               _init(prog["init_c"], seq))
    oa, ob, oc = [], [], []
    prev_a = a
    prev_x = seq[0]
    for i, x in enumerate(seq):
        env = {"a": a, "b": b, "c": c, "prev_a": prev_a, "x": x,
               "prev_x": prev_x, "idx": i, "p": p}
        na = IR.eval_ast(prog["step_a"], env)
        e2 = dict(env); e2["na"] = na
        nb = IR.eval_ast(prog["step_b"], e2)
        e3 = dict(env); e3["na"] = na; e3["nb"] = nb
        nc = IR.eval_ast(prog["step_c"], e3)
        prev_a, a, b, c = a, na, nb, nc
        oa.append(a); ob.append(b); oc.append(c)
        prev_x = x
    em = prog["emit"]
    if em == "vec_a":
        return oa
    if em == "vec_b":
        return ob
    if em == "vec_c":
        return oc
    if em == "last_a":
        return oa[-1]
    if em == "last_b":
        return ob[-1]
    if em == "last_c":
        return oc[-1]
    if em == "max_b":
        return max(ob)
    if em == "max_c":
        return max(oc)
    if em == "min_c":
        return min(oc)
    raise ValueError(em)


def run_window_kth(prog, inp):
    seq, p = _seq(inp)
    n = len(seq)
    if n == 0:
        return [] if prog["emit"] == "vec" else 0
    wm = prog.get("win_mode", "const_3")
    if wm == "param_k":
        w = max(1, min(abs(p), n))
    elif wm == "const_2":
        w = min(2, n)
    elif wm == "const_4":
        w = min(4, n)
    else:
        w = min(3, n)
    rank = int(prog.get("rank", 2))
    out = []
    for i in range(n - w + 1):
        sl = sorted(seq[i:i + w], reverse=True)
        out.append(sl[min(rank, len(sl)) - 1])
    em = prog.get("emit", "max")
    if em == "vec":
        return out
    if em == "max":
        return max(out)
    if em == "min":
        return min(out)
    if em == "last":
        return out[-1]
    return max(out)


def run_latch_transitions(prog, inp):
    seq, p = _seq(inp)
    s = 0
    cnt = 0
    out = []
    prev = None
    for x in seq:
        ns = 1 if x >= p else (0 if x <= -p else s)
        if prev is not None and ns != prev:
            cnt += 1
        prev = ns
        s = ns
        out.append(cnt)
    em = prog.get("emit", "count")
    if em == "vec":
        return out
    if em == "last":
        return cnt
    return cnt


_ORIG = IR.run_micro_program


def run_micro_program(prog, inp, lib_map=None):
    if prog.get("kind") == "WINDOW_SPAN":
        return run_window_span(prog, inp)
    if prog.get("kind") == "TRIPLE_SCAN":
        return run_triple_scan(prog, inp)
    if prog.get("kind") == "LATCH_TRANSITIONS":
        return run_latch_transitions(prog, inp)
    if prog.get("kind") == "WINDOW_KTH":
        return run_window_kth(prog, inp)
    return _ORIG(prog, inp, lib_map)


_INSTALLED = False


def install():
    global _INSTALLED
    if _INSTALLED:
        return
    IR.run_micro_program = run_micro_program
    _INSTALLED = True


def window_span_space(out_type: str) -> list[dict]:
    emits = ("vec",) if out_type == "list" else ("max", "min", "last", "sum")
    return [{"kind": "WINDOW_SPAN", "win_mode": wm, "emit": em,
             "family_tag": "window_span", "step_tag": f"span_{wm}"}
            for wm in ("param_k", "const_2", "const_3", "const_4")
            for em in emits]


def latch_space(out_type: str) -> list[dict]:
    emits = ("vec",) if out_type == "list" else ("count", "last")
    return [{"kind": "LATCH_TRANSITIONS", "emit": em,
             "family_tag": "latch", "step_tag": "hysteresis_transitions"}
            for em in emits]


def window_kth_space(out_type: str) -> list[dict]:
    emits = ("vec",) if out_type == "list" else ("max", "min", "last")
    return [{"kind": "WINDOW_KTH", "win_mode": wm, "rank": r, "emit": em,
             "family_tag": "window_kth", "step_tag": f"kth_{wm}_{r}"}
            for wm in ("param_k", "const_2", "const_3", "const_4")
            for r in (1, 2, 3) for em in emits]


def program_hash(prog):
    return hashlib.sha256(json.dumps(prog, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()[:16]
