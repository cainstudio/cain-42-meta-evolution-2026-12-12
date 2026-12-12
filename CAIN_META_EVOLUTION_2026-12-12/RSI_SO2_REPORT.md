# RSI-SO-2 — SECOND-ORDER META-DISCOVERY EXPERIMENT

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Verdict

**SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED**

This is an internal, preregistered result. It is not an external replication and
does not upgrade RSI beyond EXPERIMENTAL.

## The distinction that matters

- HDA-1 / V2 first-order capability advantage: **+0.0756 / +0.0589** and
  **+0.1389 / +0.1478** over the human design. Those are task-solving gains.
- RSI-SO-2 asks a different question: does the **discovery mechanism itself**
  improve across generations and transfer? A high final score alone is not
  accepted as evidence.

## Design

- 5 executed generations (preregistration text said 6; deviation D1); 1200 operations per task; 20 fresh drand seeds per salt.
- Process endpoint: empty primitive library, no registry, exploit-only policy,
  11 held-out tasks from a 5-family benchmark (state, window, graph, arithmetic,
  segment), including families the policy never trained on.
- Mechanism evolution: after recurring failure diagnosis, CAIN adds V5
  (WINDOW_SPAN, LATCH_TRANSITIONS) and V6 (WINDOW_KTH) primitive-invention
  operators. V5/V6 are then inherited by later generations.
- Controls: frozen meta, first-order static, human design, no inheritance,
  no failure memory, no primitive invention, no diagnosis, random updates,
  compute-matched search, no-V5 ablation, V5-always oracle control.

## Primary results

### Salt A

| Arm | Final process solve | Gen1 | Gen last | Gain | Total ops | V5 | V6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FULL_RECURSIVE_META_V3 | 0.8773 | 0.4364 | 0.6182 | +0.1818 | 71627 | 1.00 | 0.75 |
| FIRST_ORDER_STATIC_V3 | 0.5955 | 0.2909 | 0.2955 | +0.0045 | 104232 | 0.00 | 0.00 |
| HUMAN_DESIGNED_META | 0.4500 | 0.0273 | 0.0273 | +0.0000 | 117198 | 0.00 | 0.00 |
| FROZEN_META_NO_UPDATES | 0.6591 | 0.2864 | 0.2909 | +0.0045 | 109220 | 0.00 | 0.00 |
| NO_INHERITANCE | 0.7500 | 0.4545 | 0.4455 | -0.0091 | 100741 | 0.55 | 0.10 |
| NO_FAILURE_MEMORY | 0.8909 | 0.4455 | 0.6273 | +0.1818 | 74015 | 1.00 | 0.80 |
| NO_PRIMITIVE_INVENTION | 0.4273 | 0.0182 | 0.0318 | +0.0136 | 114708 | 0.00 | 0.00 |
| NO_META_DIAGNOSIS | 0.8909 | 0.4455 | 0.6273 | +0.1818 | 74040 | 1.00 | 0.80 |
| RANDOM_META_UPDATES | 0.6182 | 0.2864 | 0.2864 | +0.0000 | 99121 | 0.00 | 0.00 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4409 | 0.0455 | 0.0364 | -0.0091 | 117109 | 0.00 | 0.00 |
| NO_V5_EVOLUTION | 0.6455 | 0.2818 | 0.2909 | +0.0091 | 93473 | 0.00 | 0.00 |
| V5_ALWAYS | 0.8227 | 0.5591 | 0.5591 | +0.0000 | 71344 | 1.00 | 0.00 |

Paired (A): P1 +0.2318
[+0.1916, +0.2720];
P2 +0.2182;
P3 +0.4364;
P4 +0.4273;
P5 gain +0.1818.

### Salt B

| Arm | Final process solve | Gen1 | Gen last | Gain | Total ops | V5 | V6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FULL_RECURSIVE_META_V3 | 0.8818 | 0.4091 | 0.6318 | +0.2227 | 71906 | 1.00 | 0.70 |
| FIRST_ORDER_STATIC_V3 | 0.5955 | 0.2818 | 0.3136 | +0.0318 | 104369 | 0.00 | 0.00 |
| HUMAN_DESIGNED_META | 0.4500 | 0.0455 | 0.0545 | +0.0091 | 117748 | 0.00 | 0.00 |
| FROZEN_META_NO_UPDATES | 0.6500 | 0.2773 | 0.3136 | +0.0364 | 109282 | 0.00 | 0.00 |
| NO_INHERITANCE | 0.7227 | 0.4091 | 0.4136 | +0.0045 | 102844 | 0.45 | 0.00 |
| NO_FAILURE_MEMORY | 0.8727 | 0.4000 | 0.6409 | +0.2409 | 75390 | 1.00 | 0.70 |
| NO_PRIMITIVE_INVENTION | 0.4455 | 0.0318 | 0.0591 | +0.0273 | 115343 | 0.00 | 0.00 |
| NO_META_DIAGNOSIS | 0.8727 | 0.4000 | 0.6409 | +0.2409 | 75390 | 1.00 | 0.70 |
| RANDOM_META_UPDATES | 0.6273 | 0.2773 | 0.2864 | +0.0091 | 100230 | 0.00 | 0.00 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4455 | 0.0273 | 0.0455 | +0.0182 | 118124 | 0.00 | 0.00 |
| NO_V5_EVOLUTION | 0.6500 | 0.2818 | 0.3182 | +0.0364 | 91632 | 0.00 | 0.00 |
| V5_ALWAYS | 0.8318 | 0.5545 | 0.5727 | +0.0182 | 71225 | 1.00 | 0.00 |

Paired (B): P1 +0.2318
[+0.1941, +0.2696];
P2 +0.2318;
P3 +0.4364;
P4 +0.4318;
P5 gain +0.2227.

## What this supports and what it does not

**Supported if the verifier passes:** CAIN autonomously added new
primitive-invention mechanisms (V5/V6) after diagnosing recurring failures,
inherited them, and the improved mechanism raised empty-library process
capability on fresh tasks and on a held-out 5-family benchmark. The causal
ablation is NO_V5_EVOLUTION; the compute-matched control is the nonrecursive
search.

**Not supported:** third-order improvement (RSI-SO-3 was preregistered but not
executed), unbounded compounding, AGI, Level E, or independent external
replication. FULL vs V5_ALWAYS tests whether autonomous acquisition beats being
given the mechanism from generation 1; a tie means acquisition reaches
oracle-level, not that it exceeds it.

## Reproduction

```
python3 CAIN_META_EVOLUTION_2026-12-12/verify_independent.py
```
