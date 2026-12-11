"""Fresh literal all-partner checks of OW, including exact/near resonance."""
from fractions import Fraction
from math import gcd
from collections import Counter
from pathlib import Path
import json


def check(M,c,g,a,totals):
    assert gcd(c,M)==1 and (g-c)%M==0
    inv=pow(c,-1,M)
    def value(i): return Fraction(i)+a*(inv*i%M)
    D=a*(M-1); span=int(2*D//g)+2
    out=[None]*M; moves=0
    def F(s):
        return sum(-(-((a+g)*t)//(M*g))-1 for t in range(1,s+1))
    for i in range(M):
        u=inv*i%M; x=value(i)
        right=sum(x>value(i+k*g) for k in range(1,span+1))
        left=sum(value(i-k*g)>x for k in range(1,span+1))
        assert right==F(u) and left==F(M-1-u)
        n=right-left; dest=i+g*n
        assert out[dest%M] is None
        out[dest%M]=x-M*(dest//M); moves+=right
        totals['named_key_partner_checks']+=1
    assert all(v is not None for v in out)
    heights=[out[i]-i for i in range(M)]
    totals.update(periodic_cases=1,periodic_moves=moves)
    return heights


def main():
    totals=Counter(); examples=[]
    for M in range(2,18):
        for c in range(1,M):
            if gcd(c,M)!=1: continue
            for g in [c,M+c,3*M+c]:
                for a in [Fraction(0),Fraction(1),Fraction(g,2),Fraction(3*g,2),Fraction(4*g),Fraction(7*g,3)]:
                    check(M,c,g,a,totals)
    for M in [2,4,8,16,32]:
        for K in [0,2,4,8,12,64]:
            for g in [1,3,17,101]:
                if gcd(g,M)!=1: continue
                heights=check(M,g%M,g,Fraction(K*g),totals)
                assert len(set(heights))==1
                assert heights[0]==Fraction(K*g*(M-1),2)
                totals['exact_annihilation_cases']+=1
        for K in [2,4,8,64]:
            for r in [1,3,5,11,31]:
                H=1<<16; g=H+r
                if K*r*(M-1)>=g: continue
                heights=check(M,g%M,g,Fraction(K*H),totals)
                assert max(heights)-min(heights)==K*r*(M-1)
                expected=sorted(Fraction(K*g*(M-1),2)-K*r*u for u in range(M))
                assert sorted(heights)==expected
                totals['near_resonance_cases']+=1
                if r==1: examples.append(dict(M=M,K=K,H=H,g=g,entry_span=K*H*(M-1),output_span=K*(M-1)))
    result=dict(scope='OW independent literal left/right actual inversion partners, named-key destinations and raw endpoints, with exact rational amplitude.',totals=dict(totals),near_resonance_examples=examples)
    Path('scratch-agent-oct28-lower-one-wave-exact-sort-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),examples=len(examples))))


if __name__=='__main__': main()
