# CAIN_PRIMITIVE_INVENTOR_V5

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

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
| A | 0.8773 | 0.6455 | +0.2318 |
| B | 0.8818 | 0.6500 | +0.2318 |

## Honest distinction

Generated ≠ executes ≠ generalizes ≠ improves performance ≠ transfers.
Only the last two are claimed where the confirmatory rows and held-out families
support them.
