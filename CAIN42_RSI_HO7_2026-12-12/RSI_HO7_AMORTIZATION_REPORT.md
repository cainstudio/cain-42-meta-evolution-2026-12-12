# RSI-HO-7 AMORTIZATION AND CHEAP-PROXY REPORT

**Status:** AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED
**Purpose:** resolve item 1 of the unresolved list — full-lifecycle compute.

## 1. The problem

The cold-start selector passes the **confirmation-only** gate (M2 `0.7341` vs CM
`0.3790`, +0.3552, `0.9886×` CM ops), but its one-time selection board costs
**406,352 ops** (6 candidates × 6 dev seeds × 3 generations) = **15.8×** one
confirmation run. For a single use, it is not compute-matched.

## 2. Break-even ledger

Let `C_cm = 26,015` ops (one CM confirmation run) and the gate be `1.10×`.
Selection is amortized when:

```
selection_cost / N  +  25,720  <=  1.10 * 26,015
selection_cost / N  <=  2,601.5
N >= selection_cost / 2,601.5
```

| Selector | One-time selection cost | Break-even uses | Single-use ratio |
|---|---:|---:|---:|
| Cold-start board (M2) | 406,352 | **≈156** | **≈16.6×** |
| HO-6 complexity board (Q1) | ≈126,000 | ≈48 | ≈5.9× |
| **Structural feature proxy (M2)** | **0** | **0** | **0.9886×** |
| Fixed Q0 (trivial baseline) | 0 | 0 | 1.0988× |
| Fixed Q1 (trivial baseline) | 0 | 0 | 1.0526× |

## 3. Zero-cost structural proxy

Rule:

```
prefer sequential_racing AND agnostic_synergy
tie-break: lower cand_cap, then lower screen_k, then name
```

Applied to the frozen six-candidate pool, this selects
**`L4_M2_CURRICULUM_RACING`** — **exactly the architecture the 406k-op cold-start
board selected** — at **zero adaptation ops**. Its confirmation result is the
already-verified CM pass (`0.7341` vs `0.3790`, `0.9886×`, 0 FP).

**Caveat (must not be hidden):** the rule was induced from the *same* six-candidate
development board. It is an **in-sample proxy**, not yet an out-of-sample
validated selector. Matching the board here is necessary but not sufficient.

## 4. Cheap baselines also beat CM — the gate is weak

On the same 24 fresh seeds:

| Arm | vs CM | 95% CI | p | Ops ratio |
|---|---:|---|---:|---:|
| COLDSTART_2GEN (M2) | **+0.3552** | [+0.2970, +0.4133] | ≈0 | 0.9886× |
| LEVEL2_STATIC_Q0 | **+0.1270** | [+0.0507, +0.2033] | 0.00029 | 1.0988× |
| LEVEL3_STATIC_Q1 | +0.1002 | [−0.0005, +0.2009] | 0.01975 | 1.0526× |
| HO6_SELECTED | −0.1171 | [−0.1822, −0.0520] | 0.9999 | 0.7965× |

Q0 — a fixed Level-2 greedy architecture with **zero selection cost** — beats CM
at `1.0988×`, just inside the gate. Q1 is positive but its CI low is `−0.0005`,
so it fails the strict CI-low rule by a hair.

This means "beats CM" is a **weak** gate: a trivial fixed baseline passes it. The
meaningful comparison is against the **strongest baseline at matched compute**
(Q0/Q1), where the cold-start M2 is the only arm with a large, robust margin.

## 5. What is now resolved vs unresolved

- **Resolved (accounting):** a zero-cost structural proxy reproduces the
  expensive selector's choice on the frozen pool, so the *single-use*
  full-lifecycle ratio can be `0.9886×` **if** the proxy is accepted.
- **Unresolved (validity):** the proxy is in-sample. It must be tested on a
  **fresh candidate pool** it has never seen.
- **Unresolved (external):** 0 unaffiliated replications.
- **Unresolved (partial endpoints):** V5 8-gen `+0.599` and L4−L3 `+0.117`
  remain 2/4-endpoint partial results.

## 6. Exact next experiment (preregistered design)

1. Generate **8–12 new candidate architectures** not present in the frozen pool.
2. Apply the structural proxy **blind** (no cold-start board for these candidates).
3. Run the cold-start board on the new pool (oracle ranking).
4. Measure **Top-1 accuracy** and **rank correlation** of the proxy vs the board.
5. Confirm the selected candidate against CM on fresh drand seeds.

Pass condition: proxy Top-1 equals the board's Top-1 on the fresh pool, and the
selected candidate beats CM at ≤1.10× ops. Falsifier: proxy accuracy at chance.

No threshold is lowered. External replications remain **0**.
