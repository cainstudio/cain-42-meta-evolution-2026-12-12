"""Freeze the RSI-SO-2 / RSI-SO-3 preregistration before confirmatory seeds."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import time
import urllib.request

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"
PRE = OUT / "RSI_SO2_PREREGISTRATION.json"
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"

HASHED = [
    "cain/meta_v3/__init__.py", "cain/meta_v3/baseline.py", "cain/meta_v3/ops.py",
    "cain/meta_v3/policy.py", "cain/meta_v3/runner.py", "cain/meta_v3/newbench.py",
    "cain/meta_v3/ext3.py", "cain/meta_v3/inventor_v5.py",
    "cain/meta_v3/run_experiment.py",
    "CAIN42_RSI_2026-12-12/CAIN_NEW_PRIMITIVE_REGISTRY.json",
    "CAIN_META_EVOLUTION_BASELINE/baseline.json",
]


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def seeds_from(r, n, lo, tag):
    b = bytes.fromhex(r)
    out, i = [], 0
    while len(out) < n:
        s = int.from_bytes(hashlib.sha256(tag.encode() + b + i.to_bytes(4, "big")).digest()[:4],
                           "big") % 90000 + lo
        if s not in out:
            out.append(s)
        i += 1
    return out


def timestamp(path):
    q, t = path.with_suffix(".tsq"), path.with_suffix(".tsr")
    subprocess.run(["openssl", "ts", "-query", "-data", str(path), "-sha256", "-cert",
                    "-out", str(q)], check=True)
    for tsa in ("https://timestamp.sectigo.com", "https://timestamp.digicert.com"):
        subprocess.run(["curl", "-sS", "--max-time", "40", "-H",
                        "Content-Type: application/timestamp-query", "--data-binary",
                        f"@{q}", tsa, "-o", str(t)], check=False)
        v = subprocess.run(["openssl", "ts", "-verify", "-data", str(path), "-in", str(t),
                            "-CAfile", "/etc/ssl/certs/ca-certificates.crt"],
                           capture_output=True, text=True)
        if "Verification: OK" in v.stdout + v.stderr:
            return tsa
    return "FAILED"


def main():
    dev = json.loads((OUT / "RSI_SO2_DEV3.json").read_text())["summary"]
    d1 = json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest", timeout=20).read())
    time.sleep(31)
    d2 = json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest", timeout=20).read())
    assert d2["round"] > d1["round"]
    pre = {
        "schema": "cain42.meta.rsi_so2.preregistration.v1",
        "status_line": STATUS,
        "study": "RSI-SO-2: does CAIN's meta-discovery mechanism improve across generations and transfer to held-out task families?",
        "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "designer_disclosure": (
            "The V3 operators, V5/V6 primitive families and the recurring-failure trigger were designed by Claude "
            "from development seeds only. The confirmatory seeds below did not exist before this freeze. No CAIN "
            "component rewrote its own verification criteria. This is an isolated research campaign; historical HDA-1 and V2 evidence is untouched."),
        "development_disclosure": {
            "dev_seeds": "cain42-meta-dev / 560000-649999 (6 seeds)",
            "summary": dev,
            "selected_candidate": "FULL_RECURSIVE_META_V3 with recurring-failure V5 (WINDOW_SPAN, LATCH) and V6 (WINDOW_KTH) acquisition",
            "selection_rule": "highest final_process_solve with zero false positives on development seeds; V5_ALWAYS retained as an oracle-acquisition control",
        },
        "definition": {
            "first_order": "the system solves a task better with a procedure it invented",
            "second_order_here": "the system adds a new primitive-invention mechanism (V5/V6 operator family) after diagnosing recurring failures, inherits it, and the improved mechanism raises empty-library process capability on fresh tasks",
            "not_claimed": "third-order improvement of the mechanism that chooses improvement mechanisms; AGI; Level E",
        },
        "arms": list(dev.keys()),
        "generations": 6,
        "budget_ops_per_task": 1200,
        "primary": [
            {"id": "P1", "treatment": "FULL_RECURSIVE_META_V3", "control": "NO_V5_EVOLUTION",
             "metric": "final_process_solve", "sesoi": 0.05,
             "hypothesis": "The evolved mechanism (V5/V6 acquisition) beats the same policy without mechanism evolution."},
            {"id": "P2", "treatment": "FULL_RECURSIVE_META_V3", "control": "FROZEN_META_NO_UPDATES",
             "metric": "final_process_solve", "sesoi": 0.05,
             "hypothesis": "Recursive mechanism evolution beats a frozen meta-policy."},
            {"id": "P3", "treatment": "FULL_RECURSIVE_META_V3", "control": "COMPUTE_MATCHED_SEARCH_CONTROL",
             "metric": "final_process_solve", "sesoi": 0.10,
             "hypothesis": "The evolved mechanism beats compute-matched nonrecursive search."},
            {"id": "P4", "treatment": "FULL_RECURSIVE_META_V3", "control": "HUMAN_DESIGNED_META",
             "metric": "final_process_solve", "sesoi": 0.10,
             "hypothesis": "The evolved mechanism beats the human-designed meta procedure."},
            {"id": "P5", "treatment": "FULL_RECURSIVE_META_V3", "control": "SELF_GEN1",
             "metric": "process_gain_last_minus_first", "sesoi": 0.10,
             "hypothesis": "Within-run process capability rises across generations (gen6 minus gen1)."},
        ],
        "secondary": [
            {"id": "S1", "treatment": "FULL_RECURSIVE_META_V3", "control": "FIRST_ORDER_STATIC_V3"},
            {"id": "S2", "treatment": "FULL_RECURSIVE_META_V3", "control": "NO_INHERITANCE"},
            {"id": "S3", "treatment": "FULL_RECURSIVE_META_V3", "control": "NO_FAILURE_MEMORY"},
            {"id": "S4", "treatment": "FULL_RECURSIVE_META_V3", "control": "NO_META_DIAGNOSIS"},
            {"id": "S5", "treatment": "FULL_RECURSIVE_META_V3", "control": "RANDOM_META_UPDATES"},
            {"id": "S6", "treatment": "FULL_RECURSIVE_META_V3", "control": "V5_ALWAYS",
             "kind": "non_inferiority", "margin": 0.05,
             "hypothesis": "Autonomous acquisition is not worse than being given V5 from generation 1."},
        ],
        "decision_rule": {
            "primary": ("P1-P4 must each show mean paired difference >= SESOI, two-sided 95% t lower bound > 0, "
                        "full-ledger total_ops ratio treatment/control <= 1.5 (P3/P4 <= 2.0), and zero treatment false positives, "
                        "on BOTH independent seed sets. Holm correction across P1-P5 at family alpha 0.05."),
            "p5": "P5 is a paired within-seed gen6-gen1 process gain; mean >= 0.10 and CI low > 0 on both salts.",
            "secondary": "Holm correction across S1-S6 at alpha 0.05; reported, not gating.",
            "pass_verdict": "SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED",
            "fail_verdict": "SECOND_ORDER_MECHANISM_EVOLUTION_NOT_SUPPORTED",
        },
        "rsi_so3": {
            "status": "PREREGISTERED_NOT_EXECUTED",
            "hypothesis": "A meta-level policy that selects the failure-recurrence trigger for V5/V6 improves process gain per compute over any fixed trigger.",
            "reason_not_run": "Resource and time isolation: SO-2 confirmatory execution and independent verification take priority. No SO-3 claim will be made.",
            "claim_if_unrun": "NONE",
        },
        "salts": {
            "A": {"drand_round": d1["round"], "randomness": d1["randomness"],
                  "seeds": seeds_from(d1["randomness"], 20, 800000, "so2")},
            "B": {"drand_round": d2["round"], "randomness": d2["randomness"],
                  "seeds": seeds_from(d2["randomness"], 20, 850000, "so2")},
        },
        "seed_derivation": "SHA256('so2' || drand_randomness || uint32_be(i))[:4] mod 90000 + offset (A:800000 B:850000)",
        "stopping_rule": "every (arm, seed) runs exactly once; fixed n=20 per salt; no optional stopping; no exclusions",
        "exclusion_rule": "none; errors are reported and counted",
        "hashed_files": {f: sha(REPO / f) for f in HASHED},
    }
    OUT.mkdir(exist_ok=True)
    PRE.write_text(json.dumps(pre, indent=1) + "\n")
    tsa = timestamp(PRE)
    (OUT / "RSI_SO2_PREREGISTRATION.tsa.txt").write_text(tsa + "\n")
    md = f"""# RSI-SO-2 PREREGISTRATION

Status: **{STATUS}**

Frozen: {pre['frozen_at']}  
Drand rounds: A={d1['round']} B={d2['round']}  
Timestamp: {tsa}  
SHA-256: `{sha(PRE)}`

## Primary hypothesis

CAIN's meta-discovery mechanism improves across generations by acquiring new
primitive-invention operators after diagnosing recurring failures, and the
improved mechanism transfers to a held-out 5-family benchmark.

## Primary endpoints (20 fresh seeds per salt; 6 generations; 1200 ops/task)

| ID | Treatment vs control | SESOI |
|---|---|---|
| P1 | FULL vs NO_V5_EVOLUTION | +0.05 |
| P2 | FULL vs FROZEN_META_NO_UPDATES | +0.05 |
| P3 | FULL vs COMPUTE_MATCHED_SEARCH_CONTROL | +0.10 |
| P4 | FULL vs HUMAN_DESIGNED_META | +0.10 |
| P5 | FULL gen6 − gen1 process gain | +0.10 |

Both salts must pass; Holm correction across P1–P5; full-ledger compute ratio
gates; zero false positives. A high final score alone is not sufficient.

## What is *not* claimed

- Third-order improvement (RSI-SO-3 is preregistered but **not executed**).
- AGI, Level E, or independent external replication.
- That the meta-policy improves indefinitely; only the measured generations.

## Integrity

All hashed files must match at run time. The confirmatory runner refuses altered
code. Raw rows and seeds are published with the results.
"""
    (OUT / "RSI_SO2_PREREGISTRATION.md").write_text(md)
    print("frozen", sha(PRE), "tsa", tsa, "rounds", d1["round"], d2["round"])


if __name__ == "__main__":
    main()
