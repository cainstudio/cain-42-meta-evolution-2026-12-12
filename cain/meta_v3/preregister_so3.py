"""Freeze RSI-SO-3: does CAIN improve the mechanism that selects improvements?"""
from __future__ import annotations

import hashlib, json, pathlib, subprocess, time, urllib.request

REPO = pathlib.Path("/root/cain-studio-platform")
OUT = REPO / "CAIN_META_EVOLUTION_2026-12-12"
PRE = OUT / "RSI_SO3_PREREGISTRATION.json"
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
HASHED = ["cain/meta_v3/runner_v4.py", "cain/meta_v3/run_experiment_v4.py",
          "cain/meta_v3/runner.py", "cain/meta_v3/ops.py", "cain/meta_v3/policy.py",
          "cain/meta_v3/ext3.py", "cain/meta_v3/inventor_v5.py",
          "CAIN_META_EVOLUTION_2026-12-12/RSI_SO3_DEV.json"]


def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def seeds_from(r, n, lo, tag):
    b = bytes.fromhex(r); out=[]; i=0
    while len(out) < n:
        s = int.from_bytes(hashlib.sha256(tag.encode()+b+i.to_bytes(4,"big")).digest()[:4],"big")%90000+lo
        if s not in out: out.append(s)
        i += 1
    return out


def main():
    dev = json.loads((OUT/"RSI_SO3_DEV.json").read_text())["summary"]
    d1 = json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest",timeout=20).read())
    time.sleep(31)
    d2 = json.loads(urllib.request.urlopen("https://api.drand.sh/public/latest",timeout=20).read())
    pre = {
        "schema":"cain42.meta.rsi_so3.preregistration.v1",
        "status_line":STATUS,
        "study":"RSI-SO-3: can CAIN improve the mechanism that decides when/how to improve the meta-discovery mechanism?",
        "frozen_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
        "designer_disclosure":"Trigger-selection policies designed by Claude from development seeds only. Confirm seeds drawn after this freeze. No code/verifier changes after this point.",
        "development_disclosure":{"summary":dev,"dev_seeds":6,
            "note":"Adaptive pilot did not beat the best fixed trigger on development; confirmatory test proceeds to establish the boundary."},
        "arms":["FIXED_TRIGGER_1","FIXED_TRIGGER_2","FIXED_TRIGGER_3","ADAPTIVE_TRIGGER","RANDOM_TRIGGER","NO_V5_EVOLUTION"],
        "primary":[
            {"id":"P1","treatment":"ADAPTIVE_TRIGGER","control":"FIXED_TRIGGER_1","metric":"final_process_solve","sesoi":0.03},
            {"id":"P2","treatment":"ADAPTIVE_TRIGGER","control":"FIXED_TRIGGER_2","metric":"final_process_solve","sesoi":0.03},
            {"id":"P3","treatment":"ADAPTIVE_TRIGGER","control":"RANDOM_TRIGGER","metric":"final_process_solve","sesoi":0.03},
        ],
        "compute_gate":"ADAPTIVE total_ops (including pilot experiments) / control total_ops <= 1.30",
        "decision_rule":"P1 and P2 must pass on BOTH salts (mean >= SESOI, CI low > 0, compute ratio <= 1.30, zero treatment FP), Holm across P1-P3. Otherwise THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED.",
        "pass_verdict":"THIRD_ORDER_MECHANISM_SELECTION_SUPPORTED",
        "fail_verdict":"THIRD_ORDER_MECHANISM_SELECTION_NOT_SUPPORTED",
        "salts":{"A":{"drand_round":d1["round"],"randomness":d1["randomness"],
                       "seeds":seeds_from(d1["randomness"],12,900000,"so3")},
                 "B":{"drand_round":d2["round"],"randomness":d2["randomness"],
                       "seeds":seeds_from(d2["randomness"],12,950000,"so3")}},
        "seed_derivation":"SHA256('so3'||randomness||uint32_be(i))[:4] mod 90000 + offset (A:900000 B:950000)",
        "stopping_rule":"every (arm, seed) once; n=12 per salt; no optional stopping",
        "hashed_files":{f:sha(REPO/f) for f in HASHED},
    }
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
    (OUT/"RSI_SO3_PREREGISTRATION.tsa.txt").write_text(tsa+"\n")
    (OUT/"RSI_SO3_PREREGISTRATION.md").write_text(f"""# RSI-SO-3 PREREGISTRATION

Status: **{STATUS}**

Frozen: {pre['frozen_at']} · rounds A={d1['round']} B={d2['round']} · TSA: {tsa}
SHA-256: `{sha(PRE)}`

## Question

Can CAIN improve the mechanism that decides **when** to add a new
primitive-invention mechanism? The adaptive arm runs a small pilot experiment
over recurrence triggers 1/2/3 and selects the best gain-per-op, then runs the
5-generation discovery loop with that trigger.

## Endpoints

- P1 ADAPTIVE vs FIXED_TRIGGER_1, final process solve, SESOI +0.03.
- P2 ADAPTIVE vs FIXED_TRIGGER_2, +0.03.
- P3 ADAPTIVE vs RANDOM_TRIGGER, +0.03.
- Compute: pilot operations are charged to ADAPTIVE; ratio <= 1.30.

Both salts required; Holm across P1-P3. If it fails, the exact boundary is that
CAIN improves primitive-invention mechanisms (SO-2) but not the selection of
improvement timing (SO-3).
""")
    print("frozen",sha(PRE),tsa)


if __name__=="__main__": main()
