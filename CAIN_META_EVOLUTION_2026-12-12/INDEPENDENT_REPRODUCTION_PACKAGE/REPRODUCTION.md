# REPRODUCTION

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## Fast verification (no CAIN imports)

```
python3 CAIN_META_EVOLUTION_2026-12-12/verify_independent.py
```

This verifies the RFC-3161 timestamp, every frozen hash, both drand seed
derivations, every (arm, seed) row, all primary/secondary statistics, Holm
correction and the preregistered verdict.

## Baseline

```
python3 -m cain.meta_v3.baseline
python3 -I cain/hda/verify_hda1_offline.py artifacts/hda
```

## Development (never touches confirmatory seeds)

```
python3 -m cain.meta_v3.run_experiment --set dev --n 6 --out RSI_SO2_DEV3 --workers 8
```

## Confirmatory (requires the frozen preregistration and seeds)

```
python3 -m cain.meta_v3.run_experiment --set so2_confirmA \
  --seeds CAIN_META_EVOLUTION_2026-12-12/seeds_so2_A.txt \
  --out RSI_SO2_CONFIRM_A --workers 16
python3 -m cain.meta_v3.run_experiment --set so2_confirmB \
  --seeds CAIN_META_EVOLUTION_2026-12-12/seeds_so2_B.txt \
  --out RSI_SO2_CONFIRM_B --workers 16
```

## Evidence commits

- baseline/evidence commit: see `BASELINE_COMMIT.txt` and git history
- preregistration SHA-256: `1710fdda7fe1c3dfc5e0d20471bf7acfc9dbc3d2aa6b89d9a4868cdbc252fc32`
- verifier verdict: **SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED**

## Limits

No external replication. Constructed benchmark. Five executed generations
(preregistration text said six; D1). RSI remains EXPERIMENTAL.
