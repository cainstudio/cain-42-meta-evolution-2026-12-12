"""Assemble RSI-SO-4 FINAL results and report."""
from __future__ import annotations
import json,pathlib,time
OUT=pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")
STATUS="AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
def load(n):
    p=OUT/n; return json.loads(p.read_text()) if p.exists() else None
def main():
    A=load("RSI_SO4F_CONFIRM_A.json"); B=load("RSI_SO4F_CONFIRM_B.json"); V=load("RSI_SO4F_INDEPENDENT_VERIFICATION.json")
    if not A or not B: print("missing"); return
    payload={"schema":"cain42.meta.rsi_so4.results.v1",
             "generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
             "status_line":STATUS,"verdict":V["verdict"] if V else "PENDING",
             "prereg_sha256":V["prereg_sha256"] if V else None,
             "salts":{"A":{"n":20,"summary":A["summary"]},"B":{"n":20,"summary":B["summary"]}}}
    (OUT/"RSI_SO4_FINAL_RESULTS.json").write_text(json.dumps(payload,indent=1)+"\n")
    sA,sB=A["summary"],B["summary"]
    md=f"""# RSI-SO-4 FINAL — SUCCESSOR IMPROVER vs PREDECESSOR

Status: **{STATUS}**

## Verdict

**{payload['verdict']}**

## Design

Every arm starts with an **empty primitive library**, the same policy-learning
rule, the same 1200 ops/task and 5 generations. Only the improver's operator
vocabulary differs:

- Predecessor: base operators.
- Successor V5: base + WINDOW_SPAN/LATCH.
- Successor V5+V6: base + WINDOW_SPAN/LATCH + WINDOW_KTH.
- Frozen predecessor and compute-matched random search are controls.

This is the direct earlier-improver versus later-improver test from identical
starting artifacts.

## Salt A

| Arm | Final process solve | Total ops | FP |
|---|---:|---:|---:|
""" + "\n".join(f"| {a} | {s['final_process_solve']:.4f} | {s['total_ops']:.0f} | {s['false_positives']} |" for a,s in sA.items()) + f"""

## Salt B

| Arm | Final process solve | Total ops | FP |
|---|---:|---:|---:|
""" + "\n".join(f"| {a} | {s['final_process_solve']:.4f} | {s['total_ops']:.0f} | {s['false_positives']} |" for a,s in sB.items()) + f"""

## Boundary

A positive verdict supports the claim that the **later improver itself** is
better than the earlier improver from identical starts, under matched compute.
It does not establish third-order selection (SO-3 remains NOT_SUPPORTED), AGI,
Level E, or external replication.
"""
    (OUT/"RSI_SO4_FINAL_REPORT.md").write_text(md)
    print(payload["verdict"])
if __name__=="__main__": main()
