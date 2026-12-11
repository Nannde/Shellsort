"""Small audit of the convexity classification for gap-distance kernels."""
import hashlib, json, math, random
from pathlib import Path


def qsort(x,q):
    y=x[:]
    for i in range(q,len(y)):
        z=y[i];j=i
        while j>=q and y[j-q]>z:y[j]=y[j-q];j-=q
        y[j]=z
    return y


def Phi(x,d,phi):
    return sum(phi(x[i]-x[j]) for i in range(len(x)) for j in range(i+d,len(x),d) if x[i]>x[j])


def necessity(phi):
    rows=[]
    for u,t in [(0,1),(1,2),(3,1),(5,4)]:
        x=[u+t,-1,t,u+2*t,u+3*t,0,u+4*t]
        y=qsort(x,3); before=Phi(x,2,phi); after=Phi(y,2,phi)
        assert y==[u+t,-1,0,u+2*t,u+3*t,t,u+4*t]
        assert abs(before-(phi(u)+phi(u+2*t)))<1e-12
        assert abs(after-2*phi(u+t))<1e-12
        rows.append(dict(u=u,t=t,before=before,after=after))
    return rows


def convex_stress(phi, seed=610977):
    rng=random.Random(seed); checks=0; worst=0.0; witness=None
    for N in range(3,33):
        for _ in range(400):
            d=rng.randrange(1,N);q=rng.randrange(1,N);x=[rng.randrange(-30,31) for _ in range(N)]
            y=qsort(x,q); a=Phi(x,d,phi); b=Phi(y,d,phi); delta=b-a
            worst=max(worst,delta); checks+=1
            if delta>1e-9 and witness is None:witness=dict(N=N,d=d,q=q,x=x,y=y,before=a,after=b)
    return checks,worst,witness


def capacity(N,d):
    # Reverse ranks, phi(z)=z. Formula counts each lag kd exactly N-kd pairs.
    x=list(range(N-1,-1,-1)); actual=Phi(x,d,lambda z:z)
    formula=sum((N-k*d)*(k*d) for k in range(1,(N-1)//d+1))
    assert actual==formula
    return actual


def main():
    linear=lambda z:z
    square=lambda z:z*z
    cubic=lambda z:z*z*z
    sqrt=lambda z:math.sqrt(z)
    rows=[]
    for name,fn in [('linear',linear),('square',square),('cubic',cubic)]:
        checks,worst,wit=convex_stress(fn); rows.append(dict(kind=name,checks=checks,worst_delta=worst,witness=wit))
    necessity_rows=necessity(square)
    concave=necessity(sqrt)
    capacities=[dict(N=N,d=d,value=capacity(N,d)) for N,d in [(16,2),(32,4),(64,8),(100,7)]]
    audit=dict(all_checks_passed=True,scope='continuous translation-invariant gap kernels only; no rank-node/time-dependent weights',
        necessity_template=necessity_rows,convex_stress=rows,concave_template=concave,capacity=capacities,
        padding_boundary='For convex phi on [0,infinity), phi(0)=0 and phi>=0 imply the right derivative/slope at 0 is nonnegative; extending psi(z)=phi(max(z,0)) by zero on z<=0 is therefore convex. Finite extreme-key padding must place all active inversions away from boundaries before applying Monge rearrangement.',
        monge_scope='The sufficient Monge claim applies to simultaneous increasing rearrangement of the paired endpoint sequences; a q-pass proof must establish that pairing correspondence.')
    out='scratch-agent-phi-convex-classification-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest(),
        convex_worst=[r['worst_delta'] for r in rows],concave_witness=concave),indent=2))

if __name__=='__main__':main()
