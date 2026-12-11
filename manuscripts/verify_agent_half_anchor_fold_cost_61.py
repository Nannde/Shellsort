"""Independent exact half-anchor formulas, cost bound and finite diagnostics."""
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import hashlib, json, math, random


def cd(a,b): return (a+b-1)//b

def sort_pass(v,t):
    z=v.copy(); W=0
    for a in range(min(t,len(v))):
        raw=v[a::t]
        W+=sum(raw[i]>raw[j] for i in range(len(raw)) for j in range(i+1,len(raw)))
        z[a::t]=sorted(raw)
    return z,W

def inv(v):
    return sum(v[i]>v[j] for i in range(len(v)) for j in range(i+1,len(v)))

def badroot(c,g,D): return min(c,g-c,abs(2*c-g)/2)<=D

def check_formula(i,N,g,T):
    R=cd(N,T); D=60*R
    a=i%T;k=i//T;c=a%g;L=cd(N-a,T)
    raw=[((a+j*T)%g,a+j*T) for j in range(L)]
    val=sorted(raw)[k]
    if badroot(c,g,D):return val,False
    bases=[c,(c+T)%g];e=int(bases[1]<bases[0]);nlow=(L+1-e)//2
    assert all(bases[f]+15*j<g for f in [0,1] for j in range((L+1-f)//2))
    u=(2*i+15*k)%g
    if min(u,g-u)<=D:return val,False
    if k<nlow:
        expected=u+15*e
        assert 2*val[0]==expected and 2*val[0]<g
    else:
        expected=g+u+15*(1-e)-30*nlow
        assert 2*val[0]==expected and 2*val[0]>g
    return val,True


def materialized(g,H,R):
    M=H*g+5;assert M%2==0
    T=3*M//2;K=H-8;q=K*g-2;p=(K+2)*g;N=q*R
    assert 2*q>=T and q<M and g>240*R+30
    x=[(i%g,i) for i in range(N)]
    y,Wt=sort_pass(x,T);z,Wq=sort_pass(y,q)
    D=60*R;Lmax=cd(N,T);Astar=(6*D+8)*cd(T,g)*Lmax
    A=slab=checked=0
    good=[]
    for i in range(N):
        a=i%T;k=i//T;u=(2*i+15*k)%g
        exceptional=badroot(a%g,g,D) or min(u,g-u)<=D
        A+=exceptional;central=abs(2*i-N)<=4*T;slab+=central
        good.append(not exceptional and not central)
        # Formula is checked on a deterministic set including both blocks.
        if i%37==0:
            value,formula_good=check_formula(i,N,g,T)
            assert value==y[i]
            checked+=formula_good
    assert A<=Astar and slab<=4*T+2
    for lag in range(18,R):
        for i in range(N-lag*q):
            if good[i] and good[i+lag*q]:assert y[i]<y[i+lag*q]
    bound=25*N+2*R+Astar*R
    assert Wq<=17*N+(A+slab)*R<=bound
    later=y
    subsequent=[]
    for gap in [M-1,M-5,p]:
        later,moves=sort_pass(later,gap)
        subsequent.append(dict(gap=gap,moves=moves))
    _,Wlater=sort_pass(later,q)
    assert all(later[i]<later[i+g] for i in range(N-g))
    return dict(g=g,H=H,R=R,M=M,T=T,q=q,N=N,
        local_exact_gaps=True,dyadic_high_fit=False,half_anchor_moves=Wt,
        q_cost_after_half=Wq,q_cost_over_N=float(Fraction(Wq,N)),
        theorem_bound=bound,bad_sites=A,bad_sites_bound=Astar,central_sites=slab,
        formula_good_samples=checked,subsequent_passes=subsequent,
        q_cost_after_subsequent=Wlater,
        subsequent_scope='Finite diagnostics only; theorem covers half anchor alone.')


def order2(g):
    z=2%g;P=1
    while z!=1:z=2*z%g;P+=1
    return P


def symbolic(m,nsamples):
    g=(1<<m)-5;P=order2(g);n=m+cd(m*m-m,P)*P;M=1<<n
    lr=n*math.log(2);r=math.ceil(max(128,16*lr/math.log(lr)))
    t=cd(M-28*r,32*r*g);K=(M-5)//g-8*t;q=K*g-2;R=m;N=q*R;T=3*M//2
    assert M%g==5 and 2*q>=T and q<M and g>240*R+30
    Astar=(360*R+8)*cd(T,g)*cd(N,T)
    upper=Fraction(25*N+2*R+Astar*R,N)
    original=Fraction(3*q*R*(R-1)-2*K*R*(R*R-1),6*N)
    rng=random.Random(2026101100+m)
    roots={0,q-1,q//2}
    roots.update(rng.randrange(q) for _ in range(nsamples))
    @lru_cache(maxsize=64)
    def outchain(a):
        return sorted(((a+j*T)%g,a+j*T) for j in range(cd(N-a,T)))
    total=highlag=goodformula=0;maxcost=0
    for a in roots:
        ys=[];good=[]
        for j in range(R):
            i=a+j*q;b=i%T;k=i//T;v=outchain(b)[k]
            vf,fg=check_formula(i,N,g,T)
            assert v==vf;goodformula+=fg
            u=(2*i+15*k)%g
            good.append(not badroot(b%g,g,60*R) and min(u,g-u)>60*R and abs(2*i-N)>4*T)
            ys.append(v)
        w=inv(ys);total+=w;maxcost=max(maxcost,w)
        for j in range(R):
            for k in range(j+18,R):
                if good[j] and good[k]:
                    assert ys[j]<ys[k];highlag+=1
    return dict(m=m,g=g,n=n,r=r,R=R,log2_M=n,
        certified_q_cost_over_N_upper=float(upper),
        original_q_cost_over_N=float(original),
        selected_q_roots=len(roots),sampled_cost_per_entry=total/(len(roots)*R),
        sampled_max_chain_cost=maxcost,good_formula_checks=goodformula,
        good_high_lag_checks=highlag,
        sampled_scope='Diagnostics, not an estimate used in the theorem proof.')


def stability_checks():
    rng=random.Random(20261011061)
    for _ in range(100):
        N=rng.randrange(8,80);q=rng.randrange(1,N);T=rng.randrange(1,N)
        x=list(range(N));rng.shuffle(x);xp=x.copy()
        a,b=rng.sample(range(N),2);xp[a],xp[b]=xp[b],xp[a]
        A=sum(u!=v for u,v in zip(x,xp))
        y,_=sort_pass(x,T);yp,_=sort_pass(xp,T)
        changed=sum(u!=v for u,v in zip(y,yp))
        assert changed<=A*cd(N,T)
        _,W=sort_pass(y,q);_,Wp=sort_pass(yp,q)
        assert abs(W-Wp)<=A*cd(N,T)*(cd(N,q)-1)
    return 100


def main():
    stability=stability_checks()
    rows=[]
    for params in [(1531,33,4),(2043,33,6),(4091,33,12)]:
        row=materialized(*params);rows.append(row);print(json.dumps(row),flush=True)
    certificates=[]
    for m in [12,16,20,24]:
        row=symbolic(m,16 if m==20 else 250);certificates.append(row);print(json.dumps(row),flush=True)
    note='scratch-agent-half-anchor-fold-cost-61.md'
    audit=dict(all_checks_passed=True,stability_cases=stability,materialized_rows=rows,dyadic_symbolic_certificates=certificates,
        proof=note,proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Proved O(N) q-cost after single exact 3M/2 anchor on lex source; no full-prefix or net-drop gate theorem.')
    Path('scratch-agent-half-anchor-fold-cost-audit-61.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')

if __name__=='__main__':main()
