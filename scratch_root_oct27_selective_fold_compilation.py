"""Exact selector and actual full-history checks of SC3."""
from fractions import Fraction as F
from itertools import product
from random import Random
from pathlib import Path
import json,importlib.util


def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def packet_price(U,b,refined=False):
    if not U:return F(0)
    d=1<<b
    if not refined:return F(U*b,2)
    if d<=U:phi=F(d)
    else:
        e=0
        while U*(1<<e)<d:e+=1
        phi=F(U*(1+e))
    return min(F(U*b,2),phi-1,F(d-1,2))


def price(gaps,caps,a,V,b,S,refined=False):
    D=[i for i in range(len(gaps)) if i not in S]
    if not D:return F(3*a*len(S))
    U=max(caps[i] for i in D)
    if U==0:return F(3*a*len(S)+2*len(D))
    return F(3*a*len(S)+2*len(D))+2*packet_price(U,b,refined)+F(V,min(gaps[i] for i in D)*(1<<b))


def select(gaps,caps,a,V,b,refined=False):
    m=len(gaps);sets={tuple(range(m))}
    for G in gaps:
        for U in caps:sets.add(tuple(i for i in range(m) if gaps[i]<G or caps[i]>U))
    return min((price(gaps,caps,a,V,b,set(S),refined),S) for S in sets)


def main():
    rng=Random(271040);counts={'selector_cases':0,'actual_histories':0,'macro_endpoints':0};examples=[]
    for m in range(1,9):
        for _ in range(20):
            gaps=rng.sample(range(1,100),m);caps=[rng.randrange(0,20) for _ in range(m)]
            a=rng.randrange(1,8);V=rng.randrange(1,10000);b=rng.randrange(0,12)
            for refined in (False,True):
                got=select(gaps,caps,a,V,b,refined)
                expected=min((price(gaps,caps,a,V,b,{i for i in range(m) if mask>>i&1},refined),tuple(i for i in range(m) if mask>>i&1)) for mask in range(1<<m))
                assert got[0]==expected[0];counts['selector_cases']+=1
    op=load('op','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
    for h,t in ((3,3),(4,3),(5,3),(5,5)):
        pg=op.construct(h,t);H=1<<h;V=F((H*H-1)*((H+1)**2-1),12)
        for rep in range(8):
            n=3*H*H+1;x=list(range(n));rng.shuffle(x)
            for g in (H,H+1):op.rawpass(x,g)
            for j in range(pg['J']):
                mods=pg['modules'][j*h:(j+1)*h];gaps=[m[0] for m in mods];caps=[(pg['ell']-1)//2]*h
                cost,S,b=min((select(gaps,caps,pg['a'],V,b,True)[0],select(gaps,caps,pg['a'],V,b,True)[1],b) for b in range(0,2*h+6))
                # Also exercise nonoptimal partial subsets; choices remain parameter-only.
                if rep%2:S=tuple(i for i in range(h) if (i+rep)%3==0);b=h;cost=price(gaps,caps,pg['a'],V,b,set(S),True)
                direct=x[:];total=0
                for i,(g,_,_,_,kernel) in enumerate(mods):
                    op.rawpass(direct,g)
                    for z in kernel if i in S else [g]:
                        if i in S:assert op.held(x,2*z) and op.held(x,3*z)
                        total+=sum(op.rawpass(x,z))
                    assert x==direct;counts['macro_endpoints']+=1
                assert total<=n*cost
            counts['actual_histories']+=1
        examples.append({'h':h,'t':t,'entry_variance':str(V)})
    out={'counts':counts,'examples':examples,'scope':'Exact optimization of SC3 certificate and literal selective kernels; no growing-row coarse-fee claim.'}
    Path(__file__).with_name('scratch-root-oct27-selective-fold-compilation-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
