"""Fixed rational anchor denominator clearing: independent analytic audit."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math


def cd(a,b):return (a+b-1)//b

def oddrad(v):
    while v%2==0:v//=2
    p=3;rad=1
    while p*p<=v:
        if v%p==0:
            rad*=p
            while v%p==0:v//=p
        p+=2
    if v>1:rad*=v
    return rad


def constants(D,d):
    B=max(abs(b) for beta,b in D);A0=0
    while F(1<<A0)<max(beta for beta,b in D):A0+=1
    lam=(1<<A0)*math.lcm(*(beta.denominator for beta,b in D))
    rad=oddrad(lam);k0=((d-3)*pow(rad,-1,d))%d
    C=rad*k0
    if C<B+2:C+=rad*d*cd(B+2-C,rad*d)
    assert C>=B+2 and C%2==1 and C%d==d-3
    assert C%rad==0
    return lam,C,B,A0


def source(N,g,lam):
    inverse=pow(lam,-1,g);counts=[cd(N-c*inverse%g,g) for c in range(g)]
    prefixes=[];total=0
    for count in counts:prefixes.append(total);total+=count
    assert total==N
    return [prefixes[lam*i%g]+i//g for i in range(N)]

def cost_sort(x,t):
    y=x.copy();W=0
    for a in range(min(t,len(x))):
        raw=x[a::t];W+=sum(raw[i]>raw[j] for i in range(len(raw)) for j in range(i+1,len(raw)))
        y[a::t]=sorted(raw)
    return y,W

def Id(x,d):
    N=len(x);W=0
    for a in range(d):
        bit=[0]*(N+1);seen=0
        for value in x[a::d]:
            at=value+1;le=0
            while at:le+=bit[at];at-=at&-at
            W+=seen-le;seen+=1;at=value+1
            while at<=N:bit[at]+=1;at+=at&-at
    return W


def exact_cost_checks():
    count=0
    for lam in [1,2,3,4,6,12]:
        for g in [43,91,251,1019]:
            if math.gcd(lam,g)>1:continue
            for K in [1,5]:
                for R in [2,3,5]:
                    if g<=2*lam*R:continue
                    q=K*g-2;x=source(q*R,g,lam);_,W=cost_sort(x,q)
                    assert 6*W==3*q*R*(R-1)-2*lam*K*R*(R*R-1)
                    count+=1
    return count


def materialized_odd_floor():
    D=[(F(1),1),(F(1),5),(F(2,3),2)];d=8
    lam,C,B,A0=constants(D,d);g=(1<<12)-C;M=41*g+C;R=4;K=33;q=K*g-2;N=q*R
    assert math.gcd(lam*d,g)==1 and q<M and q>3*M/4
    J=0
    while (1<<J)*M<N:J+=1
    events={};odd_nonzero=0
    for j in range(-A0,J+1):
        for beta,b in D:
            gamma=beta*F(2)**j;v=gamma.numerator*M//gamma.denominator-b
            if v<=q:continue
            assert gamma>=1 and lam%gamma.denominator==0
            rem=gamma.numerator*M%gamma.denominator
            e=int(lam*gamma)*C-(lam//gamma.denominator)*rem-lam*b
            assert e==lam*v%g and 0<e<g
            odd_nonzero+=int(gamma.denominator%2==1 and gamma.denominator>1 and rem>0)
            events[v]=e
    x=source(N,g,lam);y=x;H=0
    for v,e in sorted(events.items(),reverse=True):
        y,W=cost_sort(y,v);H+=e*(cd(N,v)-1)
        assert all(u==w or lam*i%g<H or lam*i%g>=g-H for i,(u,w) in enumerate(zip(x,y)))
    A=sum(u!=v for u,v in zip(x,y));Astar=2*H*cd(N,g)
    assert A<=Astar and odd_nonzero>0
    zx,Wx=cost_sort(x,q);zy,Wy=cost_sort(y,q)
    assert 6*Wx==3*q*R*(R-1)-2*lam*K*R*(R*R-1)
    assert Wy>=Wx-A*(R-1) and sum(u!=v for u,v in zip(zx,zy))<=A*R
    Bq=2*lam*(R-1);Hs=2*Bq*cd(N,g)*cd(N,d)+N*(4*Bq+1)*cd(N,d*g)
    before,after=Id(y,d),Id(zy,d)
    assert abs(before-after)<=Hs+A*(R+1)*cd(N,d)
    assert all(y[i]<y[i+g] for i in range(N-g))
    return dict(lambda_frequency=lam,C=C,g=g,M=M,R=R,N=N,q=q,J=J,
        nonzero_odd_floor_remainders=odd_nonzero,anchor_count=len(events),boundary_width=H,
        changed_sites=A,changed_sites_bound=Astar,initial_q_cost=Wx,actual_anchor_q_cost=Wy,
        Id_entry=before,Id_exit=after,
        scope='Exact odd-denominator all-anchor algebraic diagnostic; no registered gridfit claimed for this materialized size.')


def rr(n):
    l=n*math.log(2);return math.ceil(max(128,16*l/math.log(l)))

def window(S,r,z):
    lo=S//2+z*(S//2)//r;hi=S//2+(z+1)*(S//2)//r;w=hi-lo
    return lo+cd(w,4),lo+3*w//4


def registered_dictionary(D,d,m,n):
    lam,C,B,A0=constants(D,d);g=(1<<m)-C;M=1<<n;r=rr(n);R=m
    assert math.gcd(lam*d,g)==1 and g%d==3 and pow(2,n,g)==C and m*m<=n<m*m+g
    t=cd(M-4*r*(C+2),4*r*d*g);K=(M-C)//g-d*t;q=K*g-2;N=q*R
    assert K%d==1 and q%d==1 and q>M*3//4 and M-q>=M//(4*r)
    J=0
    while (1<<J)*M<N:J+=1
    anchors={};records=[];negative_index=odd_nonzero=0;H=0
    for j in range(-A0,J+1):
        for beta,b in D:
            gamma=beta*F(2)**j;v=gamma.numerator*M//gamma.denominator-b
            assert v!=q
            if v<q:continue
            assert gamma>=1 and lam%gamma.denominator==0
            rem=gamma.numerator*M%gamma.denominator
            e=int(lam*gamma)*C-(lam//gamma.denominator)*rem-lam*b
            assert 0<e<g and e==lam*v%g
            negative_index+=int(j<0);odd_nonzero+=int(gamma.denominator%2==1 and gamma.denominator>1 and rem>0)
            if v not in anchors:H+=e*(cd(N,v)-1)
            else:assert anchors[v]==e
            anchors[v]=e
            records.append(dict(j=j,beta=str(beta),offset=b,reduced_denominator=gamma.denominator,
                floor_remainder=rem,phase=e))
    Hbar=2*len(D)*lam*(C+B)*R*(J+A0+1);assert H<=Hbar
    pending=sorted(anchors,reverse=True);previous=max(pending[0],(1<<J)*M)+1
    count=avoided=0;minchoices=None;pa=None;rho=pow(3,-1,d)
    for j in range(J,0,-1):
        S=(1<<j)*M;rj=rr(n+j)
        for z in range(rj-1,-1,-1):
            left,right=window(S,rj,z);first=rho*g+d*g*cd(left-rho*g,d*g)
            choices=(right-first)//(d*g)+1;assert choices>len(anchors)
            minchoices=choices if minchoices is None else min(minchoices,choices)
            index=choices//2;v=first+d*g*index
            while v in anchors:
                avoided+=1;index+=1
                if index>=choices:index=0
                v=first+d*g*index
            assert left<=v<=right and v%g==0 and v%d==1
            while pending and pending[0]>v:
                w=pending.pop(0);assert w<previous;previous=w
            assert v<previous;previous=v;count+=1
            if j==1 and z==0:pa=v
    for v in pending:assert v<previous;previous=v
    left,right=window(M,r,r-1);assert left<=q<=right and q<previous
    h=M-(d-3);Delta=pa-q;a=3*q-h
    assert h in anchors and M-1 in anchors and pa>M and Delta*r<=2*M and a>=M>=2*Delta
    assert M>=16*d*r and odd_nonzero>0 and negative_index>0
    p_near=min([pa]+[v for v in anchors if v%d==1])
    assert q<p_near<=pa and (p_near-q)*r<=2*M and a>=2*(p_near-q)
    assert anchors[h]==lam*(C-(d-3))>0
    return dict(dictionary=[(str(beta),b) for beta,b in D],d=d,lambda_frequency=lam,C=C,m=m,n=n,g=g,R=R,J=J,A0=A0,
        all_older_windows_checked=count,minimum_grid_choices_bit_length=minchoices.bit_length(),
        anchor_collisions_avoided=avoided,distinct_prefix_anchors=len(anchors),negative_band_anchor_records=negative_index,
        nonzero_odd_denominator_remainders=odd_nonzero,boundary_width=H,width_bound=Hbar,
        anchor_phase_records=records,actual_previous_regular_fit=True,actual_first_q_fit=True,
        actual_mixer_executed=True,mixer_color_phase=anchors[h],mixer_inert_claimed=False,
        actual_nearest_residue1_gap_fit=True,nearest_residue1_gap_is_added_anchor=p_near in anchors,
        scope='Exact registered grid/highfit/descending prefix membership with odd denominators and beta>1 lower-band events.')


def uniform_certificate(D,d,m):
    lam,C,B0,A0=constants(D,d);R=m;g=(1<<m)-C;Mmin=1<<(m*m);Jbar=(R-1).bit_length()
    H=2*len(D)*lam*(C+B0)*R*(Jbar+A0+1);B=2*lam*(R-1)
    low=F(R-1,2)-F(lam*(R*R-1),g)-2*H*(R-1)*(F(1,g)+F(1,Mmin))
    bracket=F(R,g)+F(d,Mmin*g)+F(1,Mmin)+F(d,Mmin*Mmin)
    upper=(2*B+2*H*(R+1))*bracket+(4*B+1)*(F(R,g)+F(d,Mmin))
    assert low-3*upper>F(5,2)
    return dict(m=m,lambda_frequency=lam,C=C,Hbar=H,
        q_cost_over_N_uniform_lower=float(low),scaled_absolute_drop_over_N_uniform_upper=float(upper),
        C2_5_c3_uniform_residual=float(low-3*upper-F(5,2)),
        scope='Exact rational asymptotic parameter certificate, conditional on the stated eventual dictionary gridfit conditions; no huge M constructed.')


def main():
    D=[(F(1),1),(F(1),5),(F(1),7),(F(3,4),0),(F(1,2),0),(F(2,3),2),(F(7,3),-3),(F(1,3),4),(F(11,5),7)]
    exact=exact_cost_checks();materialized=materialized_odd_floor();print(json.dumps(materialized),flush=True)
    # For g=2^24-45, ord_g(2)=900 and n=924 is a fitting exponent.
    registered=registered_dictionary(D,8,24,924);print(json.dumps({k:v for k,v in registered.items() if k!='anchor_phase_records'}),flush=True)
    uniform=[uniform_certificate(D,8,m) for m in [40,48,64]];print(json.dumps(uniform),flush=True)
    note='scratch-agent-rational-anchor-denominator-clearing-61.md'
    out=dict(all_checks_passed=True,independent_exact_cost_cases=exact,materialized_odd_floor_diagnostic=materialized,
        registered_rational_dictionary_certificate=registered,uniform_rational_certificates=uniform,
        proof=note,proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        weighted_spectral_AL3_certification_claimed=False,all_schedules_claimed=False,full_word_O_B_ruled_out=False,
        scope='Each fixed finite rational dictionary in stated globally ordered/dedup registered mixedword class with g-multiple choices; no growing dictionary or extra spectral-policy theorem.')
    Path('scratch-agent-rational-anchor-denominator-clearing-audit-61.json').write_text(json.dumps(out,indent=2),encoding='utf-8')

if __name__=='__main__':main()
