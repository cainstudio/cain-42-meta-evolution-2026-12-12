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
> **MDL selector — selector line closed (2026-12-12):** MDL ranking over 30 exact fits gives **0.7917** at 11,984 ops/task (0 FP), identical coverage to HO-50 at 20% more compute. Six selector variants are now tested (greedy 0.50, hierarchical 0.63–0.83, OMP 0.77, agreement 0.73, bootstrap 0.71, MDL 0.79); **none reaches 0.90**. The preregistered falsifier is met: **the selector line is closed**. The limit is small-sample selection (~22 visible examples). Best: HO-50, 0.792 at ~10k ops/task. External verification of this repository: open.
>
> **Bootstrap-ensemble selector (2026-12-12):** collecting exact fits and choosing the most coefficient-stable across 5 bootstrap refits gives **0.7083** at 14,314 ops/task (0 FP), **worse** than HO-50 (0.792). Five selector variants are now measured (greedy 0.50, hierarchical 0.63–0.83, OMP 0.77, agreement 0.73, bootstrap 0.71); the simplest top-60 first-fit is best. Selector tuning has reached diminishing returns under ~22 visible examples. External verification of this repository: open.
>
> **Selector stabilization attempt (2026-12-12):** ranking by holdout agreement plus tighter coefficients did **not** help. v1 exhausted the budget in the prefilter (0/6, 24k ops/task); v2 (top-200 shortlist) reached only **0.729** at 11,222 ops/task, below HO-50 (0.792), with `tree_flag` 1.00→0.75 and `deg_var` 0.25→0.00. **HO-50 remains the best measured configuration**; no threshold was changed. External verification of this repository: open.
>
> **Staged grammar v2 (2026-12-12):** adding the subtract-inside-product construct `f//(g*(h−1))` and widening staging to top-60 reaches **0.7917** on the graph composition suite at **9,982 ops/task** (**~430× cheaper** than the unpruned search) with 0 FP (8 seeds) → `STAGED2_PASS`. Density is now solved (`(deg_sum*100)//(n_nodes*(n_nodes-1))`) and tree_flag stabilizes at 1.00 via `EQ(...)`. Two tasks remain intermittent (deg-variance 0.25, deg-sum/edges 0.50). External verification of this repository: open.
>
> **Staged grammar (2026-12-12):** a top-40 correlation prefilter plus new constructs (`f//(g*h)`, `(f*m)//(g*h)`, `EQ(f,g)`) runs at **7,592 ops/task — 570× cheaper** than the unpruned search — with solve **0.625** (8 seeds, 0 FP) → `STAGED_PARTIAL`. The equality construct works: `tree_flag` solves via `EQ(n_components, n_nodes_minus_edges)` on 7/8 seeds. Coverage fell from 0.6875 to 0.625, and `density_pct` still needs a **subtract-inside-product** construct (`g*(h−1)`). External verification of this repository: open.
>
> **Graph composition suite (2026-12-12):** scaled-ratio grammar on graph composition targets solves **4/6** (0.6875) at **4,337,286 ops per seed**, 0 FP → `GRAPH_COMPOSE_PARTIAL`. Solved: average degree, edges-per-node %, degree variance numerator, degree-sum/edges. Failed: density (needs a **product in the denominator**) and tree_flag (**conditional**). Coverage is real but the procedure is **not compute-viable** at this grammar size; staging/pruning is required. External verification of this repository: open.
>
> **Graph-structured suite (2026-12-12):** adjacency-list graphs with a generic graph extractor and the unchanged pair procedure solve **6/6** (1.0000, 300 ops, 0 FP, 8 seeds) → `GRAPH_SUITE_PASS`. The procedure transfers to a **fourth structural category**, but the suite is **extractor-dominated**: every target is a single aggregate the extractor already computes. A fair follow-up needs composition targets (density, average degree, tree condition, degree variance). External verification of this repository: open.
>
> **Automata/boolean primitives (2026-12-12):** a predeclared stateful/boolean feature class (period, transitions, 01/10 counts, xor/and/or adjacency, run statistics, n-grams, sum residues) beneath the all-lever engine raises the 8-domain solve from **0.9453 to 1.0000** (**+0.0547**, 95% CI +0.0407 to +0.0687; **8/8 wins**) at **1.0139×** ops, 0 FP → `AB_PRIMITIVES_SUPPORTED`. Gains: program_transformation +0.156, information_theory +0.141, automata +0.078, optimization +0.063. The 8-domain suite is now **saturated**; further claims need a new held-out family. External verification of this repository: open.
>
> **Feature layer beneath composition (2026-12-12):** adding the generic feature layer beneath the all-lever engine raises the 8-domain solve from **0.9316 to 0.9453** (+0.0137, 95% CI +0.0053 to +0.0220; 6 wins / 0 losses) at **1.0028×** ops, 0 FP. The effect is positive but **below the preregistered 2-point SESOI** → `BENEATH_NOT_SUPPORTED`. The threshold was not lowered. The layer is complementary but marginal. External verification of this repository: open.
>
> **Generic features on the real suite (2026-12-12):** a type-generic sequence feature layer (prefix sums, diff statistics, run lengths, counts, aggregates) plus linear pair composition reaches **0.7852** on the original 8-domain suite (33,748 ops, 0 FP, 8 seeds, 64 tasks) → `REAL_UNIFY_PASS`. Strongest domains: causal 0.875, optimization/info-theory 0.859; weakest: automata and symbolic logic 0.641. It is **not compute-competitive** (33.7k vs 11.7k ops for the tuned all-lever engine) and does not replace composition for the weakest domains. External verification of this repository: open.
>
> **One recursive extractor (2026-12-12):** a single walker over ints/strings/ragged lists, with the unchanged pair-selection procedure, reaches **0.9792** (646 ops, 0 FP, 8 seeds) → `GENERIC_EXTRACTOR_PASS`. Five tasks solve at 1.00; `distinct_chars` at 0.875. No per-domain feature library. This is an order of magnitude cheaper than the domain-specific suites. External verification of this repository: open.
>
> **Automatic typed features on grids (2026-12-12):** a generic 2D extractor (counts, aggregates, row/column summaries, diagonals, corners) plus the unchanged selection procedure solves **6/6** (1.0000, 2,718 ops, 0 FP, 8 seeds) → `GRID_AUTO_PASS`. The same procedure now works on **three input domains** — integer lists, strings, and grids. The feature library is still hand-written but domain-generic. External verification of this repository: open.
>
> **Domain transfer to strings (2026-12-12):** the same invention procedure applied to string inputs reaches **6/6** (1.0000, 4,734 ops, 0 FP, 8 seeds) → `STRING_B_PASS`, with scaled-ratio programmes `(n_upper*100)//len` and `(n_digit*100)//len`. Progression disclosed: v1 0.667 (degenerate floor-ratio targets), v1b 0.667 (no scaled-ratio grammar), v2 1.000. The procedure transfers across input types; the limit was a grammar construct, not the domain. External verification of this repository: open.\n>\n> **Guaranteed base-pair coverage (2026-12-12):** testing every single base feature and **all 66 base pairs** before composite search gives **0.9844** (12,211 ops, 0 FP, 8 seeds, 8 tasks incl. two new ones) → `PAIRCOV_ROBUST`. The previously unsolved `n_pos − n_neg` pair is found (`-1*n_neg + 1*n_pos`), and both new tasks are covered without extra tuning. One task solves 7/8 seeds (spurious-fit artifact). External verification of this repository: open.
>
> **Hierarchical selection + offset grammar (2026-12-12):** top-50 singles followed by exhaustive pairs, plus offset denominators `f//(g+c)`, reach **5/6** (0.8333, 21,311 ops, 0 FP, 8 seeds). The offset grammar closed the `g+1` gap (`pos_over_zero_plus1` via `n_pos//(n_zero+1)`). OMP is cheaper but worse (**0.7708**, 1,229 ops). The last failure is the 2-term pair `n_pos − n_neg`, because `n_neg` is not in the top-50 singles — a coverage/order issue, not expressibility. External verification of this repository: open.
>
> **Vocabulary invention by duality (2026-12-12):** a complement rule (`n_pos`→`n_neg`,`n_zero`; `sum`,`sum_abs`→`sum_pos`,`sum_neg`) adds usable base features: **4/6** (0.6667, 19,440 ops, 0 FP, 8 seeds) → `DUALITY_VOCAB_PARTIAL`. New features are genuinely used (`zero_count` via `1*n_zero`, `mean_pos` via `1*sum_pos//n_pos`). The two misses are **beam-budget truncation** for a 2-term fit and a missing **offset-denominator** grammar (`g+1`). v1 (0.333) was a stale feature-list bug, preserved. External verification of this repository: open.
>
> **Scaled invention (2026-12-12):** 8 base features, 220 proposed terms, beam selection up to 3 terms, shifted validation → **5/6** (0.8333, 11,900 ops, 0 FP, 8 seeds) → `SCALED_INVENTION_PARTIAL`. Exact inventions include `len*sum_sq - sum^2` and `sum_abs//len`. The single miss (`pos_minus_neg`) is a **base-vocabulary gap** (`n_neg`/`n_zero` absent), not a search failure. The machinery scales; the base is the limit. External verification of this repository: open.
>
> **Reliable term selection (2026-12-12):** shifted validation (hidden-matched L 24–40, ±50), bounded coefficients (|c|≤3), and **exhaustive** ≤2-term search (no correlation prefilter) reach **1.0000 (4/4)** on 16/16 seeds at 5,162 ops, 0 FP → `SHIFT_VALIDATION_ROBUST`. All four nested statistics are invented and selected on every seed. Iterations disclosed: v1 0.797, v2 0.766, v3 1.000; the decisive fix was removing the top-24 prefilter, which sometimes excluded the true term on six train points. External verification of this repository: open.
>
> **Selection under distribution shift (2026-12-12):** a larger in-distribution holdout (28 examples) plus MDL gives **0.7500** (2,710 ops, 0 FP) → `MDL_SELECTION_PARTIAL`. The forms are correct, but one task solves only 0.125 of seeds. Diagnosis: the hidden split is **out-of-distribution** (longer sequences, wider values), so a spurious in-distribution fit passes 28 visible examples and fails on shift — selection is validated on the wrong distribution. v1 (0/4) was a budget-charging artifact, preserved. The fix is shifted validation examples. External verification of this repository: open.
>
> **Selection v2 (2026-12-12):** depth-2 proposals (`f//(g*g)`, `(f*f)//g`) plus correlation prefilter and exhaustive ≤2-term selection with train-only fit and holdout verification reach **0.7969** on a fresh held-out statistics suite (11,490 ops, 0 FP, 16 seeds) → `SELECTION_V2_COVERS`. Nested statistics are invented and selected (`sum_sq//(len*len)`, `(max*max)//len`, `range*sum` all at 1.00). One task (`range^2 - sum`) is found but intermittently fooled by a spurious visible fit (0.19). Depth-2 proposal coverage works; **small-sample selection reliability** is the remaining limit. External verification of this repository: open.
>
> **Basis invention (2026-12-12):** depth-1 candidate proposal (originals, squares, products, ratios) plus greedy least-squares fit scores **2/4** on a fresh held-out statistics suite (2,476 ops, 0 FP) → `BASIS_INVENTION_PARTIAL`. It invents `len*range` and `range*range`, but greedy selection misses `max*sum` (spurious visible fit) and cannot propose the nested ratio `sum_sq/(len*len)`. Proposal works; selection and proposal depth are the weak links. External verification of this repository: open.
>
> **Least-squares algebra (2026-12-12):** a 12-term predeclared nonlinear basis, fitted by least squares with integer rounding and exact verification, covers four held-out statistics **4/4** at 1,194 ops, 0 FP (16 seeds) → `LS_ALGEBRA_COVERS`. The learned programmes include a genuine quadratic variance form `1*len*sum_sq - 1*sum*sum`, plus `mean`, `range_per_len`, and `mean_sq`. The system learns the **coefficients**; the basis remains hand-specified. External verification of this repository: open.
>
> **Result algebra (2026-12-12):** a linear composition layer `a*f1 + b*f2 + c` over scalar features derives withheld statistics. Budget disclosure: the initial 1,100-op run scored 0.25 (search truncated); a preregistered sized-budget run (4,600 ops, fresh seeds) scores **1.0000 (4/4), 7,065 ops, 0 FP**. Derived forms include `non_eq_pairs = total - eq` and `non_gt_pairs = eq + lt`. Three of four tasks were solved by **deriving** the statistic rather than being given it — a first step toward parameter-space invention. The feature set and linear form remain hand-specified; nonlinear combinations are the next test. External verification of this repository: open.
>
> **Parameterized DP families (2026-12-12):** two general combinators — `pair_count(pred)` with pred ∈ {gt, lt, eq, sum_gt_0, sum_lt_0, diff_gt_2} and `subseq_len(mode)` with mode ∈ {inc, dec} — cover a **held-out** pairwise/DP micro-suite **4/4** at 1,156 ops, 0 FP (16 seeds), selecting the correct parameter every time (`eq`, `sum_gt_0`, `lt`, `dec`). This closes the stateful-DP gap from HO-28. The **parameter space** is still hand-specified; inventing it is the remaining frontier. External verification of this repository: open.
>
> **Composition boundary (2026-12-12):** with the rich DSL but direct operators disabled, **6/8** novel tasks are expressible by composition (solve 0.7500, 3,692 ops, 0 FP). The two failures are `inv_count` and `lis_len`, both requiring order-dependent/stateful DP. Adding the two direct operators covers 8/8. The invention gap is exactly **stateful dynamic programming**, not general reasoning. External verification of this repository: open.
>
> **Algorithmic DSL extension (2026-12-12):** adding four predeclared atoms (`prime_flags`, `local_min_flags`, `inc_run_lengths`, `alt_signed`) plus three direct operators (`inversion_count`, `lis_length`, `fold_gcd`) covers the novel suite **8/8** at 3,344 ops, 0 FP (16 seeds) → `ALGO_DSL_COVERS`. **5 of 8 are solved by composition** of a new atom with an existing reducer (`sum(prime_flags)`, `longest_const_run(sort_asc)`, `max(inc_run_lengths)`, `sum(local_min_flags)`, `sum(alt_signed)`). The synthesis engine generalizes compositionally; the bottleneck is **primitive invention**, which remains hand-specified. External verification of this repository: open.
>
> **Order-atom DSL extension (2026-12-12):** five predeclared general order atoms (`sort_asc`, `sort_desc`, `rank_asc`, `prefix_max`, `prefix_min`) solve **1 of 8** novel tasks: `mode_freq` via **`longest_const_run(sort_asc(x))`** (solve 0.125, 3,488 ops, 0 FP) → `ORDER_ATOMS_PARTIAL`. This is genuine **compositional generalization inside the DSL** — a new order atom combined with an existing reducer — but it is **targeted coverage, not broad reasoning**; 7/8 novel tasks remain at zero. External verification of this repository: open.
>
> **Novel function class — zero coverage (2026-12-12):** on eight predeclared functions requiring sorting/selection, number theory, or DP (`inv_count`, `gcd_list`, `prime_count`, `lis_len`, `mode_freq`, `inc_run_longest`, `local_min_count`, `alt_sum`), the architecture solves **0.0000** (CM also 0.0000; 16 seeds; 0 FP) → `NOVEL_CLASS_LIMIT`. The ~100% template-suite result is **catalog coverage, not general synthesis**. Capability is a direct function of the primitive catalog; the recursive layer cannot compensate. External verification of this repository: open.
>
> **Atom transfer boundary (2026-12-12):** the six new atoms produce **0 new solves** on the four LODO domains: ALL 0.7385 vs ALL+atoms 0.7313 (Δ **−0.0073**, 95% CI −0.0285 to +0.0139; 9 wins / 10 losses; ops 1.0341×) → `ATOM_TRANSFER_FAIL`. The +5-point gain on the 8-domain suite is **suite-specific coverage**, not a general primitive improvement. External verification of this repository: open.
>
> **Harder distribution shift (2026-12-12):** same public templates with inputs 24–40 long, values −50..50, hidden 32–56: ALL + new atoms scores **1.0000 vs CM 0.3672** (**+0.6328**, 95% CI +0.5979 to +0.6677; **16/16 wins**) at **0.2465×** ops, 0 FP. The programs are exact algorithms, not scale-fitted. This tests input-scale generalization, **not** new function classes; the template suite is saturated. External verification of this repository: open.
>
> **New primitive class (2026-12-12):** six **predeclared** run-length/stateful atoms (`rle_lengths`, `rle_values`, `ewma_3`, `ewma_5`, `cusum_pos`, `cusum_neg`), composed with the frozen reducers, raise the 8-domain solve from **0.9424 to 0.9980** (+0.0557, 95% CI +0.0482 to +0.0631; **16/16 wins**) at **1.0092×** ops, 0 FP; replication **+0.0475** (95% CI +0.0410 to +0.0540; **24/24**) at 1.0077×. Pooled 40 seeds: **0.947 → 0.998, +0.0507 at ~1.008×**, 40/40 wins. The HO-17 coverage gap was run-length/stateful structure. First-order, hand-specified; the 8-domain suite is now **saturated** (~99.9%). External verification of this repository: open.
>
> **Bundle-aware selector (2026-12-12):** a 5-lever bundle derived by LOO on the 4 LODO dev domains, confirmed on the 8 unseen domains, scores **0.8594 vs ALL 0.9486** (Δ **−0.0892**, 95% CI −0.0961 to −0.0823; **0/24 wins**) at 0.9578× ops — it still beats CM (+0.4928) but does **not** recover the static catalog. The minimal sufficient lever set is domain-dependent. The recursive selection component remains unsupported on this benchmark. External verification of this repository: open.
>
> **Leave-one-lever-out (2026-12-12):** on 64 tasks, the all-lever baseline is 0.9570. Removing `two_stage_compositional_synth` costs **−0.5664**, `stage1_beam_abstraction` **−0.3594**, `three_stage_pipeline_synth` −0.1035, `dual_register_grammar` −0.0625; the other six are ~0 to −0.006, and removing `semantic_dedup` **improves** +0.0137. The trio is **complementary**, so marginal-utility selection cannot assemble it from small probes — this explains why the meta selector underperforms the static engine. A repaired selector must test composition levers as a bundle on a broad validation set. External verification of this repository: open.
>
> **All-lever transfer (2026-12-12):** on **4 never-probed domains** the static engine scores **0.7427 vs CM 0.2917** (+0.4510, 95% CI +0.4163 to +0.4858; **24/24 wins**) at **0.5318×** ops; on the **8-domain set** it scores **0.9440 vs CM 0.3835** (+0.5605, 95% CI +0.5332 to +0.5879; **24/24**) at **0.3020×**, 0 FP. The advantage is not in-distribution luck. Hand-specified configuration, first-order capability; it further weakens the recursive-component claim. External verification of this repository: open.
>
> **Static all-lever engine dominates (2026-12-12):** with all 10 levers enabled, no meta phase, and a 1000-op budget, the engine solves **0.8534** vs CM **0.3713** at **0.3903×** ops, **32/32 wins**, 0 FP; internal replication **32/32** at 0.3845×. The recursive M2 arm reaches 0.7775 at ~25k ops (0.98× CM). Pooled 64 seeds: **+0.479 at ~0.39× ops, 64/64 wins, 0 FP**. The meta phase is pruning levers that are collectively necessary. This is a **first-order capability** result and a direct **negative for the recursive-selection component**; it does not establish RSI or AGI. External verification of this repository: open.
>
> **Catalog coverage ceiling (2026-12-12):** with all 10 levers and exhaustive search, the engine saturates at **0.8512** on the protected 5-domain set (budget 3,000 and 6,000 both spend 11,738 ops and give the same solve → candidate space exhausted). Meta-discovered maps reach only 0.57–0.79, so the **discovery gap** is the main opportunity; ~15% of tasks are unreachable with the current atoms (8 templates). The unreachable IDs are protected evaluation tasks, so no primitive is designed to them. External verification of this repository: open.
>
> **Learned sub-program library (2026-12-12):** mining 6 recurring compositions from 4 dev seeds and adding them as reusable atoms gives **0.6290** vs engine-1000 **0.7599** (Δ −0.1310) at 0.739× ops — higher capability per op (+12%) but lower absolute capability. Equal-op top-up (engine 600 + library + engine to 1000) still trails: **0.7093 vs 0.7778** (Δ −0.0685, 95% CI −0.0922 to −0.0447; 2/24 wins, ops 0.9882×) → `TOPOUT_NOT_SUPPORTED`. The mined compositions are largely redundant with the engine's own search. External verification of this repository: open.
>
> **Depth-4 composition (2026-12-12):** equal-budget test — engine budget 1000 vs engine 600 + depth-4 chains (400 ops). A scores **0.7688**, B **0.6131** (B − A **−0.1558**, 95% CI −0.1834 to −0.1281, **0/24 wins**, ops 0.9584×) → `DEPTH4_NOT_SUPPORTED`. Depth-4 solves 54 instances, but curated depth-3 search is more efficient per op. Composition is load-bearing; **brute depth is not** the answer. External verification of this repository: open.
>
> **Reproduction kit v2 (2026-12-12, tested):** the earlier kit was non-functional (wrong paths, new seeds). v2 provides `verify_all.sh` (offline, zero CAIN imports → **ALL VERIFIERS PASS**) and `reproduce_strongest.sh` (re-executes E4 and M2 with the **frozen drand seeds** into a sandbox → **REPRODUCTION MATCH**: E4 +0.6040 at 0.9227×, M2 +0.4355 at 0.9621×). This makes the evidence independently runnable; it is **not** an external replication. External verification of this repository: open.
>
> **Ablation replication (2026-12-12):** on the broader 8-domain set with 16 fresh seeds, FULL 0.6387 → −composition **0.1250** (Δ **−0.5137**), EMPTY 0.0000. The load-bearing role of composition replicates with a larger effect; on these domains the no-lever arm has zero search candidates. The compositional-depth direction is being pursued in the parallel v9 lineage and is not claimed here.
>
> **Lever-family ablation (2026-12-12):** on a fixed modal map, removing **composition** drops solve from **0.5694 to 0.1617** (Δ −0.4077), while removing abstraction or grammar costs only −0.0506 / −0.0337; the no-lever floor is 0.0903. Compositional depth is the load-bearing primitive. The next evolutionary step must extend composition (recursive / depth-budgeted synthesis), not add single-stage aggregators. External verification of this repository: open.
>
> **Learned lever prior (2026-12-12):** family priors estimated on 8 development seeds, applied at meta budget 1600, give **−0.0417** capability (95% CI −0.0845 to +0.0012; **1/32 wins**) for only **0.9576×** ops → `LEVER_PRIOR_NOT_SUPPORTED`. The prior does not transfer to fresh seeds. This closes the five-intervention efficiency search of this cycle: larger task suite, equal-budget ensemble, fixed discovery set, cascade, and lever prior all failed. External verification of this repository: open.
>
> **Anytime budget cascade (2026-12-12):** a cheap 300-op pass followed by a 600-op pass only on failures is a capability superset of the direct pass (+0.0089; 10 wins, 0 losses) but costs **1.0948×** its operations and produced **1 false positive** → `CASCADE_NOT_SUPPORTED`. Per-task cost is difficulty-dominated, so scheduling tricks do not create compute headroom; only better levers per meta op have done so. External verification of this repository: open.
>
> **Selection variance located (2026-12-12):** enlarging the task suite 4× (42→168 tasks) changes the across-seed SD from **0.2266 to 0.2255** (exponent ≈ 0), so the noise is generated by seed-dependent **meta-phase lever discovery**, not scoring. Fixing the discovery set (CRN) cuts the SD to **0.026–0.047**, but the architecture ranking **flipped** between the two distinct discovery sets tested (**Spearman 0.0**; V_F 0.753→0.369). Limitation: a third probe seed reproduced the second set's lever maps, so the cross-set claim rests on n=2 sets. The pattern is consistent with a large architecture×discovery-set interaction, so cheap selection is **target-ambiguous**, not merely underpowered. Equal-budget meta-ensembling collapses capability (0.12; 0.38 levers). External verification of this repository: open.
>
> **Causal placebo control (2026-12-12):** `M2` beats a **count-matched random-lever placebo** by **+0.3512** (95% CI +0.2690 to +0.4334; **29/32 wins**), while the placebo is indistinguishable from CM (+0.0685; 16/32). The capability is carried by **which** levers the meta phase discovers, not by lever count or extra compute → `DISCOVERED_LEVERS_CAUSAL`. External verification of this repository: open.
>
> **Cross-family transfer (2026-12-12):** `M2_AB600` was tested on four domains **never used in its meta probes** (algebraic, graph, sequential, dynamic). Primary (task budget 600): **+0.3219** (95% CI +0.2725 to +0.3713; **31/32 wins**) but **1.1374×** ops → `TRANSFER_FAIL` on compute. Exploratory adaptation (task budget 550, chosen after the 600 compute failure, fresh seeds): **+0.3367** (95% CI +0.3050 to +0.3685; **32/32**) at **1.0688×**, 0 FP → `TRANSFER_TB550_PASS`. Capability generalizes across domain families; strict compute parity needs the tighter cap. External verification of this repository: open.
>
> **Selection measurement-power limit (2026-12-12):** the cheapest staged board (SBAB) ran at **45.4%** of full board cost and still mis-selected (V_K 0.482 vs oracle V_A 0.574). Measured cause: within-arm across-seed SD **0.181**, median paired SD **0.156**, 95% CI half-width **0.250** at 2 seeds vs a between-arm spread of 0.247. Detecting a 0.05 gap needs **~205 seeds/arm**. Cheap selection fails because of measurement power, not selector design. This unifies rounds 1/3/4/6/SBAB. External verification of this repository: open.
>
> **Composed efficiency primitives (2026-12-12):** `R2G_COMP` = meta budget 2400 + task budget 720 beats the compute-matched control by **+0.1900** (95% CI +0.1145 to +0.2654; 33/48) at **0.6546×** ops, 0 FP; replication **+0.2143** (39/48) at **0.7274×**. Pooled 96 seeds: **+0.2021 at 0.6910×, 72/96 wins, 0 FP**. Selection break-even falls to **N≈187–228** (from 561). Annealed per-generation budgets gave no dev advantage and were not promoted. External verification of this repository: open.
>
> **HO7-M2 repair (2026-12-12):** `M2_AB600` (task budget 600) beats the compute-matched nonrecursive control by **+0.4355** (95% CI +0.3874 to +0.4837; **46/48 wins**) at **0.9621×** ops, 0 FP. Internal replication on 48 disjoint seeds: **+0.4221** (95% CI +0.3824 to +0.4618; **46/48**) at **0.9774×**, 0 FP. Pooled 96 seeds: **+0.4288 at 0.9698×, 92/96 wins, 0 FP**. The frozen M2@850 failure (1.1206×) is preserved. External verification of this repository: open.
>
> **HO5 Level-5 check (2026-12-12):** under the same adaptive budget, L5 − L4 = **+0.00098** (95% CI −0.0010 to +0.0030; **1/32 wins**), ops 0.9869×. The Level-5 plateau is **robust**, not an artifact of the task budget. Higher-order gain beyond Level 4 remains **not established**.
>
> **HO5-E4 repair (2026-12-12):** a new variant `L4_AB720` (frozen L4 architecture, task budget 720) passes the frozen E4 gate: **+0.6040** vs the universal compute-matched nonrecursive control (95% CI +0.5559 to +0.6521; **32/32 wins**) at **0.9227×** ops, 0 FP. Internal replication on 32 disjoint seeds: **+0.6162** (95% CI +0.5894 to +0.6430; **32/32**) at **0.9233×**, 0 FP. Pooled 64 seeds: **+0.6101 at 0.9230×, 64/64 wins, 0 FP**. The frozen L4@850 E4 failure (1.0508×) is preserved unchanged. L5−L4 remains 0. External verification of this repository: open.
>
> **RSI-HO-7 meta-budget cut (2026-12-12):** reducing the meta budget 5200→2400 preserves held-out capability at lower cost. `R2_G_2400` beats the compute-matched control by **+0.2877** (95% CI +0.2160 to +0.3594; 40/48) at **0.8138×** ops, 0 FP; an internal replication on 48 disjoint seeds gives **+0.2063** (95% CI +0.1274 to +0.2853) at **0.7421×**, 0 FP. Pooled 96 seeds: **+0.2470 at 0.7780×**, 74/96 wins. Selection break-even falls **639 → 292** tasks. This is internal replication only; external verification of this repository: open.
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

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
