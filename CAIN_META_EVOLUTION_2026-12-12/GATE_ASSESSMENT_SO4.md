# GATE ASSESSMENT — HIGHER-ORDER META-EVOLUTION CAMPAIGN

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

This is the honest gate-by-gate verdict for the campaign. A gate that failed is
not redefined after the fact.

| Gate | Verdict | Exact evidence | Boundary |
|---|---|---|---|
| **A. Improvement of the improvement process** | **PARTIAL** | SO-2: FULL−NO_V5 `+0.2318` both salts; SO-4 dev: acquisition `+0.2879` at `0.75×` ops | The acquisition event is causal and efficient. SO-3 shows the *selection* of when to acquire is not improved. |
| **B. ≥5-generation compounding** | **NOT ESTABLISHED** | SO-2/SO-3/SO-4 trajectories rise then plateau or dip; SO-4 gen6−gen1 `+0.1026` (dev) | Six generations executed, but no monotone five-successive-generation claim is made. |
| **C. Empty-library compounding resolved** | **NOT RESOLVED** | SO-4 NO_V7 `0.9242` ≥ FULL `0.9091`; V8 unreached; base SINGLE solves the "missing" families in 357–641 ops under a 1200-op budget | The bottleneck is search allocation, not primitive inventory. A new, positive result is required. |
| **D. Higher-order transfer to fresh successors** | **NOT ESTABLISHED** | SO-3 adaptive timing `NOT_SUPPORTED` (all six primaries, 3.6–3.8× ops) | No clean predecessor/successor Level-4 comparison has been run yet. |
| **E. Compositional capability gains** | **NOT TESTED** | V7/V8 are additional families, not compositions of validated primitives | The compositional-schema experiment (SO-6) is designed but not run. |
| **F. Robust cross-domain transfer** | **PARTIAL** | Frozen 5-family held-out benchmark; 11 tasks; SO-2 FULL `0.8773`/`0.8818` | Same team authors the benchmark. Not broad general intelligence; one constructed substrate. |
| **G. Protected evaluation / adversarial verification** | **PARTIAL** | `verify_so4.py` and `verify_independent.py` are standalone (zero CAIN imports); `CONTAMINATION_AUDIT.json` PASS; RFC-3161 tokens verify | The *evaluator* (`O.evaluate`, `run_task`) is not independently reimplemented; no blinded human review; 0 external execution. |
| **H. External unaffiliated reproduction** | **BLOCKED** | `EXTERNAL_REPRODUCTION_STATUS.md` | Zero external replications. A package is not a replication. |

## Status of the five demanded results

1. **Generational compounding** — UNPROVEN. Not claimed.
2. **Higher-order RSI** — EXPERIMENTAL, and the one clean third-order test (SO-3)
   is negative. Not claimed.
3. **Autonomous scientific discovery** — BOUNDED. The campaign produced two
   falsifications (SO-3 timing, SO-4 ladder) and one diagnostic that redirects
   the program; no new independently verified discovery.
4. **Broad transferable capability** — UNPROVEN broadly. Bounded 5-family
   transfer only.
5. **Independent reproduction** — ZERO completed. Blocked.

## What would move each gate

- **A/B/C:** a positive, preregistered search-allocation or compositional-schema
  experiment that raises the empty-library endpoint monotonically across fresh
  generations at equal compute.
- **D:** Level-4 predecessor vs successor from identical artifacts, fresh seeds,
  compute-matched.
- **E:** factorial composition of independently validated primitives on a new
  unseen family.
- **F:** independently generated held-out families across mathematics, software,
  causal and dynamic systems, with no team authorship.
- **G:** a second, independent implementation of the evaluator and adversarial
  reward-hacking probes.
- **H:** an unaffiliated researcher executes the package and publishes the
  result, including disagreement.
