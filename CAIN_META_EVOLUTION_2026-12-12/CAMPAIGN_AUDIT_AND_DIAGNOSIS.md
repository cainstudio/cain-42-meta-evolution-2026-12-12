# CAIN-42 — HIGHER-ORDER META-EVOLUTION CAMPAIGN: BASELINE AUDIT AND DIAGNOSIS

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**
Frozen baseline: December 11, 2026 META-EVOLUTION package (`HEAD 8e318b873`)
Campaign directory: `CAIN_META_EVOLUTION_2026-12-12/`

## 1. Baseline integrity (verified this session)

| Check | Result |
|---|---|
| SO-2 standalone verifier (`verify_independent.py`) | PASS — `SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED` |
| SO-2 frozen hashes (runner, benchmark, ext3, inventor, registry, baseline) | all PASS |
| SO-2 salt A/B seed re-derivation from drand | PASS |
| SO-3 RFC-3161 token | PASS (`Verification: OK`) |
| SO-3 frozen hashes | PASS |
| SO-3 salt A/B seed re-derivation | PASS |
| Contamination/leakage audit (`CONTAMINATION_AUDIT.json`) | PASS |
| Historical files overwritten | none |

The December 11 package is intact. This campaign adds new modules
(`ext4.py`, `inventor_v7.py`, `runner_v5.py`, `runner_v6.py`, `newbench2.py`)
and does not edit frozen predecessors.

## 2. What the baseline actually established

- **SO-2 (supported, bounded):** adding V5/V6 primitive-invention operators after
  recurring failure, inheriting them, raised the empty-library held-out process
  endpoint. Confirmatory FULL final solve `0.8773`/`0.8818`; gen5−gen1
  `+0.1818`/`+0.2227`; FULL−NO_V5 `+0.2318` on both salts.
- **SO-3 (new, negative):** improving *when* to acquire is not the bottleneck.
  Adaptive trigger selection lost or tied against fixed triggers and spent
  `3.6–3.8×` the operations. All six primaries failed on both salts.
- **Compounding (not established):** the process curve is stepwise, then
  plateaus. The preregistration text said six generations; the frozen runner
  executed five (D1, preserved).

## 3. This campaign's diagnostic chain

The mission asked for compounding and higher-order improvement. We tested the
three cheapest candidate bottlenecks before spending on a large campaign.

### 3.1 Timing of acquisition (SO-3) — ruled out
12 fresh seeds × 2 salts × 6 arms. Adaptive trigger: 0.8712/0.8788; fixed
trigger 1: 0.8788/0.8864; random: 0.8788/0.8864. Ops ratio 3.6–3.8×. The
acquisition event matters (+0.25 over no-evolution); its schedule does not.

### 3.2 Inventory of primitive families (SO-4) — ruled out
We added two new families (V7 `WINDOW_AGG_SUM`, V8 `CLIPPED_SCAN`) and a
one-acquisition-per-generation ladder over six generations. Development result
(6 seeds): FULL_LADDER `0.9091` vs NO_EVOLUTION `0.6212` at `0.75×` the
operations; but NO_V7 `0.9242` was *not worse* than FULL_LADDER, and V8 was
never reached because V7 rarely acquired.

**Mechanism:** the residual held-out failures are *search-limited*, not
expressivity-limited. The base `SINGLE` operator solves the development
instances of the supposedly missing families in 357–641 operations, but the
frozen slice policy abandons `SINGLE` after 220 operations. Adding a family does
not help when the task is already in the base program space.

### 3.3 Budget reallocation (SO-5) — ruled out (development)
A yield-adaptive slice allocator with a retry pass was implemented and probed.
On a probe seed it scored `0.7273` vs `1.0000` for the frozen slice, at higher
cost. The naive allocator can starve a high-yield operator because the
cold-start prior (0.5) and the ops discount mis-rank early generations. This is
preserved as a negative development result; it is not preregistered.

## 4. Diagnosis: where compounding actually has to come from

Three independent null results converge on one conclusion:

> The plateau is not a scheduling, trigger, or family-inventory problem. It is a
> **candidate-search and representation** problem. The system can express the
> missing solutions but does not allocate search to find them efficiently, and
> its mechanism space is a finite set of human-authored program schemas.

This matches the repository's earlier E304 finding (boundedness of
human-authored mechanism spaces) and the capability-frontier "Category A —
search failure" classification.

## 5. Ranked next experiments (expected information gain per compute)

1. **SO-5b — starvation-safe learned allocation (high, cheap).** Allocate by
   marginal expected solves per operation with an explicit floor per operator;
   compare against the frozen slice at *equal total operations*; confirm on fresh
   seeds only after a positive development effect. The current negative probe
   already identifies the failure mode to fix.
2. **SO-6 — compositional schema synthesis (high, expensive).** Let the inventor
   compose two verified primitives into a new schema and evaluate on a genuinely
   unseen family. This is the only route that can move the expressivity frontier
   rather than the search frontier.
3. **SO-7 — independent evaluator reimplementation (required, medium).** A second
   implementation of `O.evaluate` and `run_task` (not only the statistics),
   with adversarial submissions and reward-hacking probes. Required for Gate G.
4. **SO-8 — Level-4 predecessor/successor with identical artifacts (medium).**
   Direct earlier-vs-later improver comparison from the same snapshot; likely
   null at the current compute, but it is the only clean higher-order test.
5. **External reproduction (blocked).** No unaffiliated researcher has executed
   the package. This cannot be manufactured internally; see
   `EXTERNAL_REPRODUCTION_STATUS.md`.

## 6. Standing declaration

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
Independent external replications: **0**.
