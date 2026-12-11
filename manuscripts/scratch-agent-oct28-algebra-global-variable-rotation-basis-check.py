"""Fresh positive Newton witnesses at true physical old moduli, plus paid words."""
from pathlib import Path
from random import Random
import json


def coefficients(q,C):
    A=[1]
    for _ in range(q):
        A=[(A[a-1] if a else 0)+(C[a+1]*A[a] if a<len(A) else 0)
           for a in range(len(A)+1)]
    return A


def basis(H,B,R,Q,c,C,old,stats,ordinary_array=None):
    t=B.bit_length()-1;r=Q.bit_length()-1
    m=(H.bit_length()-2)//t+1
    F=sum(4**(s%r)*(R+max(C))**(2*(s//r)) for s in range(t))
    square_sum=0;d=1
    while d<H:
        width=min(t,(H//d).bit_length()-1)
        for s in range(width):
            q,b=divmod(s,r);A=coefficients(q,C)
            P=1;identity=0
            for a,x in enumerate(A):
                if a:P*=Q-C[a]
                identity+=x*P
            assert identity==Q**q
            assert sum(x*R**a for a,x in enumerate(A))<=(R+max(C))**q
            f=sum((1<<b)*x*(R**(a+1)*H+old[a]*d%(R**(a+1)*H))
                  for a,x in enumerate(A))
            assert (f&-f)==d*(1<<s)
            assert f<2*R*H*(1<<b)*(R+max(C))**q
            if ordinary_array is not None:
                assert held(ordinary_array,f)
                stats['literal_old_basis_held_checks']+=1
            square_sum+=f*f
            stats['exact_positive_basis_gaps']+=1
            stats['variable_newton_identities']+=q>0
            stats['partial_top_basis_gaps']+=width<t
        d*=B
    assert square_sum<=4*R*R*H*H*m*F
    stats['exact_entry_proxy_bounds']+=1


def arithmetic(stats):
    rng=Random(281063)
    for t in (4,5,6,8,12,16):
        B=1<<t
        for r in range(3,t):
            Q=1<<r
            for R in (2,4,8):
                cap=min(Q-2*R-3,R**4)
                if cap<1:continue
                cap-=not cap%2
                depth=2+(t-1)//r
                for h in (t,t+1,2*t-1,3*t+2):
                    H=1<<h;c=rng.randrange(H//2)*2+1
                    C=[rng.randrange((cap+1)//2)*2+1 for _ in range(depth)]
                    old=[];oldc=c
                    for k in range(depth):
                        modulus=H*R**(k+1)
                        oldc=oldc*(Q-C[k]-B)%modulus;old.append(oldc)
                    basis(H,B,R,Q,c,C,old,stats)
                    d=1;rho=Q-C[0]
                    while d<H:
                        g=H+c*d%H;far=H+c*B*d%H if B*d<H else H
                        oldG=R*H+old[0]*d%(R*H)
                        assert (rho*g-oldG-far)%H==0
                        assert rho*g-oldG-far>=2*H
                        assert (B*g-far)%H==0 and B*g>=far
                        stats['true_variable_rho_parents']+=1
                        d*=B
                    stats['arithmetic_parameter_paths']+=1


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


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def ordinary(stats):
    rng=Random(281064);B=32;Q=16;R=2;Cs=[1,7,3,5,7,1,5,3]
    for N in (48,80,128,256):
        for trial in range(3):
            a=list(range(N))
            if trial:rng.shuffle(a)
            else:a.reverse()
            top=1<<(N-1).bit_length();units={0:1};depth=3
            for k in range(depth):
                idx=-k;oldidx=idx-1;modulus=top*R**(k+1)
                units[oldidx]=units[idx]*(Q-Cs[idx%len(Cs)]-B)%modulus
            stages=top.bit_length()
            for stage in range(1,stages):
                H=top//R**stage
                units[stage]=units[stage-1]*pow(Q-Cs[stage%len(Cs)]-B,-1,H)%H if H>1 else 0
            for stage in range(stages):
                H=top//R**stage;c=units[stage];rho=Q-Cs[stage%len(Cs)]
                fees=insertion(a,H)
                for key,x in zip(('actual_moves','actual_comparisons','actual_scans'),fees):stats[key]+=x
                stats['actual_anchor_passes']+=1
                if H==1:break
                old=[units[stage-k] for k in range(1,depth+1)]
                C=[Cs[(stage-k)%len(Cs)] for k in range(depth)]
                basis(H,B,R,Q,c,C,old,stats,a)
                d=1;ds=[]
                while d<H:ds.append(d);d*=B
                for d in ds[::-1]:
                    g=H+c*d%H
                    assert held(a,B*g) and held(a,rho*g)
                    deg=[0]*N
                    for i in range(N):
                        for j in range(i+g,N,g):
                            if a[i]>a[j]:deg[i]+=1;deg[j]+=1
                    assert max(deg,default=0)<=(B-1)*(rho-1)
                    fees=insertion(a,g)
                    assert held(a,g)
                    for key,x in zip(('actual_moves','actual_comparisons','actual_scans'),fees):stats[key]+=x
                    stats['actual_offset_passes']+=1
                    stats['literal_parent_degree_checks']+=1
            assert a==sorted(a)
            stats['ordinary_complete_histories']+=1


def main():
    stats=dict(arithmetic_parameter_paths=0,exact_positive_basis_gaps=0,variable_newton_identities=0,
               partial_top_basis_gaps=0,exact_entry_proxy_bounds=0,true_variable_rho_parents=0,
               ordinary_complete_histories=0,actual_anchor_passes=0,actual_offset_passes=0,
               literal_parent_degree_checks=0,actual_moves=0,actual_comparisons=0,actual_scans=0)
    stats['literal_old_basis_held_checks']=0
    arithmetic(stats);ordinary(stats)
    result=dict(scope='Exact positive variable-rotation Newton basis and true old physical prices; paid ordinary full words; no coarse or TOTAL-rate claim',counts=stats)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
