#!/usr/bin/env python3
"""Standalone RSI-SO-2 verifier. Zero CAIN imports.

Recomputes every primary/secondary statistic from raw rows, verifies frozen
hashes, RFC-3161 timestamp and drand seed derivation, and applies the
preregistered decision rule. Exit non-zero on any failure.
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
PRE = OUT / "RSI_SO2_PREREGISTRATION.json"
FAILS = []


def chk(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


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


def paired(a, b):
    d = [x - y for x, y in zip(a, b)]
    n = len(d)
    m, sd = st.fmean(d), st.stdev(d)
    se = sd / math.sqrt(n)
    q = 2.093 if n == 20 else 1.96
    t = m / se if se else float("inf")
    p = 0.5 * math.erfc(t / math.sqrt(2)) if se else (0.0 if m > 0 else 1.0)
    return {"n": n, "mean": m, "sd": sd, "se": se,
            "ci95": [m - q * se, m + q * se], "t": t, "p_one_sided": p}


def arm_vals(rows, arm, key):
    return {r["seed"]: r[key] for r in rows if r["arm"] == arm and "error" not in r}


def main():
    pre = json.loads(PRE.read_text())
    chk("RFC-3161 timestamp verifies",
        "Verification: OK" in (lambda v: v.stdout + v.stderr)(subprocess.run(
            ["openssl", "ts", "-verify", "-data", str(PRE),
             "-in", str(PRE.with_suffix(".tsr")),
             "-CAfile", "/etc/ssl/certs/ca-certificates.crt"],
            capture_output=True, text=True)))
    for f, h in pre["hashed_files"].items():
        chk(f"frozen hash {f}", sha(REPO / f) == h)
    for salt, lo in (("A", 800000), ("B", 850000)):
        chk(f"salt {salt} seeds re-derived",
            seeds_from(pre["salts"][salt]["randomness"], 20, lo, "so2") ==
            pre["salts"][salt]["seeds"])

    results = {}
    for salt in ("A", "B"):
        p = OUT / f"RSI_SO2_CONFIRM_{salt}.json"
        if not p.exists():
            chk(f"salt {salt} results present", False)
            continue
        rows = json.loads(p.read_text())["rows"]
        seeds = set(pre["salts"][salt]["seeds"])
        by = {}
        for r in rows:
            if "error" in r:
                continue
            by.setdefault(r["arm"], []).append(r)
        chk(f"salt {salt} every arm has all 20 seeds",
            all(sorted(x["seed"] for x in rs) == sorted(seeds) for rs in by.values())
            and set(by) == set(pre["arms"]))
        chk(f"salt {salt} zero execution errors",
            all("error" not in r for r in rows))

        full = arm_vals(rows, "FULL_RECURSIVE_META_V3", "final_process_solve")
        out = {"primary": {}, "secondary": {}}
        for pid, ctrl, sesoi in (("P1", "NO_V5_EVOLUTION", 0.05),
                                 ("P2", "FROZEN_META_NO_UPDATES", 0.05),
                                 ("P3", "COMPUTE_MATCHED_SEARCH_CONTROL", 0.10),
                                 ("P4", "HUMAN_DESIGNED_META", 0.10)):
            c = arm_vals(rows, ctrl, "final_process_solve")
            stt = paired([full[s] for s in sorted(full)], [c[s] for s in sorted(c)])
            ratio = (st.fmean(arm_vals(rows, "FULL_RECURSIVE_META_V3", "total_ops").values()) /
                     st.fmean(arm_vals(rows, ctrl, "total_ops").values()))
            fp = sum(r["final_process_fp"] for r in rows
                     if r["arm"] == "FULL_RECURSIVE_META_V3")
            gate = 1.5 if pid in ("P1", "P2") else 2.0
            ok = stt["mean"] >= sesoi and stt["ci95"][0] > 0 and ratio <= gate and fp == 0
            out["primary"][pid] = {**stt, "sesoi": sesoi, "ops_ratio": ratio,
                                   "false_positives": fp, "pass": bool(ok)}
            chk(f"salt {salt} {pid} {ctrl}", ok)
        gains = []
        for r in rows:
            if r["arm"] == "FULL_RECURSIVE_META_V3":
                gains.append(r["trajectory"][-1] - r["trajectory"][0])
        g = paired(gains, [0.0] * len(gains))
        ok5 = g["mean"] >= 0.10 and g["ci95"][0] > 0
        out["primary"]["P5"] = {**g, "sesoi": 0.10, "pass": bool(ok5)}
        chk(f"salt {salt} P5 generation gain", ok5)
        for sid, ctrl in (("S1", "FIRST_ORDER_STATIC_V3"), ("S2", "NO_INHERITANCE"),
                          ("S3", "NO_FAILURE_MEMORY"), ("S4", "NO_META_DIAGNOSIS"),
                          ("S5", "RANDOM_META_UPDATES")):
            c = arm_vals(rows, ctrl, "final_process_solve")
            out["secondary"][sid] = {"control": ctrl,
                                     **paired([full[s] for s in sorted(full)],
                                              [c[s] for s in sorted(c)])}
        va = arm_vals(rows, "V5_ALWAYS", "final_process_solve")
        out["secondary"]["S6"] = {"control": "V5_ALWAYS",
                                  **paired([full[s] for s in sorted(full)],
                                           [va[s] for s in sorted(va)])}
        results[salt] = out

    # Holm across P1-P5 per salt
    for salt, res in results.items():
        ps = [(k, v.get("p_one_sided", 1.0)) for k, v in res["primary"].items()]
        ps.sort(key=lambda x: x[1])
        m = len(ps)
        holm_pass = {}
        for i, (k, p) in enumerate(ps):
            holm_pass[k] = p <= 0.05 / (m - i)
        for k, v in res["primary"].items():
            v["holm_pass"] = holm_pass.get(k, False)

    verdict = ("SECOND_ORDER_MECHANISM_EVOLUTION_SUPPORTED"
               if results and all(all(v["pass"] and v.get("holm_pass", True)
                                       for v in r["primary"].values())
                                  for r in results.values())
               else "SECOND_ORDER_MECHANISM_EVOLUTION_NOT_SUPPORTED")
    payload = {"schema": "cain42.meta.rsi_so2.verification.v1",
               "prereg_sha256": sha(PRE), "results": results, "verdict": verdict,
               "fails": FAILS}
    (OUT / "RSI_SO2_INDEPENDENT_VERIFICATION.json").write_text(json.dumps(payload, indent=1) + "\n")
    print("VERDICT", verdict)
    print("OVERALL", "PASS" if not FAILS else f"FAIL ({len(FAILS)})")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
