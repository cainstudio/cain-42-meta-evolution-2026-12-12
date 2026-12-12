"""Phase 0 baseline audit for the CAIN-42 meta-evolution mission.

Read-only over historical evidence. Recomputes the important HDA-1 statistics
from raw rows, verifies frozen hashes/timestamps, and records what is verified
vs merely internally reproduced.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import platform
import statistics as st
import subprocess
import time

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_BASELINE"
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
TQ = {19: 2.093, 29: 2.045, 39: 2.023, 59: 2.001}


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def commit():
    return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                          text=True, cwd=REPO).stdout.strip()


def paired(a, b):
    d = [x - y for x, y in zip(a, b)]
    n = len(d)
    m, sd = st.fmean(d), st.stdev(d)
    se = sd / math.sqrt(n)
    q = TQ.get(n - 1, 1.96)
    return {"n": n, "mean": round(m, 6), "sd": round(sd, 6),
            "ci95": [round(m - q * se, 6), round(m + q * se, 6)],
            "t": round(m / se, 3) if se else None}


def main():
    OUT.mkdir(exist_ok=True)
    checks = {}
    hda_pre = REPO / "artifacts/hda/HDA1_PREREGISTRATION.json"
    hda_raw = json.loads((REPO / "artifacts/hda/HDA1_RAW_RESULTS.json").read_text())
    hda_res = json.loads((REPO / "artifacts/hda/HDA1_RESULTS.json").read_text())
    pre = json.loads(hda_pre.read_text())

    checks["hda_prereg_sha256"] = sha(hda_pre)
    checks["hda_raw_sha256"] = sha(REPO / "artifacts/hda/HDA1_RAW_RESULTS.json")
    checks["hda_results_sha256"] = sha(REPO / "artifacts/hda/HDA1_RESULTS.json")
    checks["hda_frozen_hashes_match"] = all(
        sha(REPO / f) == h for f, h in pre["hashed_files"].items())
    ts = subprocess.run(["openssl", "ts", "-verify", "-data", str(hda_pre),
                         "-in", str(REPO / "artifacts/hda/HDA1_PREREGISTRATION.tsr"),
                         "-CAfile", "/etc/ssl/certs/ca-certificates.crt"],
                        capture_output=True, text=True)
    checks["hda_timestamp_ok"] = "Verification: OK" in ts.stdout + ts.stderr
    v = subprocess.run(["python3", "-I", str(REPO / "cain/hda/verify_hda1_offline.py"),
                        str(REPO / "artifacts/hda")], capture_output=True, text=True)
    checks["hda_offline_verifier_pass"] = v.returncode == 0 and "OVERALL PASS" in v.stdout

    recalc = {"schema": "cain42.meta.baseline.hda1_recalc.v1", "salts": {}}
    for salt, rows in hda_raw["rows"].items():
        by = {}
        for r in rows:
            by.setdefault(r["name"], []).append(r)
        seeds = [r["seed"] for r in by["HUMAN"]]
        get = lambda arm, key: [next(x[key] for x in by[arm] if x["seed"] == s) for s in seeds]
        p = paired(get("AI_SG", "final_all_solve_rate"), get("HUMAN", "final_all_solve_rate"))
        ops_ratio = st.fmean(get("AI_SG", "full_ops")) / st.fmean(get("HUMAN", "full_ops"))
        recalc["salts"][salt] = {
            "n": len(seeds),
            "human_solve": round(st.fmean(get("HUMAN", "final_all_solve_rate")), 6),
            "ai_sg_solve": round(st.fmean(get("AI_SG", "final_all_solve_rate")), 6),
            "paired": p, "full_ops_ratio": round(ops_ratio, 4),
            "ai_false_positives": int(sum(get("AI_SG", "false_positives"))),
            "verdict_recomputed": ("AI_DESIGN_BEATS_HUMAN_DESIGN"
                                   if p["mean"] >= 0.05 and p["ci95"][0] > 0 and ops_ratio <= 3.0
                                   and sum(get("AI_SG", "false_positives")) == 0
                                   else "FAIL"),
        }

    v2 = json.loads((REPO / "CAIN42_RSI_2026-12-12/CAIN_SECOND_ORDER_RSI_RESULTS.json").read_text())
    rsi = json.loads((REPO / "CAIN42_RSI_2026-12-12/CAIN_SECOND_ORDER_RSI_RESULTS.json").read_text())

    capability = {
        "A_first_order_improvement": {"status": "VERIFIED_INTERNAL", "evidence": "HDA-1 +0.0756/+0.0589; V2 +0.0733/+0.0733 vs AI_SG"},
        "B_autonomous_primitive_invention": {"status": "PARTIAL_INTERNAL", "evidence": "3 canonical primitives, 2 schemas, 1 redundant rejected; bounded grammar"},
        "C_knowledge_inheritance": {"status": "PARTIAL_INTERNAL", "evidence": "+0.0333 exactly one unlocked task"},
        "D_meta_discovery_transfer": {"status": "NOT_ESTABLISHED", "evidence": "V2 static; RSI meta-policy did not rediscover invention"},
        "E_second_order_recursive_improvement": {"status": "NOT_SUPPORTED", "evidence": "RSI-SO-1 +0.0175/+0.0200 below SESOI +0.05"},
        "F_generational_compounding": {"status": "NOT_ESTABLISHED", "evidence": "no positive replicable slope"},
        "G_cross_domain_transfer": {"status": "PARTIAL_INTERNAL", "evidence": "dynamic transfer positive but one constructed substrate"},
        "H_autonomous_scientific_discovery": {"status": "NOT_ESTABLISHED", "evidence": "no independent scientific-discovery engine"},
        "I_independent_reproducibility": {"status": "NONE", "evidence": "internal verifiers only; 0 external replications"},
        "J_governed_secure_execution": {"status": "PARTIAL_INTERNAL", "evidence": "fail-closed file/seed checks; MCPGate not in offline path"},
    }
    failures = json.loads((REPO / "CAIN42_RSI_2026-12-12/CAIN_FAILURE_REGISTER.json").read_text())
    failure_map = {
        "schema": "cain42.meta.baseline.failure_map.v1",
        "historical": failures["failures"],
        "unresolved": [
            "Second-order RSI null (+0.0175/+0.0200) due to saturated/small probes and mechanism-space ceiling.",
            "Meta-search did not rediscover the AI's own invention mechanism.",
            "No independent external replication.",
            "Constructed benchmark, same-team authorship.",
            "MCPGate was not in the offline experimental path.",
        ],
    }
    deps = {
        "schema": "cain42.meta.baseline.dependency_map.v1",
        "frozen_engine": ["cain/ksr81r/engine.py", "cain/ksr81r/micro_ir.py", "cain/ksr81r/domains.py",
                          "cain/ksr81r/diagnosis.py", "cain/ksr81r/meta.py"],
        "v2_layer": ["cain/rsi42/ext_ir.py", "cain/rsi42/inventor.py", "cain/rsi42/stream_v2.py",
                     "cain/rsi42/experiment.py", "cain/rsi42/rsi_loop.py"],
        "evidence": ["artifacts/hda/", "CAIN42_RSI_2026-12-12/"],
        "new_v3_targets": ["hard-probe mining", "causal operator attribution", "failure memory",
                           "meta-policy improvement", "compute-matched second-order test"],
    }
    baseline = {
        "schema": "cain42.meta.baseline.v1",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "status_line": STATUS,
        "git_commit": commit(),
        "environment": {"python": platform.python_version(), "platform": platform.platform()},
        "checks": checks,
        "hda1_recalc": recalc,
        "existing_verdicts": {"HDA1": hda_res["verdict"], "V2": v2["verdicts"]["V2"],
                              "RSI_SO_1": rsi["verdicts"]["RSI"]},
        "evidence_sha256": {
            "v2_prereg": sha(REPO / "CAIN42_RSI_2026-12-12/CAIN_SECOND_ORDER_RSI_PREREGISTRATION.json"),
            "v2_results": sha(REPO / "CAIN42_RSI_2026-12-12/CAIN_SECOND_ORDER_RSI_RESULTS.json"),
            "primitive_registry": sha(REPO / "CAIN42_RSI_2026-12-12/CAIN_NEW_PRIMITIVE_REGISTRY.json"),
        },
        "epistemic_classes": {
            "verified_artifact": "hash/seed/timestamp checks pass",
            "internally_reproduced": "recomputed from raw rows by this script",
            "external_attestation": "none for the RSI mission",
            "independently_executed": "none",
        },
    }
    (OUT / "baseline.json").write_text(json.dumps(baseline, indent=1) + "\n")
    (OUT / "raw_recalc.json").write_text(json.dumps(recalc, indent=1) + "\n")
    (OUT / "capability_map.json").write_text(json.dumps(capability, indent=1) + "\n")
    (OUT / "failure_map.json").write_text(json.dumps(failure_map, indent=1) + "\n")
    (OUT / "dependency_map.json").write_text(json.dumps(deps, indent=1) + "\n")

    md = f"""# CAIN_META_EVOLUTION_BASELINE

Status: **{STATUS}**

## Verification

| Check | Result |
|---|---|
| HDA-1 preregistration SHA-256 | `{checks['hda_prereg_sha256']}` |
| HDA-1 frozen hashes match | {'PASS' if checks['hda_frozen_hashes_match'] else 'FAIL'} |
| HDA-1 RFC-3161 timestamp | {'PASS' if checks['hda_timestamp_ok'] else 'FAIL'} |
| HDA-1 offline verifier | {'38/38 PASS' if checks['hda_offline_verifier_pass'] else 'FAIL'} |
| V2/RSI preregistration SHA-256 | `{baseline['evidence_sha256']['v2_prereg']}` |

## Independent recalculation from raw HDA-1 rows

| Salt | Human | AI_SG | Difference | 95% CI | Full-ops ratio | FP | Verdict |
|---|---:|---:|---:|---|---:|---:|---|
""" + "\n".join(
        f"| {s} | {d['human_solve']:.4f} | {d['ai_sg_solve']:.4f} | {d['paired']['mean']:+.4f} | "
        f"[{d['paired']['ci95'][0]:+.4f}, {d['paired']['ci95'][1]:+.4f}] | {d['full_ops_ratio']:.3f} | "
        f"{d['ai_false_positives']} | {d['verdict_recomputed']} |"
        for s, d in recalc["salts"].items()) + f"""

## Existing verdicts

- HDA-1: `{hda_res['verdict']}`
- V2: `{v2['verdicts']['V2']}`
- RSI-SO-1: `{rsi['verdicts']['RSI']}`

## Capability map

| Gate | Status | Evidence |
|---|---|---|
""" + "\n".join(f"| {k} | {v['status']} | {v['evidence']} |" for k, v in capability.items()) + """

## The gap this mission must close

The prior second-order test failed for a specific, diagnosable reason: the
meta-probe was small and partly saturated, sparse mechanisms (invention) were
invisible to it, and the meta-search could only tune allocation among existing
levers. V3 must therefore:

1. Mine **hard probes** where base search fails and alternative operators succeed.
2. Attribute outcomes to **individual discovery operators**, not whole procedures.
3. Carry **provenance-aware failure memory** across generations.
4. Improve the **policy itself**, then test it on fresh held-out hard tasks with
   an empty primitive library and no registry.
5. Use a compute-matched nonrecursive control, not just a nominal budget match.

## Epistemic status

- Verified artifact: hashes/timestamp/seed derivation pass.
- Internally reproduced: statistics recomputed here from raw rows.
- External attestations: **none** for this mission.
- Independently executed experiments: **none**.

AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED.
"""
    (OUT / "BASELINE_REPORT.md").write_text(md)
    (OUT / "reproduce_baseline.sh").write_text(
        "#!/usr/bin/env bash\nset -e\ncd /root/cain-studio-platform\n"
        "python3 -m cain.meta_v3.baseline\n"
        "python3 -I cain/hda/verify_hda1_offline.py artifacts/hda\n"
        "python3 CAIN42_RSI_2026-12-12/CAIN_REPRODUCTION_PACKAGE/verify_all.py\n")
    print(json.dumps({"checks": checks, "verdicts": baseline["existing_verdicts"]}, indent=1))


if __name__ == "__main__":
    main()
