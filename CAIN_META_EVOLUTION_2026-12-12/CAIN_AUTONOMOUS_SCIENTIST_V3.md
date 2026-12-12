# CAIN_AUTONOMOUS_SCIENTIST_V3 — one executed loop

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Loop record

1. **Observe**: held-out window-span and regime tasks fail under all base
   operators.
2. **Identify limitation**: no operator computes max(window)−min(window) or a
   transition count over a hysteresis state.
3. **Hypothesis**: a `WINDOW_SPAN` / `LATCH_TRANSITIONS` primitive family will
   solve the failures and transfer.
4. **Design experiment**: compare V5-enabled vs V5-disabled on fresh dev
   instances; admission requires train+val+adv+novelty+untouched test.
5. **Invent**: enumerate the two families, verify.
6. **Predict**: V5 should solve the dev/held-out window and regime tasks; no
   claim on arithmetic drawdown (different mechanism).
7. **Execute**: V5 unlocked on 100% (A) /
   100% (B) of seeds.
8. **Analyze**: FULL beats NO_V5_EVOLUTION by
   +0.2318 (A) /
   +0.2318 (B).
9. **Revise**: V6 WINDOW_KTH is added after a further recurring failure.
10. **Inherit**: later generations keep the operators and policy statistics.

## Limits

This is a scaffolded scientific loop, not an autonomous paper author. Candidate
generation and evaluation are separated; the evaluator was not modified by the
candidate. No external scientific claim is made.
