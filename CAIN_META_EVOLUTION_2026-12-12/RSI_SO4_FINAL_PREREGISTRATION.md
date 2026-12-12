# RSI-SO-4 FINAL PREREGISTRATION

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Frozen: 2026-12-12T05:34:48Z · rounds A=6720754 B=6720755 · TSA: https://timestamp.sectigo.com
SHA-256: `c7ea9e86743612fdf4af0ea42f1463704bd0c6bf891f7f2a35fd9d5df90d8951`

## Question

From identical empty-library starts, the same policy-learning rule and the same
compute, is the later improver (operator vocabulary V5/V6) better than the
earlier improver (base operators only)?

## Endpoints

| ID | Treatment vs control | SESOI |
|---|---|---|
| P1 | SUCCESSOR_V5V6 vs PREDECESSOR_BASE | +0.05 |
| P2 | SUCCESSOR_V5 vs PREDECESSOR_BASE | +0.03 |
| P3 | SUCCESSOR_V5V6 vs SUCCESSOR_V5 | +0.03 |
| P4 | SUCCESSOR_V5V6 vs FROZEN_PREDECESSOR | +0.05 |
| P5 | SUCCESSOR_V5V6 vs COMPUTE_CONTROL | +0.10 |

20 fresh seeds/salt; 5 generations; 1200 ops/task; compute ratio <=1.30; zero
treatment false positives; Holm. Both salts required.

## Prior failed attempt

The first SO-4 execution produced 0 valid rows because a concurrent research
process overwrote `runner_v6.py`. That is recorded as an execution failure, not
as evidence. This v2 preregistration uses isolated filenames and fresh seeds.
