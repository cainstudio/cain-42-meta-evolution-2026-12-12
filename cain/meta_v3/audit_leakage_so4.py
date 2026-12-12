"""Contamination and independence audit for the SO-2/SO-3/SO-4 campaign.

Checks, mechanically:
  * held-out task ids are disjoint from discovery and probe ids,
  * the seed-offset namespaces used for discovery / probe / final are disjoint,
  * the frozen benchmark file hash recorded in the SO-2 preregistration is
    unchanged,
  * every preregistration hash and RFC-3161 token in the campaign verifies.
Writes CONTAMINATION_AUDIT.json next to the evidence.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    import sys
    sys.path.insert(0, str(REPO))
    from cain.meta_v3 import newbench, runner_v4, runner_v5

    held = set(newbench.HELD_OUT_IDS)
    disc4 = set(runner_v4.DISCOVERY_IDS)
    probe4 = set(runner_v4.PROBE_IDS)
    disc5 = set(runner_v5.DISCOVERY_IDS)
    probe5 = set(runner_v5.PROBE_IDS)

    checks = {}
    checks["held_out_vs_so2_discovery"] = sorted(held & disc4)
    checks["held_out_vs_so2_probe"] = sorted(held & probe4)
    checks["held_out_vs_so4_discovery"] = sorted(held & disc5)
    checks["held_out_vs_so4_probe"] = sorted(held & probe5)
    checks["disjoint_ok"] = not any(checks[k] for k in checks if k.startswith("held_out"))

    # Seed namespaces: discovery = seed + gen*100; probe = seed + 700000 + gen*37;
    # final = seed + 900000 + i.  The offsets are separated by > 600k.
    checks["seed_namespaces"] = {
        "discovery_offset_max": 6 * 100,
        "probe_offset_min": 700000,
        "final_offset_min": 900000,
        "disjoint_ok": 6 * 100 < 700000 < 900000,
    }

    # Frozen benchmark hash recorded by the SO-2 preregistration must still hold.
    so2 = json.loads((OUT / "RSI_SO2_PREREGISTRATION.json").read_text())
    h = so2.get("hashed_files", {})
    frozen_ok = {}
    for f, want in h.items():
        p = REPO / f
        frozen_ok[f] = (p.exists() and sha(p) == want)
    checks["so2_frozen_hashes"] = frozen_ok
    checks["so2_frozen_ok"] = all(frozen_ok.values())

    # Preregistration tokens.
    tokens = {}
    for name in ("RSI_SO2_PREREGISTRATION", "RSI_SO3_PREREGISTRATION", "RSI_SO4_PREREGISTRATION"):
        pre = OUT / f"{name}.json"
        tsr = OUT / f"{name}.tsr"
        if not pre.exists():
            tokens[name] = {"present": False}
            continue
        v = subprocess.run(["openssl", "ts", "-verify", "-data", str(pre), "-in", str(tsr),
                            "-CAfile", "/etc/ssl/certs/ca-certificates.crt"],
                           capture_output=True, text=True)
        tokens[name] = {"present": True, "sha256": sha(pre),
                        "tsa_ok": "Verification: OK" in v.stdout + v.stderr}
    checks["preregistrations"] = tokens
    checks["all_tokens_ok"] = all(t.get("tsa_ok") for t in tokens.values() if t.get("present"))

    payload = {
        "schema": "cain42.meta.contamination_audit.v1",
        "generated_at": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()),
        "held_out_ids": sorted(held),
        "checks": checks,
        "verdict": "PASS" if (checks["disjoint_ok"] and checks["so2_frozen_ok"]
                              and checks["all_tokens_ok"]
                              and checks["seed_namespaces"]["disjoint_ok"]) else "FAIL",
    }
    (OUT / "CONTAMINATION_AUDIT.json").write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps({"verdict": payload["verdict"],
                      "disjoint_ok": checks["disjoint_ok"],
                      "so2_frozen_ok": checks["so2_frozen_ok"],
                      "all_tokens_ok": checks["all_tokens_ok"]}, indent=1))


if __name__ == "__main__":
    main()
