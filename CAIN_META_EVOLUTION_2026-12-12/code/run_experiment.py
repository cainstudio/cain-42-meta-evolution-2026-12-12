"""Parallel runner for RSI-SO-2 development/confirmatory arms."""
from __future__ import annotations

import hashlib
import json
import multiprocessing as mp
import pathlib
import statistics as st
import sys
import time

sys.path.insert(0, "/root/cain-studio-platform")
from cain.meta_v3 import runner as R

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
OUT.mkdir(exist_ok=True)
ARMS = ("FULL_RECURSIVE_META_V3", "FIRST_ORDER_STATIC_V3", "HUMAN_DESIGNED_META",
        "FROZEN_META_NO_UPDATES", "NO_INHERITANCE", "NO_FAILURE_MEMORY",
        "NO_PRIMITIVE_INVENTION", "NO_META_DIAGNOSIS", "RANDOM_META_UPDATES",
        "COMPUTE_MATCHED_SEARCH_CONTROL", "NO_V5_EVOLUTION", "V5_ALWAYS")


def seeds(n: int, tag: str, lo: int) -> list[int]:
    out, i = [], 0
    while len(out) < n:
        s = int.from_bytes(hashlib.sha256(f"{tag}|{i}".encode()).digest()[:4], "big") % 90000 + lo
        if s not in out:
            out.append(s)
        i += 1
    return out


def _job(a):
    arm, seed = a
    try:
        return R.run_arm(arm, seed, gens=R.GENS, budget=R.BUDGET)
    except Exception as e:  # noqa: BLE001
        return {"arm": arm, "seed": seed, "error": f"{type(e).__name__}: {e}"}


def summarize(rows, arms):
    by = {}
    for r in rows:
        if "error" not in r:
            by.setdefault(r["arm"], []).append(r)
    out = {}
    for a in arms:
        rs = by.get(a, [])
        if not rs:
            out[a] = {"n": 0}
            continue
        out[a] = {
            "n": len(rs),
            "final_process_solve": round(st.fmean(r["final_process_solve"] for r in rs), 4),
            "final_process_ops": round(st.fmean(r["final_process_ops"] for r in rs), 1),
            "process_gen1": round(st.fmean(r["trajectory"][0] for r in rs), 4),
            "process_gen_last": round(st.fmean(r["trajectory"][-1] for r in rs), 4),
            "process_gain": round(st.fmean(r["trajectory"][-1] - r["trajectory"][0] for r in rs), 4),
            "v5_unlock_rate": round(st.fmean(1.0 if r["v5_unlocked"] else 0.0 for r in rs), 3),
            "v6_unlock_rate": round(st.fmean(1.0 if r.get("v6_unlocked") else 0.0 for r in rs), 3),
            "final_fp": sum(r["final_process_fp"] for r in rs),
            "library": round(st.fmean(r["library_size"] for r in rs), 2),
        }
    return out


def paired(rows, a, b, key):
    ta = {r["seed"]: r[key] for r in rows if r["arm"] == a and "error" not in r}
    tb = {r["seed"]: r[key] for r in rows if r["arm"] == b and "error" not in r}
    s = sorted(set(ta) & set(tb))
    if len(s) < 2:
        return {"n": len(s)}
    d = [ta[x] - tb[x] for x in s]
    m, sd = st.fmean(d), st.stdev(d)
    se = sd / len(d) ** 0.5
    return {"n": len(d), "mean": round(m, 4), "sd": round(sd, 4),
            "ci95": [round(m - 2.093 * se, 4), round(m + 2.093 * se, 4)]}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default="dev")
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--seeds", default="")
    ap.add_argument("--lo", type=int, default=560000)
    ap.add_argument("--tag", default="cain42-meta-dev")
    ap.add_argument("--out", default="RSI_SO2_DEV")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    if a.seeds:
        sd = [int(x) for x in pathlib.Path(a.seeds).read_text().split()]
    else:
        sd = seeds(a.n, a.tag, a.lo)
    t0 = time.time()
    with mp.get_context("fork").Pool(a.workers) as pool:
        rows = pool.map(_job, [(arm, s) for arm in ARMS for s in sd], chunksize=1)
    payload = {"schema": "cain42.meta.rsi_so2.run.v1",
               "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "set": a.set, "seeds": sd, "arms": list(ARMS), "gens": R.GENS,
               "budget": R.BUDGET, "wall_seconds": round(time.time() - t0, 1),
               "summary": summarize(rows, ARMS), "rows": rows}
    (OUT / f"{a.out}.json").write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps(payload["summary"], indent=1))
    for pair in [("FULL_RECURSIVE_META_V3", "FROZEN_META_NO_UPDATES"),
                 ("FULL_RECURSIVE_META_V3", "COMPUTE_MATCHED_SEARCH_CONTROL"),
                 ("FULL_RECURSIVE_META_V3", "HUMAN_DESIGNED_META"),
                 ("FULL_RECURSIVE_META_V3", "FIRST_ORDER_STATIC_V3"),
                 ("FULL_RECURSIVE_META_V3", "NO_INHERITANCE")]:
        print(pair, paired(rows, pair[0], pair[1], "final_process_solve"))


if __name__ == "__main__":
    main()
