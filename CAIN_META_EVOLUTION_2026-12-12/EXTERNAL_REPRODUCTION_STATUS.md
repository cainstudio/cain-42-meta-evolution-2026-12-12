# EXTERNAL REPRODUCTION STATUS — GATE H

Status: **BLOCKED. ZERO UNAFFILIATED REPLICATIONS.**

A published package, an internal verifier, or a self-generated attestation is
**not** an external replication. This campaign does not claim otherwise.

## What exists (internal, reproducible)

| Artifact | Purpose |
|---|---|
| `RSI_SO4_PREREGISTRATION.json` + `.tsr` | Frozen design, Sectigo RFC 3161 |
| `seeds_so4_A.txt`, `seeds_so4_B.txt` | Fresh drand-derived confirmatory seeds |
| `RSI_SO4_CONFIRM_A.json`, `_B.json` | Raw per-(arm, seed) rows, full compute ledger |
| `verify_so4.py` | Standalone verifier, **zero CAIN imports** |
| `CONTAMINATION_AUDIT.json` | Held-out/discovery disjointness and frozen-hash audit |
| `RSI_SO2_CONFIRM_A/B.json` | Prior supported rung, same verifier pattern |

## What is missing (Gate H)

- An unaffiliated researcher or institution.
- An independent machine, independent dependency install.
- An executed run of `verify_so4.py` and `verify_independent.py` on that machine.
- A published result, including any discrepancy or failure.

## Turnkey instructions for an external reviewer

```bash
# 1. Clone the public evidence repo at the pinned commit.
# 2. Do not install CAIN; the verifier is pure stdlib + openssl.
python3 verify_so4.py          # re-derives seeds, hashes, contrasts, Holm
python3 verify_independent.py  # SO-2 supported rung
openssl ts -verify -data RSI_SO4_PREREGISTRATION.json \
  -in RSI_SO4_PREREGISTRATION.tsr -CAfile /etc/ssl/certs/ca-certificates.crt
```

Expected: `integrity PASS`. The scientific verdict may differ from ours; report
it as measured.

## Exact blocker

No external party has been engaged. This is a coordination and trust problem,
not a software problem, and it cannot be solved by the system that produced the
claim. The next actionable step is to send the package to a named, unaffiliated
reviewer and publish their result verbatim, including disagreement.
