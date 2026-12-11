"""Fresh true old-frame binomial-basis ordinary concentration audit."""
import json,math
from random import Random


def F(t,r):return sum(4**(s%r)*9**(s//r) for s in range(t))
def choose(t):return min(range(3,t+1),key=lambda r:(F(t,r),r))
def v2(x):return (x&-x).bit_length()-1


def construct(h,t,r,c,R=2):
    H=1<<h;B=1<<t;rho=(1<<r)-1;lam=rho-B
    basis=[];details=[]
    for j in range((h+t-1)//t):
        d=1<<(j*t)
        for s in range(min(t,h-j*t)):
            q,b=divmod(s,r);g=0;terms=[]
            for a in range(q+1):
                coefficient=(1<<b)*math.comb(q,a)
                modulus=R**(a+1)*H;cold=pow(lam,a+1,modulus)*c%modulus
                oldgap=modulus+cold*d%modulus
                assert oldgap<2*R**(a+1)*H
                g+=coefficient*oldgap;terms.append((a+1,coefficient,oldgap))
            assert sum(coef*rho**a for a,coef,_ in [(i, (1<<b)*math.comb(q,i),0) for i in range(q+1)])==1<<s
            assert v2(g)==j*t+s
            assert g<2*R*H*(1<<b)*(R+1)**q
            basis.append(g);details.append(dict(v=j*t+s,s=s,q=q,b=b,g=g,terms=terms))
    m=(h+t-1)//t
    proxy_num=sum(g*g-4**v for v,g in enumerate(basis))
    FR=sum(4**(s%r)*(R+1)**(2*(s//r)) for s in range(t))
    assert proxy_num<4*R*R*H*H*m*FR
    return basis,details,proxy_num


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        value=x[i];z=i
        while z>=g:
            c+=1
            if x[z-g]<value:break
            x[z]=x[z-g];z-=g;w+=1
        x[z]=value
    return w,c,max(0,len(x)-g)


def actual(h,t,r,n,c,rng,stats):
    H=1<<h;B=1<<t;rho=(1<<r)-1;lam=rho-B
    top=h
    while 1<<top<n:top+=1
    x=list(range(n));rng.shuffle(x);fees=[0,0,0]
    for exponent in range(top,h-1,-1):
        K=1<<exponent;depth=exponent-h;unit=pow(lam,depth,K)*c%K
        oldmod=2*K;oldunit=pow(lam,depth+1,oldmod)*c%oldmod
        fee=rawpass(x,K);fees=[a+b for a,b in zip(fees,fee)];stats['actual_anchors']+=1
        for j in range((exponent-1)//t,-1,-1):
            d=1<<(j*t);u=unit*d%K;uf=unit*B*d%K;uo=oldunit*d%oldmod
            g=K+u;far=K+uf;oldgap=oldmod+uo;k=(rho*u-uo-uf)//K
            assert rho*u-uo-uf==k*K and k>=-2
            assert rho*g==oldgap+far+(rho-3+k)*K
            assert B*g==far+(B-1+(B*u-uf)//K)*K
            assert held(x,B*g) and held(x,rho*g)
            fee=rawpass(x,g);fees=[a+b for a,b in zip(fees,fee)]
            stats['actual_offsets']+=1;stats['true_parent_pairs']+=1
    basis,details,proxy_num=construct(h,t,r,c)
    assert all(held(x,g) for g in basis)
    Q=sum((value-i)**2 for i,value in enumerate(x))
    assert 4*Q<=n*proxy_num
    stats['ordinary_histories']+=1;stats['basis_held_checks']+=len(basis)
    for key,value in zip(('moves','comparisons','scans'),fees):stats[key]+=value


def main():
    rng=Random(2810286)
    stats=dict(parameter_cases=0,positive_basis_gaps=0,max_old_depth=0,
               ordinary_histories=0,actual_anchors=0,actual_offsets=0,
               true_parent_pairs=0,basis_held_checks=0,moves=0,comparisons=0,scans=0)
    examples=[]
    for h in list(range(3,65))+[80,96,128,192,256]:
        for t in sorted(set((3,min(h,4),min(h,8),min(h,16),h))):
            r=choose(t)
            for c in (1,(1<<h)-1,2*rng.randrange(1<<(h-1))+1):
                basis,details,proxy=construct(h,t,r,c)
                stats['parameter_cases']+=1;stats['positive_basis_gaps']+=h
                stats['max_old_depth']=max(stats['max_old_depth'],max(z['q']+1 for z in details))
                if h in (32,64,128,256) and t==h and c==1:
                    examples.append(dict(h=h,t=t,r=r,rho=(1<<r)-1,
                                         old_depth=max(z['q']+1 for z in details),
                                         proxy_num_bitlength=proxy.bit_length(),
                                         F_bitlength=F(t,r).bit_length()))
    for h,t in ((3,3),(4,3),(5,4),(6,4),(7,6),(8,8)):
        H=1<<h;r=choose(t)
        for n in (2*H+3,5*H+7,H*H+1):
            for c in (1,H-1):actual(h,t,r,n,c,rng,stats)
    general=[]
    for R in (2,4,8,16,32):
        for t in (8,12,16,24):
            candidates=[r for r in range(3,t+1) if (1<<r)-1>=2*R+3]
            if not candidates:continue
            r=min(candidates,key=lambda z:sum(4**(s%z)*(R+1)**(2*(s//z)) for s in range(t)))
            for h in (t,2*t+3):
                H=1<<h;B=1<<t;rho=(1<<r)-1;lam=rho-B;c=2*rng.randrange(H//2)+1
                basis,details,proxy=construct(h,t,r,c,R)
                oldmod=R*H;oldunit=lam*c%oldmod
                for j in range((h+t-1)//t):
                    d=1<<(j*t);u=c*d%H;far=c*B*d%H;uo=oldunit*d%oldmod
                    k=(rho*u-uo-far)//H
                    assert rho*u-uo-far==k*H and k>=-R
                    assert rho*(H+u)==oldmod+uo+H+far+(rho-R-1+k)*H
                    assert rho-R-1+k>=2
                general.append(dict(R=R,h=h,t=t,r=r,basis_count=len(basis)))
    polynomial=[]
    for L in (200,400,800,1600):
        t=L//4;q=L//100;r=(L+19)//20
        B=1<<t;R=1<<q;rho=(1<<r)-1;h=2*t+3;H=1<<h
        assert q>=1 and 2*R+3<=rho<B and r<t
        c=2*rng.randrange(H//2)+1
        basis,details,proxy=construct(h,t,r,c,R)
        oldmod=R*H;oldunit=(rho-B)*c%oldmod
        for j in range((h+t-1)//t):
            d=1<<(j*t);u=c*d%H;far=c*B*d%H;uo=oldunit*d%oldmod
            k=(rho*u-uo-far)//H
            assert rho*u-uo-far==k*H and k>=-R
            assert rho*(H+u)==oldmod+uo+H+far+(rho-R-1+k)*H
            assert rho-R-1+k>=2
        polynomial.append(dict(log2_h0=L,t=t,log2_R=q,r=r,
                               basis_count=len(basis),
                               max_old_depth=max(z['q']+1 for z in details)))
    out=dict(stats=stats,examples=examples,general_ratio_cases=general,
             polynomial_ratio_example_cases=polynomial,
             status='all positive-binomial and actual-history checks passed')
    with open('scratch-agent-oct28-global-positive-binomial-entry-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
