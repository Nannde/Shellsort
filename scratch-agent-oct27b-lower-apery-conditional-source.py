"""Exact-Apéry adaptation of prior section384's conditional subset selector.

Not a new basic random-subset/conditional-expectation mechanism. This fresh
checker uses the exact a_r costs and R-breakpoint formulation of the AR note.
"""
from fractions import Fraction
from collections import Counter
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json

spec=spec_from_file_location('ar','scratch-agent-oct27b-lower-apery-random-subset-source.py')
ar=module_from_spec(spec); spec.loader.exec_module(ar)


def kernels(a,R):
    m=len(a); breaks=sorted({0,R}|{x for x in a if 0<=x<R}); terms=Counter()
    for left,right in zip(breaks,breaks[1:]):
        balls=[sum(1<<s for s in range(m) if a[(r-s)%m]<=left) for r in range(m)]
        width=right-left
        for b in balls: terms[b]+=width*m
        for b in balls:
            for c in balls: terms[b|c]-=width
    return [(mask,2*coefficient) for mask,coefficient in terms.items() if coefficient]


def expected_numerator(terms,included,unassigned,d):
    u=unassigned.bit_count()
    powers=[(d-1)**k*d**(u-k) for k in range(u+1)]
    return sum(coef*powers[(mask&unassigned).bit_count()]
               for mask,coef in terms if not (mask&included))


def choose_height(a,R):
    m=len(a); J=(m-1).bit_length()+1; terms=kernels(a,R); full=(1<<m)-1
    choices=[]
    for j in range(1,J+1):
        d=1<<j
        numerator=expected_numerator(terms,0,full,d)
        choices.append((Fraction(numerator,m*m*d**m),j))
    initial,j=max(choices)
    assert sum((x for x,j in choices),Fraction())>=Fraction(R,16)
    assert initial>=Fraction(R,16*J)
    d=1<<j; included=0; unassigned=full; previous=initial
    for r in range(m):
        newunassigned=unassigned^(1<<r)
        n1=expected_numerator(terms,included|(1<<r),newunassigned,d)
        n0=expected_numerator(terms,included,newunassigned,d)
        if n1>=n0: included|=1<<r; n=n1
        else: n=n0
        unassigned=newunassigned
        current=Fraction(n,m*m*d**unassigned.bit_count())
        assert current>=previous
        previous=current
    T=[r for r in range(m) if included>>r&1]; f=ar.height(a,T,R)
    assert ar.spread(f)==previous>=initial
    return dict(j=j,T=T,height=f,initial_expectation=[initial.numerator,initial.denominator],
                final_spread=[previous.numerator,previous.denominator],kernel_terms=len(terms),
                distinct_breakpoints=len({0,R}|{x for x in a if 0<=x<R}))


def main():
    cases=[[m,m+1] for m in range(2,10)]+[[m]+list(range(m+1,2*m)) for m in range(2,10)]
    cases += [[3,10**60+1],[5,10**60+1],[7,10**60+1],[11,10**60+1],[15,10**60+1]]
    rows=[]
    for gens in cases:
        a=ar.apery(gens) if max(gens)<10**25 else None
        if a is None:
            # Exact one-nonzero-generator Apéry formula avoids any inf sentinel.
            m=min(gens); z=max(gens); a=[0]*m
            for t in range(m): a[(t*z)%m]=t*z
        R=max(1,max(a)//4); row=choose_height(a,R)
        m=len(a)
        if m<=9:
            best=max(ar.spread(ar.height(a,[r for r in range(m) if mask>>r&1],R)) for mask in range(1<<m))
            final=Fraction(*row['final_spread']); assert final<=best
        rows.append(dict(gens=gens,m=m,R=R,apery=a,**row))
    out=dict(scope='Exact conditional-expectation realization of AR spread; no old checker runs, no dependence on numeric R loops.',cases=len(rows),rows=rows)
    Path('scratch-agent-oct27b-lower-apery-conditional-source-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(cases=len(rows),max_m=max(x['m'] for x in rows),
                         max_height_digits=max(len(str(x['R'])) for x in rows),
                         conditional_steps=sum(x['m'] for x in rows),max_kernel_terms=max(x['kernel_terms'] for x in rows))))


if __name__=='__main__': main()
