"""Finalize SO-3 files and hashes without touching SO-2 frozen artifacts."""
from __future__ import annotations
import hashlib, json, pathlib, time

OUT=pathlib.Path("/root/cain-studio-platform/CAIN_META_EVOLUTION_2026-12-12")

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def main():
    files=sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in ("SHA256SUMS.txt","MERKLE.json"))
    (OUT/"SHA256SUMS.txt").write_text("\n".join(f"{sha(p)}  {p.relative_to(OUT)}" for p in files)+"\n")
    leaves=[hashlib.sha256((sha(p)+p.name).encode()).hexdigest() for p in files]
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[hashlib.sha256((leaves[i]+leaves[i+1]).encode()).hexdigest() for i in range(0,len(leaves),2)]
    (OUT/"MERKLE.json").write_text(json.dumps({"schema":"cain42.meta.merkle.v1","leaf_count":len(files),
        "root":leaves[0] if leaves else None,"generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())},indent=1)+"\n")
    print("finalized",len(files),"files")

if __name__=="__main__": main()
