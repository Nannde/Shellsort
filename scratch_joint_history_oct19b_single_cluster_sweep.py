"""New seed-first single-cluster fundamental residue sweep.

Arithmetic/ordinary diagnostics only. No whole-history fee theorem is
inferred from the probes. Imports no frozen checker or registered driver.
"""
import argparse
import heapq
import json
import numpy as np


def gray(q):
    bits=q.bit_length()-1
    for i in range(q):
        a=i^(i>>1)
        r=0
        for _ in range(bits):
            r=2*r+(a&1)
            a>>=1
        yield r


def order(d):
    if d==1:
        return []
    even=[2*r for r in order(d//2)]
    if d==2:
        return even+[1]
    z=pow(3,-1,d)
    odd=[r for r in gray(d) if r&1 and r!=z]
    if d==4:
        return even+[z]+odd
    return even+[z]+[r for c in (7,5,1,3) for r in odd if r%8==c]


def apery(d,coins):
    inf=10**100
    w=[inf]*d
    w[0]=0
    hp=[(0,0)]
    while hp:
        cost,r=heapq.heappop(hp)
        if cost!=w[r]:
            continue
        for g in coins:
            s=(r+g)%d
            v=cost+g
            if v<w[s]:
                w[s]=v
                heapq.heappush(hp,(v,s))
    return w


def compile_word(d,b=1,independent=False):
    R=b*d+1
    w=np.arange(d,dtype=np.int64)*R
    ix=np.arange(d,dtype=np.int64)
    coins=[d,R]
    word=[]
    turns=order(d)
    assert sorted(turns)==list(range(1,d))
    for r in turns:
        lower=max((int(w[2*r%d])+1)//2,(int(w[3*r%d])+2)//3,r)
        g=r+d*max(0,(lower-r+d-1)//d)
        assert 2*g>=w[2*g%d] and 3*g>=w[3*g%d]
        if g<w[r]:
            v=(g&-g).bit_length()-1
            node=d//(2**v)
            assert 3*g>=R*(2**v)
            assert 3*g<=R*(2**v)+15*d
            word.append(g)
            coins.append(g)
            w=np.minimum(w,g+w[(ix-g)%d])
            if independent:
                assert list(w)==apery(d,coins)
    for r in range(d):
        cap=(R+15*d)/3 if r&1 else (2*R+30*d)/3
        assert w[r]<=cap
    return word,list(map(int,w))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--js',type=int,nargs='+',default=[1,2,3,4,5,6,7,8])
    ap.add_argument('--bs',type=int,nargs='+',default=[1,2,3,8,31,1000])
    ap.add_argument('--independent',action='store_true')
    args=ap.parse_args()
    total=0
    for j in args.js:
        d=2**j
        for b in args.bs:
            word,w=compile_word(d,b,args.independent)
            total+=len(word)
            print(json.dumps(dict(d=d,b=b,passes=len(word),conductor=max(w)-d+1)),flush=True)
    print(json.dumps(dict(total_passes=total)),flush=True)


if __name__=='__main__':
    main()
