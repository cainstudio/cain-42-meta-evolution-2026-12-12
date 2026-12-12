"""Finalize mission docs, compute accounting, reproduction package, hashes."""
from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import statistics as st
import time

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def ops(rows, arm):
    rs = [r for r in rows if r["arm"] == arm and "error" not in r]
    return round(st.fmean(r.get("total_ops", 0) for r in rs), 1)


def main():
    A = json.loads((OUT / "RSI_SO2_CONFIRM_A.json").read_text())
    B = json.loads((OUT / "RSI_SO2_CONFIRM_B.json").read_text())
    pre = json.loads((OUT / "RSI_SO2_PREREGISTRATION.json").read_text())
    V = json.loads((OUT / "RSI_SO2_INDEPENDENT_VERIFICATION.json").read_text())

    acc = {"schema": "cain42.meta.compute.v1",
           "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "definition": "total_ops = discovery + process probes + final held-out + V5/V6 synthesis; every candidate evaluation, novelty battery and test example charged",
           "salts": {}}
    for salt, d in (("A", A), ("B", B)):
        acc["salts"][salt] = {a: {"total_ops": ops(d["rows"], a),
                                  "final_ops": round(st.fmean(r["final_process_ops"] for r in d["rows"]
                                                              if r["arm"] == a and "error" not in r), 1)}
                              for a in d["summary"]}
        f = acc["salts"][salt]["FULL_RECURSIVE_META_V3"]["total_ops"]
        for a in d["summary"]:
            acc["salts"][salt][a]["ratio_vs_FULL"] = round(acc["salts"][salt][a]["total_ops"] / max(1, f), 3)
    (OUT / "COMPUTE_ACCOUNTING.json").write_text(json.dumps(acc, indent=1) + "\n")

    so3 = pre["rsi_so3"]
    (OUT / "RSI_SO3_PREREGISTRATION.md").write_text(f"""# RSI-SO-3 PREREGISTRATION (NOT EXECUTED)

Status: **{STATUS}**

## Hypothesis

A meta-level policy that selects the failure-recurrence trigger for V5/V6
(trigger 1 vs 2 vs 3) improves process gain per compute over any fixed trigger.

## Status

**{so3['status']}**

Reason: {so3['reason_not_run']}

Claim: **{so3['claim_if_unrun']}**

No SO-3 result is reported. This file exists so the negative/blocked state is
visible and cannot be mistaken for a positive third-order result.
""")

    (OUT / "REPRODUCTION.md").write_text(f"""# REPRODUCTION

Status: **{STATUS}**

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
python3 -m cain.meta_v3.run_experiment --set so2_confirmA \\
  --seeds CAIN_META_EVOLUTION_2026-12-12/seeds_so2_A.txt \\
  --out RSI_SO2_CONFIRM_A --workers 16
python3 -m cain.meta_v3.run_experiment --set so2_confirmB \\
  --seeds CAIN_META_EVOLUTION_2026-12-12/seeds_so2_B.txt \\
  --out RSI_SO2_CONFIRM_B --workers 16
```

## Evidence commits

- baseline/evidence commit: see `BASELINE_COMMIT.txt` and git history
- preregistration SHA-256: `{sha(OUT/'RSI_SO2_PREREGISTRATION.json')}`
- verifier verdict: **{V['verdict']}**

## Limits

No external replication. Constructed benchmark. Five executed generations
(preregistration text said six; D1). RSI remains EXPERIMENTAL.
""")

    audit = {"schema": "cain42.meta.publication_audit.v1",
             "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "status_line": STATUS,
             "verified_artifacts": ["RSI_SO2_PREREGISTRATION.json",
                                    "RSI_SO2_CONFIRM_A.json", "RSI_SO2_CONFIRM_B.json",
                                    "RSI_SO2_INDEPENDENT_VERIFICATION.json",
                                    "CAIN_META_EVOLUTION_BASELINE/baseline.json"],
             "claims_allowed": ["second-order mechanism evolution in the measured scope",
                                "autonomous V5/V6 primitive-family invention",
                                "held-out 5-family transfer in this benchmark"],
             "claims_forbidden": ["AGI", "Level E", "third-order RSI", "external replication",
                                  "unbounded compounding", "broad intelligence"],
             "external_surfaces": [
                 "https://github.com/cainstudio/cain-42-meta-evolution-2026-12-12",
                 "https://huggingface.co/datasets/vicentenoriega/cain42-meta-evolution-2026-12-12",
                 "https://huggingface.co/spaces/vicentenoriega/cain42-meta-evolution",
                 "https://cainstudio.online/public-disclosure-2026-12-12-meta.html",
                 "https://mcpgate.online/public-disclosure-2026-12-12-meta.html",
                 "https://clawx.click/public-disclosure-2026-12-12-meta.html"],
             "note": "Populated by the publication step after live URL checks."}
    (OUT / "PUBLICATION_AUDIT.json").write_text(json.dumps(audit, indent=1) + "\n")

    # reproduction package
    rep = OUT / "INDEPENDENT_REPRODUCTION_PACKAGE"
    rep.mkdir(exist_ok=True)
    shutil.copy2(OUT / "verify_independent.py", rep / "verify_independent.py")
    shutil.copy2(OUT / "REPRODUCTION.md", rep / "REPRODUCTION.md")
    shutil.copy2(OUT / "RSI_SO2_PREREGISTRATION.json", rep / "RSI_SO2_PREREGISTRATION.json")
    shutil.copy2(OUT / "RSI_SO2_CONFIRM_A.json", rep / "RSI_SO2_CONFIRM_A.json")
    shutil.copy2(OUT / "RSI_SO2_CONFIRM_B.json", rep / "RSI_SO2_CONFIRM_B.json")

    files = sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in
                   ("SHA256SUMS.txt", "MERKLE.json"))
    (OUT / "SHA256SUMS.txt").write_text(
        "\n".join(f"{sha(p)}  {p.relative_to(OUT)}" for p in files) + "\n")
    leaves = [hashlib.sha256((sha(p) + p.name).encode()).hexdigest() for p in files]
    while len(leaves) > 1:
        if len(leaves) % 2:
            leaves.append(leaves[-1])
        leaves = [hashlib.sha256((leaves[i] + leaves[i + 1]).encode()).hexdigest()
                  for i in range(0, len(leaves), 2)]
    (OUT / "MERKLE.json").write_text(json.dumps({
        "schema": "cain42.meta.merkle.v1", "leaf_count": len(files),
        "root": leaves[0] if leaves else None,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }, indent=1) + "\n")
    print("finalized", len(files), "files", V["verdict"])


if __name__ == "__main__":
    main()
