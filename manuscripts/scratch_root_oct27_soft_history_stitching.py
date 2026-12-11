"""Fresh literal validation of whole-suffix hybrid fees and high-gap deletion."""
from itertools import permutations
from collections import Counter
from random import Random
from pathlib import Path
import json


def run(x,word):
    a=list(x);w=c=s=0;n=len(a)
    for g in word:
        s+=max(0,n-g)
        for i in range(g,n):
            j=i
            while j>=g:
                c+=1
                if a[j-g]<a[j]:break
                a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return a,(w,c,s)


def project(x,R):
    z=[min(i+R,max(i-R,a)) for i,a in enumerate(x)]
    y=[0]*len(x)
    for rank,i in enumerate(sorted(range(len(x)),key=lambda i:(z[i],i))):y[i]=rank
    return y


def distance(x,y):
    t=[0]*len(x)
    for a,b in zip(x,y):t[a]=b
    return sum(t[i]>t[j] for i in range(len(t)) for j in range(i+1,len(t)))


def check(x,phases,radii,cnt):
    n=len(x);word=sum(phases,[]);_,actual=run(x,word)
    shadow=list(x);fees=[0,0,0];deltas=[0,0];sumK=sumL=0
    for j,(phase,R) in enumerate(zip(phases,radii)):
        z=project(shadow,R);K=distance(shadow,z)
        L=sum(max(0,abs(i-a)-R) for i,a in enumerate(shadow))
        assert K<=2*L
        suffix=sum(phases[j:],[])
        f=run(shadow,suffix)[1];fz=run(z,suffix)[1]
        for t in range(2):
            assert abs(f[t]-fz[t])<=K
            deltas[t]+=f[t]-fz[t]
        shadow,fee=run(z,phase)
        fees=[a+b for a,b in zip(fees,fee)]
        sumK+=K;sumL+=L;cnt['projections']+=1
    for t in range(2):assert actual[t]==fees[t]+deltas[t]
    assert actual[2]==fees[2]
    assert sum(actual)<=sum(fees)+2*sumK<=sum(fees)+4*sumL
    # Independent same-input deletion comparison for the entire base word.
    R=radii[0];small=[g for g in word if g<4*R]
    out,new=run(x,small);removed=sum(max(0,n-g) for g in word if g>=4*R)
    L=sum(max(0,abs(i-a)-R) for i,a in enumerate(x))
    assert new[0]<=actual[0]+4*L
    assert new[1]<=actual[1]-removed+4*L
    assert new[2]==actual[2]-removed
    assert sum(new)<=sum(actual)-2*removed+8*L
    if word and word[-1]==1:assert out==list(range(n))
    cnt['histories']+=1;cnt['actual_moves']+=actual[0]
    cnt['actual_comparisons']+=actual[1];cnt['actual_scans']+=actual[2]
    cnt['deleted_scans']+=removed
    cnt['nonzero_projection_histories']+=sumK>0
    # Multiple actual phase deletions: independent SH5 construction.
    truncated=[[g for g in phase if g<4*R] for phase,R in zip(phases,radii)]
    real_out,real_fee=run(x,sum(truncated,[]))
    shadow=list(x);base_total=deleted_total=tail_total=0
    for base,small,R in zip(phases,truncated,radii):
        tail_total+=sum(max(0,abs(i-a)-R) for i,a in enumerate(shadow))
        z=project(shadow,R)
        shadow,fb=run(z,base);ys,fs=run(z,small)
        bd=sum(max(0,n-g) for g in base if g>=4*R)
        assert shadow==ys
        assert fb[0]==fs[0] and fb[1]-fs[1]==bd and fb[2]-fs[2]==bd
        base_total+=sum(fb);deleted_total+=bd
    assert sum(real_fee)<=base_total-2*deleted_total+4*tail_total
    if word and word[-1]==1:assert real_out==list(range(n))
    cnt['phased_deletion_checks']+=1
    cnt['phased_deleted_scans']+=deleted_total


def main():
    rng=Random(271030);cnt=Counter()
    for n in range(2,8):
        for x in permutations(range(n)):
            phases=[[rng.randrange(1,n+2) for _ in range(3)] for _ in range(3)]
            phases[-1].append(1)
            check(x,phases,[rng.randrange(1,n+1) for _ in phases],cnt)
    for n in (9,17,31,65,129):
        for _ in range(8):
            x=list(range(n));rng.shuffle(x)
            phases=[[rng.randrange(1,n+2) for _ in range(6)] for _ in range(5)]
            phases[-1].append(1)
            check(x,phases,[rng.randrange(1,max(2,n//4)) for _ in phases],cnt)
    # SH6: one intrinsic reference for an entire divisible package,
    # followed by arbitrary NONdivisible global requests.
    for n in range(2,8):
        for x in permutations(range(n)):
            d=rng.randrange(1,n+1);R=rng.randrange(1,4)
            q=[rng.randrange(1,n+2) for _ in range(8)]+[1]
            small=[g for g in q if g<4*R]
            base=[d*g for g in q];new=[d*g for g in small]
            suffix=[rng.randrange(1,n+2) for _ in range(5)]+[1]
            L=0
            for r in range(min(d,n)):
                vals=list(x[r::d]);ranks={a:i for i,a in enumerate(sorted(vals))}
                L+=sum(max(0,abs(i-ranks[a])-R) for i,a in enumerate(vals))
            xb,fb=run(x,base);xn,fn=run(x,new)
            assert xb==xn==run(x,[d])[0]
            bd=sum(max(0,n-d*g) for g in q if g>=4*R)
            assert fn[0]<=fb[0]+4*L
            assert fn[1]<=fb[1]-bd+4*L
            assert fn[2]==fb[2]-bd
            ob,cb=run(x,base+suffix);on,cn=run(x,new+suffix)
            assert ob==on==list(range(n))
            assert tuple(a-b for a,b in zip(cb,cn))==tuple(a-b for a,b in zip(fb,fn))
            assert sum(cn)<=sum(cb)-2*bd+8*L
            cnt['exact_exit_package_histories']+=1
            cnt['package_deleted_scans']+=bd
    out={'counts':dict(cnt),'scope':'Exact multiple-projection whole-suffix telescopes and actual high-gap scan deletion, no new full asymptotic rate.'}
    Path(__file__).with_name('scratch-root-oct27-soft-history-stitching-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
