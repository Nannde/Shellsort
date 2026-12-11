"""Independent literal tests of dense-tail bridges and paid parent compilation.

Writes only this new scratch audit. No frozen verifiers or registrations.
"""
import json
from itertools import permutations
from random import Random


def held(a,g):
    return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def dense(a,H):
    return all(held(a,g) for g in range(H,len(a)))


def run(a,g):
    a=list(a);w=c=0;sites=set();matching=True
    for i in range(g,len(a)):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:break
            if j-g in sites or j in sites:matching=False
            sites.update((j-g,j))
            a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return a,(w,c,max(0,len(a)-g)),matching


def compiled(H,g):
    seen=set();out=[]
    def acquire(h):
        if h>=H or h in seen:return
        acquire(2*h);acquire(3*h);out.append(h);seen.add(h)
    acquire(g)
    return out


def check(a,H,g):
    assert dense(a,H)
    y,fee,_=run(a,g)
    n=len(a);r=(H-1)//g
    pair_bound=sum(max(0,n-k*g) for k in range(1,r+1))
    assert fee[0]<=pair_bound<=n*r
    x=list(a);paid=[0,0,0];word=compiled(H,g)
    for h in word:
        assert held(x,2*h) and held(x,3*h)
        x,f,m=run(x,h)
        assert m and f[0]<=n//2 and dense(x,H)
        paid=[u+v for u,v in zip(paid,f)]
    assert x==y and paid[0]<=fee[0]
    assert paid[0]<=n//2*len(word)
    assert paid[1]<=paid[0]+paid[2]
    assert paid[2]==sum(n-h for h in word)
    return len(word),fee[0],paid[0]


def lca_rectangles(n):
    nodes=[]
    def tree(lo,hi):
        if hi-lo<=1:return
        m=(lo+hi)//2;nodes.append((lo,m,hi));tree(lo,m);tree(m,hi)
    tree(0,n)
    cnt=0
    for b in range(n):
        for a in range(b+1,n):
            total=0
            for lo,m,hi in nodes:
                K=lambda u,v:int(b<=u and a>=v)
                val=K(m-1,m)-K(lo-1,m)-K(m-1,hi)+K(lo-1,hi)
                assert val==int(lo<=b<m<=a<hi)
                total+=val;cnt+=1
            assert total==1
    return cnt


def main():
    counts=dict(exhaustive_sources=0,bridge_cases=0,compiled_passes=0,
                larger_histories=0,source_formula_checks=0,lca_pair_node_checks=0)
    for n in range(2,8):
        for a in permutations(range(n)):
            for H in range(2,n+1):
                if not dense(a,H):continue
                counts['exhaustive_sources']+=1
                for g in range(1,H):
                    p,_,_=check(a,H,g)
                    counts['bridge_cases']+=1;counts['compiled_passes']+=p
    rng=Random(271043)
    examples=[]
    for n in (13,31,64,97):
        for H in (3,7,n//2,n):
            for _ in range(4):
                a=list(range(n));rng.shuffle(a)
                old=list(range(H,n));rng.shuffle(old);prefix=[0,0,0]
                for h in old:
                    a,f,_=run(a,h);prefix=[u+v for u,v in zip(prefix,f)]
                for g in sorted({1,max(1,(H+2)//3),max(1,H//2)}):
                    if g>=H:continue
                    p,d,c=check(a,H,g)
                    counts['larger_histories']+=1
                    examples.append(dict(n=n,H=H,g=g,paid_prefix=prefix,
                                         direct_moves=d,compiled_moves=c,compiled_passes=p))
    for g in (1,2,5):
        for k in range(1,9):
            R=2*k;n=3*R*g
            a=[(b%3)*R*g+(b//3)*g+r for b in range(3*R) for r in range(g)]
            assert sorted(a)==list(range(n)) and held(a,3*g)
            _,f,_=run(a,g)
            assert f[0]==g*(6*k*k-3*k)
            if k>=2:
                assert a[2*g]>a[6*g] and not held(a,4*g)
                assert not dense(a,3*g)
            counts['source_formula_checks']+=1
    for n in range(2,35):counts['lca_pair_node_checks']+=lca_rectangles(n)
    out=dict(scope='dense-tail compiler corollary and correction of entry-class conflation; LCA reuse of section334',
             counts=counts,examples=examples)
    with open('scratch-root-oct27-dense-tail-bridge-recovery-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(counts))


if __name__=='__main__':main()
