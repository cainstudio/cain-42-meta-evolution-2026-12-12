# CAIN-42 — HIGHER-ORDER META-EVOLUTION MISSION REPORT

**Organization:** FIRME AI CORPORATION
**Campaign:** 2026-12-12 higher-order meta-evolution and compounding
**Frozen baseline:** December 11, 2026 META-EVOLUTION package
**Status:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**
**Independent external replications:** **0**

---

## 1. Executive summary

The mission asked for five breakthroughs: five-generation compounding,
higher-order RSI, independent invention (the empty-library problem),
compositional intelligence, and independent external reproduction.

This campaign delivered a **rigorous, preregistered negative/partial result set**
rather than a fabricated breakthrough. Three candidate bottlenecks were tested
and falsified, and one strong second-order effect was replicated at a longer
horizon:

| Result | Verdict |
|---|---|
| Mechanism acquisition (V5/V6) raises the empty-library process endpoint | **SUPPORTED (bounded), replicated at 6 generations** |
| Adaptive *timing* of acquisition (SO-3) | **NOT SUPPORTED** — all 6 primaries failed, 3.6–3.8× compute |
| Longer primitive-family ladder (SO-4, V7/V8) | **NOT REQUIRED** — V7 removed did not hurt; V8 unreached |
| Naive adaptive budget allocator (SO-5) | **NEGATIVE** — `0.8030` vs `0.9091`, higher compute |
| Five-successive-generation compounding | **NOT ESTABLISHED** |
| Level-4/5 higher-order RSI | **NOT ESTABLISHED** (SO-3 is the clean third-order test and it failed) |
| Independent invention / empty-library solved | **NOT RESOLVED** |
| Compositional intelligence | **NOT TESTED** (V7/V8 are families, not compositions) |
| External reproduction | **BLOCKED** (0 unaffiliated replications) |

The single most important scientific output is a **diagnosis**: the plateau is
not caused by acquisition timing, family inventory, or naive budget
reallocation. It is caused by **candidate-search and representation
efficiency**. The base `SINGLE` operator already solves the "missing" families
in 357–641 operations; the frozen policy abandons it after 220. Adding families
cannot help when the solution is already expressible but not found.

---

## 2. Frozen baseline audit

| Check | Result |
|---|---|
| SO-2 standalone verifier | **PASS** — `SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED` |
| SO-2 frozen hashes | all PASS |
| SO-2 drand seed re-derivation | PASS |
| SO-3 RFC-3161 token + frozen hashes | PASS |
| Contamination/leakage (`CONTAMINATION_AUDIT.json`) | **PASS** |
| Historical files modified | none |

SO-2 confirmatory anchors: FULL final solve `0.8773`/`0.8818`; gen5−gen1
`+0.1818`/`+0.2227`; FULL−NO_V5 `+0.2318` on both salts.

---

## 3. SO-3 — can CAIN improve *when* to improve? (negative)

12 fresh drand seeds per salt, 6 arms, 6 generations.

| Arm (salt A / B) | Final process solve | Ops |
|---|---:|---:|
| ADAPTIVE_TRIGGER | 0.8712 / 0.8788 | 262,597 / 260,595 |
| FIXED_TRIGGER_1 | 0.8788 / 0.8864 | 69,641 / 69,423 |
| FIXED_TRIGGER_2 | 0.8712 / 0.8939 | 71,442 / 71,114 |
| RANDOM_TRIGGER | 0.8788 / 0.8864 | 72,807 / 71,842 |
| NO_V5_EVOLUTION | 0.6288 / 0.6136 | 97,535 / 98,140 |

All six primaries (P1–P3 × two salts) failed. Adaptive timing lost or tied and
spent **3.6–3.8×** the operations. Verdict:
`THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED`. The *acquisition* matters
(+0.25); its schedule does not.

---

## 4. SO-4 — does a longer mechanism ladder compound?

Six generations; one acquisition per generation; ladder V5 → V6 → V7
(WINDOW_AGG_SUM) → V8 (CLIPPED_SCAN); recurring-failure trigger; one-generation
cooldown. Development (6 seeds):

| Arm | Final process solve | Gen gain | Ops |
|---|---:|---:|---:|
| FULL_LADDER | 0.9091 | +0.1026 | 98,243 |
| NO_V7 | 0.9242 | +0.1154 | 97,390 |
| NO_V8 | 0.9091 | +0.1026 | 98,243 |
| NO_EVOLUTION | 0.6212 | −0.0128 | 131,400 |
| FROZEN_META_NO_UPDATES | 0.6667 | −0.1026 | 152,560 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4545 | +0.0256 | 161,487 |
| HUMAN_DESIGNED_META | 0.4394 | −0.0256 | 157,449 |

The acquisition effect is large and compute-efficient (`0.9091` vs `0.6212` at
`0.75×` ops). The **ladder extension is not required**: `NO_V7` was not worse,
and `V8` was never reached because `V7` rarely acquired.

Confirmatory fresh-seed result (salt A, 12 drand seeds, 6 generations):

| Arm | Final process solve | Gen gain | Ops |
|---|---:|---:|---:|
| FULL_LADDER | 0.8939 | +0.1218 | 96,900 |
| NO_V7 | 0.8939 | +0.1026 | 97,004 |
| NO_EVOLUTION | 0.6212 | +0.0064 | 128,796 |
| FROZEN_META_NO_UPDATES | 0.6515 | −0.0385 | 152,665 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4545 | +0.0000 | 161,803 |
| HUMAN_DESIGNED_META | 0.4545 | +0.0192 | 157,493 |

Salt A primaries: P1 `+0.2727` CI `[0.2301, 0.3154]`; P2 `+0.1218`; P3
`+0.2424` CI `[0.1855, 0.2993]`; P4 `+0.4394` CI `[0.3750, 0.5038]`; P5
`0.0000` CI `[-0.0246, 0.0246]` (non-inferior); ops ratio `0.752`; zero FPs.
All five pass on salt A. Salt B confirmation and the combined verdict are in
`RSI_SO4_REPORT.md` and `RSI_SO4_INDEPENDENT_VERIFICATION.json`.

The FULL_LADDER trajectory on salt A is `0.5321 → 0.6026 → 0.6282 → 0.5962 →
0.6603 → 0.6538` (3/5 non-decreasing steps). The mean generational gain is
positive, but the curve is **not monotone**. No smooth-compounding claim is
made.

### Mechanistic explanation

`nb_dev_window_kmax` (the V7 target) is solved by the *base* `SINGLE` operator
in **641** operations; `nb_dev_clipped` (the V8 target) in **357**. The frozen
slice policy gives the first `SINGLE` probe only **220** operations and then
abandons it. The residual held-out failures are therefore **search failures**,
not missing primitives. This is the same "Category A" pattern recorded in the
capability-frontier map.

---

## 5. SO-5 — can a naive adaptive allocator fix the search bottleneck?

Development (6 seeds, 3 arms):

| Arm | Final process solve | Ops |
|---|---:|---:|
| ADAPTIVE_RETRY | 0.8030 | 89,785 |
| NO_RETRY | 0.8030 | 90,277 |
| FIXED_SLICE_FULL | 0.9091 | 80,654 |

Paired adaptive − fixed: **−0.1061**, 95% CI `[-0.2016, -0.0106]`. The naive
allocator starves a high-yield operator because the cold-start prior and ops
discount mis-rank early generations. **Negative, preserved, not preregistered.**

---

## 6. Diagnosis and the actual frontier

Three independent nulls converge:

> The plateau is not scheduling (SO-3), family inventory (SO-4), or naive budget
> reallocation (SO-5). It is **candidate-search and representation efficiency**,
> inside a **finite, human-authored schema space**.

This matches the repository's earlier E304 conclusion (boundedness of
human-authored mechanism spaces; zero external reproduction) and the
capability-frontier "Category A — search failure" classification.

---

## 7. The 14 demands — status

| # | Demand | Status |
|---|---|---|
| 1 | New improvement engine | **PARTIAL** — acquisition mechanism replicated; no new engine |
| 2 | Five-generation compounding | **NOT ESTABLISHED** |
| 3 | Higher-order RSI | **NOT SUPPORTED** — SO-3 negative |
| 4 | Discovery composition | **NOT TESTED** — families, not compositions |
| 5 | Autonomous science | **PARTIAL** — two falsifications + one diagnostic |
| 6 | Generalization | **PARTIAL** — bounded 5-family transfer only |
| 7 | Independent evaluation | **PARTIAL** — standalone stats verifier + contamination audit; evaluator not reimplemented |
| 8 | Causal experimentation | **PARTIAL** — SO-3/4/5 causal contrasts; SO-4 confirm pending |
| 9 | Compute efficiency | **PARTIAL** — acquisition is 0.75×; allocator is worse |
| 10 | Research leadership | **NOT CLAIMED** — no independent comparison |
| 11 | Security | **PRESERVED** — no privilege change, historical evidence intact |
| 12 | Breakthrough gates A–H | **A/B/C/D/E/F/G partial or failed; H blocked** |
| 13 | Evidence publication | **PACKAGE BUILT**; public surfaces not updated in this session |
| 14 | Continuous evolution | **NEXT EXPERIMENTS DESIGNED** (SO-5b, SO-6, SO-7, SO-8) |

## 8. The five breakthroughs — honest status

1. **Five-generation compounding:** UNPROVEN. Six generations executed; the
   curve rises then plateaus. No monotone five-successive-generation claim.
2. **Level-4/5:** NOT ESTABLISHED. SO-3 is the clean third-order test; it failed.
   No predecessor/successor Level-4 run has been executed.
3. **Independent invention:** NOT RESOLVED. The empty-library endpoint gains come
   from inherited V5/V6 within a run; independent rediscovery is weaker.
4. **Compositional intelligence:** NOT TESTED. V7/V8 are additional families, not
   compositions of validated primitives.
5. **Independent reproduction:** ZERO. Blocked on an unaffiliated researcher.

---

## 9. Exact blockers

- **External reproduction:** no unaffiliated party engaged. This cannot be
  manufactured internally. See `EXTERNAL_REPRODUCTION_STATUS.md`.
- **Compounding:** the finite human-authored schema space and the search policy
  cap. A positive result requires either a learned starvation-safe allocator or
  compositional schema synthesis, confirmed on fresh seeds.
- **Higher-order RSI:** the current Level-3 Q1 gain is small and not significant;
  a Level-4 test requires a clean predecessor/successor artifact and a larger
  compute budget.
- **Independent evaluator:** a second implementation of the evaluator (not only
  the statistics) has not been built.

---

## 10. Next experiments (ranked, not claimed)

1. **SO-5b** — starvation-safe learned allocation with an explicit per-operator
   floor, equal total compute, fresh-seed confirmation only after a positive dev
   effect. The current negative probe identifies the exact failure mode.
2. **SO-6** — compositional schema synthesis from validated primitives, on a
   genuinely unseen family.
3. **SO-7** — independent evaluator reimplementation + adversarial reward-hacking
   probes (required for Gate G).
4. **SO-8** — Level-4 predecessor vs successor from identical artifacts, fresh
   seeds, compute-matched.
5. **External package dispatch** — send the turnkey verifier to a named,
   unaffiliated reviewer; publish the result verbatim.

---

## 11. Standing declaration

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
No claim of superintelligence, unlimited compounding, or external replication is
made. Every negative result is preserved.

*Generated by the CAIN-42 campaign, 2026-12-12. See `SHA256SUMS_SO4.txt` and
`MERKLE_SO4.json` for the evidence manifest.*
