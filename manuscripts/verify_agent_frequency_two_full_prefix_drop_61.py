"""Independent frequency-two prefix phase/grid/cost/drop certificates."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math,random


def cd(a,b):return (a+b-1)//b

def cost_sort(x,t):
    y=x.copy();W=0
    for a in range(min(t,len(x))):
        raw=x[a::t];W+=sum(raw[i]>raw[j] for i in range(len(raw)) for j in range(i+1,len(raw)))
        y[a::t]=sorted(raw)
    return y,W

def ranks(N,g):
    inv2=(g+1)//2;counts=[cd(N-c*inv2%g,g) for c in range(g)]
    prefixes=[];z=0
    for count in counts:prefixes.append(z);z+=count
    assert z==N
    return [prefixes[(2*i)%g]+i//g for i in range(N)]

def I8(x):
    N=len(x);total=0
    for a in range(8):
        bit=[0]*(N+1);seen=0
        for value in x[a::8]:
            k=value+1;le=0
            while k:le+=bit[k];k-=k&-k
            total+=seen-le;seen+=1;k=value+1
            while k<=N:bit[k]+=1;k+=k&-k
    return total


def exact_cost_cases():
    cases=0
    for g in [27,43,59,91,123,251]:
        for K in [1,5,9]:
            for R in range(2,min(8,(g-1)//4)+1):
                if 4*R>=g:continue
                q=K*g-2;x=ranks(q*R,g);_,W=cost_sort(x,q)
                assert 6*W==3*q*R*(R-1)-4*K*R*(R*R-1)
                cases+=1
    return cases


def materialized(g,Hbase,R):
    M=Hbase*g+5;q=(Hbase-8)*g-2;N=q*R
    assert M%2==0 and q>=3*M/4 and g>4*R
    J=0
    while (1<<J)*M<N:J+=1
    x=ranks(N,g);y=x;H=0;events=[]
    for j in range(J,0,-1):
        S=(1<<j)*M
        # Algebraic anchor diagnostic: all exact mandatory anchors, plus a
        # representative actual g-multiple no-op, not a registered gridfit claim.
        reg=(7*S//8)//g*g
        for v in sorted(set([S-1,S-5,3*S//4,S//2,reg]),reverse=True):
            a=(2*v)%g;y,W=cost_sort(y,v);H+=a*(cd(N,v)-1)
            assert all(u==w or (2*i)%g<H or (2*i)%g>=g-H for i,(u,w) in enumerate(zip(x,y)))
            if v==reg:assert W==0
            events.append(dict(gap=v,color_phase=a,moves=W,width=H))
    for v in [M-1,M-5]:
        a=(2*v)%g;y,W=cost_sort(y,v);H+=a*(cd(N,v)-1)
        assert all(u==w or (2*i)%g<H or (2*i)%g>=g-H for i,(u,w) in enumerate(zip(x,y)))
        events.append(dict(gap=v,color_phase=a,moves=W,width=H))
    assert H<=70*R*(J+1)
    A=sum(u!=v for u,v in zip(x,y));Astar=2*H*cd(N,g);assert A<=Astar
    zx,Wx=cost_sort(x,q);zy,Wy=cost_sort(y,q)
    assert 6*Wx==3*q*R*(R-1)-4*((q+2)//g)*R*(R*R-1)
    assert Wy>=Wx-A*(R-1)
    assert sum(u!=v for u,v in zip(zx,zy))<=A*R
    B=4*(R-1);Hs=2*B*cd(N,g)*cd(N,8)+N*(4*B+1)*cd(N,8*g)
    bx,ex=I8(x),I8(zx);by,ey=I8(y),I8(zy)
    assert abs(bx-ex)<=Hs and abs(by-ey)<=Hs+A*(R+1)*cd(N,8)
    assert all(y[i]<y[i+g] for i in range(N-g))
    return dict(g=g,M=M,R=R,q=q,N=N,J=J,events=events,width=H,
        changed_sites=A,changed_sites_bound=Astar,initial_q_cost=Wx,actual_anchor_q_cost=Wy,
        Id_entry=by,Id_exit=ey,net_Id_drop=by-ey,
        scope='All exact algebraic anchors; representative g-multiple regular. Not labeled as a registered high-fit dyadic word.')


def rr(n):
    l=n*math.log(2);return math.ceil(max(128,16*l/math.log(l)))

def window(S,r,j):
    lo=S//2+j*(S//2)//r;hi=S//2+(j+1)*(S//2)//r;w=hi-lo
    return lo+cd(w,4),lo+3*w//4

def legal_symbolic(m,n):
    g=(1<<m)-5;M=1<<n;r=rr(n);R=m
    assert pow(2,n,g)==5 and m*m<=n<m*m+g and g>4*R
    t=cd(M-28*r,32*r*g);K=(M-5)//g-8*t;q=K*g-2;N=q*R;h=M-5
    assert M>=16*8*r and 4*q>=3*M and q<h
    J=0
    while (1<<J)*M<N:J+=1
    assert (1<<J)<2*R and J<=(R-1).bit_length()
    H=0;regular_count=0;previous=(1<<J)*M+1;pa=None;min_grid_count=None
    for j in range(J,0,-1):
        S=(1<<j)*M;rj=rr(n+j)
        anchors=[S-1,S-5,3*S//4,S//2]
        expected=[10*(1<<j)-2,10*(1<<j)-10,15*(1<<(j-1)),5*(1<<j)]
        for v,a in zip(anchors,expected):
            assert (2*v)%g==a and 0<a<g
            H+=a*(cd(N,v)-1)
        pending=anchors.copy()
        for z in range(rj-1,-1,-1):
            left,right=window(S,rj,z)
            first=3*g+8*g*cd(left-3*g,8*g);count=(right-first)//(8*g)+1
            assert count>0
            min_grid_count=count if min_grid_count is None else min(min_grid_count,count)
            v=first+8*g*(count//2)
            assert left<=v<=right and v%g==0 and v%8==1
            while pending and pending[0]>v:
                w=pending.pop(0);assert w<previous;previous=w
            assert v<previous and v not in pending;previous=v;regular_count+=1
            if j==1 and z==0:pa=v
        for w in pending:assert w<previous;previous=w
    for v in [M-1,h]:assert v<previous;previous=v
    H+=8*(cd(N,M-1)-1)
    assert H<=70*R*(J+1)
    left,right=window(M,r,r-1)
    assert left<=q<=right and q%8==1 and q<previous
    assert pa>M and pa%g==0 and pa%8==1
    Delta=pa-q;a=3*q-h
    assert Delta*r<=2*M and a>=M and a>=2*Delta
    Astar=2*H*cd(N,g);B=4*(R-1)
    Hs=2*B*cd(N,g)*cd(N,8)+N*(4*B+1)*cd(N,8*g)
    cost6=3*q*R*(R-1)-4*K*R*(R*R-1)
    lower=F(cost6-6*Astar*(R-1),6*N)
    upper=F(8*(Hs+Astar*(R+1)*cd(N,8)),a*N)
    if m>=24:assert lower-3*upper>F(5,2)
    return dict(m=m,n=n,g=g,R=R,J=J,registered_older_regulars=regular_count,
        minimum_grid_choices_bit_length=min_grid_count.bit_length(),all_required_grid_windows_nonempty=True,exact_width=H,width_bound=70*R*(J+1),
        actual_previous_regular_above_M=True,actual_previous_positive_gap_sorted=True,
        actual_delta_scale_fit=True,actual_first_q_window_fit=True,
        W_over_N_certified_lower=float(lower),scaled_absolute_net_drop_over_N_upper=float(upper),
        residual_C2_5_c3=float(lower-3*upper-F(5,2)),
        scope='Exact legal selected older-word parameters and analytic certificates; no huge array materialization.')


def universal_cert(m):
    R=m;g=(1<<m)-5;Mmin=1<<(m*m);Jbar=(R-1).bit_length();H=70*R*(Jbar+1);B=4*(R-1)
    low=F(R-1,2)-F(2*(R*R-1),g)-2*H*(R-1)*(F(1,g)+F(1,Mmin))
    bracket=F(R,g)+F(8,Mmin*g)+F(1,Mmin)+F(8,Mmin*Mmin)
    upper=(2*B+2*H*(R+1))*bracket+(4*B+1)*(F(R,g)+F(8,Mmin))
    assert low-3*upper>F(5,2)
    return dict(m=m,g=g,Jbar=Jbar,Hbar=H,W_over_N_uniform_certified_lower=float(low),
        scaled_absolute_drop_over_N_uniform_upper=float(upper),
        C2_5_c3_uniform_residual=float(low-3*upper-F(5,2)),
        scope='Exact rational bounds using only M>=2^(m²); applies to every fitting parameter choice.')


def main():
    cases=exact_cost_cases()
    rows=[materialized(1531,33,4),materialized(2043,33,6)]
    print(json.dumps(dict(exact_cost_cases=cases,materialized_q_costs=[r['actual_anchor_q_cost'] for r in rows])),flush=True)
    # These exact exponents are already independently certified in the frozen
    # single-half parameter audit; modular congruence is checked again here.
    symbolic=[legal_symbolic(16,7774),legal_symbolic(24,15124)]
    print(json.dumps(symbolic),flush=True)
    uniform=[universal_cert(m) for m in [24,32,64]];print(json.dumps(uniform),flush=True)
    note='scratch-agent-frequency-two-full-prefix-drop-counterfamily-61.md'
    out=dict(all_checks_passed=True,independent_exact_cost_cases=cases,materialized_anchor_diagnostics=rows,
        selected_legal_older_word_certificates=symbolic,uniform_rational_certificates=uniform,
        proof=note,proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        weighted_spectral_AL3_certification_claimed=False,full_word_O_B_ruled_out=False,
        scope='Selected full older registered-central/mesh/highfit mixedword prefix net-drop gate counterfamily at first q; no separate spectral/AL3 policy certificate, not all legal words, no full-word O(B) exclusion.')
    Path('scratch-agent-frequency-two-full-prefix-drop-audit-61.json').write_text(json.dumps(out,indent=2),encoding='utf-8')

if __name__=='__main__':main()
