"""Independent full-chain image audit of order-free Fourier cost bounds."""
import cmath,itertools,math,json,random
from pathlib import Path


def potential(x,z):
    return sum(a*z**i for i,a in enumerate(x))


def stage(x,h,z):
    y=list(x); w=0; sumI=sumK2=cells=0
    for r in range(h):
        vals=x[r::h]; out=sorted(vals)
        w+=sum(a>b for i,a in enumerate(vals) for b in vals[i+1:])
        y[r::h]=out
        for m in range(1,len(x)):
            bits=[int(a>=m) for a in vals]
            low=bits.count(0); k=sum(bits[:low])
            I=sum(a>b for i,a in enumerate(bits) for b in bits[i+1:])
            assert k*k<=I
            sumK2+=k*k;sumI+=I;cells+=1
    n=len(x)
    assert sumK2<=sumI<=n*w
    assert abs(potential(x,z)-potential(y,z))<=2*n*math.sqrt(h*w)+1e-8
    delta=abs(1-z**h)
    if delta>1e-10:
        assert abs(potential(y,z))<=2*n*h/delta+1e-8
        assert abs(potential(y,z)-potential(range(n),z))<=4*n*h/delta+1e-8
    return y,w


def audit(x,Q,r):
    n=len(x);z=cmath.exp(2j*math.pi*r); P=abs(potential(x,z)-potential(range(n),z))
    y=list(x);W=0
    for h in Q:
        y,w=stage(y,h,z); W+=w
    assert y==list(range(n))
    constraints=0
    for cutoff in (0.75,1.0,1.5,max(1,n/3),max(1,n/2)):
        d=max((abs(1-z**h) for h in Q if h>cutoff),default=0)
        choices=[max(d,0.1),max(d,0.5),max(d,1.0),max(d,2.0)]
        if P>1e-10: choices.append(max(d,10*n*cutoff/P))
        for eps in choices:
            assert eps>0 and eps+1e-10>=d
            lhs=P/(n*eps)-5*cutoff/eps**2
            assert W+1e-7>=lhs
            constraints+=1
        if P>1e-10:
            a=P*P/(20*n*n*cutoff)
            b=P/(2*n*d) if d>1e-12 else math.inf
            assert W+1e-7>=min(a,b)
    return len(Q),constraints


def main():
    count=passes=constraints=0
    for n in range(2,6):
        for Q in itertools.permutations(range(1,n)):
            for x in itertools.permutations(range(n)):
                p,c=audit(x,Q,1/n); count+=1;passes+=p;constraints+=c
    rng=random.Random(20261010)
    for n in range(6,15):
        for trial in range(24):
            Q=list(range(1,n));rng.shuffle(Q)
            Q+=rng.sample(range(1,n),min(3,n-1))
            rng.shuffle(Q)
            x=list(range(n));rng.shuffle(x)
            p,c=audit(x,Q,rng.randint(1,n//2)/n)
            count+=1;passes+=p;constraints+=c
    for n in range(6,25):
        low=list(range((n+1)//2));high=list(range((n+1)//2,n))
        x=[low[i//2] if i%2==0 else high[i//2] for i in range(n)]
        for trial in range(3):
            Q=list(range(2,n,2))+[1,2,1]
            rng.shuffle(Q)
            p,c=audit(x,Q,0.5);count+=1;passes+=p;constraints+=c
    result=dict(input_words=count,full_passes=passes,cutoff_bounds=constraints,
                method='chain sort images; rank-cut binary inversion certificates',passed=True)
    Path('scratch-orderfree-fourier-root-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
