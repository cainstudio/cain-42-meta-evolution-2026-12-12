"""Independently specified 5-family cross-domain benchmark.

These task families are not used to tune the V3 policy.  They are evaluated only
after the policy is frozen, with an empty primitive library, to test transfer of
the meta-discovery policy to unfamiliar generators.
"""
from __future__ import annotations

import random

from cain.ksr81r import domains as D


def _dd_duration(inp):
    seq, _ = inp
    if not seq:
        return 0
    rmax = seq[0]
    cur = best = 0
    for x in seq:
        if x > rmax:
            rmax = x
            cur = 0
        else:
            cur += 1
            if cur > best:
                best = cur
    return best


def _window_span(inp):
    seq, k = inp
    w = max(1, min(k, len(seq)))
    return max(max(seq[i:i + w]) - min(seq[i:i + w])
               for i in range(len(seq) - w + 1))


def _poly_drawdown(inp):
    vec, p = inp
    acc = 0
    pref = []
    for x in vec:
        acc = (acc * p + x) % 97
        pref.append(acc)
    rmax = pref[0]
    best = 0
    for v in pref:
        if v > rmax:
            rmax = v
        best = max(best, rmax - v)
    return best


def _regime_transitions(inp):
    stream, p = inp
    s = 0
    h = []
    for x in stream:
        if x >= p:
            s = 1
        elif x <= -p:
            s = 0
        h.append(s)
    return sum(1 for i in range(1, len(h)) if h[i] != h[i - 1])


def _window_kth(inp):
    seq, k = inp
    w = max(1, min(k, len(seq)))
    return max(sorted(seq[i:i + w], reverse=True)[min(1, w - 1)]
               for i in range(len(seq) - w + 1))


def _clipped(inp):
    s = 0
    tot = 0
    for x in inp[0]:
        s = max(0, s + x - inp[1])
        tot += s
    return tot


SPECS = [
    # family: state
    {"id": "nb_state_span", "family": "state", "domain": "sequential", "tier": 3, "out_type": "list",
     "fn": lambda inp: [max(inp[0][:i + 1]) - min(inp[0][:i + 1]) for i in range(len(inp[0]))]},
    {"id": "nb_state_dd_duration", "family": "state", "domain": "sequential", "tier": 4, "out_type": "int",
     "fn": _dd_duration},
    # family: window
    {"id": "nb_window_kmax", "family": "window", "domain": "sequential", "tier": 3, "out_type": "int",
     "fn": lambda inp: max(sum(inp[0][i:i + max(1, min(inp[1], len(inp[0])))])
                           for i in range(len(inp[0]) - max(1, min(inp[1], len(inp[0]))) + 1))},
    {"id": "nb_window_span", "family": "window", "domain": "sequential", "tier": 4, "out_type": "int",
     "fn": _window_span},
    {"id": "nb_window_kth", "family": "window", "domain": "sequential", "tier": 4, "out_type": "int",
     "fn": _window_kth},
    # family: graph
    {"id": "nb_graph_dist", "family": "graph", "domain": "graph", "tier": 3, "out_type": "list",
     "fn": lambda inp: D._bfs_dists(inp[0], inp[2])},
    {"id": "nb_graph_far", "family": "graph", "domain": "graph", "tier": 4, "out_type": "int",
     "fn": lambda inp: (lambda d: max([v for di, v in zip(d, inp[1]) if 3 <= di < 99] or [-999]))(
         D._bfs_dists(inp[0], inp[2]))},
    # family: arithmetic
    {"id": "nb_arith_poly_dd", "family": "arith", "domain": "algebraic", "tier": 4, "out_type": "int",
     "fn": _poly_drawdown},
    {"id": "nb_arith_clipped", "family": "arith", "domain": "algebraic", "tier": 3, "out_type": "int",
     "fn": _clipped},
    # family: segment
    {"id": "nb_seg_changes", "family": "segment", "domain": "sequential", "tier": 3, "out_type": "int",
     "fn": lambda inp: sum(1 for i in range(1, len(inp[0])) if inp[0][i] != inp[0][i - 1])},
    {"id": "nb_seg_regime", "family": "segment", "domain": "dynamic", "tier": 4, "out_type": "int",
     "fn": _regime_transitions},
]

DEV_SPECS = [
    {"id": "nb_dev_window_span", "family": "window", "domain": "sequential",
     "tier": 4, "out_type": "int", "fn": _window_span},
    {"id": "nb_dev_regime", "family": "segment", "domain": "dynamic",
     "tier": 4, "out_type": "int", "fn": _regime_transitions},
    {"id": "nb_dev_window_kth", "family": "window", "domain": "sequential",
     "tier": 4, "out_type": "int", "fn": _window_kth},
]

for s in SPECS + DEV_SPECS:
    D.TASKS_BY_ID[s["id"]] = s
    D.TASKS_BY_DOMAIN.setdefault(s["domain"], []).append(s)

HELD_OUT_IDS = [s["id"] for s in SPECS]
FAMILIES = sorted({s["family"] for s in SPECS})


def build(task_id: str, seed: int, tag: str = "newbench") -> dict:
    return D.build_task_instance(task_id, seed, tag)
