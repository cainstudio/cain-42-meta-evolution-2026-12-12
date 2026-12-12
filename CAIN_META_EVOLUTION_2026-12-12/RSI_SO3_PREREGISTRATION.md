# RSI-SO-3 PREREGISTRATION

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Frozen: 2026-12-12T05:02:17Z · rounds A=6720689 B=6720690 · TSA: https://timestamp.sectigo.com
SHA-256: `0f893cff16af035447a37ab4a4dfc6057abd5ebe8cb71aa1d0e0318803341505`

## Question

Can CAIN improve the mechanism that decides **when** to add a new
primitive-invention mechanism? The adaptive arm runs a small pilot experiment
over recurrence triggers 1/2/3 and selects the best gain-per-op, then runs the
5-generation discovery loop with that trigger.

## Endpoints

- P1 ADAPTIVE vs FIXED_TRIGGER_1, final process solve, SESOI +0.03.
- P2 ADAPTIVE vs FIXED_TRIGGER_2, +0.03.
- P3 ADAPTIVE vs RANDOM_TRIGGER, +0.03.
- Compute: pilot operations are charged to ADAPTIVE; ratio <= 1.30.

Both salts required; Holm across P1-P3. If it fails, the exact boundary is that
CAIN improves primitive-invention mechanisms (SO-2) but not the selection of
improvement timing (SO-3).
