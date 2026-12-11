"""Independent finite audit of the digit/scan counting proof."""
from pathlib import Path
from itertools import combinations
import hashlib,json,random

def fold(e,q):
    d=(e+(q-1)//2)//q
    return (-1 if d%2 else 1)*(e-q*d),d

def trace(e,word):
    ds=[];edges=[e]
    for q in word:
        e,d=fold(e,q);ds.append(d);edges.append(e)
    return e,ds,edges

def fee(e,word):return sum(abs(d) for d in trace(e,word)[1])
def worst(m,word):
    s=0;best=0;where=0
    for j in range(1,m+1):
        a=fee(j,word);s+=a;v=s+(m-j)*a
        if v>best:best,where=v,j
    return best,where

def array_from_color(colors):
    n=len(colors);x=[None]*n;a=b=0
    for rank,c in enumerate(colors):
        if c=='A':x[2*a]=rank;a+=1
        else:x[2*b+1]=rank;b+=1
    return x

def insertion(x,word):
    y=x.copy();w=c=0;per=[]
    for q in word:
        sw=sc=0
        for i in range(q,len(y)):
            v=y[i];j=i
            while j>=q:
                sc+=1
                if y[j-q]<=v:break
                y[j]=y[j-q];j-=q;sw+=1
            y[j]=v
        w+=sw;c+=sc;per.append((q,sw,sc))
    return y,w,c,per

def main():
    counts=dict(words=0,trajectories=0,code_pairs=0,actual_witnesses=0,scan_checks=0,signed_inverse=0)
    rng=random.Random(20261011)
    cases=[]
    for n in range(8,25):
        odd=list(range(3,n,2))
        for mask in range(1<<len(odd)):
            word=tuple(reversed([q for i,q in enumerate(odd) if mask>>i&1]))+(1,)
            cases.append((n,word))
    for n in [32,63,64,127,128,256,511,512]:
        for _ in range(70):
            word=tuple(q for q in range(n-1 if n%2==0 else n-2,2,-2) if rng.random()<.13)+(1,)
            cases.append((n,word))
    for n,word in cases:
        counts['words']+=1;m=n//2;M=m//2
        relevant=tuple(q for q in word if q<=m);p=len(relevant)
        K=max(fee(e,word) for e in range(1,M+1));codes=set()
        for e in range(1,M+1):
            end,ds,edges=trace(e,relevant)
            assert end==0 and all(abs(b)<=abs(a) for a,b in zip(edges,edges[1:]))
            assert fee(e,word)==sum(abs(d) for d in ds)<=K
            z=0
            for q,d in reversed(list(zip(relevant,ds))):
                z=q*d+(-1 if d%2 else 1)*z
                counts['signed_inverse']+=1
            assert z==e
            code=tuple(symbol for i,d in enumerate(ds,1) for symbol in [(i if d>0 else -i)]*abs(d))
            code=code+(0,)*(K-len(code))
            assert len(code)==K and code not in codes
            codes.add(code);counts['trajectories']+=1
        counts['code_pairs']+=len(codes)
        assert M<=(2*p+1)**K
        value,j=worst(m,word)
        assert value>=(m-M)*K
        x=array_from_color('B'*j+'AB'*(m-j)+'A'*(j+n%2))
        y,w,c,per=insertion(x,word)
        assert y==list(range(n)) and w==value and c>=w and c>=m*p
        for q,sw,sc in per:
            assert sc>=max(0,n-q)
            counts['scan_checks']+=1
        counts['actual_witnesses']+=1
    for q in range(1,100,2):
        for e in range(-150,151):
            u,d=fold(e,q)
            assert abs(u)<=abs(e) and e==q*d+(-1 if d%2 else 1)*u
            counts['signed_inverse']+=1
    names=['scratch-root-two-sorted-digit-scan-lower.md','verify_root_two_sorted_digit_scan_lower.py']
    out=dict(all_checks_passed=True,checks=counts,hashes={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in names},scope='Finite interface audit; asymptotic lower from injective digit code and scan split.',lean_verified=False)
    Path('scratch-root-two-sorted-digit-scan-lower-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out))
if __name__=='__main__':main()
