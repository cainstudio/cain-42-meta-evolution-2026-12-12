"""Assemble RSI-SO-3 results and report."""
from __future__ import annotations
import json, pathlib, statistics as st, time

OUT=pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
STATUS="AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"

def load(n):
    p=OUT/n; return json.loads(p.read_text()) if p.exists() else None

def main():
    A=load("RSI_SO3_CONFIRM_A.json"); B=load("RSI_SO3_CONFIRM_B.json"); V=load("RSI_SO3_INDEPENDENT_VERIFICATION.json")
    if not A or not B: print("missing"); return
    payload={"schema":"cain42.meta.rsi_so3.results.v1",
             "generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
             "status_line":STATUS,"verdict":V["verdict"] if V else "PENDING",
             "prereg_sha256":V["prereg_sha256"] if V else None,"salts":{}}
    for salt,d in (("A",A),("B",B)):
        payload["salts"][salt]={"n":len({r["seed"] for r in d["rows"]}),"summary":d["summary"]}
    (OUT/"RSI_SO3_RESULTS.json").write_text(json.dumps(payload,indent=1)+"\n")
    sA,sB=payload["salts"]["A"]["summary"],payload["salts"]["B"]["summary"]
    md=f"""# RSI-SO-3 — CAN CAIN IMPROVE THE MECHANISM THAT CHOOSES IMPROVEMENTS?

Status: **{STATUS}**

## Verdict

**{payload['verdict']}**

This is the third-order boundary test. SO-2 established that CAIN can add new
primitive-invention mechanisms. SO-3 asks whether it can improve the mechanism
that decides **when** to add them.

## Design

The adaptive arm runs a small pilot experiment over recurrence triggers 1/2/3,
selects the best gain-per-op, then runs the same 5-generation discovery loop.
Pilot operations are charged. Fixed-trigger and random-trigger arms are controls.

12 fresh drand seeds per salt; 5 generations; 1200 ops/task.

## Results

### Salt A

| Arm | Final process solve | Gain | Total ops (incl. pilot) | Trigger(s) |
|---|---:|---:|---:|---|
""" + "\n".join(
        f"| {a} | {s['final_process_solve']:.4f} | {s['process_gain']:+.4f} | {s['total_ops']:.0f} | {s['triggers']} |"
        for a,s in sA.items()) + f"""

### Salt B

| Arm | Final process solve | Gain | Total ops (incl. pilot) | Trigger(s) |
|---|---:|---:|---:|---|
""" + "\n".join(
        f"| {a} | {s['final_process_solve']:.4f} | {s['process_gain']:+.4f} | {s['total_ops']:.0f} | {s['triggers']} |"
        for a,s in sB.items()) + f"""

## Interpretation

If the verdict is NOT_SUPPORTED, the exact boundary is:

- **Supported (SO-2):** CAIN can invent and inherit new primitive-invention
  mechanisms, raising process capability (+0.1818/+0.2227).
- **Not supported (SO-3):** CAIN does not yet reliably improve the mechanism
  that chooses *when/how* to improve the improver. The adaptive pilot is noisy
  and does not beat the best fixed trigger.

This is a preserved negative result, not a hidden failure. It means the system
has bounded second-order mechanism evolution but no demonstrated third-order
selection over improvement policies.
"""
    (OUT/"RSI_SO3_REPORT.md").write_text(md)
    print(payload["verdict"])

if __name__=="__main__": main()
