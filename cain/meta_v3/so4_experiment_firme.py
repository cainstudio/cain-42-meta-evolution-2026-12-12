"""Parallel runner for RSI-SO-4 (isolated filename)."""
from __future__ import annotations
import hashlib,json,multiprocessing as mp,pathlib,statistics as st,sys,time
sys.path.insert(0,"/root/cain-studio-platform")
from cain.meta_v3 import so4_runner_firme as R
OUT=pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
ARMS=("PREDECESSOR_BASE","SUCCESSOR_V5","SUCCESSOR_V5V6","FROZEN_PREDECESSOR","COMPUTE_CONTROL")

def seeds(n,tag,lo):
    out=[];i=0
    while len(out)<n:
        s=int.from_bytes(hashlib.sha256(f"{tag}|{i}".encode()).digest()[:4],"big")%90000+lo
        if s not in out: out.append(s)
        i+=1
    return out
def _job(a):
    arm,seed=a
    try: return R.run(arm,seed)
    except Exception as e: return {"arm":arm,"seed":seed,"error":f"{type(e).__name__}: {e}"}
def summarize(rows):
    by={}
    for r in rows:
        if "error" not in r: by.setdefault(r["arm"],[]).append(r)
    return {a:{"n":len(rs),
               "final_process_solve":round(st.fmean(r["final_process_solve"] for r in rs),4),
               "process_gain":round(st.fmean(r["trajectory"][-1]-r["trajectory"][0] for r in rs),4),
               "total_ops":round(st.fmean(r["total_ops"] for r in rs),1),
               "false_positives":sum(r["final_process_fp"] for r in rs)} for a,rs in by.items()}
def main():
    import argparse
    ap=argparse.ArgumentParser(); ap.add_argument("--n",type=int,default=6)
    ap.add_argument("--seeds",default=""); ap.add_argument("--lo",type=int,default=560000)
    ap.add_argument("--tag",default="so4f-dev"); ap.add_argument("--out",default="RSI_SO4F_DEV")
    ap.add_argument("--workers",type=int,default=8); a=ap.parse_args()
    sd=([int(x) for x in pathlib.Path(a.seeds).read_text().split()] if a.seeds else seeds(a.n,a.tag,a.lo))
    t0=time.time()
    with mp.get_context("fork").Pool(a.workers) as pool:
        rows=pool.map(_job,[(arm,s) for arm in ARMS for s in sd],chunksize=1)
    payload={"schema":"cain42.meta.rsi_so4f.run.v1","generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
             "seeds":sd,"arms":list(ARMS),"wall_seconds":round(time.time()-t0,1),
             "summary":summarize(rows),"rows":rows}
    (OUT/f"{a.out}.json").write_text(json.dumps(payload,indent=1)+"\n")
    print(json.dumps(payload["summary"],indent=1))
if __name__=="__main__": main()
