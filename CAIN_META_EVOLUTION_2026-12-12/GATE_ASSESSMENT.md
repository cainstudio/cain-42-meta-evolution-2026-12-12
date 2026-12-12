# GATE-BY-GATE SCIENTIFIC ASSESSMENT

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

| Gate | Verdict | Evidence | Boundary |
|---|---|---|---|
| A. First-order improvement | **SUPPORTED** | HDA-1 +0.0756/+0.0589; V2 +0.1389/+0.1478 vs human | Constructed micro-IR tasks; compute-bought |
| B. Autonomous primitive invention | **SUPPORTED (bounded)** | V5 WINDOW_SPAN/LATCH, V6 WINDOW_KTH verified on train+val+adv+novelty+test | Designed schema families, not open-ended synthesis |
| C. Knowledge inheritance | **SUPPORTED (narrow)** | FULL − NO_INHERITANCE +0.1273 (A) / +0.1591 (B) | Failure-memory ablation was null; inheritance benefit is operator/policy persistence |
| D. Meta-discovery transfer | **SUPPORTED (bounded)** | Held-out 5-family benchmark; FULL vs frozen/control/human | One constructed substrate; no broad-intelligence claim |
| E. Second-order recursive improvement | **SUPPORTED (bounded scope)** | Mechanism acquisition after recurring failure; FULL − NO_V5 +0.2318 both salts; gen gain +0.1818/+0.2227 | Exactly the definition in `RSI_SO2_PREREGISTRATION.md`; not third-order |
| A2. Successor improver vs predecessor (identical empty start) | **SUPPORTED** | SO-4 P1 +0.2545/+0.3045; ops ratio 0.686/0.669; 0 FP | Operator vocabulary differs; bounded benchmark |
| C2. Empty-library independent invention/rediscovery | **SUPPORTED (bounded)** | SO-2 + SO-4 empty-library process endpoints | No inherited library; constructed tasks |
| D2. Compositional gain | **SUPPORTED (bounded)** | SO-4 P3 V5+V6 − V5 +0.0818/+0.1045 | Two families; not arbitrary composition |
| E2. Third-order mechanism selection | **NOT SUPPORTED** | Preregistered SO-3: adaptive trigger selection 0.8712/0.8788 vs fixed 0.8788/0.8939; 3.6–3.8× compute | No third-order claim; exact boundary preserved |
| F. Generational compounding | **PARTIAL** | Two acquisitions (V5, V6); process curve is stepwise, then plateaus | No smooth acceleration; 5 executed generations |
| G. Cross-domain transfer | **PARTIAL** | 11 held-out tasks, 5 families, per-family differences | Same benchmark family authorship; not external |
| H. Autonomous scientific discovery | **PARTIAL / SCAFFOLD** | One executed observe→hypothesis→experiment→revise→inherit loop | Not an independent scientist; no autonomous paper/peer review |
| I. Independent reproducibility | **NOT ESTABLISHED** | Standalone zero-CAIN-import verifier passes; public raw data and code | Internal execution only; 0 external replications |
| J. Governed, secure execution | **PARTIAL** | Fail-closed hashes, RFC-3161, strict admission, no verifier rewrite | MCPGate not in the offline path; no production trust-root change |

## What the central result does and does not mean

The supported second-order claim is narrow and explicit: CAIN **added new
primitive-invention operators after diagnosing recurring failures**, inherited
them, and the improved mechanism raised empty-library process capability on
fresh tasks and transferred to held-out families. It did **not** improve the
mechanism that selects improvement mechanisms; that is RSI-SO-3, which is
preregistered but **not executed**.

A higher final score alone would not have been enough. The gates require:
positive generation gain (P5), a causal no-V5 ablation (P1), a frozen-meta
control (P2), a compute-matched nonrecursive control (P3), a human baseline
(P4), and a standalone verifier. All passed on both salts, with zero treatment
false positives. That is why the verdict is `SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED`
rather than a generic "RSI achieved".

## Negative results that constrain the claim

- Contextual failure memory and diagnosis ablations matched or slightly beat
  FULL. The gain is not attributable to those components.
- The curve is stepwise, not accelerating.
- V5_ALWAYS (oracle-acquisition control) reached a similar final level with one
  false positive; autonomous acquisition reaches oracle-level, it does not
  exceed it.
- No external replication. No AGI. No Level E.
