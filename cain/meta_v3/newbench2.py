"""Development instances for the V7/V8 families (SO-4).

These are *development* tasks, analogous to nb_dev_window_span / nb_dev_window_kth.
The held-out endpoint remains newbench.HELD_OUT_IDS, which is never used to
choose or verify a candidate.  Registering new task ids at import time does not
modify the frozen newbench.py file or its preregistered hashes.
"""
from __future__ import annotations

from cain.ksr81r import domains as D
from cain.meta_v3 import newbench as NB


def _window_kmax(inp):
    seq, k = inp
    w = max(1, min(k, len(seq)))
    return max(sum(seq[i:i + w]) for i in range(len(seq) - w + 1))


SPECS = [
    {"id": "nb_dev_window_kmax", "family": "window", "domain": "sequential",
     "tier": 4, "out_type": "int", "fn": _window_kmax},
    {"id": "nb_dev_clipped", "family": "arith", "domain": "algebraic",
     "tier": 3, "out_type": "int", "fn": NB._clipped},
]

for s in SPECS:
    D.TASKS_BY_ID[s["id"]] = s
    D.TASKS_BY_DOMAIN.setdefault(s["domain"], []).append(s)

DEV_IDS = [s["id"] for s in SPECS]


def build(task_id: str, seed: int, tag: str = "newbench2") -> dict:
    return D.build_task_instance(task_id, seed, tag)
