"""Run RSI-SO-4 (mechanism-ladder compounding)."""
from __future__ import annotations

import hashlib
import json
import multiprocessing as mp
import pathlib
import sys
import time

sys.path.insert(0, "/root/cain-studio-platform")
from cain.meta_v3 import runner_v5 as R5

OUT = pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
ARMS = ("FULL_LADDER", "NO_V7", "NO_V8", "NO_EVOLUTION",
        "FROZEN_META_NO_UPDATES", "COMPUTE_MATCHED_SEARCH_CONTROL",
        "HUMAN_DESIGNED_META")


def seeds(n, tag, lo):
    out, i = [], 0
    while len(out) < n:
        s = int.from_bytes(hashlib.sha256(f"{tag}|{i}".encode()).digest()[:4], "big") % 90000 + lo
        if s not in out:
            out.append(s)
        i += 1
    return out


def _job(a):
    arm, seed, trigger = a
    try:
        return R5.run_arm(arm, seed, trigger=trigger)
    except Exception as e:  # noqa: BLE001
        return {"arm": arm, "seed": seed, "error": f"{type(e).__name__}: {e}"}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--set", default="dev")
    ap.add_argument("--lo", type=int, default=560000)
    ap.add_argument("--tag", default="cain42-so4-dev")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--out", default="RSI_SO4_DEV")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--trigger", type=int, default=2)
    a = ap.parse_args()
    sd = ([int(x) for x in pathlib.Path(a.seeds).read_text().split()]
          if a.seeds else seeds(a.n, a.tag, a.lo))
    t0 = time.time()
    with mp.get_context("fork").Pool(a.workers) as pool:
        rows = pool.map(_job, [(arm, s, a.trigger) for arm in ARMS for s in sd], chunksize=1)
    payload = {"schema": "cain42.meta.rsi_so4.run.v1",
               "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "set": a.set, "seeds": sd, "arms": list(ARMS), "trigger": a.trigger,
               "wall_seconds": round(time.time() - t0, 1),
               "summary": R5.summarize(rows), "rows": rows}
    (OUT / f"{a.out}.json").write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps(payload["summary"], indent=1))


if __name__ == "__main__":
    main()
