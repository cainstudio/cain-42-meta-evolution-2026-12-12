# CAIN-42 META-EVOLUTION — FINAL SCIENTIFIC REPORT

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Verdict

**SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED**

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
| FULL final process solve | 0.8773 | 0.8818 |
| FULL gen5−gen1 | +0.1818 | +0.2227 |
| FULL − NO_V5 | +0.2318 | +0.2318 |
| FULL − FROZEN | +0.2182 | +0.2318 |
| FULL − HUMAN | +0.4273 | +0.4318 |
| FULL − compute-matched | +0.4364 | +0.4363 |
| FULL false positives | 0 | 0 |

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

## RSI-SO-3 boundary — third-order not supported

The preregistered SO-3 campaign tested whether CAIN can improve the mechanism
that decides **when** to add a new primitive-invention mechanism. The adaptive
arm ran a pilot over recurrence triggers 1/2/3, charged the pilot compute, and
then ran the 5-generation loop.

Result: **THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED** on both salts.
Adaptive final: 0.8712 (A) / 0.8788 (B); best fixed: 0.8788 (A) / 0.8939 (B).
Adaptive used **3.6–3.8×** the fixed-trigger total operations because the pilot
experiments were expensive and noisy. No third-order claim is made.

This is the exact boundary: CAIN can add new primitive-invention mechanisms
(SO-2, supported), but it does not yet reliably improve the policy that chooses
when/how to improve the improver (SO-3, not supported).

## RSI-SO-4 — successor improver beats predecessor from identical empty starts

Preregistered successor test: every arm starts with an **empty primitive
library**, the same policy-learning rule, 1200 ops/task and 5 generations. Only
the improver's operator vocabulary differs.

| Endpoint | Salt A | Salt B |
|---|---:|---:|
| Predecessor final | 0.6273 | 0.6136 |
| Successor V5+V6 final | 0.8818 | 0.9182 |
| Successor − predecessor (P1) | **+0.2545** | **+0.3045** |
| V5 − predecessor (P2) | +0.1727 | +0.2000 |
| V5+V6 − V5 (P3, composition) | **+0.0818** | **+0.1045** |
| Successor − frozen predecessor | +0.2773 | +0.3273 |
| Successor − compute control | +0.4364 | +0.4500 |
| Ops ratio successor/predecessor | **0.686×** | **0.669×** |
| Successor false positives | 0 | 0 |

**Verdict: `SUCCESSOR_IMPROVER_BEATS_PREDECESSOR`** — all five primary gates
pass on both salts with Holm correction. This is the direct earlier-improver
versus later-improver test from identical starting artifacts. It supports
Gate A/D and a compositional gain (P3); it does not establish third-order
selection (SO-3 remains NOT_SUPPORTED) or external replication.

## Gate-by-gate assessment

See `GATE_ASSESSMENT.md` for gates A–J. Summary: first-order, bounded
invention, narrow inheritance, bounded meta-discovery transfer and bounded
second-order mechanism evolution are supported; compounding is partial;
independent external reproducibility and AGI/Level E are not established.

## Distinction from HDA-1

## Execution deviation D1

The preregistration text specified 6 generations, but the frozen runner constant
executed **5 generations**. This was discovered after the confirmatory results
were complete. No code or result was changed. Five generations exceeds the
mission minimum, and P5 is computed as gen5 minus gen1. No sixth-generation
claim is made.

## RSI-SO-3 boundary — third-order not supported

The preregistered SO-3 campaign tested whether CAIN can improve the mechanism
that decides **when** to add a new primitive-invention mechanism. The adaptive
arm ran a pilot over recurrence triggers 1/2/3, charged the pilot compute, and
then ran the 5-generation loop.

Result: **THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED** on both salts.
Adaptive final: 0.8712 (A) / 0.8788 (B); best fixed: 0.8788 (A) / 0.8939 (B).
Adaptive used **3.6–3.8×** the fixed-trigger total operations because the pilot
experiments were expensive and noisy. No third-order claim is made.

This is the exact boundary: CAIN can add new primitive-invention mechanisms
(SO-2, supported), but it does not yet reliably improve the policy that chooses
when/how to improve the improver (SO-3, not supported).

## RSI-SO-4 — successor improver beats predecessor from identical empty starts

Preregistered successor test: every arm starts with an **empty primitive
library**, the same policy-learning rule, 1200 ops/task and 5 generations. Only
the improver's operator vocabulary differs.

| Endpoint | Salt A | Salt B |
|---|---:|---:|
| Predecessor final | 0.6273 | 0.6136 |
| Successor V5+V6 final | 0.8818 | 0.9182 |
| Successor − predecessor (P1) | **+0.2545** | **+0.3045** |
| V5 − predecessor (P2) | +0.1727 | +0.2000 |
| V5+V6 − V5 (P3, composition) | **+0.0818** | **+0.1045** |
| Successor − frozen predecessor | +0.2773 | +0.3273 |
| Successor − compute control | +0.4364 | +0.4500 |
| Ops ratio successor/predecessor | **0.686×** | **0.669×** |
| Successor false positives | 0 | 0 |

**Verdict: `SUCCESSOR_IMPROVER_BEATS_PREDECESSOR`** — all five primary gates
pass on both salts with Holm correction. This is the direct earlier-improver
versus later-improver test from identical starting artifacts. It supports
Gate A/D and a compositional gain (P3); it does not establish third-order
selection (SO-3 remains NOT_SUPPORTED) or external replication.

## Gate-by-gate assessment

See `GATE_ASSESSMENT.md` for gates A–J. Summary: first-order, bounded
invention, narrow inheritance, bounded meta-discovery transfer and bounded
second-order mechanism evolution are supported; compounding is partial;
independent external reproducibility and AGI/Level E are not established.

## Distinction from HDA-1

HDA-1's +0.0756/+0.0589 and V2's +0.1389/+0.1478 are **first-order
task-solving** gains. RSI-SO-2 measures a **process** gain under an empty
library; it must not be conflated with the first-order numbers.
