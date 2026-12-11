"""Exact algebra plus literal chronological finite-orbit audit."""
from pathlib import Path
import hashlib,json

BASE=[(0,1,2,3),(3,-2,1,4),(6,7,0,-7),(17,-28,-1,18)]
VE=(52,44,-12,-84);VO=(52,-84,-12,44)
def val(x,i):return x[i%4]+4*(i//4)
def stable(x,h):return all(val(x,i+h)>x[i] for i in range(4))
def invmatch(x,q,starts):
    sig={r:1 for r in starts}
    for r in starts:sig[(r+q)%4]=-1
    return tuple(val(x,i+sig[i]*q) for i in range(4))
def closed(R):
    s,b=divmod(R,4);factor=3**b*(81**s-1)//80;V=VE if b%2==0 else VO
    return tuple(BASE[b][i]+factor*V[i] for i in range(4))
def build(R):
    x=BASE[0];history=[]
    for j in range(R):
        q=3**j;U=invmatch(x,q,(0,2));history.append((q,(0,2),x,U))
        starts=(0,3) if j%2==0 else (0,1)
        y=invmatch(U,2*q,starts);history.append((2*q,starts,U,y));x=y
    return x,history

def one(x,q):
    y=x.copy();w=c=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q:
            c+=1
            if y[j-q]<=v:break
            y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w,c

def strip(n):
    q=1;g=[]
    while q<n:
        g.append(q)
        if 2*q<n:g.append(2*q)
        q*=3
    return tuple(sorted(g,reverse=True))

def main():
    checks=dict(algebra_levels=0,infinite_passes=0,finite_words=0,finite_passes=0,core_site_equalities=0,actual_gross_moves=0)
    x=BASE[0]
    for R in range(1001):
        assert x==closed(R) and sum(x)==6 and len({v%4 for v in x})==4
        assert stable(x,4) and stable(x,3**R)
        checks['algebra_levels']+=1
        q=3**R;U=invmatch(x,q,(0,2));starts=(0,3) if R%2==0 else (0,1)
        y=invmatch(U,2*q,starts)
        assert stable(U,2*q) and stable(U,3*q)
        assert invmatch(U,q,(0,2))==x and invmatch(y,2*q,starts)==U
        checks['infinite_passes']+=2;x=y
    rows=[]
    for R in range(1,8):
        p=3**R;window,history=build(R)
        for mult in (16,32,64):
            n=mult*p;x=[val(window,i) for i in range(n)]
            assert all(x[i]<x[i+p] for i in range(n-p))
            word=strip(n);sw=sc=0;B=0;steps=[];expected={q:(post,pre) for q,starts,post,pre in history}
            for q in word:
                old=x;x,w,c=one(x,q);sw+=w;sc+=c;checks['finite_passes']+=1
                assert c>=w+max(0,n-2*q) and c<=w+max(0,n-q)
                if q>=p:
                    assert w==0 and x==old
                else:
                    post,pre=expected[q]
                    assert all(old[i]==val(pre,i) for i in range(B,n-B))
                    assert w>=n//2-B-q
                    B+=q
                    for i in range(B,n-B):
                        assert x[i]==val(post,i);checks['core_site_equalities']+=1
                    steps.append((q,w,B))
            assert x==sorted(x)
            assert sw>=R*n-3*R*(p-1)
            assert sw<=len(word)*n//2
            assert sc>=len(word)*n+sw-2*sum(word)
            checks['finite_words']+=1;checks['actual_gross_moves']+=sw
            rows.append(dict(R=R,n=n,moves=sw,comparisons=sc,stages=steps,proved_lower=R*n-3*R*(p-1)))
    names=['scratch-root-four-affine-strip-attainer.md','verify_root_four_affine_strip_attainer.py']
    out=dict(all_checks_passed=True,checks=checks,finite_rows=rows,hashes={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names},scope='One fixed two-column strip family; no arbitrary-word optimality claim.',lean_verified=False)
    Path('scratch-root-four-affine-strip-attainer-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps({k:v for k,v in out.items() if k!='finite_rows'}))
if __name__=='__main__':main()
