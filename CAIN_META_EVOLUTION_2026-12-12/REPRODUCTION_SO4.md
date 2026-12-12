# REPRODUCTION GUIDE — SO-3 / SO-4 / SO-5

Status: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

All commands run from the repository root. No third-party Python packages are
needed for verification; `openssl` is used for RFC-3161 tokens.

## 1. Verify the frozen baseline (SO-2)

```bash
python3 CAIN_META_EVOLUTION_2026-12-12/verify_independent.py
```

Expected: `VERDICT SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED` and
`OVERALL PASS`.

## 2. Verify the third-order boundary (SO-3)

```bash
python3 CAIN_META_EVOLUTION_2026-12-12/verify_so3.py
```

Expected: `VERDICT THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED`. The line
`OVERALL FAIL (6)` means the six *hypotheses* failed; the integrity checks above
it are `PASS`. This is the intended negative result.

## 3. Verify the ladder result (SO-4)

```bash
python3 CAIN_META_EVOLUTION_2026-12-12/verify_so4.py
```

This re-derives the drand seeds, checks every frozen hash and the Sectigo token,
and recomputes P1–P5, the compute gate, Holm correction and the verdict from the
raw rows.

## 4. Re-run the development experiment (never touches confirm seeds)

```bash
python3 -m cain.meta_v3.run_experiment_v5 --set so4_dev --n 6 \
  --out RSI_SO4_DEV --workers 6 --trigger 2
```

## 5. Re-run the confirmatory experiment (only with the frozen seeds)

```bash
python3 -m cain.meta_v3.run_experiment_v5 --set so4_confirmA \
  --seeds CAIN_META_EVOLUTION_2026-12-12/seeds_so4_A.txt \
  --out RSI_SO4_CONFIRM_A --workers 6 --trigger 2
python3 -m cain.meta_v3.run_experiment_v5 --set so4_confirmB \
  --seeds CAIN_META_EVOLUTION_2026-12-12/seeds_so4_B.txt \
  --out RSI_SO4_CONFIRM_B --workers 6 --trigger 2
```

## 6. Rebuild the manifest

```bash
python3 cain/meta_v3/make_so4_manifest.py
sha256sum -c CAIN_META_EVOLUTION_2026-12-12/SHA256SUMS_SO4.txt
```

## Notes

- The confirmatory runner is deterministic given a seed; wall-clock differences
  do not change results.
- `runner_v4.py`, `ops.py`, `policy.py`, `ext3.py`, `inventor_v5.py` and
  `newbench.py` are frozen predecessors and are hashed in the SO-2/SO-3/SO-4
  preregistrations. New modules are additive.
- Development diagrams in `CAMPAIGN_AUDIT_AND_DIAGNOSIS.md` are not
  confirmatory evidence.
