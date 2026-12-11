"""Finite sanity checker for SB1--SB3; it is not the all-size proof."""
import json, math, random


def prime_at_least(a):
    p=a
    while p>2 and any(p%d==0 for d in range(2,int(p**.5)+1)):
        p-=1
    return p


def witness(h,gaps):
    P=prime_at_least(h//16)
    m=len(gaps);Q=max(2,int(P**(1/m))-1)
    k=None
    for q in range(1,P):
        if all(min((q*g)%P,P-(q*g)%P)<=P//Q for g in gaps):
            k=q;break
    if k is None:return dict(h=h,P=P,Q=Q,found=False)
    A=h*Q//4
    raw=[min((k*r)%P,P-(k*r)%P) for r in range(P)]
    z=[P*((A*f)//(P*P)) for f in raw]
    mu=sum(z)//P
    v=[u-mu for u in z]
    assert sum(v)==0
    D=max(abs(u) for u in v)
    N=P*((max(8*D+4*P,2*max(gaps)+P)+P-1)//P)
    x=[i+v[i%P] for i in range(N)]
    assert len(set(x))==N
    held={g:all(x[i+g]>x[i] for i in range(N-g)) for g in gaps}
    assert all(held.values())
    ranks={raw:i for i,raw in enumerate(sorted(x))}
    y=[ranks[raw] for raw in x]
    assert all(y[i]==x[i] for i in range(2*D,N-2*D))
    assert all(y[i+g]>y[i] for g in gaps for i in range(N-g))
    energy=sum((r-i)**2 for i,r in enumerate(y))
    periods=max(0,(N-2*D)//P-(2*D+P-1)//P)
    assert energy>=periods*sum(u*u for u in v)
    var=sum(u*u for u in v)/P
    return dict(h=h,P=P,Q=Q,k=k,N=N,var=var,
                normalized_var=var/(h*h*Q*Q),ordinary_energy=energy,
                complete_central_periods=periods,held=held,found=True)


def main():
    rng=random.Random(2710275);rows=[]
    for h in [64,96,128,192,256,384,512]:
        for m in [1,2,3,4]:
            gaps=[h+rng.randrange(h) for _ in range(m)]
            gaps += [h,h+1]
            rows.append(witness(h,gaps))
    out=dict(cases=len(rows),found=sum(r.get('found',False) for r in rows),
             min_normalized_var=min(r['normalized_var'] for r in rows if r.get('found')),
             rows=rows,status='all checks passed')
    with open('scratch-agent-oct27b-global-sparse-band-obstruction-audit.json','w') as f:json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
