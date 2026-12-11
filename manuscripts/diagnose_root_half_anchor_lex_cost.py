"""Exact selected q-chain costs after one complete half anchor, without full allocation."""
import json,math,random
from functools import lru_cache
from pathlib import Path
from verify_root_fixed_mixer_unweighted_drop import order2,ceildiv


def trial(m,samples=400):
    g=(1<<m)-5;R=m;P=order2(g);n=m+ceildiv(m*m-m,P)*P;M=1<<n
    r=math.ceil(max(128,16*n*math.log(2)/math.log(n*math.log(2))))
    a=ceildiv(M-28*r,32*r*g);ell=7+8*a*g;q=M-ell;N=q*R;h=3*M//2
    rng=random.Random(20261011+m)
    source=lambda i:(i%g,i)
    @lru_cache(maxsize=256)
    def chain(root):return sorted(source(i) for i in range(root,N,h))
    def value(i):return chain(i%h)[i//h]
    roots=set(rng.randrange(q) for _ in range(samples));rows=[]
    for root in sorted(roots):
        x=[source(i) for i in range(root,N,q)];y=[value(i) for i in range(root,N,q)]
        W=lambda z:sum(z[i]>z[j] for i in range(len(z)) for j in range(i+1,len(z)))
        rows.append([W(x),W(y)])
    return dict(m=m,g=g,n=n,R=R,anchor_residue=h%g,sampled_chains=len(rows),
        sampled_shifts_before=sum(v[0] for v in rows),sampled_shifts_after=sum(v[1] for v in rows),
        max_after=max(v[1] for v in rows),after_inversions_per_entry=sum(v[1] for v in rows)/(len(rows)*R),
        scope='Exact independently sorted anchor chains for selected roots only; not complete-pass cost bound.')


def main():
    rows=[trial(m) for m in [5,7,9,12,16,24]]
    result=dict(diagnostic_only=True,rows=rows)
    Path('scratch-root-half-anchor-lex-cost-diagnostic.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
