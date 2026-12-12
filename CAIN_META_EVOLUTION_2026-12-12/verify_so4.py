#!/usr/bin/env python3
"""Standalone RSI-SO-4 verifier. Zero CAIN imports.

Re-derives the drand seeds, checks every frozen hash and the RFC-3161 token,
then recomputes the preregistered paired contrasts, the compute gate, the
false-positive gate, Holm correction and the verdict from raw rows.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import pathlib
import statistics as st
import subprocess
import sys

REPO = pathlib.Path(os.environ.get("CAIN_ROOT", "/root/cain-studio-platform"))
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"
PRE = OUT / "RSI_SO4_PREREGISTRATION.json"
FAILS: list[str] = []


def chk(name: str, ok: bool):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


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


def one_sided_p(mean, se):
    if se <= 0:
        return 0.0 if mean > 0 else (0.5 if mean == 0 else 1.0)
    t = mean / se
    return 0.5 * math.erfc(t / math.sqrt(2))


def paired(treat, ctrl, margin=0.0):
    ks = sorted(treat)
    d = [treat[k] - ctrl[k] for k in ks]
    n = len(d)
    m = st.fmean(d)
    sd = st.stdev(d) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n else 0.0
    q = 2.201 if n == 12 else 1.96
    p = one_sided_p(m - margin, se)
    return {"n": n, "mean": round(m, 6), "sd": round(sd, 6), "se": round(se, 6),
            "ci95_low": round(m - q * se, 6), "ci95_high": round(m + q * se, 6),
            "p_one_sided": p}


def holm(pvals: dict[str, float]) -> dict[str, float]:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out, running = {}, 0.0
    for i, (k, p) in enumerate(items):
        adj = min(1.0, max(running, (m - i) * p))
        out[k] = adj
        running = adj
    return out


def vals(rows, arm, key):
    return {r["seed"]: r[key] for r in rows if r["arm"] == arm and "error" not in r}


def main():
    pre = json.loads(PRE.read_text())
    v = subprocess.run(["openssl", "ts", "-verify", "-data", str(PRE),
                        "-in", str(PRE.with_suffix(".tsr")),
                        "-CAfile", "/etc/ssl/certs/ca-certificates.crt"],
                       capture_output=True, text=True)
    chk("timestamp verifies", "Verification: OK" in v.stdout + v.stderr)
    for f, h in pre["hashed_files"].items():
        chk(f"frozen hash {f}", sha(REPO / f) == h)
    for salt, lo in (("A", 1100000), ("B", 1150000)):
        chk(f"salt {salt} seeds re-derived",
            seeds_from(pre["salts"][salt]["randomness"], 12, lo, "so4") == pre["salts"][salt]["seeds"])

    results, all_pass = {}, True
    for salt in ("A", "B"):
        p = OUT / f"RSI_SO4_CONFIRM_{salt}.json"
        if not p.exists():
            chk(f"{salt} present", False)
            all_pass = False
            continue
        rows = json.loads(p.read_text())["rows"]
        chk(f"{salt} no errors", all("error" not in r for r in rows))

        full = vals(rows, "FULL_LADDER", "final_process_solve")
        nonevo = vals(rows, "NO_EVOLUTION", "final_process_solve")
        frozen = vals(rows, "FROZEN_META_NO_UPDATES", "final_process_solve")
        cm = vals(rows, "COMPUTE_MATCHED_SEARCH_CONTROL", "final_process_solve")
        nov7 = vals(rows, "NO_V7", "final_process_solve")

        p1 = paired(full, nonevo, margin=0.0)
        p3 = paired(full, frozen, margin=0.0)
        p4 = paired(full, cm, margin=0.0)
        p5 = paired(nov7, full, margin=-0.03)

        # P2 within-arm generation gain (gen6 - gen1), paired by seed.
        gain = {}
        for r in rows:
            if r["arm"] == "FULL_LADDER" and "error" not in r:
                gain[r["seed"]] = r["trajectory"][-1] - r["trajectory"][0]
        g = list(gain.values())
        gm = st.fmean(g)
        gsd = st.stdev(g) if len(g) > 1 else 0.0
        gse = gsd / math.sqrt(len(g)) if g else 0.0
        q = 2.201 if len(g) == 12 else 1.96
        p2 = {"n": len(g), "mean": round(gm, 6), "sd": round(gsd, 6),
              "ci95_low": round(gm - q * gse, 6), "ci95_high": round(gm + q * gse, 6),
              "p_one_sided": one_sided_p(gm, gse)}

        # Compute gate and false-positive gate.
        full_ops = st.fmean(r["total_ops"] for r in rows if r["arm"] == "FULL_LADDER" and "error" not in r)
        no_ops = st.fmean(r["total_ops"] for r in rows if r["arm"] == "NO_EVOLUTION" and "error" not in r)
        ops_ratio = full_ops / no_ops if no_ops else float("inf")
        fp = sum(r["final_process_fp"] for r in rows if r["arm"] in ("FULL_LADDER", "NO_V7"))

        pvals = {"P1": p1["p_one_sided"], "P2": p2["p_one_sided"],
                 "P3": p3["p_one_sided"], "P4": p4["p_one_sided"],
                 "P5": p5["p_one_sided"]}
        adj = holm(pvals)

        def passes_positive(d, sesoi):
            return d["mean"] >= sesoi and d["ci95_low"] > 0

        decide = {
            "P1": passes_positive(p1, 0.10),
            "P2": passes_positive(p2, 0.05),
            "P3": passes_positive(p3, 0.10),
            "P4": passes_positive(p4, 0.10),
            "P5": p5["ci95_low"] > -0.03,
        }
        sig = {k: (adj[k] < 0.05) for k in adj}
        salt_pass = all(decide.values()) and ops_ratio <= 1.00 and fp == 0
        all_pass = all_pass and salt_pass
        results[salt] = {
            "P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5,
            "ops_ratio_full_vs_no_evolution": round(ops_ratio, 4),
            "treatment_false_positives": fp,
            "decisions": decide, "holm_adjusted_p": adj, "holm_significant": sig,
            "salt_pass": salt_pass,
        }
        for k in ("P1", "P2", "P3", "P4", "P5"):
            chk(f"{salt} {k}", decide[k])
        chk(f"{salt} compute gate", ops_ratio <= 1.00)
        chk(f"{salt} zero treatment FP", fp == 0)

    verdict = pre["pass_verdict"] if (all_pass and results) else pre["fail_verdict"]
    payload = {"schema": "cain42.meta.rsi_so4.verification.v1",
               "prereg_sha256": sha(PRE), "results": results,
               "verdict": verdict, "fails": FAILS}
    (OUT / "RSI_SO4_INDEPENDENT_VERIFICATION.json").write_text(json.dumps(payload, indent=1) + "\n")
    print("VERDICT", verdict)
    print("INTEGRITY", "PASS" if not FAILS else f"FAIL ({len(FAILS)})")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
