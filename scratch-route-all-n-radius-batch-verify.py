"""Independent checks of the whole-prefix, adaptively interleaved radius budget."""
import importlib.util
import json
import random
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("packing",ROOT/"scratch-route-all-n-packing-compression.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
rng=random.Random(71820261017)
counts=dict(interleaved_prefixes=0,actual_steps=0,marked_passes=0,
            pair_separations=0,closure_orders=0,ordinary_histories=0)


def radius(w,g):
    d=1
    while d<=g and mod.member(w,g-d) and mod.member(w,g+d):
        d+=1
    return d


def full_candidates(w):
    c,G=mod.invariants(w)
    return [g for g in range(1,c) if not mod.member(w,g)
            and mod.member(w,2*g) and mod.member(w,3*g)]


def saturate(w,R,reverse):
    w=tuple(w);word=[]
    while True:
        candidates=[g for g in full_candidates(w) if radius(w,g)>=R]
        if not candidates:return w,tuple(word)
        g=max(candidates) if reverse else min(candidates)
        word.append(g);w,gain=mod.adjoin_fundamental(w,g)


for q in range(2,41):
    initial=tuple(r*(q+1) for r in range(q));c0,G0=mod.invariants(initial)
    for trial in range(12):
        w=initial;R=rng.randrange(2,max(3,q+1));marked=[];fee=Fraction(0);word=[]
        for t in range(80):
            choices=full_candidates(w)
            if not choices:break
            g=rng.choice(choices);r=radius(w,g);word.append(g)
            if r>=R:
                assert all(abs(g-h)>=R for h in marked)
                counts["pair_separations"]+=len(marked)
                marked.append(g);fee+=Fraction(1,r);counts["marked_passes"]+=1
            w,gain=mod.adjoin_fundamental(w,g);counts["actual_steps"]+=1
        assert len(marked)<=((c0-2)//R+1 if c0>=2 else 0)
        assert fee<=Fraction(c0,R*R)+Fraction(1,R)
        counts["interleaved_prefixes"]+=1
    if q<=20:
        for R in (2,max(2,q//2),q):
            a,wa=saturate(initial,R,False);b,wb=saturate(initial,R,True)
            assert a==b
            counts["closure_orders"]+=1


def ordinary_pass(x,g):
    fee=0
    for i in range(g,len(x)):
        j=i
        while j>=g and x[j-g]>x[j]:
            x[j-g],x[j]=x[j],x[j-g];fee+=1;j-=g
    return fee


def random_retained(n,q):
    children=[[] for _ in range(n)];indeg=[0]*n
    for i in range(n):
        for d in (q,q+1):
            if i+d<n:children[i].append(i+d);indeg[i+d]+=1
    available=[i for i in range(n) if not indeg[i]];x=[None]*n
    for rank in range(n):
        j=rng.randrange(len(available));pos=available.pop(j);x[pos]=rank
        for nxt in children[pos]:
            indeg[nxt]-=1
            if not indeg[nxt]:available.append(nxt)
    return x


for q in range(2,18):
    w=tuple(r*(q+1) for r in range(q));R=max(2,q//3);steps=[]
    for t in range(30):
        eligible=[g for g in full_candidates(w) if radius(w,g)>=R]
        if eligible:g=max(eligible)
        else:
            candidates=mod.fundamental_minima(w)
            if not candidates:break
            g=max(candidates,key=lambda h:mod.adjoin_fundamental(w,h)[1])
        r=radius(w,g);steps.append((g,r));w,gain=mod.adjoin_fundamental(w,g)
    marked=[g for g,r in steps if r>=R]
    assert all(abs(a-b)>=R for i,a in enumerate(marked) for b in marked[i+1:])
    price=sum((Fraction(1,r) if r>=R else Fraction(1,2)) for g,r in steps)
    for n in (17,53,131):
        for trial in range(12):
            x=random_retained(n,q);total=0
            for g,r in steps:
                actual=ordinary_pass(x,g);assert actual<=n*(Fraction(1,r) if r>=R else Fraction(1,2));total+=actual
            assert total<=n*price
            counts["ordinary_histories"]+=1

audit=dict(status="PASS",scope="whole-prefix temporal gap packing, monotone closure, same ordinary histories",**counts)
(ROOT/"scratch-route-all-n-radius-batch-audit.json").write_text(json.dumps(audit,indent=2)+"\n",encoding="utf-8")
print(json.dumps(audit,indent=2))
