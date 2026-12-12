#!/usr/bin/env python3
"""Standalone RSI-SO-4 FINAL verifier. Zero CAIN imports."""
from __future__ import annotations
import hashlib,json,math,os,pathlib,statistics as st,subprocess,sys
REPO=pathlib.Path(os.environ.get("CAIN_ROOT","/root/cain-studio-platform"))
OUT=REPO/"CAIN_META_EVOLUTION_2026-12-12"; PRE=OUT/"RSI_SO4_FINAL_PREREGISTRATION.json"; FAILS=[]

def chk(n,ok):
    print(("PASS " if ok else "FAIL ")+n)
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
    d=[x-y for x,y in zip(a,b)]; n=len(d); m=st.fmean(d); sd=st.stdev(d); se=sd/math.sqrt(n)
    q=2.093 if n==20 else 1.96; t=m/se if se else float('inf')
    p=0.5*math.erfc(t/math.sqrt(2)) if se else (0.0 if m>0 else 1.0)
    return {"n":n,"mean":m,"sd":sd,"ci95":[m-q*se,m+q*se],"p":p}
def vals(rows,arm,key): return {r["seed"]:r[key] for r in rows if r["arm"]==arm and "error" not in r}

def main():
    pre=json.loads(PRE.read_text())
    v=subprocess.run(["openssl","ts","-verify","-data",str(PRE),"-in",str(PRE.with_suffix(".tsr")),
                      "-CAfile","/etc/ssl/certs/ca-certificates.crt"],capture_output=True,text=True)
    chk("timestamp","Verification: OK" in v.stdout+v.stderr)
    for f,h in pre["hashed_files"].items(): chk(f"hash {f}",sha(REPO/f)==h)
    for s,lo in (("A",1100000),("B",1150000)):
        chk(f"salt {s} seeds",seeds_from(pre["salts"][s]["randomness"],20,lo,"so4f")==pre["salts"][s]["seeds"])
    results={}
    for salt in ("A","B"):
        p=OUT/f"RSI_SO4F_CONFIRM_{salt}.json"
        if not p.exists(): chk(f"{salt} present",False); continue
        rows=json.loads(p.read_text())["rows"]
        chk(f"{salt} no errors",all("error" not in r for r in rows))
        chk(f"{salt} all arms/seeds",all(sorted(vals(rows,a,"final_process_solve"))==sorted(pre["salts"][salt]["seeds"]) for a in pre["arms"]))
        out={}
        for pid,t,c,s in (("P1","SUCCESSOR_V5V6","PREDECESSOR_BASE",0.05),
                          ("P2","SUCCESSOR_V5","PREDECESSOR_BASE",0.03),
                          ("P3","SUCCESSOR_V5V6","SUCCESSOR_V5",0.03),
                          ("P4","SUCCESSOR_V5V6","FROZEN_PREDECESSOR",0.05),
                          ("P5","SUCCESSOR_V5V6","COMPUTE_CONTROL",0.10)):
            a=vals(rows,t,"final_process_solve"); b=vals(rows,c,"final_process_solve")
            stt=paired([a[x] for x in sorted(a)],[b[x] for x in sorted(b)])
            aops=st.fmean(r["total_ops"] for r in rows if r["arm"]==t)
            bops=st.fmean(r["total_ops"] for r in rows if r["arm"]==c)
            fp=sum(r["final_process_fp"] for r in rows if r["arm"]==t)
            ok=stt["mean"]>=s and stt["ci95"][0]>0 and aops/bops<=1.30 and fp==0
            out[pid]={**stt,"sesoi":s,"ops_ratio":aops/bops,"fp":fp,"pass":ok}
            print(("GATE PASS " if ok else "GATE FAIL ")+f"{salt} {pid} {t} vs {c}")
        results[salt]=out
    for salt,r in results.items():
        ps=sorted(((k,v["p"]) for k,v in r.items()),key=lambda x:x[1]); m=len(ps)
        for i,(k,p) in enumerate(ps): r[k]["holm_pass"]=p<=0.05/(m-i)
    verdict=("SUCCESSOR_IMPROVER_BEATS_PREDECESSOR"
             if results and all(all(v["pass"] and v.get("holm_pass",True) for v in r.values()) for r in results.values())
             else "SUCCESSOR_IMPROVER_DOES_NOT_BEAT_PREDECESSOR")
    payload={"schema":"cain42.meta.rsi_so4f.verification.v1","prereg_sha256":sha(PRE),
             "results":results,"verdict":verdict,"fails":FAILS}
    (OUT/"RSI_SO4F_INDEPENDENT_VERIFICATION.json").write_text(json.dumps(payload,indent=1)+"\n")
    print("VERDICT",verdict); print("INTEGRITY","PASS" if not FAILS else f"FAIL ({len(FAILS)})")
    return 0 if not FAILS else 1
if __name__=="__main__": sys.exit(main())
