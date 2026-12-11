"""Actual all-prefix retirement budget and independent affine edge checks."""
import json
from random import Random
from scratch_root_oct24_multichain_fold import fold,edge_fee
from scratch_root_oct27_gray_prefix_module import execute
from scratch_root_oct27_deferred_matching_cleanup import cmp_distance


def project(a):
    e=a[0]+a[2];o=a[1]+a[3]
    return ((e+1)//2,(o+1)//2,e//2,o//2)


def fee(A,T,g):
    diff=[y-x for x,y in zip(A,T)]
    assert sorted(diff)==[0,0,0,1]
    # Existing finite-runner fee clips indices at zero. Normalize BOTH
    # vectors by a common physical translation before using it here.
    shift=max(0,-min(A))+8
    return edge_fee(tuple(x+shift for x in A),diff.index(1),g)


def phi(A,g):
    B=project(A);X=fold(A,g)
    death=A!=B and X==project(X)
    if not death:return 0,0
    h0=A[0]!=B[0];h1=A[1]!=B[1]
    e=A[0]+A[2]-A[1]-A[3]
    value=1 if h0 and h1 else ((1 if e<=0 else -1) if h0 else (-1 if e<=0 else 1))
    return 1,value


def edge_checks():
    count=0
    for g in range(3,24,2):
        for e in range(-6*g,6*g+1):
            for flags in range(4):
                A=[(e+1)//2,0,e//2,0]
                if flags&1:
                    s=1 if e%2==0 else -1;A[0]+=s;A[2]-=s
                if flags&2:A[1]+=1;A[3]-=1
                A=tuple(A)
                for r in range(4):
                    T=list(A);T[r]+=1;T=tuple(T)
                    if not(-1<=T[0]-T[2]<=2 and -1<=T[1]-T[3]<=2):continue
                    B,U=project(A),project(T);X,Y=fold(A,g),fold(T,g)
                    K=fee(A,T,g)+fee(X,Y,2)-fee(A,T,2)-fee(B,U,g)
                    da,pa=phi(A,g);dt,pt=phi(T,g)
                    assert -1<=K<=1
                    assert da or dt or K==0
                    assert 2*K<=da+dt+pt-pa
                    count+=1
    return count


def hole_thresholds(a):
    return {r for i in range(len(a)-2) if a[i]>a[i+2] for r in range(a[i+2],a[i])}


def trajectory(source,P,R):
    x=source[:];execute(x,[4,6]);n=len(x)
    A=x[:];oldholes=hole_thresholds(A);initial=len(oldholes)
    sumkappa=sumdistance=retired=0;steps=[]
    for g in P:
        assert g>=2
        Z=A[:];w_before=execute(Z,[2])['moves']
        Y=Z[:];ref=execute(Y,[g])['moves']
        actual=execute(A,[g])['moves']
        Znext=A[:];w_after=execute(Znext,[2])['moves']
        newholes=hole_thresholds(A)
        assert newholes<=oldholes
        K=len(oldholes-newholes);oldholes=newholes
        kappa=actual+w_after-w_before-ref
        D=cmp_distance(Znext,Y)
        assert kappa<=K and abs(kappa)<=2*K and D<=K
        sumkappa+=kappa;sumdistance+=D;retired+=K
        steps.append(dict(gap=g,kappa=kappa,retired=K,repair_endpoint_distance=D))
    assert retired<=initial<=n-1
    a=x[:];b=x[:]
    delayed=execute(a,P+[2]+R);early=execute(b,[2]+P+R)
    delta=delayed['moves']-early['moves']
    assert delta<=sumkappa+sumdistance<=2*retired
    assert abs(delta)<=3*retired
    return dict(n=n,prefix=P,suffix=R,steps=steps,initial_hole_thresholds=initial,
                retired=retired,delta_moves=delta,signed_local_sum=sumkappa,
                tail_distance_sum=sumdistance,delayed=delayed,early=early)


if __name__=='__main__':
    checked=edge_checks();rng=Random(271050);results=[]
    for n in (8,16,31,64,127):
        for trial in range(20):
            x=list(range(n));rng.shuffle(x)
            P=rng.sample(range(2,n),min(10,n-2))
            R=rng.sample(range(2,n),min(6,n-2))+[1]
            results.append(trajectory(x,P,R))
    with open('scratch-root-oct27-retirement-ledger-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(affine_edge_checks=checked,results=results,
                       scope='symbolic move-ledger calibration; no analogous comparison-retirement theorem'),f,indent=2)
    print(json.dumps(dict(affine_edge_checks=checked,histories=len(results),
                         local_steps=sum(len(r['steps']) for r in results),
                         retired=sum(r['retired'] for r in results))))
