# GENERATIONAL INTELLIGENCE — measured

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Process trajectory (empty library, exploit policy, fresh tasks)

Executed: **5 generations** (preregistration text said 6; see `DEVIATIONS.json` D1).

| Salt | Gen1 | Gen2 | Gen3 | Gen4 | Gen5 | Gen5−Gen1 |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.4364 | 0.5636 | 0.5773 | 0.5955 | 0.6182 | +0.1818 |
| B | 0.4091 | 0.5636 | 0.5545 | 0.5909 | 0.6318 | +0.2227 |

- V5 acquisition (WINDOW_SPAN + LATCH): 1.00 of seeds on A,
  1.00 on B.
- V6 acquisition (WINDOW_KTH): 0.75 on A,
  0.70 on B.
- The gain is **stepwise**, not a smooth exponential: mechanism acquisition
  produces a jump, followed by a plateau until the next mechanism is diagnosed.

## Inheritance ablations

| Control | A final | B final | Full − control (A) | Full − control (B) |
|---|---:|---:|---:|---:|
| NO_INHERITANCE | 0.7500 | 0.7227 | +0.1273 | +0.1591 |
| NO_FAILURE_MEMORY | 0.8909 | 0.8727 | -0.0136 | +0.0091 |
| NO_META_DIAGNOSIS | 0.8909 | 0.8727 | -0.0136 | +0.0091 |

Key negative finding: contextual failure memory and diagnosis did **not** add
measurable final capability in these runs; the V5/V6 mechanism acquisition did.
That is reported, not hidden.
