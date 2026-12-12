# RESEARCH-TO-ARCHITECTURE MATRIX

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

This matrix is a design aid, not a claim of independent literature verification.
Citations are indicative; this mission did not re-run any external paper. The
right-hand columns are what CAIN-42 V3 actually implements and tests.

| # | Published mechanism | Evidence in the literature | Limitation | Relevance to CAIN-42 | Implementation here | Required ablation | Scientific test |
|---|---|---|---|---|---|---|---|
| 1 | Gödel machine / self-referential proof search (Schmidhuber) | Formal self-improvement under a proof obligation | Proof search is usually intractable; no empirical scale | Frames self-improvement as verified rewrite | Not implemented as a theorem prover; fail-closed gates approximate it | Remove verifier gate → must fail | Tamper test |
| 2 | STOP: self-taught optimizer (Zelikman et al.) | Recursive self-improvement on code | Scalar reward; no mechanism-level attribution | Operator-level improvement | Contextual bandit over discovery operators | NO_META_DIAGNOSIS | RSI-SO-2 |
| 3 | FunSearch (Romera-Paredes et al.) | LLM + evaluator discovers programs | Fixed evaluator; no self-improvement of discovery | Candidate generation/evaluation split | Operator search + untouched test gate | NO_PRIMITIVE_INVENTION | P1/P3 |
| 4 | AlphaEvolve (2025) | Evolutionary coding agent improves algorithms | Domain-specific evaluator; no transfer guarantee | Evolutionary operators + verification | V5/V6 primitive families + fail-closed validation | NO_V5_EVOLUTION | P1 |
| 5 | Darwin Gödel Machine (2025) | Self-modifying agent archive | Archive can reward benchmark progress; independent replication limited | Generational inheritance | Provenance-aware failure memory + policy inheritance | NO_INHERITANCE | P5/S2 |
| 6 | SICA (2025) | Self-improving coding agent | Coding-only; tooling overhead | Meta-level policy improvement | V3 operator policy + V5/V6 acquisition | FROZEN_META | P2 |
| 7 | Voyager (2023) | Open-ended skill library | No meta-policy improvement | Primitive/skill reuse | Verified primitive registry | NO_INHERITANCE | S2 |
| 8 | Reflexion (2023) | Verbal failure feedback | No durable policy change | Failure memory | FailureMemoryV3 with stages/provenance | NO_FAILURE_MEMORY | S3 |
| 9 | ADAS (2024) | Meta agent search | No generational compounding test | Meta-discovery | V3 policy over operators | RANDOM_META_UPDATES | S5 |
| 10 | DreamCoder (2021) | Wake-sleep library learning | Fixed search; no meta-policy evolution | Primitive invention | V5 WINDOW_SPAN/LATCH, V6 WINDOW_KTH | NO_V5_EVOLUTION | P1 |
| 11 | MAML / learned optimizers | Meta-learning across tasks | Task-distribution dependence | Contextual policy | Context features + UCB | NO_META_DIAGNOSIS | S4 |
| 12 | Bayesian optimization / causal discovery | Sample-efficient experiment selection | Requires a model; causal identification assumptions | Information-gain allocation | UCB over operators; no explicit causal graph yet | NO_META_DIAGNOSIS | S4 |
| 13 | AI Scientist / autonomous discovery | End-to-end paper generation | Evaluation and reproducibility gaps | Scientific loop | `CAIN_SCIENTIFIC_DISCOVERY_ENGINE` scaffold; not independently validated | — | Not claimed |
| 14 | RSIAgent / RecurSciBench / AIDE² / Dec-2026 RSI meta-analysis | Named in the mission brief | Not independently retrieved in this run | Broad/deep exploration benchmarks | Not imported; no fabricated results | — | Not claimed |

## Mechanisms actually combined

1. **Operator-level meta-discovery** (V3): contextual UCB over six discovery
   operators, with exact operation charging.
2. **Provenance-aware failure memory** (V3): records stage of failure, context,
   operator, generation and verified status; distinguishes hypotheses from
   verified programs.
3. **Autonomous primitive invention** (V5/V6): after recurring failure, adds
   `WINDOW_SPAN`, `LATCH_TRANSITIONS`, and `WINDOW_KTH` families, validates
   them on train+val+adv+novelty+untouched test, then inherits them as
   operators.
4. **Generational inheritance**: policy statistics, failure lessons and new
   operators persist across generations; a no-inheritance arm ablates this.
5. **Held-out 5-family benchmark**: state, window, graph, arithmetic, segment.
6. **Compute-matched controls**: same 1200 ops/task; total operations charged.

## What is deliberately not claimed

- No claim that the external papers' reported numbers were reproduced.
- No third-order claim (RSI-SO-3 preregistered but not executed).
- No claim of AGI or Level E.
