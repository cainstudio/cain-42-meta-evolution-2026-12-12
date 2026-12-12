"""Freeze RSI-SO-4 final (isolated filenames) after the concurrent overwrite pilot."""
from __future__ import annotations
import hashlib,json,pathlib,subprocess,time,urllib.request
REPO=pathlib.Path("/root/cain-studio-platform"); OUT=REPO/"CAIN_META_EVOLUTION_2026-12-12"
PRE=OUT/"RSI_SO4_FINAL_PREREGISTRATION.json"
STATUS="AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
HASHED=["cain/meta_v3/so4_runner_firme.py","cain/meta_v3/so4_experiment_firme.py",
        "cain/meta_v3/runner_v4.py","cain/meta_v3/ops.py","cain/meta_v3/policy.py",
        "cain/meta_v3/ext3.py","cain/meta_v3/inventor_v5.py",
        "CAIN_META_EVOLUTION_2026-12-12/RSI_SO4F_DEV.json"]
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def seeds_from(r,n,lo,tag):
    b=bytes.fromhex(r); out=[]; i=0
    while len(out)<n:
        s=int.from_bytes(hashlib.sha256(tag.encode()+b+i.to_bytes(4,"big")).digest()[:4],"big")%90000+lo
        if s not in out: out.append(s)
        i+=1
    return out
def main():
    dev=json.loads((OUT/"RSI_SO4F_DEV.json").read_text())["summary"]
    d1=json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest",timeout=20).read())
    time.sleep(31)
    d2=json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest",timeout=20).read())
    pre={"schema":"cain42.meta.rsi_so4.preregistration.v2","status_line":STATUS,
         "study":"RSI-SO-4 final: is the later improver better than the earlier improver from identical empty-library starts?",
         "frozen_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
         "protocol_note":"Supersedes the first SO-4 attempt, whose runner file was overwritten by a concurrent process before any valid row was produced. The failed attempt is preserved as an execution failure, not a result.",
         "development_disclosure":{"summary":dev,"dev_seeds":6},
         "arms":["PREDECESSOR_BASE","SUCCESSOR_V5","SUCCESSOR_V5V6","FROZEN_PREDECESSOR","COMPUTE_CONTROL"],
         "primary":[
             {"id":"P1","treatment":"SUCCESSOR_V5V6","control":"PREDECESSOR_BASE","metric":"final_process_solve","sesoi":0.05},
             {"id":"P2","treatment":"SUCCESSOR_V5","control":"PREDECESSOR_BASE","metric":"final_process_solve","sesoi":0.03},
             {"id":"P3","treatment":"SUCCESSOR_V5V6","control":"SUCCESSOR_V5","metric":"final_process_solve","sesoi":0.03},
             {"id":"P4","treatment":"SUCCESSOR_V5V6","control":"FROZEN_PREDECESSOR","metric":"final_process_solve","sesoi":0.05},
             {"id":"P5","treatment":"SUCCESSOR_V5V6","control":"COMPUTE_CONTROL","metric":"final_process_solve","sesoi":0.10}],
         "decision_rule":"Each P1-P5: mean paired difference >= SESOI, 95% CI low > 0, total_ops ratio <= 1.30, zero treatment FP, both salts; Holm across P1-P5. Else NOT_SUPPORTED.",
         "pass_verdict":"SUCCESSOR_IMPROVER_BEATS_PREDECESSOR",
         "fail_verdict":"SUCCESSOR_IMPROVER_DOES_NOT_BEAT_PREDECESSOR",
         "salts":{"A":{"drand_round":d1["round"],"randomness":d1["randomness"],
                        "seeds":seeds_from(d1["randomness"],20,1100000,"so4f")},
                  "B":{"drand_round":d2["round"],"randomness":d2["randomness"],
                        "seeds":seeds_from(d2["randomness"],20,1150000,"so4f")}},
         "seed_derivation":"SHA256('so4f'||randomness||uint32_be(i))[:4] mod 90000 + offset (A:1100000 B:1150000)",
         "stopping_rule":"every (arm, seed) once; n=20/salt; no optional stopping",
         "hashed_files":{f:sha(REPO/f) for f in HASHED}}
    OUT.mkdir(exist_ok=True); PRE.write_text(json.dumps(pre,indent=1)+"\n")
    q=PRE.with_suffix(".tsq"); t=PRE.with_suffix(".tsr")
    subprocess.run(["openssl","ts","-query","-data",str(PRE),"-sha256","-cert","-out",str(q)],check=True)
    tsa="FAILED"
    for s in ("https://timestamp.sectigo.com","https://timestamp.digicert.com"):
        subprocess.run(["curl","-sS","--max-time","40","-H","Content-Type: application/timestamp-query",
                        "--data-binary",f"@{q}",s,"-o",str(t)],check=False)
        v=subprocess.run(["openssl","ts","-verify","-data",str(PRE),"-in",str(t),
                          "-CAfile","/etc/ssl/certs/ca-certificates.crt"],capture_output=True,text=True)
        if "Verification: OK" in v.stdout+v.stderr: tsa=s; break
    (OUT/"RSI_SO4_FINAL_PREREGISTRATION.tsa.txt").write_text(tsa+"\n")
    (OUT/"RSI_SO4_FINAL_PREREGISTRATION.md").write_text(f"""# RSI-SO-4 FINAL PREREGISTRATION

Status: **{STATUS}**

Frozen: {pre['frozen_at']} · rounds A={d1['round']} B={d2['round']} · TSA: {tsa}
SHA-256: `{sha(PRE)}`

## Question

From identical empty-library starts, the same policy-learning rule and the same
compute, is the later improver (operator vocabulary V5/V6) better than the
earlier improver (base operators only)?

## Endpoints

| ID | Treatment vs control | SESOI |
|---|---|---|
| P1 | SUCCESSOR_V5V6 vs PREDECESSOR_BASE | +0.05 |
| P2 | SUCCESSOR_V5 vs PREDECESSOR_BASE | +0.03 |
| P3 | SUCCESSOR_V5V6 vs SUCCESSOR_V5 | +0.03 |
| P4 | SUCCESSOR_V5V6 vs FROZEN_PREDECESSOR | +0.05 |
| P5 | SUCCESSOR_V5V6 vs COMPUTE_CONTROL | +0.10 |

20 fresh seeds/salt; 5 generations; 1200 ops/task; compute ratio <=1.30; zero
treatment false positives; Holm. Both salts required.

## Prior failed attempt

The first SO-4 execution produced 0 valid rows because a concurrent research
process overwrote `runner_v6.py`. That is recorded as an execution failure, not
as evidence. This v2 preregistration uses isolated filenames and fresh seeds.
""")
    print("frozen",sha(PRE),tsa)
if __name__=="__main__": main()
