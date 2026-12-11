"""Independent true two-frame phase-pair and ordinary-insertion NF audit."""
from math import prod
from random import Random
from collections import Counter
from pathlib import Path
import json


def digitsum(u,B):
    value=0
    while u:
        value+=u%B; u//=B
    return value


def places(H,B):
    ds=[]; d=1
    while d<H: ds.append(d); d*=B
    return ds


def raw(i,H,B,c,a):
    return i+a*digitsum(pow(c,-1,H)*i%H,B)


def parameters(H,B,R1,R2,c2):
    lam1=2*R1+3-B; lam2=2*R2+3-B
    assert lam1<0 and lam2<0
    c1=c2*pow(lam2,-1,R1*H)%(R1*H)
    c=c1*pow(lam1,-1,H)%H
    return lam1,lam2,c1,c


def literal_pass(a,g):
    W=C=0
    for root in range(g,len(a)):
        at=root; key=a[at]
        while at>=g:
            C+=1
            if a[at-g]<key: break
            a[at]=a[at-g]; at-=g; W+=1
        a[at]=key
    return W,C,max(0,len(a)-g)


def main():
    totals=Counter(); symbolic=[]; finite=[]; rng=Random(281031)
    for B,R1,R2,m in [(8,2,2,3),(8,2,2,4),(16,2,2,3),(16,2,4,3),(16,4,2,3),(32,2,4,3)]:
        H=B**m; c2=rng.randrange(1,R1*R2*H,2)
        lam1,lam2,c1,c=parameters(H,B,R1,R2,c2)
        a=R1*H//(B-(2*R1+3)); inv=pow(c,-1,H)
        values=[i+a*digitsum(inv*i%H,B) for i in range(H)]
        for d in places(R1*H,B):
            g=R1*H+(c1*d)%(R1*H)
            for i in range(H):
                diff=g+values[(i+g)%H]-(i+g)%H-(values[i]-i)
                assert diff>=0
                totals['old_last_table_phase_orders']+=1
        delta=lam1*lam2; phase=c*(H-delta)%H
        g2=R1*R2*H+c2
        observed=raw(phase+g2,H,B,c,a)-raw(phase,H,B,c,a)
        exact=g2-a*digitsum(H-delta,B)
        assert observed==exact
        assert digitsum(H-delta,B)>= (m-2)*(B-1)
        totals['two_frame_exact_phase_pairs']+=1
    for t in range(3,25):
        B=1<<t
        for R1 in [2,4,8]:
            for R2 in [2,4,8]:
                if max(2*R1+3,2*R2+3)>=B: continue
                m=8*R2+4; H=B**m; c2=1
                lam1,lam2,c1,c=parameters(H,B,R1,R2,c2)
                a=R1*H//(B-(2*R1+3))
                delta=lam1*lam2; g2=R1*R2*H+c2
                defect=g2-a*digitsum(H-delta,B)
                assert defect<0
                assert a*(B-(2*R1+3))<=R1*H
                symbolic.append(dict(t=t,R1=R1,R2=R2,m=m,negative_older_pair=True))
                totals['symbolic_joint_compatibility_failures']+=1
    B=8; R1=R2=2; m=3; H=B**m; c2=1
    lam1,lam2,c1,c=parameters(H,B,R1,R2,c2)
    a=R1*H//(B-(2*R1+3)); delta=lam1*lam2
    N=(2*R1*R2+1)*H; originals=[raw(i,H,B,c,a) for i in range(N)]
    ordering=sorted(range(N),key=lambda i:(originals[i],i)); rank={i:j for j,i in enumerate(ordering)}
    x=[rank[i] for i in range(N)]
    old1=[R1*H+(c1*d)%(R1*H) for d in places(R1*H,B)]
    for g in old1:
        assert all(x[i]<x[i+g] for i in range(N-g))
        test=x[:]; w,cc,ss=literal_pass(test,g); assert w==0
        totals.update(finite_inert_old_passes=1,finite_inert_old_comparisons=cc,finite_inert_old_scans=ss)
    g2=R1*R2*H+c2; phase=c*(H-delta)%H
    assert originals[phase]>originals[phase+g2]
    assert x[phase]>x[phase+g2]
    test=x[:]; w,cc,ss=literal_pass(test,g2); assert w>0
    totals.update(finite_older_moves=w,finite_older_comparisons=cc,finite_older_scans=ss)
    finite.append(dict(B=B,H=H,R1=R1,R2=R2,c2=c2,c1=c1,c_new=c,a=a,N=N,older_gap=g2,phase=phase,raw_pair_difference=originals[phase+g2]-originals[phase],older_moves=w,older_comparisons=cc,older_scans=ss))
    result=dict(scope='NF last-table held orders and exact older two-frame wrap obstruction on one original source, plus literal finite ordinary rank refinement.',totals=dict(totals),symbolic_cases=symbolic,finite_cases=finite)
    Path('scratch-agent-oct28-lower-negative-digit-two-frame-gate-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),finite_cases=len(finite))))


if __name__=='__main__': main()
