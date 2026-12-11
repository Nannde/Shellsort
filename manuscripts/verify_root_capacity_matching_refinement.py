"""Check actual boundaries, costs, and closure in capacity-paid refinement."""
from itertools import permutations
from pathlib import Path
import json
import random


def close(s,g,n):
    out = set(s)
    for d in range(g,n):
        if d-g in out:
            out.add(d)
    return out


def smooth(t):
    x=1
    out=set()
    while x<t:
        y=x
        while y<t:
            out.add(y)
            y*=3
        x*=2
    return sorted(out,reverse=True)


def run_pass(a,g,matching=False):
    w=c=roots=0
    for i in range(g,len(a)):
        v,j,shift=a[i],i,0
        while j>=g:
            c+=1
            if a[j-g]<=v:break
            a[j]=a[j-g]
            j-=g;w+=1;shift+=1
        a[j]=v
        roots+=int(shift>0 and j<g)
    if matching:
        assert all(a[i]<=a[i+g] for i in range(len(a)-g))
    assert c==len(a)-g+w-roots
    return w,c,len(a)-g


def core(g):
    while g%2==0:g//=2
    while g%3==0:g//=3
    return g


def check(source,word,core_capacity=None):
    n=len(source)
    original=list(source);refined=list(source)
    s={0};t={0}
    total=[0,0,0];new=[0,0,0]
    macros=helpers=0
    J=Jp=Utotal=reduced_B=conductor_price=0
    compiled=[]
    for g in word:
        oldfee=run_pass(original,g)
        total=[x+y for x,y in zip(total,oldfee)]
        if g not in s:
            holes=[k for k in range(1,(n-1)//g+1) if k*g not in s]
            K=len(holes)
            c=holes[-1]+1
            assert c<=2*K
            q,r=divmod(n,g)
            def v(l):return min(l*(l-1)//2,l*K//2)
            u=r*v(q+1)+(g-r)*v(q)
            pair=sum(n-k*g for k in holes)
            assert pair<=2*u
            J+=(K+1)*(n-g);Jp+=n-g+u;Utotal+=u
            reduced_B+=n-g
            conductor_price+=(n-g)*len(smooth(2*K))
            macro=[k*g for k in smooth(c) if k*g<n and k*g not in s]
            bill=[0,0,0]
            for h in macro:
                if h in t:continue
                assert core(h)==core(g)
                assert all(p*h>=n or p*h in t for p in (2,3))
                assert all(refined[i]<=refined[i+p*h] for p in (2,3)
                           for i in range(n-p*h))
                fee=run_pass(refined,h,True)
                # Each matching runner has at most floor(l/2) swaps.
                qq,rr=divmod(n,h)
                assert fee[0]<=rr*((qq+1)//2)+(h-rr)*(qq//2)
                bill=[x+y for x,y in zip(bill,fee)]
                t=close(t,h,n);helpers+=1
                compiled.append(h)
            assert bill[0]<=oldfee[0] and bill[2]<=pair<=2*u
            assert bill[2]<=K*(n-g)
            new=[x+y for x,y in zip(new,bill)]
            macros+=1
        s=close(s,g,n)
        assert s==t and original==refined
    assert original==sorted(source)
    assert new[0]<=total[0] and new[2]<=2*Utotal
    assert 2*new[1]<=3*new[2] and sum(new)<=3*new[2]
    assert total[1]<=Jp+total[2]-reduced_B
    assert total[0]<=Jp-reduced_B and new[2]<=J-reduced_B
    if core_capacity is not None:
        assert all(core(g) in core_capacity for g in word)
        targets=[h for h in smooth(n) if 18*h<n];assigned={}
        for h in targets:
            a=b=0;v=h
            while v%2==0:a+=1;v//=2
            while v%3==0:b+=1;v//=3
            separator=close(close({0},2**(a+1),n),3**(b+1),n)
            r=next(r for r in compiled if r not in separator)
            assert 3*r<n and 2*r in separator and 3*r in separator
            assigned.setdefault(r,[]).append(h)
        for r,cells in assigned.items():assert len(cells)<=core_capacity[core(r)]
        Kcore=max(core_capacity.values());count=(len(targets)+Kcore-1)//Kcore
        assert 3*new[2]>=2*n*count
        assert 3*(J-reduced_B)>=2*n*count
        assert 3*(Jp-reduced_B)>=n*count
        assert 3*conductor_price>=2*n*count
    return macros,helpers,new[2]


def main():
    rng=random.Random(281029)
    counts=dict(histories=0,macros=0,helpers=0,compiled_scans=0)
    for n in range(2,8):
        words=[(1,),tuple(range(n-1,0,-1)),tuple(range(2,n))+(1,)]
        for source in permutations(range(n)):
            for word in words:
                row=check(source,word)
                counts['histories']+=1
                for name,value in zip(('macros','helpers','compiled_scans'),row):counts[name]+=value
    for n in (8,9,13,16,23,32,65,128):
        for _ in range(25):
            word=tuple(rng.randrange(1,n) for _ in range(12))+(1,)
            for source in (rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)]):
                row=check(source,word)
                counts['histories']+=1
                for name,value in zip(('macros','helpers','compiled_scans'),row):counts[name]+=value
    core_histories=0
    for n in (64,128,256,512):
        alphabet=[g for g in range(1,n) if core(g) in (1,5,11)]
        for _ in range(12):
            word=tuple(rng.choice(alphabet) for _ in range(8))+(1,)
            for source in (rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)]):
                row=check(source,word,{1:1,5:2,11:3});core_histories+=1
                counts['histories']+=1
                for name,value in zip(('macros','helpers','compiled_scans'),row):counts[name]+=value
    result=dict(status='PASS',counts=counts,
                core_certificate_histories=core_histories,
                scope='Actual endpoint/cost audit and fixed-core certificate lower CR8--9; no original actual-cost lower or unrestricted optimum inferred.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
