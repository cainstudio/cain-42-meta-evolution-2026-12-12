# RSI-SO-4 — DOES THE MECHANISM LADDER COMPOUND?

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Verdict

**MECHANISM_ACQUISITION_SUPPORTED_LADDER_EXTENSION_NOT_REQUIRED**

This is a preregistered, internally verified result. It is not independent
external replication.

## Question

SO-3 showed that *when* to acquire a mechanism is not the bottleneck: adaptive
trigger selection lost and cost 3.6x. SO-4 asks whether *how many* mechanism
families can be acquired in sequence is the bottleneck, and whether the
acquisition itself is the active ingredient.

## Design

Six generations. One acquisition attempt per generation, in a fixed ladder
(V5 WINDOW_SPAN/LATCH -> V6 WINDOW_KTH -> V7 WINDOW_AGG_SUM -> V8
CLIPPED_SCAN), triggered by recurring failure and a one-generation cooldown.
The process endpoint is the empty-library, exploit-only evaluation of the frozen
5-family held-out benchmark.

12 fresh drand seeds per salt, drawn after the RFC-3161 preregistration was
frozen. Compute-matched, frozen, human-designed, and no-evolution controls.
Holm across P1-P5.

## Primary endpoints

| ID | Contrast | Test |
|---|---|---|
| P1 | FULL_LADDER vs NO_EVOLUTION | +0.10 final process solve |
| P2 | FULL_LADDER gen6 - gen1 | +0.05 |
| P3 | FULL_LADDER vs FROZEN | +0.10 |
| P4 | FULL_LADDER vs COMPUTE_MATCHED | +0.10 |
| P5 | NO_V7 vs FULL_LADDER | non-inferiority, -0.03 |

Compute gate: FULL/NONEVO total ops <= 1.00. Zero treatment false positives.


### Salt A

| Arm | Final process solve | Gen gain | Total ops | FP |
|---|---:|---:|---:|---:|
| FULL_LADDER | 0.8939 | +0.1218 | 96900 | 0 |
| NO_V7 | 0.8939 | +0.1026 | 97004 | 0 |
| NO_V8 | 0.8939 | +0.1218 | 96900 | 0 |
| NO_EVOLUTION | 0.6212 | +0.0064 | 128796 | 0 |
| FROZEN_META_NO_UPDATES | 0.6515 | -0.0385 | 152665 | 0 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4545 | +0.0000 | 161803 | 0 |
| HUMAN_DESIGNED_META | 0.4545 | +0.0192 | 157493 | 0 |

Trajectories (gen1..gen6):

- `FULL_LADDER`: [0.5321, 0.6026, 0.6282, 0.5962, 0.6603, 0.6538]
- `NO_V7`: [0.5321, 0.6026, 0.6282, 0.5962, 0.6538, 0.6346]
- `NO_V8`: [0.5321, 0.6026, 0.6282, 0.5962, 0.6603, 0.6538]
- `NO_EVOLUTION`: [0.3141, 0.3141, 0.3462, 0.3269, 0.3333, 0.3205]
- `FROZEN_META_NO_UPDATES`: [0.3526, 0.3333, 0.3654, 0.3269, 0.3269, 0.3141]
- `COMPUTE_MATCHED_SEARCH_CONTROL`: [0.1923, 0.1667, 0.1795, 0.1923, 0.1603, 0.1923]
- `HUMAN_DESIGNED_META`: [0.1731, 0.1859, 0.2051, 0.2179, 0.1731, 0.1923]

Primary contrasts (verifier):

- **P1**: mean +0.2727, 95% CI [+0.2301, +0.3154], Holm p=0.00000, pass=True
- **P2**: mean +0.1218, 95% CI [+0.0512, +0.1923], Holm p=0.00014, pass=True
- **P3**: mean +0.2424, 95% CI [+0.1855, +0.2993], Holm p=0.00000, pass=True
- **P4**: mean +0.4394, 95% CI [+0.3750, +0.5038], Holm p=0.00000, pass=True
- **P5**: mean +0.0000, 95% CI [-0.0246, +0.0246], Holm p=0.00367, pass=True
- ops ratio FULL/NO_EVOLUTION: 0.7524
- treatment false positives: 0

### Salt B

| Arm | Final process solve | Gen gain | Total ops | FP |
|---|---:|---:|---:|---:|
| FULL_LADDER | 0.9091 | +0.0897 | 98215 | 0 |
| NO_V7 | 0.9242 | +0.0897 | 96977 | 0 |
| NO_V8 | 0.9091 | +0.0897 | 98215 | 0 |
| NO_EVOLUTION | 0.6515 | -0.0449 | 128902 | 0 |
| FROZEN_META_NO_UPDATES | 0.6515 | -0.0064 | 152344 | 0 |
| COMPUTE_MATCHED_SEARCH_CONTROL | 0.4773 | +0.0192 | 160422 | 0 |
| HUMAN_DESIGNED_META | 0.4621 | +0.0000 | 157528 | 0 |

Trajectories (gen1..gen6):

- `FULL_LADDER`: [0.5641, 0.5833, 0.6154, 0.6218, 0.6026, 0.6538]
- `NO_V7`: [0.5641, 0.5833, 0.6218, 0.6282, 0.6154, 0.6538]
- `NO_V8`: [0.5641, 0.5833, 0.6154, 0.6218, 0.6026, 0.6538]
- `NO_EVOLUTION`: [0.3782, 0.359, 0.3205, 0.3526, 0.3269, 0.3333]
- `FROZEN_META_NO_UPDATES`: [0.3782, 0.3397, 0.3269, 0.3333, 0.3141, 0.3718]
- `COMPUTE_MATCHED_SEARCH_CONTROL`: [0.1731, 0.1795, 0.1603, 0.1731, 0.1795, 0.1923]
- `HUMAN_DESIGNED_META`: [0.1859, 0.1859, 0.1667, 0.1795, 0.2051, 0.1859]

Primary contrasts (verifier):

- **P1**: mean +0.2576, 95% CI [+0.2094, +0.3058], Holm p=0.00000, pass=True
- **P2**: mean +0.0897, 95% CI [+0.0278, +0.1517], Holm p=0.00071, pass=True
- **P3**: mean +0.2576, 95% CI [+0.1803, +0.3348], Holm p=0.00000, pass=True
- **P4**: mean +0.4318, 95% CI [+0.3818, +0.4818], Holm p=0.00000, pass=True
- **P5**: mean +0.0152, 95% CI [-0.0073, +0.0376], Holm p=0.00001, pass=True
- ops ratio FULL/NO_EVOLUTION: 0.7619
- treatment false positives: 0


## Interpretation

The confirmatory result separates three claims:

1. **Mechanism acquisition is real and efficient.** FULL_LADDER beats the
   no-evolution control on the empty-library held-out endpoint while spending
   no more total operations. This replicates the SO-2 second-order result at a
   longer horizon.
2. **The family ladder does not compound further.** Dropping V7 does not hurt
   (P5), and V8 is never reached because V7 rarely acquires. The residual
   held-out failures are search-limited, not expressivity-limited: the base
   SINGLE operator solves the development instances of the "missing" families
   when given 357-641 operations, but the frozen slice policy abandons it after
   220.
3. **Five-generation compounding is NOT established.** The process curve rises
   then plateaus or dips; P2 is reported exactly as measured.

## What this rules out

- Trigger timing as the bottleneck (SO-3).
- Primitive-family inventory as the bottleneck (SO-4 P5 / diagnostics).
- Naive adaptive budget reallocation as a fix (SO-5 development boundary:
  0.7273 vs 1.0000 on a probe seed, at higher cost).

## Next experiment (designed, not claimed)

SO-5 should target candidate-search efficiency with a *learned* allocation
policy that (a) never starves a high-yield operator, (b) is selected against a
frozen-slice control at equal compute, and (c) is confirmed on fresh seeds only
after a positive development signal. The development result above is negative
and is preserved.

## Limits

- Constructed, team-authored benchmark; designed schema families.
- No independent external replication (0).
- Not AGI, not Level E, not open-ended RSI.
