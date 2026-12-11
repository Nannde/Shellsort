"""Fresh true old-frame positive base7 valuation/MGF-entry audit."""
import json,math
from random import Random


def digits7(n):
    result=[]
    while n:result.append(n%7);n//=7
    return result or [0]


def v2(x):return (x&-x).bit_length()-1


def construct(h,t,c):
    H=1<<h;B=1<<t;lam=7-B;basis=[];details=[]
    for j in range((h+t-1)//t):
        d=1<<(j*t)
        for s in range(min(t,h-j*t)):
            qs=digits7(1<<s);g=0;terms=[]
            for a,q in enumerate(qs):
                mod=(1<<(a+1))*H;cold=pow(lam,a+1,mod)*c%mod
                G=mod+cold*d%mod
                assert G%mod!=0 and G<(1<<(a+2))*H
                g+=q*G;terms.append((a+1,q,G))
            assert v2(g)==j*t+s
            A=len(qs)-1
            assert g<48*H*(1<<A)
            assert (sum(q*7**a for a,q in enumerate(qs)))==(1<<s)
            basis.append(g);details.append(dict(v=j*t+s,s=s,A=A,g=g,terms=terms))
    assert len(basis)==h
    return basis,details


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        val=x[i];z=i
        while z>=g:
            c+=1
            if x[z-g]<val:break
            x[z]=x[z-g];z-=g;w+=1
        x[z]=val
    return w,c,max(0,len(x)-g)


def actual(h,t,n,c,rng,stats):
    H=1<<h;B=1<<t;lam=7-B
    top=h
    while 1<<top<n:top+=1
    x=list(range(n));rng.shuffle(x)
    fees=[0,0,0]
    previous=None
    for exponent in range(top,h-1,-1):
        K=1<<exponent;depth=exponent-h;unit=pow(lam,depth,K)*c%K
        if previous is None:
            oldK=2*K;oldunit=pow(lam,depth+1,oldK)*c%oldK
            previous=(oldK,oldunit)
        oldK,oldunit=previous
        assert oldK==2*K
        fee=rawpass(x,K);fees=[a+b for a,b in zip(fees,fee)]
        stats['actual_anchors']+=1
        for j in range((exponent-1)//t,-1,-1):
            d=1<<(j*t);r=unit*d%K;far=unit*B*d%K
            g=K+r;f=K+far;oldG=oldK+oldunit*d%oldK
            q=(7*r-(oldunit*d%oldK)-far)//K
            assert 7*r-(oldunit*d%oldK)-far==q*K and q>=-2
            assert 7*g==oldG+f+(4+q)*K
            assert B*g==f+(B-1+(B*r-far)//K)*K
            assert held(x,B*g) and held(x,7*g)
            fee=rawpass(x,g);fees=[a+b for a,b in zip(fees,fee)]
            assert held(x,g)
            stats['true_parent_pairs']+=1;stats['actual_offsets']+=1
        previous=(K,unit)
    basis,details=construct(h,t,c)
    assert all(held(x,g) for g in basis)
    Vnum=sum(g*g-4**v for v,g in enumerate(basis))
    Q=sum((val-i)**2 for i,val in enumerate(x))
    assert 4*Q<=n*Vnum
    stats['ordinary_histories']+=1;stats['basis_held_checks']+=len(basis)
    for key,val in zip(('moves','comparisons','scans'),fees):stats[key]+=val


def main():
    rng=Random(2810285)
    stats=dict(parameter_cases=0,positive_basis_gaps=0,max_old_depth=0,
               ordinary_histories=0,actual_anchors=0,actual_offsets=0,
               true_parent_pairs=0,basis_held_checks=0,moves=0,comparisons=0,scans=0)
    examples=[]
    for h in list(range(3,65))+[80,96,128,192,256]:
        for t in sorted(set((3,min(h,4),min(h,8),min(h,16),h))):
            for c in (1,(1<<h)-1,2*rng.randrange(1<<(h-1))+1):
                basis,details=construct(h,t,c)
                stats['parameter_cases']+=1;stats['positive_basis_gaps']+=h
                stats['max_old_depth']=max(stats['max_old_depth'],max(z['A']+1 for z in details))
                if h in (32,64,128,256) and t==h and c==1:
                    m=(h+t-1)//t
                    Vnum=sum(g*g-4**v for v,g in enumerate(basis))
                    examples.append(dict(h=h,t=t,old_depth=max(z['A']+1 for z in details),
                                         variance_log2=Vnum.bit_length()-2,
                                         one_frame_proxy_log2=2*h+2*t+math.log2(m)))
    for h,t in ((3,3),(4,3),(5,3),(6,3),(6,4),(7,4),(8,6)):
        H=1<<h
        for n in (2*H+3,5*H+7,H*H+1):
            for c in (1,H-1):actual(h,t,n,c,rng,stats)
    out=dict(stats=stats,examples=examples,status='all positive-entry and actual-history checks passed')
    with open('scratch-agent-oct28-global-positive-base-seven-entry-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
