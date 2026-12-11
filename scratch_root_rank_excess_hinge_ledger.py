"""Convex rank-excess hinges and paid unweighted/harmonic regeneration.

Complete passes contract every exact-lag hinge. Concave costs may grow;
their increases are paid by actual losses of higher-span hinge reserves.
For a d-chain fee, only passes with d not dividing g can create it.
"""
from fractions import Fraction as F
from scratch_root_ordinary_divisor_energy_bridge import validate_input,pass_literal


def lag_hinge(x,lag,r):
    validate_input(x)
    if lag<1 or r<0:raise ValueError('positive lag and nonnegative rank threshold required')
    return sum(max(0,x[i]-x[i+lag]-r) for i in range(max(0,len(x)-lag)))


def chain_hinge(x,d,r):
    if d<1 or r<0:raise ValueError('positive gap and nonnegative rank threshold required')
    return sum(lag_hinge(x,a,r) for a in range(d,len(x),d))


def concave_curvatures(phi):
    phi=tuple(map(F,phi))
    if len(phi)<2 or phi[0]!=0:raise ValueError('normalized fee table through a positive rank span required')
    slopes=[phi[i+1]-phi[i] for i in range(len(phi)-1)]
    if any(a<0 for a in slopes) or any(a<b for a,b in zip(slopes,slopes[1:])):
        raise ValueError('nondecreasing concave span fees required')
    return phi[1],{r:2*phi[r]-phi[r-1]-phi[r+1] for r in range(1,len(phi)-1)}


def fee(x,d,phi):
    validate_input(x)
    if len(phi)<len(x):raise ValueError('fee table must cover all possible rank spans')
    return sum((F(phi[x[i]-x[j]]) for i in range(len(x)) for j in range(i+d,len(x),d)
                if x[i]>x[j]),F(0))


def harmonic_table(n):
    out=[F(0)]
    for r in range(1,n):out.append(out[-1]+F(1,r))
    return tuple(out)


def uniform_hinge_mean(n,d,r):
    if any(not isinstance(a,int) for a in [n,d,r]) or n<1 or d<1 or r<0:
        raise ValueError('positive integer size/gap and nonnegative integer threshold required')
    if n<2 or r>=n-1:return F(0)
    q,left=divmod(n,d);pairs=d*q*(q-1)//2+left*q;m=n-r-1
    return F(pairs*m*(m+1)*(m+2),6*n*(n-1))


def actual_history(x,word,phi,cost_weights=None):
    validate_input(x);word=tuple(word);n=len(x);slope,kappa=concave_curvatures(phi)
    support=list(range(1,n))
    if cost_weights is None:cost_weights={d:F(1) for d in set(word) if d<n}
    if any(d<1 or a<0 for d,a in cost_weights.items()):raise ValueError('positive gaps/nonnegative weights needed')
    initial={d:fee(x,d,phi) for d in support};current=tuple(x)
    production={d:F(0) for d in support};foreign={d:F(0) for d in support}
    tail_production={(d,r):0 for d in support for r in range(n-1)}
    tail_foreign={key:0 for key in tail_production}
    tail_initial={(d,r):chain_hinge(x,d,r+1) for d,r in tail_production}
    begin=sum((F(a)*initial.get(d,F(0)) for d,a in cost_weights.items()),F(0))
    paid=F(0);weighted_rebate=F(0);rows=[]
    for g in word:
        oldQ=sum((v-i)**2 for i,v in enumerate(current));out,W,C,B=pass_literal(current,g)
        newQ=sum((v-i)**2 for i,v in enumerate(out))
        gross=F(oldQ-newQ,2*g);rebate=chain_hinge(current,g,1)
        assert W==gross-rebate
        for d in support:
            before=fee(current,d,phi);after=fee(out,d,phi)
            decomposition=slope*chain_hinge(current,d,0)-sum((a*chain_hinge(current,d,r) for r,a in kappa.items()),F(0))
            assert decomposition==before
            increment=max(F(0),after-before);production[d]+=increment
            budget=sum((a*(chain_hinge(current,d,r)-chain_hinge(out,d,r)) for r,a in kappa.items()),F(0))
            assert budget>=0
            if g%d==0:assert after<=before
            else:foreign[d]+=budget
            assert production[d]<=foreign[d]
            for r in range(n-1):
                assert chain_hinge(out,d,r)<=chain_hinge(current,d,r)
                tailbefore=chain_hinge(current,d,r)-chain_hinge(current,d,r+1)
                tailafter=chain_hinge(out,d,r)-chain_hinge(out,d,r+1)
                assert max(0,tailafter-tailbefore)<=chain_hinge(current,d,r+1)-chain_hinge(out,d,r+1)
                tail_production[d,r]+=max(0,tailafter-tailbefore)
                assert tail_production[d,r]<=tail_initial[d,r]-chain_hinge(out,d,r+1)
                if g%d==0:assert tailafter<=tailbefore
                else:tail_foreign[d,r]+=chain_hinge(current,d,r+1)-chain_hinge(out,d,r+1)
                assert tail_production[d,r]<=tail_foreign[d,r]
        paid+=F(cost_weights.get(g,0))*fee(current,g,phi)
        terminal=sum((F(a)*fee(out,d,phi) for d,a in cost_weights.items()),F(0))
        available=begin+sum((F(a)*foreign.get(d,F(0)) for d,a in cost_weights.items()),F(0))-terminal
        assert paid<=available
        weighted_rebate+=rebate
        rows.append(dict(g=g,W=W,C=C,scans=B,gross_rank_span=gross,excess_rebate=rebate))
        current=out
    return dict(output=current,initial=begin,production=production,foreign_hinge_budget=foreign,
                weighted_span_fee_paid=paid,total_excess_rebate=weighted_rebate,
                rank_tail_production=tail_production,rank_tail_foreign_budget=tail_foreign,rows=rows)
