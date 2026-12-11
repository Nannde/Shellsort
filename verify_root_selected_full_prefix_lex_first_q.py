"""Actual finite local prefixes plus exact nonmaterialized asymptotic certificates."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,math
from verify_agent_half_anchor_fold_cost_61 import sort_pass,cd


def local_case(g,R):
    M=33*g+5;q=25*g-2;N=q*R;T=3*M//2;k=M-1;h=M-5
    assert M%8==0 and g>240*R+30 and 3*M<=4*q and q<h
    J=0
    while (1<<J)*M<N:J+=1
    x=[(i%g,i) for i in range(N)];y=x;H=0;events=[]
    for j in range(J,0,-1):
        band=(1<<j)*M
        coefficient=(7*band//8)//g
        coefficient-=(coefficient-3)%8
        gaps=sorted(set([band-1,band-5,3*band//4,band//2,coefficient*g]),reverse=True)
        for gap in gaps:
            if gap<=T:continue
            y,W=sort_pass(y,gap);H+=(gap%g)*(cd(N,gap)-1)
            if gap%g==0:assert W==0 and gap%8==1
            events.append(dict(gap=gap,moves=W))
    A0=sum(v!=w for v,w in zip(x,y))
    assert H<=30*R*(J+1) and A0<=2*H*cd(N,g)
    y,Wfold=sort_pass(y,T)
    # Remaining older representative regulars are actual complete no-op passes.
    for gap in [43*g,35*g,M,k,h]:
        assert gap<T and gap>q
        y,W=sort_pass(y,gap)
        if gap%g==0:assert W==0
        events.append(dict(gap=gap,moves=W))
    _,Wactual=sort_pass(y,q)
    Astar=(360*R+8)*cd(T,g)*cd(N,T);LM=cd(N,M);Lk=cd(N,k)
    upper=25*N+2*R+Astar*R+Astar*LM*Lk*(R-1)+2*H*cd(N,g)*cd(N,T)*LM*Lk*(R-1)
    assert Wactual<=upper
    assert all(y[i]<y[i+g] for i in range(N-g))
    return dict(g=g,R=R,M=M,N=N,q=q,T=T,prior_events=events,
        prehalf_changed_sites=A0,boundary_width=H,half_moves=Wfold,
        actual_first_q_moves=Wactual,certified_upper=upper,
        scope='Materialized algebraic local prefix, not a dyadic high-fit central-window realization.')


def conservative(m):
    R=m;g=(1<<m)-5;Mlo=1<<(m*m);J=(R-1).bit_length()
    rupper=128+16*(m*m+g)+3*J
    assert g>240*R+30 and g>10*R
    assert Mlo>128*g*rupper
    P=2*(360*R+8)*R**3+60*R**5*(J+1)
    Q=Fraction(8+4*(360*R+8)*R**3,3)+40*R**5*(J+1)
    upper=25+Fraction(P,g)+Q/Mlo
    original_lower=Fraction(R-1,2)-Fraction(2*(R*R-1),3*g)
    if m>=64:
        assert upper<Fraction(2500000003,100000000)
        assert original_lower>Fraction(3149,100)
    return dict(m=m,g=g,J_upper=J,log2_M_lower=m*m,
        normalized_first_q_cost_exact_rational_bound_as_float=float(upper),
        normalized_original_q_cost_exact_rational_lower_as_float=float(original_lower),
        gridfit_certified_by_lower_M_and_upper_r=True,
        scope='Exact rational analytic certificate using M lower bound; order n and huge word not computed or executed.')


def main():
    rows=[local_case(*a) for a in [(1531,4),(2043,6),(4091,12)]]
    certificates=[conservative(m) for m in [12,16,24,32,64,128]]
    note='scratch-root-selected-full-prefix-lex-first-q.md'
    out=dict(all_checks_passed=True,materialized_local_prefixes=rows,
        conservative_exact_analytic_certificates=certificates,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Selected full older prefix on lex source; not all input states or all schedules, not full-word upper.')
    Path('scratch-root-selected-full-prefix-lex-first-q-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,local_prefix_cases=len(rows),
        actual_first_q_costs=[r['actual_first_q_moves'] for r in rows],analytic_certificates=certificates)))

if __name__=='__main__':main()
