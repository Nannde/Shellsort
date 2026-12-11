"""Exact row thresholds for growing clearing data; no huge sort or WS claim."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math

ROOT=Path(__file__).resolve().parent
DEPENDENCIES=[
 'scratch-agent-rational-anchor-denominator-clearing-61.md',
 'scratch-agent-weighted-positive-phase-boundary-budget-61.md',
 'scratch-agent-finite-coset-weighted-obstruction-61.md',
 'scratch-agent-ordered-q-hull-61.md']


def cd(a,b):return (a+b-1)//b

def oddrad(n):
    n>>=(n&-n).bit_length()-1
    p=3;rad=1
    while p*p<=n:
        if n%p==0:
            rad*=p
            while n%p==0:n//=p
        p+=2
    if n>1:rad*=n
    return rad

def crt_C(lam,B,d=8):
    rad=oddrad(lam);C=rad*(((d-3)*pow(rad,-1,d))%d)
    C+=rad*d*max(0,cd(2*B+4-C,rad*d))
    assert 2*B+4<=C<2*B+4+rad*d and C%2==1 and C%d==d-3 and C%rad==0
    return C


def scalar_bounds(m,lam,C,H,d=8):
    g=(1<<m)-C;Mmin=1<<(m*m);Bq=2*lam*(m-1)
    low=F(m-1,2)-F(lam*(m*m-1),g)-2*H*(m-1)*(F(1,g)+F(1,Mmin))
    bracket=F(m,g)+F(d,Mmin*g)+F(1,Mmin)+F(d,Mmin*Mmin)
    generic=(2*Bq+2*H*(m+1))*bracket+(4*Bq+1)*(F(m,g)+F(d,Mmin))
    hull=4*(H+Bq)*bracket+(4*Bq+1)*(F(m,g)+F(d,Mmin))
    return low,generic,hull


def polynomial_rows():
    rows=[];fitting_checks=phase_checks=0
    for m in [32,48,64,96,128,192,256,512]:
        lam=m*m;B=m;s=m*m+3;A=0;C=crt_C(lam,B);g=(1<<m)-C;J=(m-1).bit_length()
        # A concrete external dictionary family realizing these data is all
        # k/m², 1<=k<=m², offset0, plus (1,1),(1,5),(1,m).
        assert math.gcd(lam*8,g)==1 and g%8==3 and g>2*lam*m
        H=2*s*lam*(C+2*B)*m*(J+A+1);Bq=2*lam*(m-1)
        W=160*lam*lam*C*C*m**5<=g*g
        raw=2*lam*(C+2*B)*m<g
        if raw:
            gammas=[F(1),F(3,4),F(1,2)+F(1,lam),F(3*m,4)]
            for gamma in gammas:
                assert lam%gamma.denominator==0
                for rho in [0,gamma.denominator-1]:
                    for offset in [-B,B]:
                        e=int(lam*gamma)*C-(lam//gamma.denominator)*rho-lam*offset
                        assert 0<e<g;phase_checks+=1
        if W:
            assert m*C<g and C<=1<<(m-1) and lam<g
            for j in range(m.bit_length()):
                for b in range(m.bit_length()):
                    if 1<<(b+j+1)>=m:continue
                    CS=(1<<j)*C;residual=160*(1<<b)*F(lam*CS,g)**2
                    floor_delta=F(1,1<<(4*(b+1)))
                    assert residual<floor_delta/2
                    assert CS*CS*(1<<b)*4*(1<<b)<C*C*m*m
                    fitting_checks+=1
        low,generic,hull=scalar_bounds(m,lam,C,H)
        if H*(m-1)>=Bq:assert hull<=generic
        rows.append(dict(m=m,lambda_frequency=lam,C=C,Boffset=B,dictionary_cardinality=s,Hbar=H,
            small_actual_anchor_phase_condition=raw,uniform_fitting_residual_condition=W,
            generic_gate_ratio=float(F(H*m,g)),generic_zero_ratio=float(F(H*m*m,g)),
            hull_gate_ratio=float(F(H+Bq,g)),hull_zero_ratio=float(F((H+Bq)*m,g)),
            uniform_q_cost_over_N_lower=float(low),generic_scaled_drop_upper=float(generic),
            hull_scaled_drop_upper=float(hull),hull_C2_5_c3_residual=float(low-3*hull-F(5,2)),
            actually_fitted_above_cutoff_window_asserted=False))
    assert all(r['hull_C2_5_c3_residual']>0 and r['uniform_fitting_residual_condition'] for r in rows if r['m']>=64)
    return rows,fitting_checks,phase_checks


def near_one_margin_failures():
    rows=[]
    for m in [64,128,256]:
        lam=m**3;C=m**4+5;B=C-2;g=(1<<m)-C
        gamma=F(lam-1,lam);raw=int(lam*gamma)*C-lam*B
        assert raw==2*lam-C<0 and -g<raw<0 and C%8==5 and math.gcd(lam*8,g)==1
        Cstrong=crt_C(lam,B);strong=int(lam*gamma)*Cstrong-lam*B
        assert strong>0 and strong<(1<<m)-Cstrong
        rows.append(dict(m=m,lambda_frequency=lam,weak_C=C,offset=B,gamma=str(gamma),
            weak_raw_phase=raw,weak_canonical_phase=g+raw,strong_C=Cstrong,strong_raw_phase=strong,
            scope='Exact arithmetic margin failure; no fitted dyadic M or infinite active family is asserted.'))
    return rows


def near_critical_rows():
    rows=[]
    for K in [F(5,4),F(7,4),F(9,4),F(11,4),F(7,2)]:
        last=None;trend=[]
        for logm in [8,12,16,20]:
            m=1<<logm;e=m-int(K*logm)-20
            lam=1<<e;B=5;C=crt_C(lam,B);g=(1<<m)-C;s=5;J=logm
            assert C==21 and math.gcd(lam*8,g)==1 and g>2*lam*m
            H=2*s*lam*(C+2*B)*m*(J+1);Bq=2*lam*(m-1)
            gate=F(H+Bq,g);zero=gate*m;ws=F(160*lam*lam*C*C*m**5,g*g)
            assert 2*lam*(C+2*B)*m<g
            if last:
                assert gate<last[0]
                assert (zero<last[1])==(K>2)
                assert (ws<last[2])==(K>F(5,2))
            last=(gate,zero,ws)
            trend.append(dict(m=m,hull_gate_ratio=float(gate),hull_zero_ratio=float(zero),
                source_frequency_residual_ratio=float(ws)))
        rows.append(dict(K=str(K),trends=trend,
            certified_asymptotic_hull_gate=K>1,hull_zero=K>2,
            uniform_source_frequency_residual_decay=K>F(5,2),
            generic_gate=K>2,generic_zero=K>3,
            scope='Arithmetic certificate trends; source-frequency residual is not WS existence, and inactive-denominator pruning may improve clearing data.'))
    return rows


def coset_threshold_rows():
    rows=[]
    for m in [64,128,256,512,1024,2048,4096]:
        lam=m*m;C=crt_C(lam,m);g=(1<<m)-C;base=240*m**4
        L=1
        while base**(L+1)*C*C*m*m<4*g*g:L+=1
        assert L>=1
        if L>1:assert base**L*C*C*m*m<4*g*g
        assert base**(L+1)*C*C*m*m>=4*g*g
        rows.append(dict(m=m,C=C,g_bit_length=g.bit_length(),
            minimum_nonzero_cosets_not_excluded_by_uniform_integer_test=L,
            all_L_below_this_value_rejected=True,
            actually_tested_fitting_above_cutoff_window_asserted=False,
            scope='Necessary support-count certificate only; not a WS-passing construction.'))
    return rows


def lcm_obstruction_checks():
    checks=valuation_checks=geometry_checks=0;rows=[]
    for m in range(2,129):
        for nratio in [F(m)-F(1,2),F(m)-F(1,4*m),F(m)-F(3,4)]:
            J=0
            while (1<<J)<nratio:J+=1
            top=1<<J
            assert top>=m and F(top,2)<nratio and top>=nratio
            for k in range(2,m+1):
                assert F(top,k)>=1 and F(top,k)<nratio
                denominator=F(top,k).denominator
                assert denominator==(k>>((k&-k).bit_length()-1))
                geometry_checks+=1
        L=math.lcm(*range(1,m+1));odd=L>>((L&-L).bit_length()-1)
        assert L>=1<<(m-1)
        assert 2*odd*m>=1<<m
        for k in range(m):
            number=m*math.comb(m-1,k);assert L%number==0;checks+=1
            if m<=32:
                for p in [2,3,5,7,11,13,17,19,23,29,31]:
                    if p>m:continue
                    q=p;v=0
                    while q<=m:
                        bracket=m//q-k//q-(m-1-k)//q
                        assert bracket in [0,1];v+=bracket;q*=p
                    tmp=number;actual=0
                    while tmp%p==0:tmp//=p;actual+=1
                    assert v==actual;valuation_checks+=1
        if m in [8,16,32,64,128]:
            rows.append(dict(m=m,dictionary_cardinality_with_mandatory=m+2,
                each_denominator_at_most=m,odd_clearing_bit_length=odd.bit_length(),
                exact_q_colour_step_condition_impossible=True,
                scope='Clearing-constructor failure for active top-band rational anchors; not a gate or WS construction.'))
    return checks,valuation_checks,geometry_checks,rows


def main():
    before={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in DEPENDENCIES}
    poly,fit,phase=polynomial_rows();near=near_critical_rows();margins=near_one_margin_failures()
    cosets=coset_threshold_rows();lcm_checks,valuations,geometry,lcmrows=lcm_obstruction_checks()
    after={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in DEPENDENCIES};assert before==after
    note='scratch-agent-growing-anchor-clearing-thresholds-61.md'
    audit=dict(all_checks_passed=True,frozen_dependencies=before,dependencies_unchanged=True,
        polynomial_conditional_rows=poly,exact_fitting_residual_checks=fit,positive_margin_checks=phase,
        near_one_weak_margin_failures=margins,near_critical_certificate_trends=near,
        sharper_fitting_coset_integer_thresholds=cosets,
        lcm_divisibility_checks=lcm_checks,independent_prime_valuation_checks=valuations,
        nonvacuous_active_top_anchor_geometry_checks=geometry,
        active_polynomial_denominator_obstructions=lcmrows,
        proof=note,proof_hash=hashlib.sha256((ROOT/note).read_bytes()).hexdigest(),
        all_growing_dictionaries_claimed=False,WS_passing_escape_constructed=False,
        actual_above_cutoff_fitting_window_asserted=False,full_word_O_B_ruled_out=False,
        scope='Conditional rowwise growing clearing budgets; generic and hull sufficient regimes, fitting residual and coset necessary conditions, explicit constructor failures.')
    (ROOT/'scratch-agent-growing-anchor-clearing-thresholds-audit-61.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,polynomial_rows=len(poly),fitting_checks=fit,
        positive_margin_checks=phase,lcm_checks=lcm_checks,prime_valuation_checks=valuations,
        first_polynomial_hull_gate_certificate=next(r['m'] for r in poly if r['hull_C2_5_c3_residual']>0),
        coset_thresholds=cosets),indent=2))

if __name__=='__main__':main()
