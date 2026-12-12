#!/usr/bin/env python3
"""Standalone RSI-SO-3 verifier. Zero CAIN imports."""
from __future__ import annotations
import hashlib, json, math, os, pathlib, statistics as st, subprocess, sys

REPO = pathlib.Path(os.environ.get("CAIN_ROOT", "/root/cain-studio-platform"))
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"
PRE = OUT / "RSI_SO3_PREREGISTRATION.json"
FAILS = []


def chk(n, ok):
    print(("PASS " if ok else "FAIL ") + n)
    if not ok: FAILS.append(n)


def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def seeds_from(r,n,lo,tag):
    b=bytes.fromhex(r); out=[]; i=0
    while len(out)<n:
        s=int.from_bytes(hashlib.sha256(tag.encode()+b+i.to_bytes(4,"big")).digest()[:4],"big")%90000+lo
        if s not in out: out.append(s)
        i+=1
    return out


def paired(a,b):
    d=[x-y for x,y in zip(a,b)]; n=len(d); m=st.fmean(d); sd=st.stdev(d)
    se=sd/math.sqrt(n); q=2.201 if n==12 else 1.96
    t=m/se if se else float('inf')
    p=0.5*math.erfc(t/math.sqrt(2)) if se else (0.0 if m>0 else 1.0)
    return {"n":n,"mean":m,"sd":sd,"ci95":[m-q*se,m+q*se],"p":p}


def vals(rows, arm, key):
    return {r["seed"]: r[key] for r in rows if r["so3_arm"]==arm and "error" not in r}


def main():
    pre=json.loads(PRE.read_text())
    v=subprocess.run(["openssl","ts","-verify","-data",str(PRE),"-in",str(PRE.with_suffix(".tsr")),
                      "-CAfile","/etc/ssl/certs/ca-certificates.crt"],capture_output=True,text=True)
    chk("timestamp verifies","Verification: OK" in v.stdout+v.stderr)
    for f,h in pre["hashed_files"].items():
        chk(f"frozen hash {f}", sha(REPO/f)==h)
    for salt,lo in (("A",900000),("B",950000)):
        chk(f"salt {salt} seeds re-derived", seeds_from(pre["salts"][salt]["randomness"],12,lo,"so3")==pre["salts"][salt]["seeds"])
    results={}
    for salt in ("A","B"):
        p=OUT/f"RSI_SO3_CONFIRM_{salt}.json"
        if not p.exists():
            chk(f"{salt} present",False); continue
        rows=json.loads(p.read_text())["rows"]
        chk(f"{salt} no errors",all("error" not in r for r in rows))
        ad=vals(rows,"ADAPTIVE_TRIGGER","final_process_solve")
        out={}
        for pid,ctrl,s in (("P1","FIXED_TRIGGER_1",0.03),("P2","FIXED_TRIGGER_2",0.03),("P3","RANDOM_TRIGGER",0.03)):
            c=vals(rows,ctrl,"final_process_solve")
            stt=paired([ad[x] for x in sorted(ad)],[c[x] for x in sorted(c)])
            aops=st.fmean(r.get("total_ops",0)+r.get("pilot_ops",0) for r in rows if r["so3_arm"]=="ADAPTIVE_TRIGGER")
            cops=st.fmean(r.get("total_ops",0) for r in rows if r["so3_arm"]==ctrl)
            fp=sum(r["final_process_fp"] for r in rows if r["so3_arm"]=="ADAPTIVE_TRIGGER")
            ok=stt["mean"]>=s and stt["ci95"][0]>0 and aops/cops<=1.30 and fp==0
            out[pid]={**stt,"sesoi":s,"ops_ratio":aops/cops,"fp":fp,"pass":ok}
            print(("GATE PASS " if ok else "GATE FAIL ") + f"{salt} {pid}")
        results[salt]=out
    verdict=("THIRD_ORDER_MECHANISM_SELECTION_SUPPORTED"
             if results and all(r["P1"]["pass"] and r["P2"]["pass"] for r in results.values())
             else "THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED")
    payload={"schema":"cain42.meta.rsi_so3.verification.v1","prereg_sha256":sha(PRE),
             "results":results,"verdict":verdict,"fails":FAILS}
    (OUT/"RSI_SO3_INDEPENDENT_VERIFICATION.json").write_text(json.dumps(payload,indent=1)+"\n")
    print("VERDICT",verdict)
    print("INTEGRITY","PASS" if not FAILS else f"FAIL ({len(FAILS)})")
    return 0 if not FAILS else 1


if __name__=="__main__": sys.exit(main())
