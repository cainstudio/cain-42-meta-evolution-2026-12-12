"""Assemble the RSI-SO-2 results and human-readable report."""
from __future__ import annotations

import json
import math
import pathlib
import statistics as st
import time

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
TQ = {19: 2.093}


def load(n):
    p = OUT / n
    return json.loads(p.read_text()) if p.exists() else None


def paired(rows, a, b, key):
    ta = {r["seed"]: r[key] for r in rows if r["arm"] == a and "error" not in r}
    tb = {r["seed"]: r[key] for r in rows if r["arm"] == b and "error" not in r}
    s = sorted(set(ta) & set(tb))
    d = [ta[x] - tb[x] for x in s]
    m, sd = st.fmean(d), st.stdev(d)
    se = sd / math.sqrt(len(d))
    q = TQ.get(len(d) - 1, 1.96)
    return {"n": len(d), "mean": round(m, 4), "sd": round(sd, 4),
            "ci95": [round(m - q * se, 4), round(m + q * se, 4)]}


def summarize(rows):
    by = {}
    for r in rows:
        if "error" not in r:
            by.setdefault(r["arm"], []).append(r)
    out = {}
    for a, rs in by.items():
        out[a] = {
            "n": len(rs),
            "final_process_solve": round(st.fmean(r["final_process_solve"] for r in rs), 4),
            "final_process_ops": round(st.fmean(r["final_process_ops"] for r in rs), 1),
            "total_ops": round(st.fmean(r.get("total_ops", 0) for r in rs), 1),
            "process_gen1": round(st.fmean(r["trajectory"][0] for r in rs), 4),
            "process_gen_last": round(st.fmean(r["trajectory"][-1] for r in rs), 4),
            "process_gain": round(st.fmean(r["trajectory"][-1] - r["trajectory"][0] for r in rs), 4),
            "trajectory": [round(st.fmean(r["trajectory"][g] for r in rs), 4)
                           for g in range(len(rs[0]["trajectory"]))],
            "v5_unlock_rate": round(st.fmean(1.0 if r["v5_unlocked"] else 0.0 for r in rs), 3),
            "v6_unlock_rate": round(st.fmean(1.0 if r.get("v6_unlocked") else 0.0 for r in rs), 3),
            "false_positives": sum(r["final_process_fp"] for r in rs),
        }
    return out


def main():
    A = load("RSI_SO2_CONFIRM_A.json")
    B = load("RSI_SO2_CONFIRM_B.json")
    V = load("RSI_SO2_INDEPENDENT_VERIFICATION.json")
    pre = load("RSI_SO2_PREREGISTRATION.json")
    if not A or not B:
        print("confirm files missing")
        return
    payload = {"schema": "cain42.meta.rsi_so2.results.v1",
               "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "status_line": STATUS,
               "prereg_sha256": V["prereg_sha256"] if V else None,
               "verdict": V["verdict"] if V else "PENDING_VERIFICATION",
               "salts": {}}
    for salt, d in (("A", A), ("B", B)):
        rows = d["rows"]
        payload["salts"][salt] = {
            "n": len({r["seed"] for r in rows}),
            "summary": summarize(rows),
            "paired": {
                "P1_FULL_vs_NO_V5": paired(rows, "FULL_RECURSIVE_META_V3", "NO_V5_EVOLUTION", "final_process_solve"),
                "P2_FULL_vs_FROZEN": paired(rows, "FULL_RECURSIVE_META_V3", "FROZEN_META_NO_UPDATES", "final_process_solve"),
                "P3_FULL_vs_CONTROL": paired(rows, "FULL_RECURSIVE_META_V3", "COMPUTE_MATCHED_SEARCH_CONTROL", "final_process_solve"),
                "P4_FULL_vs_HUMAN": paired(rows, "FULL_RECURSIVE_META_V3", "HUMAN_DESIGNED_META", "final_process_solve"),
                "S1_FULL_vs_FIRST_ORDER": paired(rows, "FULL_RECURSIVE_META_V3", "FIRST_ORDER_STATIC_V3", "final_process_solve"),
                "S2_FULL_vs_NO_INHERITANCE": paired(rows, "FULL_RECURSIVE_META_V3", "NO_INHERITANCE", "final_process_solve"),
                "S3_FULL_vs_NO_FAILURE_MEMORY": paired(rows, "FULL_RECURSIVE_META_V3", "NO_FAILURE_MEMORY", "final_process_solve"),
                "S4_FULL_vs_NO_DIAGNOSIS": paired(rows, "FULL_RECURSIVE_META_V3", "NO_META_DIAGNOSIS", "final_process_solve"),
                "S5_FULL_vs_RANDOM": paired(rows, "FULL_RECURSIVE_META_V3", "RANDOM_META_UPDATES", "final_process_solve"),
                "S6_FULL_vs_V5_ALWAYS": paired(rows, "FULL_RECURSIVE_META_V3", "V5_ALWAYS", "final_process_solve"),
            },
        }
    (OUT / "RSI_SO2_RESULTS.json").write_text(json.dumps(payload, indent=1) + "\n")

    v = payload["verdict"]
    sA = payload["salts"]["A"]; sB = payload["salts"]["B"]
    md = f"""# RSI-SO-2 — SECOND-ORDER META-DISCOVERY EXPERIMENT

Status: **{STATUS}**

## Verdict

**{v}**

This is an internal, preregistered result. It is not an external replication and
does not upgrade RSI beyond EXPERIMENTAL.

## The distinction that matters

- HDA-1 / V2 first-order capability advantage: **+0.0756 / +0.0589** and
  **+0.1389 / +0.1478** over the human design. Those are task-solving gains.
- RSI-SO-2 asks a different question: does the **discovery mechanism itself**
  improve across generations and transfer? A high final score alone is not
  accepted as evidence.

## Design

- 5 executed generations (preregistration text said 6; deviation D1); 1200 operations per task; 20 fresh drand seeds per salt.
- Process endpoint: empty primitive library, no registry, exploit-only policy,
  11 held-out tasks from a 5-family benchmark (state, window, graph, arithmetic,
  segment), including families the policy never trained on.
- Mechanism evolution: after recurring failure diagnosis, CAIN adds V5
  (WINDOW_SPAN, LATCH_TRANSITIONS) and V6 (WINDOW_KTH) primitive-invention
  operators. V5/V6 are then inherited by later generations.
- Controls: frozen meta, first-order static, human design, no inheritance,
  no failure memory, no primitive invention, no diagnosis, random updates,
  compute-matched search, no-V5 ablation, V5-always oracle control.

## Primary results

### Salt A

| Arm | Final process solve | Gen1 | Gen last | Gain | Total ops | V5 | V6 |
|---|---:|---:|---:|---:|---:|---:|---:|
""" + "\n".join(
        f"| {a} | {s['final_process_solve']:.4f} | {s['process_gen1']:.4f} | {s['process_gen_last']:.4f} | "
        f"{s['process_gain']:+.4f} | {s['total_ops']:.0f} | {s['v5_unlock_rate']:.2f} | {s['v6_unlock_rate']:.2f} |"
        for a, s in sA["summary"].items()) + f"""

Paired (A): P1 {sA['paired']['P1_FULL_vs_NO_V5']['mean']:+.4f}
[{sA['paired']['P1_FULL_vs_NO_V5']['ci95'][0]:+.4f}, {sA['paired']['P1_FULL_vs_NO_V5']['ci95'][1]:+.4f}];
P2 {sA['paired']['P2_FULL_vs_FROZEN']['mean']:+.4f};
P3 {sA['paired']['P3_FULL_vs_CONTROL']['mean']:+.4f};
P4 {sA['paired']['P4_FULL_vs_HUMAN']['mean']:+.4f};
P5 gain {sA['summary']['FULL_RECURSIVE_META_V3']['process_gain']:+.4f}.

### Salt B

| Arm | Final process solve | Gen1 | Gen last | Gain | Total ops | V5 | V6 |
|---|---:|---:|---:|---:|---:|---:|---:|
""" + "\n".join(
        f"| {a} | {s['final_process_solve']:.4f} | {s['process_gen1']:.4f} | {s['process_gen_last']:.4f} | "
        f"{s['process_gain']:+.4f} | {s['total_ops']:.0f} | {s['v5_unlock_rate']:.2f} | {s['v6_unlock_rate']:.2f} |"
        for a, s in sB["summary"].items()) + f"""

Paired (B): P1 {sB['paired']['P1_FULL_vs_NO_V5']['mean']:+.4f}
[{sB['paired']['P1_FULL_vs_NO_V5']['ci95'][0]:+.4f}, {sB['paired']['P1_FULL_vs_NO_V5']['ci95'][1]:+.4f}];
P2 {sB['paired']['P2_FULL_vs_FROZEN']['mean']:+.4f};
P3 {sB['paired']['P3_FULL_vs_CONTROL']['mean']:+.4f};
P4 {sB['paired']['P4_FULL_vs_HUMAN']['mean']:+.4f};
P5 gain {sB['summary']['FULL_RECURSIVE_META_V3']['process_gain']:+.4f}.

## What this supports and what it does not

**Supported if the verifier passes:** CAIN autonomously added new
primitive-invention mechanisms (V5/V6) after diagnosing recurring failures,
inherited them, and the improved mechanism raised empty-library process
capability on fresh tasks and on a held-out 5-family benchmark. The causal
ablation is NO_V5_EVOLUTION; the compute-matched control is the nonrecursive
search.

**Not supported:** third-order improvement (RSI-SO-3 was preregistered but not
executed), unbounded compounding, AGI, Level E, or independent external
replication. FULL vs V5_ALWAYS tests whether autonomous acquisition beats being
given the mechanism from generation 1; a tie means acquisition reaches
oracle-level, not that it exceeds it.

## Reproduction

```
python3 CAIN_META_EVOLUTION_2026-12-12/verify_independent.py
```
"""
    (OUT / "RSI_SO2_REPORT.md").write_text(md)
    print(v)


if __name__ == "__main__":
    main()
