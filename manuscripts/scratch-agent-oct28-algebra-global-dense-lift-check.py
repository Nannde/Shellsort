"""True dense-lift parents, binary bases, paid ordinary words and RF violations."""
from pathlib import Path
from math import comb
from random import Random
import json


def dense(B,rho,K):return rho-sum(B**a for a in range(1,K+1))


def basis(H,B,R,rho,c,oldcs,stats,a=None):
    r=(rho+1).bit_length()-1;t=B.bit_length()-1;d=1
    assert rho+1==1<<r
    square=0
    while d<H:
        width=min(t,(H//d).bit_length()-1)
        for s in range(width):
            q,b=divmod(s,r)
            f=sum((1<<b)*comb(q,k)*(R**(k+1)*H+oldcs[k]*d%(R**(k+1)*H)) for k in range(q+1))
            assert f&-f==d*(1<<s)
            assert f<2*R*H*(1<<b)*(R+1)**q
            if a is not None:
                assert held(a,f);stats['literal_old_basis_held_checks']+=1
            square+=f*f;stats['exact_dense_basis_gaps']+=1
            stats['partial_top_basis_gaps']+=width<t
        d*=B
    m=((H.bit_length()-2)//t)+1
    F=sum(4**(s%r)*(R+1)**(2*(s//r)) for s in range(t))
    assert square<=4*R*R*H*H*m*F
    stats['exact_entry_proxy_bounds']+=1


def parents(H,B,R,rho,K,c,oldc,stats,a=None):
    d=1
    while d<H:
        g=H+c*d%H;oldG=R*H+oldc*d%(R*H)
        fars=[H+c*(B**k)*d%H for k in range(1,K+1)]
        coefficient=rho*g-oldG-sum(fars)
        assert coefficient%H==0 and coefficient>=0
        assert coefficient//H>=rho-2*R-2*K
        assert (B*g-fars[0])%H==0 and B*g>=fars[0]
        if a is not None:
            assert held(a,rho*g) and held(a,B*g)
            deg=[0]*len(a)
            for i in range(len(a)):
                for j in range(i+g,len(a),g):
                    if a[i]>a[j]:deg[i]+=1;deg[j]+=1
            assert max(deg,default=0)<=(B-1)*(rho-1)
            stats['literal_dense_parent_degree_checks']+=1
        stats['exact_dense_parent_pairs']+=1
        stats['partial_top_parent_pairs']+=B*d>=H
        d*=B


def arithmetic(stats):
    rng=Random(281071)
    for t in (4,5,6,8,12,16,24):
        B=1<<t
        for r in range(3,min(t,10)):
            rho=(1<<r)-1
            for R in (2,4,8,16):
                if rho<2*R+3:continue
                K=min(rho//8,(rho-2*R)//2)
                if not K:continue
                lam=dense(B,rho,K)
                assert lam%2 and lam%B==rho and lam<0
                for h in (t,t+1,2*t-1,3*t+2):
                    H=1<<h;c=rng.randrange(H//2)*2+1
                    depth=2+(t-1)//r;old=[];oldc=c
                    for k in range(depth):
                        modulus=H*R**(k+1);oldc=oldc*lam%modulus;old.append(oldc)
                    parents(H,B,R,rho,K,c,old[0],stats)
                    basis(H,B,R,rho,c,old,stats)
                    stats['arithmetic_dense_paths']+=1


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def insertion(a,g):
    w=c=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            c+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;w+=1
        a[j]=key
    return w,c,max(0,len(a)-g)


def ordinary(stats):
    rng=Random(281072)
    for B,R,rho,K in ((16,2,7,1),(32,2,15,2),(64,4,31,3),(128,4,63,7)):
        lam=dense(B,rho,K)
        for N in (64,128,256):
            for trial in range(2):
                a=list(range(N));rng.shuffle(a)
                top=1<<(N-1).bit_length();units={0:1};depth=4
                oldc=1
                for k in range(1,depth+1):
                    oldc=oldc*lam%(top*R**k);units[-k]=oldc
                H=top;s=0
                while H>=1:
                    if s:
                        units[s]=units[s-1]*pow(lam,-1,H)%H if H>1 else 0
                    c=units[s]
                    fees=insertion(a,H)
                    for key,x in zip(('actual_moves','actual_comparisons','actual_scans'),fees):stats[key]+=x
                    stats['actual_anchor_passes']+=1
                    if H==1:break
                    basis(H,B,R,rho,c,[units[s-k] for k in range(1,depth+1)],stats,a)
                    ds=[];d=1
                    while d<H:ds.append(d);d*=B
                    oldc=units[s-1]
                    for d in ds[::-1]:
                        g=H+c*d%H
                        fars=[H+c*B**k*d%H for k in range(1,K+1)]
                        oldG=R*H+oldc*d%(R*H)
                        assert (rho*g-oldG-sum(fars))%H==0
                        assert rho*g>=oldG+sum(fars)
                        assert held(a,rho*g) and held(a,B*g)
                        deg=[0]*N
                        for i in range(N):
                            for j in range(i+g,N,g):
                                if a[i]>a[j]:deg[i]+=1;deg[j]+=1
                        assert max(deg,default=0)<=(B-1)*(rho-1)
                        stats['literal_dense_parent_degree_checks']+=1
                        fees=insertion(a,g);assert held(a,g)
                        for key,x in zip(('actual_moves','actual_comparisons','actual_scans'),fees):stats[key]+=x
                        stats['actual_offset_passes']+=1
                    H=max(1,H//R);s+=1
                assert a==sorted(a);stats['ordinary_complete_dense_words']+=1


def departure(stats):
    records=[]
    for B,R,rho,K,M in ((8,2,3,4,4),(32,4,15,7,4),(256,8,127,15,8),(65536,1024,16383,2047,4)):
        lam=dense(B,rho,K);H=B**(K+1);u=sum(B**j for j in range(K+1))
        assert rho+1<B
        assert u+lam==rho+1 and (rho+1)%M==0
        for c in (1,17):
            oldc=c*lam%(R*H);G=R*H+oldc%(R*H)
            gs=[H+c*B**j%H for j in range(K+1)]
            conjugated=G-(M-3)*sum(gs)
            assert conjugated<0
            if H<=1<<20:
                i=c*u%H;inv=pow(c,-1,H)
                def pi(x):
                    z=inv*x%H
                    return x+sum(g*(0 if (z//B**j)%M in (0,M-1) else M-1-2*((z//B**j)%M))
                                 for j,g in enumerate(gs))
                assert pi(i+G)-pi(i)==conjugated
                stats['literal_RF_old_violation_phases']+=1
            stats['exact_RF_old_violation_identities']+=1
            records.append(dict(B=B,R=R,rho=rho,K=K,M=M,c=c,H_bits=H.bit_length(),
                                source_coordinate_identity=True,conjugated_gap_negative=True,
                                formal_parent_guard=rho>=2*R+2*K,
                                conjugated_gap_bits=abs(conjugated).bit_length()))
    return records


def main():
    stats=dict(arithmetic_dense_paths=0,exact_dense_parent_pairs=0,partial_top_parent_pairs=0,
               exact_dense_basis_gaps=0,partial_top_basis_gaps=0,exact_entry_proxy_bounds=0,
               ordinary_complete_dense_words=0,actual_anchor_passes=0,actual_offset_passes=0,
               literal_old_basis_held_checks=0,literal_dense_parent_degree_checks=0,
               actual_moves=0,actual_comparisons=0,actual_scans=0,
               exact_RF_old_violation_identities=0,literal_RF_old_violation_phases=0)
    arithmetic(stats);ordinary(stats);violations=departure(stats)
    result=dict(scope='Exact true dense-lift parents and old physical binary basis; literal complete ordinary words; RFdeparture identities separate from formal guard and no TOTAL rate claim',counts=stats,RF_departure=violations)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],counts=stats,RF_departure=violations)))


if __name__=='__main__':main()
