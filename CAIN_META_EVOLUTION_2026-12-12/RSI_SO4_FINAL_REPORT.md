# RSI-SO-4 FINAL — SUCCESSOR IMPROVER vs PREDECESSOR

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Verdict

**SUCCESSOR_IMPROVER_BEATS_PREDECESSOR**

## Design

Every arm starts with an **empty primitive library**, the same policy-learning
rule, the same 1200 ops/task and 5 generations. Only the improver's operator
vocabulary differs:

- Predecessor: base operators.
- Successor V5: base + WINDOW_SPAN/LATCH.
- Successor V5+V6: base + WINDOW_SPAN/LATCH + WINDOW_KTH.
- Frozen predecessor and compute-matched random search are controls.

This is the direct earlier-improver versus later-improver test from identical
starting artifacts.

## Salt A

| Arm | Final process solve | Total ops | FP |
|---|---:|---:|---:|
| PREDECESSOR_BASE | 0.6273 | 98837 | 0 |
| SUCCESSOR_V5 | 0.8000 | 74189 | 0 |
| SUCCESSOR_V5V6 | 0.8818 | 67777 | 0 |
| FROZEN_PREDECESSOR | 0.6045 | 111514 | 0 |
| COMPUTE_CONTROL | 0.4455 | 124916 | 0 |

## Salt B

| Arm | Final process solve | Total ops | FP |
|---|---:|---:|---:|
| PREDECESSOR_BASE | 0.6136 | 101007 | 0 |
| SUCCESSOR_V5 | 0.8136 | 74817 | 0 |
| SUCCESSOR_V5V6 | 0.9182 | 67607 | 0 |
| FROZEN_PREDECESSOR | 0.5909 | 111296 | 0 |
| COMPUTE_CONTROL | 0.4682 | 124526 | 0 |

## Boundary

A positive verdict supports the claim that the **later improver itself** is
better than the earlier improver from identical starts, under matched compute.
It does not establish third-order selection (SO-3 remains NOT_SUPPORTED), AGI,
Level E, or external replication.
