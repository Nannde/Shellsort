"""Independent full local prefix execution and exact frequency-two ratio certificates."""
from pathlib import Path
from fractions import Fraction
import hashlib,json
from verify_root_fixed_mixer_unweighted_drop import complete_sort,ceildiv
from verify_agent_unweighted_fine_charge_counterfamily_61 import Id


def ranks(N,g):
    layers,rem=divmod(N,g);inv2=(g+1)//2;prefix=[];total=0
    for c in range(g):
        prefix.append(total);total+=layers+int((inv2*c)%g<rem)
    assert total==N
    return [prefix[(2*i)%g]+i//g for i in range(N)]


def insertion(x,q):
    y=x.copy();W=0
    for i in range(q,len(y)):
        value=y[i];j=i
        while j>=q and y[j-q]>value:y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return y,W


def local(g,R):
    M=33*g+5;K=25;q=K*g-2;N=q*R;h=M-5;k=M-1;p=35*g
    assert M%8==0 and g>20*R and g>4*R
    x=ranks(N,g);assert sorted(x)==list(range(N))
    y=x;J=0
    while (1<<J)*M<N:J+=1
    F=0;events=[]
    for j in range(J,0,-1):
        band=(1<<j)*M;coefficient=(7*band//8)//g;coefficient-=(coefficient-3)%8
        for gap in sorted(set([band-1,band-5,3*band//4,band//2,coefficient*g]),reverse=True):
            if gap<=3*M//2:continue
            phase=(2*gap)%g;y,W=complete_sort(y,gap);F+=phase*(ceildiv(N,gap)-1)
            if gap%g==0:assert W==0 and gap%8==1
            events.append(dict(gap=gap,color_phase=phase,moves=W))
    for gap in [3*M//2,43*g,p,M,k,h]:
        phase=(2*gap)%g;y,W=complete_sort(y,gap);F+=phase*(ceildiv(N,gap)-1)
        if gap%g==0:assert W==0
        events.append(dict(gap=gap,color_phase=phase,moves=W))
    Fbar=70*R*(J+1);assert F<=Fbar
    A=sum(v!=w for v,w in zip(x,y));Abar=2*F*ceildiv(N,g)
    assert A<=Abar
    assert all(v==w or (2*i)%g<F or (2*i)%g>=g-F for i,(v,w) in enumerate(zip(x,y)))
    assert all(y[i]<y[i+gap] for gap in [p,h,g] for i in range(N-gap))
    a=3*q-h;delta=p-q
    assert p%8==q%8==1 and h%8==3 and a>=2*delta
    initial=q*R*(R-1)//2-2*K*R*(R*R-1)//3
    _,independent_initial=complete_sort(x,q);assert initial==independent_initial
    z,W=insertion(y,q)
    assert W>=initial-A*(R-1)
    B=4*(R-1)
    HB=2*B*ceildiv(N,g)*ceildiv(N,8)+N*(4*B+1)*ceildiv(N,8*g)
    before=Id(y,8);after=Id(z,8);net=before-after
    assert abs(net)<=HB+A*(R+1)*ceildiv(N,8)
    return dict(g=g,R=R,M=M,N=N,q=q,h=h,p=p,a=a,delta=delta,
        prior_events=events,boundary_width=F,width_upper=Fbar,changed_keys=A,
        source_q_cost=initial,actual_q_cost=W,Id_before=before,Id_after=after,
        actual_scaled_absolute_net_drop_over_N=float(Fraction(8*abs(net),a*N)),
        scope='Actual materialized algebraic prefix, fine p/h but not labeled dyadic registered-window high fit.')


def analytic(m):
    R=m;g=(1<<m)-5;Mlo=1<<(m*m);J=(R-1).bit_length();F=70*R*(J+1)
    rupper=128+16*(m*m+g)+3*J
    assert Mlo>128*g*rupper and g>20*R and g%8==3
    lower=Fraction(R-1,2)-Fraction(4*(R*R-1),3*g)-Fraction(2*F*(R-1),g)-Fraction(8*F*(R-1),3*Mlo*R)
    scaled=Fraction((24*R+1)*R+2*F*(R+1)**2,g)+Fraction(8*(33*R+1),Mlo)+Fraction(8*F*(R+1)**2,3*Mlo*R)
    residual=lower-3*scaled
    if m>=24:assert residual>Fraction(5,2)
    if m>=64:assert lower>31 and scaled<Fraction(1,100000000)
    return dict(m=m,g=g,log2_M_lower=m*m,J_upper=J,
        certified_W_over_N_lower_as_float=float(lower),
        certified_scaled_absolute_net_drop_upper_as_float=float(scaled),
        certified_C2_5_c3_residual_lower_as_float=float(residual),
        gridfit_from_M_lower_and_r_upper=True,
        scope='Exact rational bounds on the analytic finite family; enormous word/input not computed or executed.')


def main():
    rows=[local(*args) for args in [(1531,4),(2043,6),(4091,12)]]
    certificates=[analytic(m) for m in [12,16,24,32,64,128]]
    note='scratch-root-doubled-color-full-prefix-drop-counterfamily.md'
    out=dict(all_checks_passed=True,materialized_full_local_prefixes=rows,
        exact_rational_actual_history_certificates=certificates,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Selected full older prefix cost-drop no-go; not all schedules, not full-word complexity lower.')
    Path('scratch-root-doubled-color-full-prefix-drop-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,actual_local_cases=len(rows),
        actual_q_costs=[r['actual_q_cost'] for r in rows],certificates=certificates)))

if __name__=='__main__':main()
