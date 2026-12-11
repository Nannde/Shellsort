from pathlib import Path
from random import Random
import json

def fold(e,q):
    r=(q-1)//2;d=(e+r)//q
    return ((-1 if d&1 else 1)*(e-q*d),abs(d))

def signed_action(e,word):
    total=0
    for q in word:
        e,a=fold(e,q);total+=a
    return total

def profile(m,word):
    return [signed_action(e,word) for e in range(m+1)]

rng=Random(474)
counts={'exhaustiveLayers':0,'functionalChecks':0,'randomLayers':0}
for m in range(1,101):
    for q in range(1,2*m+2,2):
        r=(q-1)//2
        for _ in range(3):
            tail=tuple(sorted({rng.randrange(1,2*m+2,2) for _ in range(rng.randrange(0,8)) if rng.randrange(1,2*m+2,2)<q},reverse=True))
            full=(q,)+tail
            A=profile(m,full);B={v:signed_action(v,tail) for v in range(-r,r+1)}
            for e in range(1,m+1):
                d=(e+r)//q;s=e-d*q
                assert -r<=s<=r
                assert A[e]==d+B[((-1)**d)*s]
                counts['exhaustiveLayers']+=1
            pref=0;V=0
            for j in range(1,m+1):
                pref+=A[j];V=max(V,pref+(m-j)*A[j])
            assert V>=max(A[1:])
            counts['functionalChecks']+=1
for _ in range(10000):
    m=rng.randrange(1,2000);q=rng.randrange(1,2*m+2,2);r=(q-1)//2
    tail=tuple(sorted({rng.randrange(1,max(2,q),2) for _ in range(rng.randrange(0,12))},reverse=True))
    full=(q,)+tail;A=profile(m,full);B={v:signed_action(v,tail) for v in range(-r,r+1)}
    for e in range(1,m+1):
        d=(e+r)//q;s=e-d*q
        assert A[e]==d+B[((-1)**d)*s]
    counts['randomLayers']+=1
result={'section':474,'counts':counts,'status':'all_checks_passed','scope':'Exact all-quotient profile stitching; no asymptotic bound.'}
Path('scratch-root-all-quotient-profile-stitching-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
