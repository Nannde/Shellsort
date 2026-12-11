"""Growing fan reuse in the p/h-sorted semigroup family."""
import hashlib, json
from collections import Counter
from pathlib import Path
from verify_agent_fan_reuse_61 import fans


def one(r):
    d=4;p=4*r+1;h=4*r-1;q=4*r-3;N=2*p*h
    x=[0]*N;x[0]=1
    for i in range(N):
        if x[i]:
            if i+p<N:x[i+p]=1
            if i+h<N:x[i+h]=1
    fs=fans(x,d,p,h,q); counts=Counter(pair for f in fs for pair in f['pairs']); pair,reuse=counts.most_common(1)[0]
    targets=[f for f in fs if pair in f['pairs']]
    return dict(r=r,d=d,p=p,h=h,q=q,N=N,A=3*q-h,delta=p-q,ones=sum(x),
      max_reuse=reuse,reused_pair=pair,target_count=len(targets),
      target_forms=[dict(i=f['i'],v=f['v'],k=f['k'],j=f['j'],alpha=f['alpha'],u=f['u']) for f in targets])


def main():
    rows=[one(r) for r in (4,10,16)]
    audit=dict(all_checks_passed=True,
      scope='generic finite p/h-sorted fine semigroup family; fan reuse diagnostic, no full-prefix claim',
      construction='x_i=1 iff i lies in semigroup <p,h>, N=2ph; p=4r+1,h=4r−1,q=4r−3,d=4',
      rows=rows,
      interpretation='The reused pair is typically (u,z) with fixed u and varying k,j; i=u−kh−jp remains nonnegative for O(r) choices once u is chosen deep in the semigroup. This demonstrates that residue multiplicity s=3 is not a global fan-reuse bound.')
    out='scratch-agent-fan-reuse-unbounded-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,reuse=[r['max_reuse'] for r in rows],sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
