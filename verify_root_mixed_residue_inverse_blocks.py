"""Direct window construction plus actual finite insertion; no inherited mapper."""
from pathlib import Path
from math import gcd
import random,json,hashlib


def value(x,i):
    r=len(x)
    return x[i%r]+r*(i//r)


def T(r,q,i):
    g=gcd(r,q);m=r//g
    if m==1:return i
    u=i%g;s=(pow(q//g,-1,m)*((i-u)//g))%m
    return i+q*(m-1-2*s)


def construct(r,qs):
    x=tuple(range(r));D=0;hist=[]
    for q in qs:
        m=r//gcd(q,r)
        assert m>1 and q>2*D
        assert all(value(x,i+q)>x[i] for i in range(r))
        y=tuple(value(x,T(r,q,i)) for i in range(r))
        assert len({v%r for v in y})==r
        assert tuple(value(y,T(r,q,i)) for i in range(r))==x
        assert all(T(r,q,T(r,q,i))==i for i in range(-r,2*r))
        D+=(m-1)*q
        assert all(abs(y[i]-i)<=D for i in range(r))
        hist.append((q,m,x,y));x=y
    return x,D,hist


def insert(x,q):
    y=list(x);w=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q and y[j-q]>v:y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w


def main():
    rng=random.Random(20261011301)
    checks=dict(window_stages=0,coprime_stages=0,noncoprime_stages=0,
                finite_histories=0,actual_passes=0,inert_passes=0,
                core_equalities=0,actual_moves=0,envelope_sites=0)
    for r in range(2,41):
        qs=[];D=0
        for j in range(18):
            q=2*D+1+rng.randrange(1,2*r+1)
            while q%r==0:q+=1
            qs.append(q);D+=(r//gcd(r,q)-1)*q
        _,_,hist=construct(r,qs)
        for q,m,_,_ in hist:
            checks['window_stages']+=1
            checks['coprime_stages']+=gcd(q,r)==1
            checks['noncoprime_stages']+=gcd(q,r)>1
    rows=[]
    for r,qs in [(3,[1,7,43]),(4,[1,8+2,91]),(5,[1,11,113]),
                 (6,[1,14,113]),(8,[1,18,129]),(9,[1,20,408])]:
        window,D,hist=construct(r,qs);L=len(qs);n=17*L*D+11
        x=[value(window,i) for i in range(n)]
        assert all(x[i]<x[i+r] for i in range(n-r))
        B=0;W=0
        for q,m,post,pre in reversed(hist):
            for gap in (2*D+1,3*r):
                z,w=insert(x,gap);assert z==x and w==0
                checks['inert_passes']+=1
            assert all(x[i]==value(pre,i) for i in range(B,n-B))
            y,w=insert(x,q)
            assert 2*w>=(m-1)*(n-2*B-2*(m-1)*q)
            assert 4*w>=(m-1)*n
            assert all(abs(v-i)<=D for i,v in enumerate(y))
            checks['envelope_sites']+=n
            B+=4*D
            for i in range(B,n-B):
                assert y[i]==value(post,i)
                checks['core_equalities']+=1
            x=y;W+=w;checks['actual_passes']+=1
        assert x==sorted(x)
        assert 4*W>=n*sum(m-1 for q,m,_,_ in hist)
        checks['finite_histories']+=1;checks['actual_moves']+=W
        rows.append(dict(r=r,gaps=qs,n=n,D=D,moves=W))
    # The envelope claim is not special to the constructed source.
    for n in range(3,30):
        for trial in range(3):
            x=list(range(n));rng.shuffle(x)
            D=max(abs(v-i) for i,v in enumerate(x))
            for q in (1,2,3,n//2+1):
                y,w=insert(x,q)
                assert all(abs(v-i)<=D for i,v in enumerate(y))
                checks['envelope_sites']+=n
    root=Path(__file__).resolve().parent
    names=['scratch-root-mixed-residue-inverse-blocks.md','verify_root_mixed_residue_inverse_blocks.py']
    result=dict(all_checks_passed=True,checks=checks,finite_rows=rows,
                required_separation='q_j > 2 sum_(i<j)(r/gcd(r,q_i)-1)*q_i',
                arbitrary_unaccounted_passes_allowed=False,unrestricted_optimality_claimed=False,
                lean_verified=False,hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-mixed-residue-inverse-blocks-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='finite_rows'}))


if __name__=='__main__':main()
