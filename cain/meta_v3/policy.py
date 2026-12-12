"""CAIN_FAILURE_MEMORY_V3 and the V3 meta-discovery policy.

The policy is a contextual UCB bandit over discovery operators.  It records
successes, failures, costs and failure stages with provenance, and inherits the
weighted statistics across generations.  Failure memory is advisory: it changes
priors, never admits a primitive and never authorizes execution.
"""
from __future__ import annotations

import copy
import json
import math
import random
import time
from typing import Any

from cain.meta_v3 import ops as OPS


class FailureMemoryV3:
    def __init__(self, inherit: bool = True, contextual: bool = True):
        self.inherit = inherit
        self.contextual = contextual
        self.entries: list[dict] = []
        self.stats: dict[str, dict[str, dict]] = {}
        self.global_stats: dict[str, dict] = {}

    def _bucket(self, ctx: str, op: str) -> dict:
        key = ctx if self.contextual else "GLOBAL"
        self.stats.setdefault(key, {}).setdefault(op, {"n": 0, "s": 0, "ops": 0,
                                                       "stages": {}})
        return self.stats[key][op]

    def record(self, ctx: str, op: str, result: dict, gen: int, task_id: str) -> None:
        b = self._bucket(ctx, op)
        b["n"] += 1
        b["s"] += int(result["solved"])
        b["ops"] += int(result["ops"])
        for k, v in result.get("stage_counts", {}).items():
            b["stages"][k] = b["stages"].get(k, 0) + v
        g = self.global_stats.setdefault(op, {"n": 0, "s": 0, "ops": 0})
        g["n"] += 1
        g["s"] += int(result["solved"])
        g["ops"] += int(result["ops"])
        self.entries.append({
            "gen": gen, "task_id": task_id, "context": ctx, "operator": op,
            "solved": bool(result["solved"]), "ops": int(result["ops"]),
            "tested": int(result.get("tested", 0)),
            "stage_counts": result.get("stage_counts", {}),
            "verified": bool(result["solved"]),
            "provenance": "V3 discovery attempt; solved means train+val+adv+novelty+untouched test passed",
        })

    def prior(self, ctx: str, op: str) -> tuple[float, float]:
        if not self.contextual:
            g = self.global_stats.get(op)
            if not g:
                return 1.0, 1.0
            return 1.0 + g["s"], 1.0 + max(0, g["n"] - g["s"])
        b = self.stats.get(ctx, {}).get(op)
        if not b:
            g = self.global_stats.get(op)
            if g and g["n"] >= 4:
                return 1.0 + g["s"] / g["n"] * 2, 1.0 + (1 - g["s"] / g["n"]) * 2
            return 1.0, 1.0
        return 1.0 + b["s"], 1.0 + max(0, b["n"] - b["s"])

    def accuracy(self, ctx: str, op: str) -> float:
        a, b = self.prior(ctx, op)
        return a / (a + b)

    def contradictions(self) -> list[dict]:
        out = []
        for ctx, ops in self.stats.items():
            for op, b in ops.items():
                if b["n"] >= 4 and 0 < b["s"] < b["n"]:
                    out.append({"context": ctx, "operator": op,
                                "successes": b["s"], "failures": b["n"] - b["s"],
                                "note": "context-dependent, not globally reliable"})
        return out

    def obsolete(self, global_mean: float) -> list[str]:
        return [op for op, g in self.global_stats.items()
                if g["n"] >= 6 and g["s"] / g["n"] < global_mean - 0.15]

    def dump(self, path) -> None:
        json.dump({"schema": "cain42.meta.failure_memory.v3",
                   "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "entries": self.entries, "stats": self.stats,
                   "global_stats": self.global_stats,
                   "contradictions": self.contradictions()},
                  open(path, "w"), indent=1)


class MetaPolicyV3:
    def __init__(self, mode: str = "full", operator_set=OPS.OPS,
                 memory: FailureMemoryV3 | None = None, seed: int = 0,
                 static_order: tuple[str, ...] | None = None,
                 exploration: float = 0.9):
        self.mode = mode
        self.operator_set = tuple(operator_set)
        self.memory = memory or FailureMemoryV3()
        self.static_order = static_order or ("SINGLE", "DUAL", "TWO_STAGE",
                                             "PIPE", "INVENT", "RANDOM")
        self.exploration = exploration
        self.rng = random.Random(seed)
        self.updates = 0
        self.meta_history: list[dict] = []
        self.blocked: set[str] = set()

    def _ctx(self, feats: dict) -> str:
        if self.mode == "no_diag":
            return "GLOBAL"
        return feats["ctx"]

    def _score(self, ctx: str, op: str, total: int, explore: bool) -> float:
        a, b = self.memory.prior(ctx, op)
        mean = a / (a + b)
        n = a + b - 2
        bonus = (self.exploration if explore else 0.0) * math.sqrt(
            math.log(total + 2) / (n + 1))
        penalty = 0.15 if op in self.blocked else 0.0
        return mean + bonus - penalty

    def rank(self, feats: dict, explore: bool = True) -> list[str]:
        ctx = self._ctx(feats)
        if self.mode == "random":
            ops = list(self.operator_set)
            self.rng.shuffle(ops)
            return ops
        if self.mode == "static":
            return [op for op in self.static_order if op in self.operator_set]
        total = sum(g["n"] for g in self.memory.global_stats.values())
        scored = [(self._score(ctx, op, total, explore), op) for op in self.operator_set]
        scored.sort(reverse=True)
        return [op for _, op in scored]

    def choose(self, feats: dict, explore: bool = True) -> str:
        return self.rank(feats, explore)[0]

    def update(self, feats: dict, op: str, result: dict, gen: int, task_id: str) -> None:
        ctx = self._ctx(feats)
        if self.mode in ("frozen", "static", "no_inheritance"):
            return
        if self.mode == "no_failure_memory":
            # record only global counts; no contextual/failure priors
            g = self.memory.global_stats.setdefault(op, {"n": 0, "s": 0, "ops": 0})
            g["n"] += 1
            g["s"] += int(result["solved"])
            g["ops"] += int(result["ops"])
            return
        self.memory.record(ctx, op, result, gen, task_id)
        self.updates += 1

    def meta_update(self, gen: int) -> dict:
        """End-of-generation policy revision (the inheritable improvement)."""
        if self.mode in ("frozen", "static", "no_inheritance", "random",
                         "no_failure_memory"):
            return {"gen": gen, "changed": False, "reason": self.mode}
        total_n = sum(g["n"] for g in self.memory.global_stats.values())
        if total_n == 0:
            return {"gen": gen, "changed": False, "reason": "no data"}
        mean = sum(g["s"] for g in self.memory.global_stats.values()) / total_n
        obsolete = self.memory.obsolete(mean)
        # Do not permanently block; apply a shrinking penalty only for the next gen.
        self.blocked = set(obsolete)
        rec = {"gen": gen, "changed": bool(obsolete), "global_mean": round(mean, 4),
               "obsolete_operators": obsolete,
               "contradictions": len(self.memory.contradictions()),
               "decisions": len(self.memory.entries)}
        self.meta_history.append(rec)
        return rec

    def snapshot(self) -> dict:
        return {"mode": self.mode, "operator_set": list(self.operator_set),
                "stats": copy.deepcopy(self.memory.stats),
                "global_stats": copy.deepcopy(self.memory.global_stats),
                "blocked": sorted(self.blocked)}
