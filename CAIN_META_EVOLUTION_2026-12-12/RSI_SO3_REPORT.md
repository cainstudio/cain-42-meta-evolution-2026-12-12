# RSI-SO-3 — CAN CAIN IMPROVE THE MECHANISM THAT CHOOSES IMPROVEMENTS?

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Verdict

**THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED**

This is the third-order boundary test. SO-2 established that CAIN can add new
primitive-invention mechanisms. SO-3 asks whether it can improve the mechanism
that decides **when** to add them.

## Design

The adaptive arm runs a small pilot experiment over recurrence triggers 1/2/3,
selects the best gain-per-op, then runs the same 5-generation discovery loop.
Pilot operations are charged. Fixed-trigger and random-trigger arms are controls.

12 fresh drand seeds per salt; 5 generations; 1200 ops/task.

## Results

### Salt A

| Arm | Final process solve | Gain | Total ops (incl. pilot) | Trigger(s) |
|---|---:|---:|---:|---|
| FIXED_TRIGGER_1 | 0.8788 | +0.0379 | 69641 | [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] |
| FIXED_TRIGGER_2 | 0.8712 | +0.1970 | 71442 | [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2] |
| FIXED_TRIGGER_3 | 0.8788 | +0.3258 | 75278 | [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] |
| ADAPTIVE_TRIGGER | 0.8712 | +0.2879 | 262597 | [3, 3, 2, 3, 2, 3, 2, 3, 2, 3, 3, 2] |
| RANDOM_TRIGGER | 0.8788 | +0.2273 | 72807 | [1, 1, 3, 3, 3, 1, 2, 3, 1, 3, 3, 1] |
| NO_V5_EVOLUTION | 0.6288 | +0.0076 | 97535 | [999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999] |

### Salt B

| Arm | Final process solve | Gain | Total ops (incl. pilot) | Trigger(s) |
|---|---:|---:|---:|---|
| FIXED_TRIGGER_1 | 0.8864 | +0.0379 | 69423 | [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] |
| FIXED_TRIGGER_2 | 0.8939 | +0.1439 | 71114 | [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2] |
| FIXED_TRIGGER_3 | 0.8788 | +0.3182 | 74502 | [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] |
| ADAPTIVE_TRIGGER | 0.8788 | +0.3182 | 260595 | [3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 3] |
| RANDOM_TRIGGER | 0.8864 | +0.2197 | 71842 | [2, 2, 3, 3, 2, 2, 2, 3, 2, 3, 1, 2] |
| NO_V5_EVOLUTION | 0.6136 | -0.0227 | 98140 | [999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999, 999] |

## Interpretation

If the verdict is NOT_SUPPORTED, the exact boundary is:

- **Supported (SO-2):** CAIN can invent and inherit new primitive-invention
  mechanisms, raising process capability (+0.1818/+0.2227).
- **Not supported (SO-3):** CAIN does not yet reliably improve the mechanism
  that chooses *when/how* to improve the improver. The adaptive pilot is noisy
  and does not beat the best fixed trigger.

This is a preserved negative result, not a hidden failure. It means the system
has bounded second-order mechanism evolution but no demonstrated third-order
selection over improvement policies.
