"""Independent exact rank-value transport audit. No frozen dependency writes."""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import math
import random

ROOT=Path(__file__).resolve().parent
STABLE=[
    'scratch-agent-actual-support-spectral-61.md',
    'verify_agent_actual_support_spectral_61.py',
    'scratch-agent-actual-support-spectral-audit-61.json',
    'scratch-agent-weighted-positive-phase-boundary-budget-61.md',
    'scratch-agent-coset-quasiuniform-long-insertion-61.md',
    'scratch-agent-frequency-two-full-prefix-drop-counterfamily-61.md',
    'verify_agent_frequency_two_full_prefix_drop_61.py',
    'scratch-agent-frequency-two-full-prefix-drop-audit-61.json',
]
VOLATILE=['scratch-chebyshev-prime-weighted-critical-refresh.md','README.md',
          '40-proved-results-and-prior-art-ledger.md']

def digest(paths):
    return {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}

def ranks(n,g,lam):
    indices=sorted(range(n),key=lambda i:(lam*i%g,i))
    result=[0]*n
    for a,i in enumerate(indices):result[i]=a
    return result

def pass_sort(x,v):
    y=x.copy()
    for r in range(min(v,len(x))):y[r::v]=sorted(x[r::v])
    return y

def ceiling(a,b):return (a+b-1)//b

def span_check(x,g,lam,v):
    n=len(x);l=n-v;a=lam*v%g;alpha=F(a,g)
    inverted=[i for i in range(l) if x[i]>x[i+v]]
    span=sum(x[i]-x[i+v] for i in inverted)
    assert len(inverted)>=a*(l//g)
    for i in inverted:
        assert lam*i%g>=g-a
        floor_bound=(n//g)*(g-a)-ceiling(v,g)
        assert x[i]-x[i+v]>=floor_bound
        assert x[i]-x[i+v]>=n*(1-alpha)-(g-a)-ceiling(v,g)
    fine=l*n*alpha*(1-alpha)-n*g*(1-alpha)-l*((g-a)+ceiling(v,g))
    uniform=l*n*alpha*(1-alpha)-2*n*g-F(n*n,g)-n
    assert span>=fine>=uniform
    return span,len(inverted)

def exact_source_checks():
    cases=edges=nonpositive=0
    for g in range(3,20):
        for lam in range(1,min(g,5)):
            if math.gcd(lam,g)!=1:continue
            for n in sorted(set([g-1,g,g+1,2*g+3,5*g+7])):
                x=ranks(n,g,lam)
                counts=[sum(lam*i%g==c for i in range(n)) for c in range(g)]
                assert set(counts)<={n//g,ceiling(n,g)}
                prefix=[sum(counts[:c]) for c in range(g)]
                assert all(x[i]==prefix[lam*i%g]+i//g for i in range(n))
                for v in range(1,n):
                    span,count=span_check(x,g,lam,v)
                    edges+=count
                    nonpositive+=(n//g)*(g-lam*v%g)-ceiling(v,g)<=0
                    cases+=1
    return dict(source_gap_cases=cases,exact_source_inversion_spans=edges,
                nonpositive_edge_lower_cases=nonpositive)

def actual_prefix_checks():
    rng=random.Random(6111)
    cases=atomic=0;rows=[]
    for trial in range(100):
        n=rng.randrange(20,100);g=rng.choice([5,7,9,11,15,17]);lam=rng.choice([1,2,4])
        if math.gcd(lam,g)!=1:continue
        x=ranks(n,g,lam);y=x.copy();old=[]
        for v in sorted(rng.sample(range(1,n),min(6,n-1)),reverse=True):
            y=pass_sort(y,v);old.append(v)
            transport=sum(abs(a-b) for a,b in zip(x,y))
            weights=[F(j+1,len(old)*(len(old)+1)//2) for j in range(len(old))]
            assert sum(weights)==1
            charged=F(0)
            for h,p in zip(old,weights):
                assert all(y[i]<y[i+h] for i in range(n-h))
                span,_=span_check(x,g,lam,h)
                charged+=p*span
                for i in range(n-h):
                    if x[i]>x[i+h]:
                        assert x[i]-x[i+h]<=abs(x[i]-y[i])+abs(x[i+h]-y[i+h])
                        atomic+=1
            assert 2*transport>=charged
            # Audit unnormalized trimmed subsets, retaining original weights.
            good=[(h,p) for h,p in zip(old,weights) if h<=F(3*n,4)]
            assert 2*transport>=sum(p*span_check(x,g,lam,h)[0] for h,p in good)
            cases+=1
        if trial<5:rows.append(dict(N=n,g=g,lambda_=lam,old_gaps=old,
                                    actual_rank_L1=transport))
    return dict(actual_prefix_states=cases,individual_edge_transport_checks=atomic,
                example_actual_orbits=rows)

def rational_constants():
    checks=0
    for delta in [F(1,2),F(1,4),F(1,16),F(1,257)]:
        eps=delta/16;r=ceiling(16*delta.denominator,delta.numerator)
        tau=2*eps+F(2,r);residual=delta/2
        circular_lower=(delta-tau-residual)/20
        assert circular_lower>=delta/80
        assert eps*circular_lower/2>=delta*delta/2560
        for g in [3,17,255]:
            for n in [g+1,5*g+3,100*g+7]:
                error=2*n*g+F(n*n,g)+n
                assert error/2==n*g+F(n*n,2*g)+F(n,2)
                checks+=1
    return checks

def sine_diagnostics():
    cases=0
    for ai in range(101):
        alpha=ai/100
        assert math.sin(math.pi*alpha)**2<=10*alpha*(1-alpha)+1e-12
        for ri in range(-20,21):
            r=ri/31
            assert math.sin(math.pi*(alpha-r))**2<=20*alpha*(1-alpha)+20*r*r+1e-12
            cases+=1
    return cases

def arithmetic_certificates():
    rows=[]
    for m in [128,256,512,1024]:
        g=(1<<m)-5;nmin=F(3*m*(1<<(m*m)),4)
        error=F(g)/nmin+F(1,2*g)+F(1)/(2*nmin)
        threshold=F(1,5120*m**8)
        assert error<threshold
        assert 64000*m**3<=(1<<m)
        # Independent support corollary separation from section260 sparse bound.
        support=F(1,2560*m**8)-F(g)/(2*nmin)
        sparse=140*m*((m-1).bit_length()+1)*(F(1,g)+F(1)/nmin)
        assert support>sparse
        rows.append(dict(m=m,rank_transport_correction_below_half_leading_term=True,
                         fitting_support_strictly_exceeds_section260_sparse_upper=True,
                         fixed_residual_integer_condition=True,
                         scope='Conditional exact arithmetic; no existence/cutoff claim for a tested window.'))
    # Formal profile/fitting inequality is checked on rational surrogate t/(4ln2).
    fitting=0
    for m in range(3,300):
        for b in range(8):
            for j in range(4):
                if 2**(b+j+1)>=m:continue
                # For t/(4ln2)<b+1, 2t<8ln2(b+1) and delta^2>2^-8(b+1)>m^-8.
                assert F(1,2**(8*(b+1)))>F(1,m**8)
                fitting+=1
    return rows,fitting

def physical_distinction():
    x=[2,3,1,0];y=pass_sort(x,3)
    transport=sum(abs(a-b) for a,b in zip(x,y))
    initial={rank:i for i,rank in enumerate(x)}
    current={rank:i for i,rank in enumerate(y)}
    physical=sum(abs(initial[r]-current[r]) for r in initial)
    assert y==[0,3,1,2] and transport==4 and physical==6
    return dict(source=x,complete_gap=3,actual_output=y,rank_position_L1=transport,
                physical_token_L1=physical)

def main():
    frozen=digest(STABLE);volatile=digest(VOLATILE)
    report=dict(scope='Actual rank-position L1 lower; no physical-motion identity or sorting-cost upper.',
                exact_source=exact_source_checks(),actual_prefix=actual_prefix_checks(),
                exact_weighted_constants=rational_constants(),
                sine_diagnostic_grid_cases=sine_diagnostics(),
                metric_distinction=physical_distinction())
    report['conditional_arithmetic_certificates'],report['exact_profile_fitting_cases']=arithmetic_certificates()
    assert frozen==digest(STABLE)
    assert volatile==digest(VOLATILE)
    report['frozen_dependencies_sha256']=frozen
    report['all_frozen_dependencies_unchanged']=True
    report['manuscript_and_indexes_readonly_within_run']=True
    report['new_note_sha256']=hashlib.sha256((ROOT/'scratch-agent-rank-transport-spectral-61.md').read_bytes()).hexdigest()
    report['new_verifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (ROOT/'scratch-agent-rank-transport-spectral-audit-61.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='frozen_dependencies_sha256'},indent=2))

if __name__=='__main__':main()
