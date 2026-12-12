# CAIN_RSI_GROWTH_OPTIMIZER

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Objective

Maximize verified process-capability gain per total charged operation, subject
to zero false positives and held-out transfer.

## Measured compute

| Arm | A total ops | B total ops | A final | B final |
|---|---:|---:|---:|---:|
| FULL_RECURSIVE_META_V3 | 71627 | 71906 | 0.8773 | 0.8818 |
| FIRST_ORDER_STATIC_V3 | 104232 | 104369 | 0.5955 | 0.5955 |
| HUMAN_DESIGNED_META | 117198 | 117748 | 0.4500 | 0.4500 |
| FROZEN_META_NO_UPDATES | 109220 | 109282 | 0.6591 | 0.6500 |
| NO_INHERITANCE | 100741 | 102844 | 0.7500 | 0.7227 |
| NO_FAILURE_MEMORY | 74015 | 75390 | 0.8909 | 0.8727 |
| NO_PRIMITIVE_INVENTION | 114708 | 115343 | 0.4273 | 0.4455 |
| NO_META_DIAGNOSIS | 74040 | 75390 | 0.8909 | 0.8727 |
| RANDOM_META_UPDATES | 99121 | 100230 | 0.6182 | 0.6273 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 117109 | 118124 | 0.4409 | 0.4455 |
| NO_V5_EVOLUTION | 93473 | 91632 | 0.6455 | 0.6500 |
| V5_ALWAYS | 71344 | 71225 | 0.8227 | 0.8318 |

FULL is more capable and uses fewer total operations than the frozen, human and
compute-matched controls. The growth metric is therefore not bought by spending
more compute. It is still a constructed benchmark; this is not a general
intelligence claim.

## Diminishing returns

The process curve is stepwise: acquisition jumps, then plateaus. The measured
five executed generations show no smooth acceleration. We therefore report **partial RSI**
unless the verifier's primary gates and the generational gate both pass.
