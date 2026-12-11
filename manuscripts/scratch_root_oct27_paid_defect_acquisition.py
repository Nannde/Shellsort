"""Exact 2q-held cleanup price and same-baseline fixed repair insertion."""
import json
from collections import Counter
from itertools import permutations
from random import Random


def held(a,g):
    return all(a[i]<a[i+g] for i in range(len(a)-g))


def literal(a,g):
    a=list(a);w=c=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:break
            a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return a,(w,c,max(0,len(a)-g))


def inv(a):
    return sum(x>y for i,x in enumerate(a) for y in a[i+1:])


def price(a,q,check_thresholds=False):
    n=len(a)
    assert held(a,2*q)
    M=sum(max(a[i]-a[i+q],0) for i in range(n-q))
    J=D=R=0
    for r in range(q):
        chain=a[r::q]
        order={key:i for i,key in enumerate(sorted(chain))}
        R+=len(chain)>1 and chain[0]>chain[1]
        for A,b in zip(chain,chain[1:]):
            if A>b:J+=order[A]-order[b];D+=1
    y,(w,c,s)=literal(a,q)
    assert 2*w==J+D
    assert c==w+s-R
    assert D<=J<=M and w<=M
    F=sum(abs(A-b) for A,b in zip(a,y))
    rel=[None]*n
    for A,b in zip(a,y):rel[A]=b
    distance=inv(rel)
    assert distance<=F<=2*M
    assert distance<=w+2*(M-J)
    acquisition=2*M-J+D
    assert w+distance<=acquisition<=2*M
    if check_thresholds:
        coarea=parity=mass=0
        for r in range(q):
            chain=a[r::q]
            for t in range(n-1):
                z=[int(key>t) for key in chain]
                d=sum(u>v for u,v in zip(z,z[1:]))
                first=next((i for i,v in enumerate(z) if v==1),len(z))
                last=max((i for i,v in enumerate(z) if v==0),default=-1)
                if first<last:assert z[first:last+1]==[1,0]*d
                hamming=sum(u!=v for u,v in zip(z,sorted(z)))
                assert hamming==2*((d+1)//2)
                coarea+=hamming;parity+=d%2;mass+=d
        assert coarea==F==M+parity and mass==M
    return y,dict(M=M,J=J,D=D,R=R,W=w,C=c,S=s,F=F,distance=distance,
                  acquisition=acquisition)


def execute(a,word):
    total=[0,0,0]
    for g in word:
        a,fees=literal(a,g)
        total=[u+v for u,v in zip(total,fees)]
    return a,total


def compile_check(source,baseline,repairs):
    # repairs=(baseline boundary, gap); ordered independently of input.
    a=list(source);states=[a]
    for g in baseline:
        a,_=literal(a,g);states.append(a)
    masses=[];prices=[];records=[]
    for t,q in repairs:
        # An input-independent certificate, not accidental entry sortedness.
        assert 2*q>=len(source) or 2*q in baseline[:t]
        _,p=price(states[t],q)
        masses.append(p['M'])
        prices.append(p['acquisition']);records.append(p['R'])
    modified=[]
    for t in range(len(baseline)+1):
        modified.extend(q for boundary,q in repairs if boundary==t)
        if t<len(baseline):modified.append(baseline[t])
    x,old=execute(source,baseline);y,new=execute(source,modified)
    assert x==y==list(range(len(source)))
    M=sum(masses);scans=sum(len(source)-q for t,q in repairs)
    P=sum(prices);R=sum(records)
    assert new[0]-old[0]<=P<=2*M
    assert new[1]-old[1]<=P+scans-R
    assert new[2]-old[2]==scans
    assert sum(new)-sum(old)<=2*P+2*scans-R<=4*M+2*scans
    return dict(repairs=len(repairs),baseline_mass=M,move_delta=new[0]-old[0],
                comparison_delta=new[1]-old[1],scan_delta=scans)


def main():
    stats=Counter()
    for n in range(2,8):
        for a in permutations(range(n)):
            for q in range(1,n):
                if held(a,2*q):
                    price(a,q,True);stats['allsmall_prices']+=1
    rng=Random(271039)
    example=None
    for n in (12,24,48,96):
        for q in range(1,min(n,12)):
            for _ in range(4):
                a=list(range(n));rng.shuffle(a)
                a,_=literal(a,2*q)
                y,p=price(a,q,True)
                tail=[rng.randrange(1,n) for _ in range(8)]+[1]
                _,old=execute(a,tail)
                _,new=execute(a,[q]+tail)
                assert new[0]-old[0]<=p['W']+p['distance']<=p['acquisition']<=2*p['M']
                assert new[1]-old[1]<=p['C']+p['distance']<=p['acquisition']+n-q-p['R']
                assert new[2]-old[2]==n-q
                stats['arbitrary_tail_prices']+=1
                stats['long_cleanup_cases']+=p['W']>n//2
                if p['W']>n//2 and example is None:
                    example=dict(n=n,q=q,input=a,price=p)
    compiler=[]
    for n in (17,32,65,128):
        for _ in range(12):
            baseline=list(range(2,n));rng.shuffle(baseline)
            baseline=baseline[:min(18,n-2)]+[1]
            candidates=[(t,q) for t in range(len(baseline)) for q in range(1,n)
                        if 2*q>=n or 2*q in baseline[:t]]
            repairs=sorted(rng.sample(candidates,5))
            # Same fixed baseline/repair word, several unrelated inputs.
            for _ in range(3):
                a=list(range(n));rng.shuffle(a)
                compiler.append(compile_check(a,baseline,repairs))
    stats['fixed_word_families']=48;stats['complete_compiler_histories']=len(compiler)
    out=dict(scope='paid actual cleanup and fixed complete-word insertion; no uniform small-stock theorem',
             counts=dict(stats),long_cleanup_example=example,compiler=compiler)
    with open('scratch-root-oct27-paid-defect-acquisition-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(counts=dict(stats),compiler_move_delta_range=
        [min(r['move_delta'] for r in compiler),max(r['move_delta'] for r in compiler)])))


if __name__=='__main__':main()
