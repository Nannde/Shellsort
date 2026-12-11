from pathlib import Path
from random import Random
import json

def fold(e,q):
    r=(q-1)//2
    d=(e+r)//q
    return ((-1 if d&1 else 1)*(e-q*d),abs(d))

def action(e,word):
    total=0
    for q in word:
        e,a=fold(e,q);total+=a
    return total

def first_data(m,q):
    r=(q-1)//2
    rows=[];mult={}
    D=0
    for e in range(1,m+1):
        r0,a=fold(e,q)
        rows.append((e,r0,a));D+=a
        mult[r0]=mult.get(r0,0)+1
    return rows,mult,D

rng=Random(470)
counts={'randomWeightedIdentities':0,'signedEdgeChecks':0,'oddNWindowChecks':0}
for m in range(1,121):
    for _ in range(80):
        q=rng.randrange(1,2*m+2,2)
        tail=tuple(sorted({rng.randrange(1,2*m+3,2) for _ in range(rng.randrange(0,8))},reverse=True))
        word=(q,)+tail
        rows,mult,D=first_data(m,q)
        lhs=sum(action(e,word) for e in range(1,m+1))
        rhs=D+sum(mult.get(v,0)*action(v,tail) for v in range(-(q-1)//2,(q-1)//2+1))
        assert lhs==rhs
        counts['randomWeightedIdentities']+=1
        for e in range(-m,m+1):
            z,a=fold(e,q);assert abs(z)<=(q-1)//2
            counts['signedEdgeChecks']+=1
for N in range(2,101):
    m=N//2
    for q in range(1,2*m+3,2):
        rows,mult,D=first_data(m,q)
        assert sum(mult.values())==m and D==sum(a for _,_,a in rows)
        counts['oddNWindowChecks']+=1

result={'section':470,'counts':counts,'status':'all_checks_passed',
        'scope':'Exact first-fold weighted occupation identity; no asymptotic bound claimed.'}
Path('scratch-root-weighted-fold-occupation-decomposition-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
