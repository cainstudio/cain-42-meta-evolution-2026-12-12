# ARCHITECTURE AND DEPENDENCY MAP

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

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
