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

rng=Random(471)
counts={'pairMultiplicityCases':0,'weightedLowerCases':0,'literalSuffixCases':0}
for m in range(2,151):
    for q in range(max(3,(m+1)//2|1),m+1,2):
        r=(q-1)//2
        pre={}
        for e in range(1,m+1):
            v,_=fold(e,q);pre.setdefault(v,[]).append(e)
        for v in range(1,r+1):
            assert v in pre and q-v in pre[v]
            assert fold(v,q)[0]==v and fold(q-v,q)[0]==v
            counts['pairMultiplicityCases']+=1
        for _ in range(3):
            tail=tuple(sorted({rng.randrange(1,2*m+2,2) for _ in range(rng.randrange(0,8))},reverse=True))
            word=(q,)+tail
            lhs=sum(action(e,word) for e in range(1,m+1))
            D=sum(fold(e,q)[1] for e in range(1,m+1))
            suffix=sum(action(v,tail) for v in range(1,r+1))
            assert lhs>=D+2*suffix
            counts['weightedLowerCases']+=1
            # Directly compare the exact preimage-weighted identity.
            rhs=D+sum(len(pre.get(v,()))*action(v,tail) for v in pre)
            assert lhs==rhs
            counts['literalSuffixCases']+=1

result={'section':471,'counts':counts,'status':'all_checks_passed',
        'scope':'High-first-gap multiplicity lower only; no asymptotic V bound.'}
Path('scratch-root-high-first-gap-multiplicity-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
