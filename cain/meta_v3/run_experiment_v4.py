"""RSI-SO-3 runner: does CAIN improve the mechanism that chooses when/how to improve?"""
from __future__ import annotations

import hashlib
import json
import multiprocessing as mp
import pathlib
import random
import statistics as st
import sys
import time

sys.path.insert(0, "/root/cain-studio-platform")
from cain.meta_v3 import runner_v4 as R

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
ARMS = ("FIXED_TRIGGER_1", "FIXED_TRIGGER_2", "FIXED_TRIGGER_3",
        "ADAPTIVE_TRIGGER", "RANDOM_TRIGGER", "NO_V5_EVOLUTION")


def seeds(n, tag, lo):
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
        meta = None
        if arm == "FIXED_TRIGGER_1":
            t, t6 = 1, 2
        elif arm == "FIXED_TRIGGER_2":
            t, t6 = 2, 3
        elif arm == "FIXED_TRIGGER_3":
            t, t6 = 3, 4
        elif arm == "ADAPTIVE_TRIGGER":
            meta = R.pilot_threshold(seed)
            t, t6 = meta["chosen"], meta["chosen"] + 1
        elif arm == "RANDOM_TRIGGER":
            t = random.Random(f"so3|{seed}").choice([1, 2, 3])
            t6 = t + 1
            meta = {"chosen": t, "mode": "random"}
        elif arm == "NO_V5_EVOLUTION":
            t, t6 = 999, 999
        else:
            raise ValueError(arm)
        r = R.run_arm("FULL_RECURSIVE_META_V3", seed, gens=5,
                      v5_trigger=t, v6_trigger=t6)
        r["so3_arm"] = arm
        r["trigger"] = t
        r["trigger_v6"] = t6
        r["pilot"] = meta
        if meta and "scores" in meta:
            r["pilot_ops"] = sum(v["ops"] for v in meta["scores"].values())
            r["total_ops"] = r.get("total_ops", 0) + r["pilot_ops"]
        return r
    except Exception as e:  # noqa: BLE001
        return {"arm": arm, "seed": seed, "error": f"{type(e).__name__}: {e}"}


def summarize(rows):
    by = {}
    for r in rows:
        if "error" not in r:
            by.setdefault(r["so3_arm"], []).append(r)
    out = {}
    for a, rs in by.items():
        out[a] = {
            "n": len(rs),
            "final_process_solve": round(st.fmean(r["final_process_solve"] for r in rs), 4),
            "process_gain": round(st.fmean(r["trajectory"][-1] - r["trajectory"][0] for r in rs), 4),
            "total_ops": round(st.fmean(r.get("total_ops", 0) + r.get("pilot_ops", 0) for r in rs), 1),
            "v5_unlock_rate": round(st.fmean(1.0 if r["v5_unlocked"] else 0.0 for r in rs), 3),
            "v6_unlock_rate": round(st.fmean(1.0 if r["v6_unlocked"] else 0.0 for r in rs), 3),
            "false_positives": sum(r["final_process_fp"] for r in rs),
            "triggers": [r["trigger"] for r in rs],
        }
    return out


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--set", default="dev")
    ap.add_argument("--lo", type=int, default=560000)
    ap.add_argument("--tag", default="cain42-so3-dev")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--out", default="RSI_SO3_DEV")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    sd = ([int(x) for x in pathlib.Path(a.seeds).read_text().split()]
          if a.seeds else seeds(a.n, a.tag, a.lo))
    t0 = time.time()
    with mp.get_context("fork").Pool(a.workers) as pool:
        rows = pool.map(_job, [(arm, s) for arm in ARMS for s in sd], chunksize=1)
    payload = {"schema": "cain42.meta.rsi_so3.run.v1",
               "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "set": a.set, "seeds": sd, "arms": list(ARMS),
               "wall_seconds": round(time.time() - t0, 1),
               "summary": summarize(rows), "rows": rows}
    (OUT / f"{a.out}.json").write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps(payload["summary"], indent=1))


if __name__ == "__main__":
    main()
