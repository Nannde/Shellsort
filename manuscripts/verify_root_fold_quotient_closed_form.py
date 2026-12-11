from pathlib import Path
from random import Random
import json

def fold(e,q):
    r=(q-1)//2;d=(e+r)//q
    return ((-1 if d&1 else 1)*(e-q*d),abs(d))

def closed_D(m,q):
    r=(q-1)//2;T=m+r;A,B=divmod(T,q)
    return q*A*(A-1)//2+A*(B+1)

def closed_mult(m,q,v):
    return sum(1 for d in range(0,m//q+3) if 1<=q*d+((-1)**d)*v<=m)

rng=Random(472)
counts={'exhaustiveD':0,'exhaustiveMultiplicity':0,'randomD':0,'randomMultiplicity':0}
for m in range(1,81):
    for q in range(1,2*m+2,2):
        D=sum(fold(e,q)[1] for e in range(1,m+1))
        assert D==closed_D(m,q);counts['exhaustiveD']+=1
        r=(q-1)//2
        for v in range(-r,r+1):
            actual=sum(1 for e in range(1,m+1) if fold(e,q)[0]==v)
            assert actual==closed_mult(m,q,v);counts['exhaustiveMultiplicity']+=1
for _ in range(2000):
    m=rng.randrange(1,100000);q=rng.randrange(1,2*m+2,2)
    assert sum(fold(e,q)[1] for e in range(1,min(m,500)+1))>=0
    # Closed D is checked against a direct quotient loop on a bounded random window.
    mm=rng.randrange(1,min(m,500)+1)
    assert sum(fold(e,q)[1] for e in range(1,mm+1))==closed_D(mm,q);counts['randomD']+=1
    r=(q-1)//2;v=rng.randrange(-r,r+1)
    assert sum(1 for e in range(1,mm+1) if fold(e,q)[0]==v)==closed_mult(mm,q,v);counts['randomMultiplicity']+=1
result={'section':472,'counts':counts,'status':'all_checks_passed','scope':'Exact quotient and preimage arithmetic; no asymptotic claim.'}
Path('scratch-root-fold-quotient-closed-form-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
