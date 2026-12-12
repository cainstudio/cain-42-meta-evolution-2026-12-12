"""Run the SO-5 development probe (allocator vs frozen slice)."""
from __future__ import annotations

import hashlib
import json
import multiprocessing as mp
import pathlib
import sys
import time

sys.path.insert(0, "/root/cain-studio-platform")
from cain.meta_v3 import runner_v6 as R6

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
ARMS = ("ADAPTIVE_RETRY", "NO_RETRY", "FIXED_SLICE_FULL")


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
        return R6.run_arm(arm, seed)
    except Exception as e:  # noqa: BLE001
        return {"arm": arm, "seed": seed, "error": f"{type(e).__name__}: {e}"}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--out", default="RSI_SO5_DEV")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    sd = seeds(a.n, "cain42-so5-dev", 1300000)
    t0 = time.time()
    with mp.get_context("fork").Pool(a.workers) as pool:
        rows = pool.map(_job, [(arm, s) for arm in ARMS for s in sd], chunksize=1)
    payload = {"schema": "cain42.meta.rsi_so5.run.v1",
               "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "set": "dev", "seeds": sd, "arms": list(ARMS),
               "wall_seconds": round(time.time() - t0, 1),
               "summary": R6.summarize(rows), "rows": rows}
    (OUT / f"{a.out}.json").write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps(payload["summary"], indent=1))


if __name__ == "__main__":
    main()
