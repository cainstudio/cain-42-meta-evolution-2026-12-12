"""Build SHA-256 and Merkle manifests for the SO-4 evidence package."""
from __future__ import annotations

import hashlib
import json
import pathlib
import time

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"

FILES = [
    "cain/meta_v3/ext4.py",
    "cain/meta_v3/inventor_v7.py",
    "cain/meta_v3/newbench2.py",
    "cain/meta_v3/runner_v5.py",
    "cain/meta_v3/run_experiment_v5.py",
    "cain/meta_v3/runner_v6.py",
    "cain/meta_v3/run_experiment_v6.py",
    "cain/meta_v3/preregister_so4.py",
    "cain/meta_v3/audit_leakage_so4.py",
    "cain/meta_v3/make_so4_report.py",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_PREREGISTRATION.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_PREREGISTRATION.tsr",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_DEV.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_CONFIRM_A.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_CONFIRM_B.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_INDEPENDENT_VERIFICATION.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_RESULTS.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_REPORT.md",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO3_CONFIRM_A.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO3_CONFIRM_B.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO3_INDEPENDENT_VERIFICATION.json",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO3_REPORT.md",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO5_DEV.json",
    "CAIN_META_EVOLUTION_2026-12-12/CONTAMINATION_AUDIT.json",
    "CAIN_META_EVOLUTION_2026-12-12/CAMPAIGN_AUDIT_AND_DIAGNOSIS.md",
    "CAIN_META_EVOLUTION_2026-12-12/HYPOTHESIS_REGISTRY.json",
    "CAIN_META_EVOLUTION_2026-12-12/EXTERNAL_REPRODUCTION_STATUS.md",
]


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def merkle(hashes):
    if not hashes:
        return hashlib.sha256(b"").hexdigest()
    layer = [bytes.fromhex(h) for h in hashes]
    while len(layer) > 1:
        if len(layer) % 2:
            layer.append(layer[-1])
        layer = [hashlib.sha256(layer[i] + layer[i + 1]).digest()
                 for i in range(0, len(layer), 2)]
    return layer[0].hex()


def main():
    rows, present, missing = [], [], []
    for f in FILES:
        p = REPO / f
        if p.exists():
            h = sha(p)
            rows.append((f, h, p.stat().st_size))
            present.append(h)
        else:
            missing.append(f)
    lines = ["# SHA-256 manifest — CAIN-42 SO-4 campaign",
             f"# generated_at {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}",
             f"# files {len(rows)}  missing {len(missing)}"]
    lines += [f"{h}  {f}" for f, h, _ in rows]
    (OUT / "SHA256SUMS_SO4.txt").write_text("\n".join(lines) + "\n")
    root = merkle(present)
    (OUT / "MERKLE_SO4.json").write_text(json.dumps({
        "schema": "cain42.meta.merkle.v1",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "file_count": len(rows),
        "missing": missing,
        "merkle_root": root,
        "files": [{"path": f, "sha256": h, "bytes": b} for f, h, b in rows],
    }, indent=1) + "\n")
    print("files", len(rows), "missing", len(missing), "merkle", root)


if __name__ == "__main__":
    main()
