"""Freeze RSI-SO-4: does a longer failure-directed mechanism ladder compound?

Development evidence is loaded from RSI_SO4_DEV.json.  Confirmation seeds are
drawn from two fresh drand rounds *after* this file is frozen, so no confirmatory
seed can influence the design.  Historical SO-2/SO-3 files are untouched.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import time
import urllib.request

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"
PRE = OUT / "RSI_SO4_PREREGISTRATION.json"
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
HASHED = [
    "cain/meta_v3/runner_v5.py", "cain/meta_v3/run_experiment_v5.py",
    "cain/meta_v3/runner_v4.py", "cain/meta_v3/ops.py", "cain/meta_v3/policy.py",
    "cain/meta_v3/ext3.py", "cain/meta_v3/ext4.py",
    "cain/meta_v3/inventor_v5.py", "cain/meta_v3/inventor_v7.py",
    "cain/meta_v3/newbench.py", "cain/meta_v3/newbench2.py",
    "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4_DEV.json",
]


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def seeds_from(r, n, lo, tag):
    b = bytes.fromhex(r)
    out, i = [], 0
    while len(out) < n:
        s = int.from_bytes(hashlib.sha256(tag.encode() + b + i.to_bytes(4, "big")).digest()[:4], "big") % 90000 + lo
        if s not in out:
            out.append(s)
        i += 1
    return out


def main():
    dev = json.loads((OUT / "RSI_SO4_DEV.json").read_text())["summary"]
    d1 = json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest", timeout=30).read())
    time.sleep(31)
    d2 = json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest", timeout=30).read())
    pre = {
        "schema": "cain42.meta.rsi_so4.preregistration.v1",
        "status_line": STATUS,
        "study": "RSI-SO-4: does a longer failure-directed mechanism ladder compound, and is the acquisition itself the active ingredient?",
        "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "designer_disclosure": "Ladder order and V7/V8 schemas designed by the agent from development evidence only. Confirmatory seeds drawn after this freeze. No code or verifier changes after this point.",
        "development_disclosure": {
            "summary": dev, "dev_seeds": 6,
            "note": "FULL_LADDER and NO_V7 both beat the no-evolution control; V7 did not add value on development. Confirmatory test is run to establish whether the acquisition effect replicates and whether the ladder extension is unnecessary.",
        },
        "arms": ["FULL_LADDER", "NO_V7", "NO_V8", "NO_EVOLUTION",
                 "FROZEN_META_NO_UPDATES", "COMPUTE_MATCHED_SEARCH_CONTROL",
                 "HUMAN_DESIGNED_META"],
        "generations": 6,
        "budget_per_task": 1200,
        "v5_trigger": 2,
        "primary": [
            {"id": "P1", "treatment": "FULL_LADDER", "control": "NO_EVOLUTION",
             "metric": "final_process_solve", "sesoi": 0.10},
            {"id": "P2", "treatment": "FULL_LADDER", "metric": "gen6_minus_gen1",
             "sesoi": 0.05, "kind": "within_arm"},
            {"id": "P3", "treatment": "FULL_LADDER", "control": "FROZEN_META_NO_UPDATES",
             "metric": "final_process_solve", "sesoi": 0.10},
            {"id": "P4", "treatment": "FULL_LADDER", "control": "COMPUTE_MATCHED_SEARCH_CONTROL",
             "metric": "final_process_solve", "sesoi": 0.10},
            {"id": "P5", "treatment": "NO_V7", "control": "FULL_LADDER",
             "metric": "final_process_solve", "kind": "non_inferiority",
             "margin": 0.03, "hypothesis": "The V7 family is not required: dropping it does not reduce the endpoint by more than the 0.03 margin."},
        ],
        "compute_gate": "FULL_LADDER total_ops / NO_EVOLUTION total_ops <= 1.00 (acquisition must be at least as efficient).",
        "decision_rule": "P1-P4 require mean >= SESOI, one-sided 95% CI low > 0, zero treatment false positives, and the compute gate. P5 requires the one-sided 95% CI low of (NO_V7 - FULL_LADDER) > -0.03. Holm across P1-P5 at alpha 0.05. All gates must pass on BOTH salts.",
        "pass_verdict": "MECHANISM_ACQUISITION_SUPPORTED_LADDER_EXTENSION_NOT_REQUIRED",
        "fail_verdict": "MECHANISM_ACQUISITION_NOT_REPLICATED",
        "salts": {
            "A": {"drand_round": d1["round"], "randomness": d1["randomness"],
                  "seeds": seeds_from(d1["randomness"], 12, 1100000, "so4")},
            "B": {"drand_round": d2["round"], "randomness": d2["randomness"],
                  "seeds": seeds_from(d2["randomness"], 12, 1150000, "so4")},
        },
        "seed_derivation": "SHA256('so4'||randomness||uint32_be(i))[:4] mod 90000 + offset (A:1100000 B:1150000)",
        "stopping_rule": "every (arm, seed) once; n=12 per salt; no optional stopping",
        "hashed_files": {f: sha(REPO / f) for f in HASHED},
    }
    PRE.write_text(json.dumps(pre, indent=1) + "\n")
    (OUT / "seeds_so4_A.txt").write_text("\n".join(map(str, pre["salts"]["A"]["seeds"])) + "\n")
    (OUT / "seeds_so4_B.txt").write_text("\n".join(map(str, pre["salts"]["B"]["seeds"])) + "\n")

    q = PRE.with_suffix(".tsq")
    t = PRE.with_suffix(".tsr")
    subprocess.run(["openssl", "ts", "-query", "-data", str(PRE), "-sha256", "-cert", "-out", str(q)], check=True)
    tsa = "FAILED"
    for s in ("https://timestamp.sectigo.com", "https://timestamp.digicert.com"):
        subprocess.run(["curl", "-sS", "--max-time", "40", "-H", "Content-Type: application/timestamp-query",
                        "--data-binary", f"@{q}", s, "-o", str(t)], check=False)
        v = subprocess.run(["openssl", "ts", "-verify", "-data", str(PRE), "-in", str(t),
                            "-CAfile", "/etc/ssl/certs/ca-certificates.crt"], capture_output=True, text=True)
        if "Verification: OK" in v.stdout + v.stderr:
            tsa = s
            break
    (OUT / "RSI_SO4_PREREGISTRATION.tsa.txt").write_text(tsa + "\n")
    (OUT / "RSI_SO4_PREREGISTRATION.md").write_text(f"""# RSI-SO-4 PREREGISTRATION

Status: **{STATUS}**

Frozen: {pre['frozen_at']} · rounds A={d1['round']} B={d2['round']} · TSA: {tsa}
SHA-256: `{sha(PRE)}`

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

{json.dumps(dev, indent=1)}
""")
    print("frozen", pre["frozen_at"], "sha", sha(PRE), "tsa", tsa)
    print("A", pre["salts"]["A"]["seeds"])
    print("B", pre["salts"]["B"]["seeds"])


if __name__ == "__main__":
    main()
