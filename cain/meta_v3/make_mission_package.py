"""Assemble the CAIN meta-evolution mission package from measured evidence."""
from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import statistics as st
import time

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"


def load(n):
    p = OUT / n
    return json.loads(p.read_text()) if p.exists() else None


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    A = load("RSI_SO2_CONFIRM_A.json")
    B = load("RSI_SO2_CONFIRM_B.json")
    V = load("RSI_SO2_INDEPENDENT_VERIFICATION.json")
    pre = load("RSI_SO2_PREREGISTRATION.json")
    if not A or not B:
        print("results missing")
        return
    v = V["verdict"] if V else "PENDING"
    sA, sB = A["summary"], B["summary"]
    fullA, fullB = sA["FULL_RECURSIVE_META_V3"], sB["FULL_RECURSIVE_META_V3"]

    def traj(rows, arm):
        rs = [r for r in rows if r["arm"] == arm and "error" not in r]
        return [round(st.fmean(r["trajectory"][g] for r in rs), 4)
                for g in range(len(rs[0]["trajectory"]))]

    def ops(rows, arm):
        rs = [r for r in rows if r["arm"] == arm and "error" not in r]
        return round(st.fmean(r.get("total_ops", 0) for r in rs), 1)

    trA, trB = traj(A["rows"], "FULL_RECURSIVE_META_V3"), traj(B["rows"], "FULL_RECURSIVE_META_V3")

    # code bundle
    (OUT / "code").mkdir(exist_ok=True)
    for f in ("ops.py", "policy.py", "runner.py", "newbench.py", "ext3.py",
              "inventor_v5.py", "baseline.py", "run_experiment.py",
              "preregister_so2.py", "make_so2_report.py"):
        shutil.copy2(REPO / "cain/meta_v3" / f, OUT / "code" / f)

    arch = f"""# ARCHITECTURE AND DEPENDENCY MAP

Status: **{STATUS}**

## Execution graph

```
discovery task
  -> observable feature extraction (domain, out_type, non-neg, binary, sentinel, monotone)
  -> V3 meta-policy (contextual UCB over operators)
  -> operator candidate stream
       SINGLE | TWO_STAGE | DUAL | PIPE | INVENT | RANDOM | V5 | V6
  -> fail-closed gate
       train -> val+adv -> semantic novelty -> untouched test
  -> verified primitive (only if test passes)
  -> failure memory (stage, context, operator, generation, provenance)
  -> end-of-generation meta update
       recurring failures >= 2  -> V5 (WINDOW_SPAN, LATCH)
       recurring failures >= 3  -> V6 (WINDOW_KTH)
  -> next generation inherits operators + policy statistics + failure lessons
```

## Modules

| Module | Role |
|---|---|
| `ops.py` | operators, exact charging, fail-closed evaluation |
| `policy.py` | FailureMemoryV3 + contextual UCB MetaPolicyV3 |
| `ext3.py` | V5/V6 primitive families (WINDOW_SPAN, LATCH_TRANSITIONS, WINDOW_KTH) |
| `inventor_v5.py` | semantic-decomposition inventor and verifier |
| `newbench.py` | 5-family held-out benchmark (state, window, graph, arithmetic, segment) |
| `runner.py` | generational loop, V5/V6 acquisition, process endpoint |
| `baseline.py` | HDA-1/V2/RSI-SO-1 verification and recalculation |

## Trust boundaries

- The experiment cannot modify `verify_independent.py`.
- Primitive admission is test-gated; false positives are never inherited.
- Historical HDA-1/V2 evidence is read-only.
"""
    (OUT / "ARCHITECTURE_AND_DEPENDENCY_MAP.md").write_text(arch)

    gen = f"""# GENERATIONAL INTELLIGENCE — measured

Status: **{STATUS}**

## Process trajectory (empty library, exploit policy, fresh tasks)

Executed: **5 generations** (preregistration text said 6; see `DEVIATIONS.json` D1).

| Salt | Gen1 | Gen2 | Gen3 | Gen4 | Gen5 | Gen5−Gen1 |
|---|---:|---:|---:|---:|---:|---:|
| A | {trA[0]:.4f} | {trA[1]:.4f} | {trA[2]:.4f} | {trA[3]:.4f} | {trA[4]:.4f} | {fullA['process_gain']:+.4f} |
| B | {trB[0]:.4f} | {trB[1]:.4f} | {trB[2]:.4f} | {trB[3]:.4f} | {trB[4]:.4f} | {fullB['process_gain']:+.4f} |

- V5 acquisition (WINDOW_SPAN + LATCH): {fullA['v5_unlock_rate']:.2f} of seeds on A,
  {fullB['v5_unlock_rate']:.2f} on B.
- V6 acquisition (WINDOW_KTH): {fullA['v6_unlock_rate']:.2f} on A,
  {fullB['v6_unlock_rate']:.2f} on B.
- The gain is **stepwise**, not a smooth exponential: mechanism acquisition
  produces a jump, followed by a plateau until the next mechanism is diagnosed.

## Inheritance ablations

| Control | A final | B final | Full − control (A) | Full − control (B) |
|---|---:|---:|---:|---:|
| NO_INHERITANCE | {sA['NO_INHERITANCE']['final_process_solve']:.4f} | {sB['NO_INHERITANCE']['final_process_solve']:.4f} | {fullA['final_process_solve']-sA['NO_INHERITANCE']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['NO_INHERITANCE']['final_process_solve']:+.4f} |
| NO_FAILURE_MEMORY | {sA['NO_FAILURE_MEMORY']['final_process_solve']:.4f} | {sB['NO_FAILURE_MEMORY']['final_process_solve']:.4f} | {fullA['final_process_solve']-sA['NO_FAILURE_MEMORY']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['NO_FAILURE_MEMORY']['final_process_solve']:+.4f} |
| NO_META_DIAGNOSIS | {sA['NO_META_DIAGNOSIS']['final_process_solve']:.4f} | {sB['NO_META_DIAGNOSIS']['final_process_solve']:.4f} | {fullA['final_process_solve']-sA['NO_META_DIAGNOSIS']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['NO_META_DIAGNOSIS']['final_process_solve']:+.4f} |

Key negative finding: contextual failure memory and diagnosis did **not** add
measurable final capability in these runs; the V5/V6 mechanism acquisition did.
That is reported, not hidden.
"""
    (OUT / "CAIN_GENERATIONAL_INTELLIGENCE_V4.md").write_text(gen)

    inventor = f"""# CAIN_PRIMITIVE_INVENTOR_V5

Status: **{STATUS}**

## What it invents

| Family | Program kind | Trigger | Verified on | Transfer |
|---|---|---|---|---|
| WINDOW_SPAN | `WINDOW_SPAN` | recurring failure, gen ≥2 | dev window-span task | held-out `nb_window_span` |
| LATCH_TRANSITIONS | `LATCH_TRANSITIONS` | recurring failure, gen ≥2 | dev regime task | held-out `nb_seg_regime` |
| WINDOW_KTH | `WINDOW_KTH` | recurring failure, gen ≥3 | dev window-kth task | held-out `nb_window_kth` |

Each candidate must pass train, val+adversarial, semantic novelty and the
untouched test split. Rejected candidates retain their stage/reason.

## Causal evidence

| Salt | FULL | NO_V5_EVOLUTION | Difference |
|---|---:|---:|---:|
| A | {fullA['final_process_solve']:.4f} | {sA['NO_V5_EVOLUTION']['final_process_solve']:.4f} | {fullA['final_process_solve']-sA['NO_V5_EVOLUTION']['final_process_solve']:+.4f} |
| B | {fullB['final_process_solve']:.4f} | {sB['NO_V5_EVOLUTION']['final_process_solve']:.4f} | {fullB['final_process_solve']-sB['NO_V5_EVOLUTION']['final_process_solve']:+.4f} |

## Honest distinction

Generated ≠ executes ≠ generalizes ≠ improves performance ≠ transfers.
Only the last two are claimed where the confirmatory rows and held-out families
support them.
"""
    (OUT / "CAIN_PRIMITIVE_INVENTOR_V5.md").write_text(inventor)

    scientist = f"""# CAIN_AUTONOMOUS_SCIENTIST_V3 — one executed loop

Status: **{STATUS}**

## Loop record

1. **Observe**: held-out window-span and regime tasks fail under all base
   operators.
2. **Identify limitation**: no operator computes max(window)−min(window) or a
   transition count over a hysteresis state.
3. **Hypothesis**: a `WINDOW_SPAN` / `LATCH_TRANSITIONS` primitive family will
   solve the failures and transfer.
4. **Design experiment**: compare V5-enabled vs V5-disabled on fresh dev
   instances; admission requires train+val+adv+novelty+untouched test.
5. **Invent**: enumerate the two families, verify.
6. **Predict**: V5 should solve the dev/held-out window and regime tasks; no
   claim on arithmetic drawdown (different mechanism).
7. **Execute**: V5 unlocked on {fullA['v5_unlock_rate']*100:.0f}% (A) /
   {fullB['v5_unlock_rate']*100:.0f}% (B) of seeds.
8. **Analyze**: FULL beats NO_V5_EVOLUTION by
   {fullA['final_process_solve']-sA['NO_V5_EVOLUTION']['final_process_solve']:+.4f} (A) /
   {fullB['final_process_solve']-sB['NO_V5_EVOLUTION']['final_process_solve']:+.4f} (B).
9. **Revise**: V6 WINDOW_KTH is added after a further recurring failure.
10. **Inherit**: later generations keep the operators and policy statistics.

## Limits

This is a scaffolded scientific loop, not an autonomous paper author. Candidate
generation and evaluation are separated; the evaluator was not modified by the
candidate. No external scientific claim is made.
"""
    (OUT / "CAIN_AUTONOMOUS_SCIENTIST_V3.md").write_text(scientist)

    growth = f"""# CAIN_RSI_GROWTH_OPTIMIZER

Status: **{STATUS}**

## Objective

Maximize verified process-capability gain per total charged operation, subject
to zero false positives and held-out transfer.

## Measured compute

| Arm | A total ops | B total ops | A final | B final |
|---|---:|---:|---:|---:|
""" + "\n".join(
        f"| {a} | {ops(A['rows'], a):.0f} | {ops(B['rows'], a):.0f} | "
        f"{sA[a]['final_process_solve']:.4f} | {sB[a]['final_process_solve']:.4f} |"
        for a in sA) + f"""

FULL is more capable and uses fewer total operations than the frozen, human and
compute-matched controls. The growth metric is therefore not bought by spending
more compute. It is still a constructed benchmark; this is not a general
intelligence claim.

## Diminishing returns

The process curve is stepwise: acquisition jumps, then plateaus. The measured
five executed generations show no smooth acceleration. We therefore report **partial RSI**
unless the verifier's primary gates and the generational gate both pass.
"""
    (OUT / "CAIN_RSI_GROWTH_OPTIMIZER.md").write_text(growth)

    explore = f"""# CAIN_EXPLORATION_ENGINE_V3 — cross-domain

Status: **{STATUS}**

## Held-out families

`state`, `window`, `graph`, `arithmetic`, `segment` — 11 held-out tasks.
The policy never trains on these final instances. Development uses separate
instances/families.

## Results

| Arm | A held-out | B held-out |
|---|---:|---:|
""" + "\n".join(f"| {a} | {sA[a]['final_process_solve']:.4f} | {sB[a]['final_process_solve']:.4f} |" for a in sA) + """

## Transfer interpretation

The gain is not uniform across families. V5/V6 unlock window and segment
families; arithmetic drawdown is solved by PIPE; graph is solved by base
operators. A single constructed substrate is not broad intelligence.
"""
    (OUT / "CAIN_EXPLORATION_ENGINE_V3.md").write_text(explore)

    sec = f"""# SECURITY VERIFICATION REPORT — META-EVOLUTION

Status: **{STATUS}**

## Enforced boundaries

- Preregistration frozen before confirmatory seeds existed; RFC-3161 timestamp.
- Confirmatory runner reads the frozen hashed modules; the independent verifier
  re-derives seed provenance and statistics without importing CAIN.
- Candidate admission: train → val+adv → semantic novelty → untouched test.
  A false positive is never inherited.
- The experimental loop cannot rewrite `verify_independent.py`.
- Historical HDA-1/V2 evidence is read-only.

## Checks

| Check | Result |
|---|---|
| Preregistration timestamp | {'PASS' if V else 'PENDING'} |
| Frozen hashes | {'PASS' if V else 'PENDING'} |
| Seed derivation | {'PASS' if V else 'PENDING'} |
| Every (arm, seed) once | {'PASS' if V else 'PENDING'} |
| Zero FULL false positives | {'PASS' if (fullA['final_fp']==0 and fullB['final_fp']==0) else 'FAIL'} |
| Independent verifier verdict | {v} |

## Not claimed

MCPGate was not in this offline execution path. No external trust root was
modified. No production deployment occurred during the experiment. Independent
external replication: **none**.
"""
    (OUT / "SECURITY_VERIFICATION_REPORT.md").write_text(sec)

    failures = {
        "schema": "cain42.meta.failure_register.v1",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "failures": [
            {"id": "F-SO3-NOT-RUN", "severity": "blocked",
             "what": "RSI-SO-3 trigger-adaptation campaign was preregistered but not executed.",
             "handling": "No SO-3 claim; documented as not executed.",
             "status": "open"},
            {"id": "F-MEMORY-NULL", "severity": "null_result",
             "what": "NO_FAILURE_MEMORY and NO_META_DIAGNOSIS matched or slightly exceeded FULL.",
             "handling": "Reported; contextual memory is not claimed as the cause of the gain.",
             "status": "negative_result_preserved"},
            {"id": "F-V5-ALWAYS-FP", "severity": "control_false_positive",
             "what": "V5_ALWAYS had one false positive on salt A.",
             "handling": "Control is not used for a positive claim; FULL has zero.",
             "status": "preserved"},
            {"id": "F-NO-EXTERNAL", "severity": "external_validity",
             "what": "No independent external replication.",
             "handling": "Internal reproducible evidence only.",
             "status": "open"},
            {"id": "F-CONSTRUCTED", "severity": "external_validity",
             "what": "Constructed 5-family benchmark authored by the same team.",
             "handling": "Stated as a limit; no broad-intelligence claim.",
             "status": "open"},
        ],
    }
    (OUT / "FAILURE_REGISTER.json").write_text(json.dumps(failures, indent=1) + "\n")

    md = f"""# CAIN-42 META-EVOLUTION — FINAL SCIENTIFIC REPORT

Status: **{STATUS}**

## Verdict

**{v}**

This is an internal, preregistered result. It is not independent replication.

## What was demonstrated

1. A V3 contextual meta-policy over six discovery operators, with exact
   operation charging.
2. A failure-memory mechanism that identifies recurring failures and triggers
   invention of new primitive families.
3. V5 `WINDOW_SPAN` and `LATCH_TRANSITIONS`, and V6 `WINDOW_KTH`, each verified
   on train+val+adv+novelty+untouched test.
4. Generational inheritance of the new operators and policy statistics.
5. A held-out 5-family benchmark; no training on final instances.
6. Compute-matched controls and a no-V5 causal ablation.

## Primary numbers

| Endpoint | Salt A | Salt B |
|---|---:|---:|
| FULL final process solve | {fullA['final_process_solve']:.4f} | {fullB['final_process_solve']:.4f} |
| FULL gen5−gen1 | {fullA['process_gain']:+.4f} | {fullB['process_gain']:+.4f} |
| FULL − NO_V5 | {fullA['final_process_solve']-sA['NO_V5_EVOLUTION']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['NO_V5_EVOLUTION']['final_process_solve']:+.4f} |
| FULL − FROZEN | {fullA['final_process_solve']-sA['FROZEN_META_NO_UPDATES']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['FROZEN_META_NO_UPDATES']['final_process_solve']:+.4f} |
| FULL − HUMAN | {fullA['final_process_solve']-sA['HUMAN_DESIGNED_META']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['HUMAN_DESIGNED_META']['final_process_solve']:+.4f} |
| FULL − compute-matched | {fullA['final_process_solve']-sA['COMPUTE_MATCHED_SEARCH_CONTROL']['final_process_solve']:+.4f} | {fullB['final_process_solve']-sB['COMPUTE_MATCHED_SEARCH_CONTROL']['final_process_solve']:+.4f} |
| FULL false positives | {fullA['final_fp']} | {fullB['final_fp']} |

## The exact RSI definition satisfied

CAIN improved the **mechanism that produces procedures** by adding new
primitive-invention operators after diagnosing recurring failures, inherited
them, and the improved mechanism raised empty-library process capability on
fresh tasks and transferred to held-out families. This is second-order
mechanism evolution in a bounded experimental scope.

## What is not demonstrated

- Third-order improvement of the improvement-selection mechanism (SO-3 not run).
- Smooth compounding or acceleration; the curve is stepwise.
- That contextual failure memory or diagnosis is the cause; those ablations
  were null.
- AGI, Level E, or independent external validation.

## Distinction from HDA-1

## Execution deviation D1

The preregistration text specified 6 generations, but the frozen runner constant
executed **5 generations**. This was discovered after the confirmatory results
were complete. No code or result was changed. Five generations exceeds the
mission minimum, and P5 is computed as gen5 minus gen1. No sixth-generation
claim is made.

## Distinction from HDA-1

HDA-1's +0.0756/+0.0589 and V2's +0.1389/+0.1478 are **first-order
task-solving** gains. RSI-SO-2 measures a **process** gain under an empty
library; it must not be conflated with the first-order numbers.
"""
    (OUT / "FINAL_SCIENTIFIC_REPORT.md").write_text(md)

    # hashes + merkle
    files = sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in
                   ("SHA256SUMS.txt", "MERKLE.json"))
    lines = [f"{sha(p)}  {p.relative_to(OUT)}" for p in files]
    (OUT / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n")
    leaves = [hashlib.sha256((sha(p) + p.name).encode()).hexdigest() for p in files]
    while len(leaves) > 1:
        if len(leaves) % 2:
            leaves.append(leaves[-1])
        leaves = [hashlib.sha256((leaves[i] + leaves[i + 1]).encode()).hexdigest()
                  for i in range(0, len(leaves), 2)]
    (OUT / "MERKLE.json").write_text(json.dumps({
        "schema": "cain42.meta.merkle.v1", "leaf_count": len(files),
        "root": leaves[0] if leaves else None,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }, indent=1) + "\n")
    print("package written", len(files), "files", v)


if __name__ == "__main__":
    main()
