# CAIN_EXPLORATION_ENGINE_V3 — cross-domain

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Held-out families

`state`, `window`, `graph`, `arithmetic`, `segment` — 11 held-out tasks.
The policy never trains on these final instances. Development uses separate
instances/families.

## Results

| Arm | A held-out | B held-out |
|---|---:|---:|
| FULL_RECURSIVE_META_V3 | 0.8773 | 0.8818 |
| FIRST_ORDER_STATIC_V3 | 0.5955 | 0.5955 |
| HUMAN_DESIGNED_META | 0.4500 | 0.4500 |
| FROZEN_META_NO_UPDATES | 0.6591 | 0.6500 |
| NO_INHERITANCE | 0.7500 | 0.7227 |
| NO_FAILURE_MEMORY | 0.8909 | 0.8727 |
| NO_PRIMITIVE_INVENTION | 0.4273 | 0.4455 |
| NO_META_DIAGNOSIS | 0.8909 | 0.8727 |
| RANDOM_META_UPDATES | 0.6182 | 0.6273 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4409 | 0.4455 |
| NO_V5_EVOLUTION | 0.6455 | 0.6500 |
| V5_ALWAYS | 0.8227 | 0.8318 |

## Transfer interpretation

The gain is not uniform across families. V5/V6 unlock window and segment
families; arithmetic drawdown is solved by PIPE; graph is solved by base
operators. A single constructed substrate is not broad intelligence.
