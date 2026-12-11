"""Independent rational audit of the canonical-phase first-moment budget."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
import hashlib, json, random

NOTE='scratch-root-linear-positive-phase-budget.md'
SCRIPT='verify_root_linear_positive_phase_budget.py'
OUT='scratch-root-linear-positive-phase-budget-audit.json'
def ceildiv(a,b):return (a+b-1)//b

def main():
    rng=random.Random(261265)
    counts=dict(cases=0,phase_identities=0,ceiling_bounds=0,band_moment_bounds=0)
    for case in range(1500):
        g=rng.randrange(3,102,2)
        lam=rng.randrange(1,g)
        S=1<<rng.randrange(g.bit_length(),g.bit_length()+5)
        b=case%6
        N=(S<<(b+1))+rng.randrange(0,5*S)
        R=F(N,S);C=S%g;u=lam*(S//g)
        assert 1<=u<S
        sizes=[rng.randrange(1,10) for k in range(b+1)]
        rmin=min(sizes)
        Z=sum((F(1,(1<<k)*(k+1)**2) for k in range(b+1)),F(0))
        weights=[F(1,(1<<k)*(k+1)**2)/Z for k in range(b+1)]
        H=0;weighted_moment=F(0);weighted_linear=F(0)
        for k,r in enumerate(sizes):
            left=S<<k;right=S<<(k+1)
            # Repeated selections are allowed in this algebraic stress audit.
            vs=[rng.randrange(left,right) for _ in range(r)]
            phases=[lam*v%g for v in vs]
            Hk=sum(a*(ceildiv(N,v)-1) for v,a in zip(vs,phases))
            Ak=sum(phases)
            assert Ak<=F(1<<(k+2))*Hk/R
            for v,a in zip(vs,phases):
                assert F(u*v,S)==(lam*v//g)+F(a,g)-F(lam*C*v,g*S)
                assert ceildiv(N,v)-1>=F(N,2*v)
                assert a*a<=g*a
                counts['phase_identities']+=1;counts['ceiling_bounds']+=1
            moment=20*(sum((F(a*a,g*g) for a in phases),F(0))/r+
                       F(lam*C,g)**2*sum((F(v,S)**2 for v in vs),F(0))/r)
            linear=20*(F(Ak,r*g)+F(lam*C,g)**2*(1<<(2*k+2)))
            assert moment<=linear
            weighted_moment+=weights[k]*moment
            weighted_linear+=weights[k]*linear
            H+=Hk;counts['band_moment_bounds']+=1
        bound=80*F(H,rmin*g)/R+160*(1<<b)*F(lam*C,g)**2
        assert weighted_moment<=weighted_linear<=bound
        counts['cases']+=1
    profile=[]
    with localcontext() as ctx:
        ctx.prec=90
        for ti in range(64,193):
            t=Decimal(ti);ln2=Decimal(2).ln();b=int(t/(4*ln2))
            log_r=Decimal(64).ln()+t*t/4-2*t.ln()
            log_fit=(b+1)*ln2
            exact=log_r+log_fit-t-Decimal(160).ln()
            simple=(Decimal(2)/5).ln()+t*t/4-3*t/4-2*t.ln()
            older=t*t/8-3*t/8-t.ln()-Decimal(5).ln()/2
            assert exact>simple>0
            assert abs(simple-2*older-ln2)<Decimal('1e-80')
            assert t/2-Decimal(3)/4-2/t>0
            if ti in (64,96,128,192):
                profile.append(dict(t=ti,b=b,log_new_H_over_g=str(simple),log_old_H_over_g=str(older)))
    out=dict(all_checks_passed=True,exact_checks=counts,registered_profile_checks=129,
             decimal_precision=90,profiles=profile,
             actual_support_or_sorting_cost_inferred=False,
             finite_cases_claimed_above_cutoff=False,
             hashes={name:hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in (NOTE,SCRIPT)})
    Path(OUT).write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_checks=counts,registered_profile_checks=129)))

if __name__=='__main__':main()
