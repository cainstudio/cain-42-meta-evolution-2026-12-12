# RSI-SO-2 PREREGISTRATION

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Frozen: 2026-12-12T00:38:14Z  
Drand rounds: A=6720161 B=6720162  
Timestamp: https://timestamp.sectigo.com  
SHA-256: `1710fdda7fe1c3dfc5e0d20471bf7acfc9dbc3d2aa6b89d9a4868cdbc252fc32`

## Primary hypothesis

CAIN's meta-discovery mechanism improves across generations by acquiring new
primitive-invention operators after diagnosing recurring failures, and the
improved mechanism transfers to a held-out 5-family benchmark.

## Primary endpoints (20 fresh seeds per salt; 6 generations; 1200 ops/task)

| ID | Treatment vs control | SESOI |
|---|---|---|
| P1 | FULL vs NO_V5_EVOLUTION | +0.05 |
| P2 | FULL vs FROZEN_META_NO_UPDATES | +0.05 |
| P3 | FULL vs COMPUTE_MATCHED_SEARCH_CONTROL | +0.10 |
| P4 | FULL vs HUMAN_DESIGNED_META | +0.10 |
| P5 | FULL gen6 − gen1 process gain | +0.10 |

Both salts must pass; Holm correction across P1–P5; full-ledger compute ratio
gates; zero false positives. A high final score alone is not sufficient.

## What is *not* claimed

- Third-order improvement (RSI-SO-3 is preregistered but **not executed**).
- AGI, Level E, or independent external replication.
- That the meta-policy improves indefinitely; only the measured generations.

## Integrity

All hashed files must match at run time. The confirmatory runner refuses altered
code. Raw rows and seeds are published with the results.
