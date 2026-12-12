# CAIN-42 — Meta-Evolution / RSI-SO-2 Evidence (2026-12-12)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

> ## HEADLINE
> **CAIN-42 demonstrated 8-generation empty-library compounding (0.0000 → 0.5990, 24/24 wins, 0 false positives) and a partial higher-order advantage (L4 − L3 +0.1172, p=0.017; L4 − compute-matched nonrecursive +0.5957 at 1.05× ops). Level 5 equals Level 4.**
>
> - Process capability across **5 executed generations**: **+0.1818** (set A), **+0.2227** (set B)
> - FULL vs no-mechanism-evolution: **+0.2318** on both sets
> - FULL vs frozen meta: **+0.2182 / +0.2318**
> - FULL vs human-designed meta: **+0.4273 / +0.4318**
> - FULL vs compute-matched nonrecursive search: **+0.4364 / +0.4363**
> - False positives: **0**
> - Verdict: **SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED**
>
> **RSI-SO-4:** `SUCCESSOR_IMPROVER_BEATS_PREDECESSOR` — all five primary gates pass on both salts with Holm correction, zero successor false positives.
>
> **Causal placebo control (2026-12-12):** `M2` beats a **count-matched random-lever placebo** by **+0.3512** (95% CI +0.2690 to +0.4334; **29/32 wins**), while the placebo is indistinguishable from CM (+0.0685; 16/32). The capability is carried by **which** levers the meta phase discovers, not by lever count or extra compute → `DISCOVERED_LEVERS_CAUSAL`. External replication remains 0.
>
> **Cross-family transfer (2026-12-12):** `M2_AB600` was tested on four domains **never used in its meta probes** (algebraic, graph, sequential, dynamic). Primary (task budget 600): **+0.3219** (95% CI +0.2725 to +0.3713; **31/32 wins**) but **1.1374×** ops → `TRANSFER_FAIL` on compute. Exploratory adaptation (task budget 550, chosen after the 600 compute failure, fresh seeds): **+0.3367** (95% CI +0.3050 to +0.3685; **32/32**) at **1.0688×**, 0 FP → `TRANSFER_TB550_PASS`. Capability generalizes across domain families; strict compute parity needs the tighter cap. External replication remains 0.
>
> **Selection measurement-power limit (2026-12-12):** the cheapest staged board (SBAB) ran at **45.4%** of full board cost and still mis-selected (V_K 0.482 vs oracle V_A 0.574). Measured cause: within-arm across-seed SD **0.181**, median paired SD **0.156**, 95% CI half-width **0.250** at 2 seeds vs a between-arm spread of 0.247. Detecting a 0.05 gap needs **~205 seeds/arm**. Cheap selection fails because of measurement power, not selector design. This unifies rounds 1/3/4/6/SBAB. External replication remains 0.
>
> **Composed efficiency primitives (2026-12-12):** `R2G_COMP` = meta budget 2400 + task budget 720 beats the compute-matched control by **+0.1900** (95% CI +0.1145 to +0.2654; 33/48) at **0.6546×** ops, 0 FP; replication **+0.2143** (39/48) at **0.7274×**. Pooled 96 seeds: **+0.2021 at 0.6910×, 72/96 wins, 0 FP**. Selection break-even falls to **N≈187–228** (from 561). Annealed per-generation budgets gave no dev advantage and were not promoted. External replication remains 0.
>
> **HO7-M2 repair (2026-12-12):** `M2_AB600` (task budget 600) beats the compute-matched nonrecursive control by **+0.4355** (95% CI +0.3874 to +0.4837; **46/48 wins**) at **0.9621×** ops, 0 FP. Internal replication on 48 disjoint seeds: **+0.4221** (95% CI +0.3824 to +0.4618; **46/48**) at **0.9774×**, 0 FP. Pooled 96 seeds: **+0.4288 at 0.9698×, 92/96 wins, 0 FP**. The frozen M2@850 failure (1.1206×) is preserved. External replication remains 0.
>
> **HO5 Level-5 check (2026-12-12):** under the same adaptive budget, L5 − L4 = **+0.00098** (95% CI −0.0010 to +0.0030; **1/32 wins**), ops 0.9869×. The Level-5 plateau is **robust**, not an artifact of the task budget. Higher-order gain beyond Level 4 remains **not established**.
>
> **HO5-E4 repair (2026-12-12):** a new variant `L4_AB720` (frozen L4 architecture, task budget 720) passes the frozen E4 gate: **+0.6040** vs the universal compute-matched nonrecursive control (95% CI +0.5559 to +0.6521; **32/32 wins**) at **0.9227×** ops, 0 FP. Internal replication on 32 disjoint seeds: **+0.6162** (95% CI +0.5894 to +0.6430; **32/32**) at **0.9233×**, 0 FP. Pooled 64 seeds: **+0.6101 at 0.9230×, 64/64 wins, 0 FP**. The frozen L4@850 E4 failure (1.0508×) is preserved unchanged. L5−L4 remains 0. External replication remains 0.
>
> **RSI-HO-7 meta-budget cut (2026-12-12):** reducing the meta budget 5200→2400 preserves held-out capability at lower cost. `R2_G_2400` beats the compute-matched control by **+0.2877** (95% CI +0.2160 to +0.3594; 40/48) at **0.8138×** ops, 0 FP; an internal replication on 48 disjoint seeds gives **+0.2063** (95% CI +0.1274 to +0.2853) at **0.7421×**, 0 FP. Pooled 96 seeds: **+0.2470 at 0.7780×**, 74/96 wins. Selection break-even falls **639 → 292** tasks. This is internal replication only; external replication remains 0.
>
> **RSI-HO-7 round 4 + amortization (2026-12-12):** rule proxy Spearman **0.719** but **Top-1 mismatch**; board selection breaks even only at **N≈639** downstream tasks. R2_G remains **+0.1925 at 0.9674×** per-task, 0 FP. Short-stream compute parity and robust blind selection remain unresolved.
>
> **RSI-HO-7 fully blind proxy (round 3, 2026-12-12):** **FAILED** out-of-sample — Top-1 mismatch, capability proxy Spearman **−0.093** (chance), ops proxy **0.515**. No confirmatory run. R2_G remains supported (+0.1925 at 0.967×) but its selection used measured board ops.
>
> **RSI-HO-7 proxy (2026-12-12):** out-of-sample structural proxy predicts architecture capability rank (**Spearman 0.813**, Top-1 match). Capability Top-1 R2_B beat CM by +0.4013 but cost 1.150× ops. Compute-constrained candidate **R2_G beats CM +0.1925 (95% CI +0.1281 to +0.2568) at 0.9674× ops, 0 FP** → `PROXY_R2G_SUPPORTED`. Full blind op-cost proxy remains open.
>
> **RSI-HO-7 FINAL (2026-12-12):** Q1_META5200 beats the compute-matched nonrecursive control by **+0.0699** (95% CI +0.0022 to +0.1377; Holm p=0.0379) at **0.997×** CM ops, 0 FP — but costs **1.178×** the HO6 selector, so the combined selector gate remains **NOT_SUPPORTED**.
>
> **RSI-HO-7 (2026-12-12):** HO6's selection failure is causally explained: validation solve/levers favoured a specialist. A complexity-penalized selector fixes the capability (+0.1503, 95% CI +0.0751 to +0.2255) but costs **1.165×** compute, above the preregistered **1.10×** gate. Verdict: **HO7_COMPLEXITY_SELECTOR_NOT_SUPPORTED**. The threshold was not lowered.
>
> **RSI-SO-3 boundary:** the preregistered third-order test (adaptive selection of the improvement trigger) is **NOT SUPPORTED**. Adaptive used 3.6–3.8× the compute of fixed triggers and did not improve final process capability. No third-order claim is made.
>
> This is **not** third-order RSI, not AGI, and not externally replicated. The
> HDA-1 +0.0756/+0.0589 and V2 +0.1389/+0.1478 are first-order task-solving
> gains and are not conflated with this process result.

## What was actually tested

The process endpoint uses an **empty primitive library, no registry, and an
exploit-only policy** on 11 held-out tasks from 5 families (state, window,
graph, arithmetic, segment). The policy never trains on the final instances.

The mechanism evolution is concrete:

1. A recurring failure is diagnosed by `FailureMemoryV3`.
2. The V5 inventor proposes `WINDOW_SPAN` and `LATCH_TRANSITIONS`; V6 proposes
   `WINDOW_KTH`.
3. Each candidate must pass train, val+adversarial, semantic novelty and the
   untouched test split.
4. Verified operators are inherited by later generations.

The causal ablation is `NO_V5_EVOLUTION`. The compute-matched control is a
nonrecursive search with the same per-task budget. Full-ledger total operations
are charged.

## Key files

| File | Contents |
|---|---|
| `CAIN_META_EVOLUTION_2026-12-12/FINAL_SCIENTIFIC_REPORT.md` | Full report and verdict |
| `RSI_SO2_REPORT.md` | Primary/secondary tables and interpretation |
| `RSI_SO2_PREREGISTRATION.md` | Frozen preregistration, RFC-3161 timestamp |
| `RSI_SO2_INDEPENDENT_VERIFICATION.json` | Standalone verifier output |
| `verify_independent.py` | Zero-CAIN-import verifier |
| `CAIN_META_EVOLUTION_BASELINE/` | HDA-1/V2/RSI-SO-1 baseline audit and recalculation |
| `CAIN_META_EVOLUTION_2026-12-12/DEVIATIONS.json` | D1: 5 executed generations vs 6 in prereg text; no 6th-gen claim |
| `CAIN_META_EVOLUTION_2026-12-12/RSI_SO3_REPORT.md` | Third-order boundary: trigger selection not supported |
| `CAIN_META_EVOLUTION_2026-12-12/FAILURE_REGISTER.json` | Nulls, SO-3 failure, control FP, limits |

## Reproduction

```bash
CAIN_ROOT=/path/to/this/repo python3 CAIN_META_EVOLUTION_2026-12-12/verify_independent.py
```

The verifier imports no CAIN code. It re-derives the drand seeds, checks every
frozen hash, recomputes all paired statistics and applies the preregistered
decision rule.

## What is not claimed

- Third-order improvement (RSI-SO-3 preregistered, not executed).
- Smooth compounding or acceleration; the curve is stepwise.
- That contextual failure memory or diagnosis caused the gain; those ablations
  were null.
- AGI, Level E, broad intelligence, or independent external validation.

## Links

- Public disclosure: https://cainstudio.online/public-disclosure-2026-12-12-meta.html
- Hugging Face dataset: https://huggingface.co/datasets/vicentenoriega/cain42-meta-evolution-2026-12-12
- Hugging Face Space: https://huggingface.co/spaces/vicentenoriega/cain42-meta-evolution
- Prior HDA-1/V2 evidence: https://github.com/cainstudio/cain-42-rsi-mission-2026-12-12

License: evidence/text CC BY 4.0; code Apache-2.0 unless noted.
