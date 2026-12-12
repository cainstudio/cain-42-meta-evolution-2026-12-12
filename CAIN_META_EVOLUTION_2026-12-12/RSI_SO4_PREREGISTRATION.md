# RSI-SO-4 PREREGISTRATION

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Frozen: 2026-12-12T05:27:37Z · rounds A=6720740 B=6720741 · TSA: https://timestamp.sectigo.com
SHA-256: `7d09e7cb647266e586fe33447e422241203f23b4979f700bc84b7c527aea3685`

## Question

Does a longer failure-directed mechanism ladder compound across generations,
and is the *acquisition* of mechanisms the active ingredient rather than the
number of families in the ladder?

SO-3 showed that *when* to acquire is not the bottleneck (adaptive timing lost
and cost 3.6x). SO-4 asks whether *how many* families can be acquired in
sequence is the bottleneck.

## Endpoints (both salts, 12 fresh drand seeds each, 6 generations)

- P1 FULL_LADDER vs NO_EVOLUTION final process solve, SESOI +0.10.
- P2 FULL_LADDER gen6 minus gen1, SESOI +0.05.
- P3 FULL_LADDER vs FROZEN_META_NO_UPDATES, +0.10.
- P4 FULL_LADDER vs COMPUTE_MATCHED_SEARCH_CONTROL, +0.10.
- P5 NO_V7 vs FULL_LADDER non-inferiority, margin -0.03.

Compute gate: FULL_LADDER total_ops / NO_EVOLUTION total_ops <= 1.00.
Holm across P1-P5. Zero treatment false positives.

## Development evidence (6 seeds, not confirmation)

{
 "FULL_LADDER": {
  "n": 6,
  "final_process_solve": 0.9091,
  "trajectory_mean": [
   0.5256,
   0.6154,
   0.5769,
   0.6026,
   0.6026,
   0.6282
  ],
  "gen_gain": 0.1026,
  "monotone_steps": 4,
  "acquisition_gens": [
   1,
   2,
   3
  ],
  "mean_acquisitions": 2.167,
  "total_ops": 98243.0,
  "false_positives": 0
 },
 "NO_V7": {
  "n": 6,
  "final_process_solve": 0.9242,
  "trajectory_mean": [
   0.5256,
   0.6154,
   0.5769,
   0.6154,
   0.6154,
   0.641
  ],
  "gen_gain": 0.1154,
  "monotone_steps": 4,
  "acquisition_gens": [
   1,
   2,
   3,
   4
  ],
  "mean_acquisitions": 2.333,
  "total_ops": 97390.3,
  "false_positives": 0
 },
 "NO_V8": {
  "n": 6,
  "final_process_solve": 0.9091,
  "trajectory_mean": [
   0.5256,
   0.6154,
   0.5769,
   0.6026,
   0.6026,
   0.6282
  ],
  "gen_gain": 0.1026,
  "monotone_steps": 4,
  "acquisition_gens": [
   1,
   2,
   3
  ],
  "mean_acquisitions": 2.167,
  "total_ops": 98243.0,
  "false_positives": 0
 },
 "NO_EVOLUTION": {
  "n": 6,
  "final_process_solve": 0.6212,
  "trajectory_mean": [
   0.3077,
   0.359,
   0.2949,
   0.3718,
   0.3205,
   0.2949
  ],
  "gen_gain": -0.0128,
  "monotone_steps": 2,
  "acquisition_gens": [],
  "mean_acquisitions": 0.0,
  "total_ops": 131400.0,
  "false_positives": 0
 },
 "FROZEN_META_NO_UPDATES": {
  "n": 6,
  "final_process_solve": 0.6667,
  "trajectory_mean": [
   0.3846,
   0.359,
   0.2949,
   0.3077,
   0.359,
   0.2821
  ],
  "gen_gain": -0.1026,
  "monotone_steps": 2,
  "acquisition_gens": [],
  "mean_acquisitions": 0.0,
  "total_ops": 152560.0,
  "false_positives": 0
 },
 "COMPUTE_MATCHED_SEARCH_CONTROL": {
  "n": 6,
  "final_process_solve": 0.4545,
  "trajectory_mean": [
   0.1538,
   0.1795,
   0.1923,
   0.1923,
   0.1795,
   0.1795
  ],
  "gen_gain": 0.0256,
  "monotone_steps": 4,
  "acquisition_gens": [],
  "mean_acquisitions": 0.0,
  "total_ops": 161486.8,
  "false_positives": 0
 },
 "HUMAN_DESIGNED_META": {
  "n": 6,
  "final_process_solve": 0.4394,
  "trajectory_mean": [
   0.1795,
   0.1923,
   0.1795,
   0.2051,
   0.1667,
   0.1538
  ],
  "gen_gain": -0.0256,
  "monotone_steps": 2,
  "acquisition_gens": [],
  "mean_acquisitions": 0.0,
  "total_ops": 157448.7,
  "false_positives": 0
 }
}
