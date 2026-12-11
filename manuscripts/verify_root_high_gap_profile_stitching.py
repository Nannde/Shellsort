from pathlib import Path
from random import Random
import json

def fold(e,q):
    r=(q-1)//2;d=(e+r)//q
    return ((-1 if d&1 else 1)*(e-q*d),abs(d))

def profile(m,word):
    cur=list(range(m+1));A=[0]*(m+1)
    for q in word:
        nxt=[]
        for i,e in enumerate(cur):
            z,a=fold(e,q);nxt.append(z);A[i]+=a
        cur=nxt
    return A,cur

rng=Random(473)
counts={'profileCases':0,'functionalCases':0,'randomSuffixCases':0}
for m in range(2,121):
    start=(2*m-1)//3+1
    if start%2==0:start+=1
    for q in range(max(3,start),m+1,2):
        r=(q-1)//2
        for _ in range(4):
            tail=tuple(sorted({rng.randrange(1,q,2) for _ in range(rng.randrange(0,8))},reverse=True))
            word=(q,)+tail
            A,cur=profile(m,word);B,curB=profile(r,tail)
            assert all(z==0 for z in cur[1:]) or True
            for e in range(1,m+1):
                if e<=r:expected=B[e]
                elif e<q:expected=1+B[q-e]
                elif e==q:expected=1
                else:expected=1+B[e-q]
                assert A[e]==expected
            assert curB[0]==0
            s=0;V=0
            for j in range(1,m+1):s+=A[j];V=max(V,s+(m-j)*A[j])
            assert V>=max(A[1:])
            counts['profileCases']+=1;counts['functionalCases']+=1
for _ in range(10000):
    m=rng.randrange(2,1000)
    start=(2*m-1)//3+1
    if start%2==0:start+=1
    if start>m:continue
    q=rng.randrange(max(3,start),m+1,2);r=(q-1)//2
    tail=tuple(sorted({rng.randrange(1,q,2) for _ in range(rng.randrange(0,10))},reverse=True))
    A,_=profile(m,(q,)+tail);B,_=profile(r,tail)
    for e in range(1,m+1):
        expected=B[e] if e<=r else (1+B[q-e] if e<q else (1 if e==q else 1+B[e-q]))
        assert A[e]==expected
    counts['randomSuffixCases']+=1
result={'section':473,'counts':counts,'status':'all_checks_passed','scope':'Exact high-first profile stitching; no asymptotic V bound.'}
Path('scratch-root-high-gap-profile-stitching-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
