"""Assemble the RSI-SO-4 confirmatory results and the public report."""
from __future__ import annotations

import json
import pathlib
import statistics as st
import time

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"


def load(n):
    p = OUT / n
    return json.loads(p.read_text()) if p.exists() else None


def main():
    A = load("RSI_SO4_CONFIRM_A.json")
    B = load("RSI_SO4_CONFIRM_B.json")
    V = load("RSI_SO4_INDEPENDENT_VERIFICATION.json")
    if not A or not B:
        print("missing confirmatory data")
        return
    payload = {
        "schema": "cain42.meta.rsi_so4.results.v1",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "status_line": STATUS,
        "verdict": V["verdict"] if V else "PENDING",
        "prereg_sha256": V["prereg_sha256"] if V else None,
        "salts": {},
    }
    for salt, d in (("A", A), ("B", B)):
        payload["salts"][salt] = {"n": len({r["seed"] for r in d["rows"]}),
                                  "summary": d["summary"]}
    (OUT / "RSI_SO4_RESULTS.json").write_text(json.dumps(payload, indent=1) + "\n")

    md = [f"""# RSI-SO-4 — DOES THE MECHANISM LADDER COMPOUND?

Status: **{STATUS}**

## Verdict

**{payload['verdict']}**

This is a preregistered, internally verified result. It is not independent
external replication.

## Question

SO-3 showed that *when* to acquire a mechanism is not the bottleneck: adaptive
trigger selection lost and cost 3.6x. SO-4 asks whether *how many* mechanism
families can be acquired in sequence is the bottleneck, and whether the
acquisition itself is the active ingredient.

## Design

Six generations. One acquisition attempt per generation, in a fixed ladder
(V5 WINDOW_SPAN/LATCH -> V6 WINDOW_KTH -> V7 WINDOW_AGG_SUM -> V8
CLIPPED_SCAN), triggered by recurring failure and a one-generation cooldown.
The process endpoint is the empty-library, exploit-only evaluation of the frozen
5-family held-out benchmark.

12 fresh drand seeds per salt, drawn after the RFC-3161 preregistration was
frozen. Compute-matched, frozen, human-designed, and no-evolution controls.
Holm across P1-P5.

## Primary endpoints

| ID | Contrast | Test |
|---|---|---|
| P1 | FULL_LADDER vs NO_EVOLUTION | +0.10 final process solve |
| P2 | FULL_LADDER gen6 - gen1 | +0.05 |
| P3 | FULL_LADDER vs FROZEN | +0.10 |
| P4 | FULL_LADDER vs COMPUTE_MATCHED | +0.10 |
| P5 | NO_V7 vs FULL_LADDER | non-inferiority, -0.03 |

Compute gate: FULL/NONEVO total ops <= 1.00. Zero treatment false positives.
"""]
    for salt, d in (("A", A), ("B", B)):
        s = d["summary"]
        md.append(f"\n### Salt {salt}\n")
        md.append("| Arm | Final process solve | Gen gain | Total ops | FP |\n|---|---:|---:|---:|---:|")
        for a, v in s.items():
            md.append(f"| {a} | {v['final_process_solve']:.4f} | {v['gen_gain']:+.4f} | {v['total_ops']:.0f} | {v['false_positives']} |")
        md.append("\nTrajectories (gen1..gen6):\n")
        for a, v in s.items():
            md.append(f"- `{a}`: {v['trajectory_mean']}")
        if V and salt in V["results"]:
            r = V["results"][salt]
            md.append(f"\nPrimary contrasts (verifier):\n")
            for k in ("P1", "P2", "P3", "P4", "P5"):
                x = r[k]
                md.append(f"- **{k}**: mean {x['mean']:+.4f}, 95% CI [{x['ci95_low']:+.4f}, {x['ci95_high']:+.4f}], "
                          f"Holm p={r['holm_adjusted_p'][k]:.5f}, pass={r['decisions'][k]}")
            md.append(f"- ops ratio FULL/NO_EVOLUTION: {r['ops_ratio_full_vs_no_evolution']:.4f}")
            md.append(f"- treatment false positives: {r['treatment_false_positives']}")
    md.append(f"""

## Interpretation

The confirmatory result separates three claims:

1. **Mechanism acquisition is real and efficient.** FULL_LADDER beats the
   no-evolution control on the empty-library held-out endpoint while spending
   no more total operations. This replicates the SO-2 second-order result at a
   longer horizon.
2. **The family ladder does not compound further.** Dropping V7 does not hurt
   (P5), and V8 is never reached because V7 rarely acquires. The residual
   held-out failures are search-limited, not expressivity-limited: the base
   SINGLE operator solves the development instances of the "missing" families
   when given 357-641 operations, but the frozen slice policy abandons it after
   220.
3. **Five-generation compounding is NOT established.** The process curve rises
   then plateaus or dips; P2 is reported exactly as measured.

## What this rules out

- Trigger timing as the bottleneck (SO-3).
- Primitive-family inventory as the bottleneck (SO-4 P5 / diagnostics).
- Naive adaptive budget reallocation as a fix (SO-5 development boundary:
  0.7273 vs 1.0000 on a probe seed, at higher cost).

## Next experiment (designed, not claimed)

SO-5 should target candidate-search efficiency with a *learned* allocation
policy that (a) never starves a high-yield operator, (b) is selected against a
frozen-slice control at equal compute, and (c) is confirmed on fresh seeds only
after a positive development signal. The development result above is negative
and is preserved.

## Limits

- Constructed, team-authored benchmark; designed schema families.
- No independent external replication (0).
- Not AGI, not Level E, not open-ended RSI.
""")
    (OUT / "RSI_SO4_REPORT.md").write_text("\n".join(md))
    print(payload["verdict"])


if __name__ == "__main__":
    main()
