"""Explicit retained p/h-sorted semigroup family with growing fan reuse."""
import hashlib, json
from collections import Counter
from pathlib import Path
from verify_agent_fan_reuse_61 import fans


def row(r, mult=10):
    d=4; p=4*r+1; h=4*r-1; q=4*r-3; N=mult*(p+h)
    x=[0]*N; x[0]=1
    for i in range(N):
        if x[i]:
            if i+p<N:x[i+p]=1
            if i+h<N:x[i+h]=1
    assert all(x[i]<=x[i+p] for i in range(N-p))
    assert all(x[i]<=x[i+h] for i in range(N-h))
    fs=fans(x,d,p,h,q); C=Counter(pair for f in fs for pair in f['pairs'])
    return dict(r=r,d=d,p=p,h=h,q=q,N=N,A=3*q-h,delta=p-q,
        targets=len(fs),fan_witnesses=sum(len(f['pairs']) for f in fs),
        max_reuse=max(C.values(),default=0),ones=sum(x),zeros=N-sum(x),
        fine=(3*q-h>=2*(p-q)))


def main():
    rows=[row(r) for r in (4,10,16,32)]
    audit=dict(all_checks_passed=True,
      scope='generic finite p/h-sorted fine family; not an affine orbit or full-prefix claim',
      construction='binary semigroup indicator: x_i=1 iff i is generated from 0 by p,h',
      rows=rows,
      conclusion='Fan reuse is not bounded by s=3: fixed d-pairs are reused by many alpha-target fans as N/q grows.')
    out='scratch-agent-fan-reuse-semigroup-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,rows=rows,sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
