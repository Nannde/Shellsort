"""Independent actual-insertion audit of the two-list atom closure and entropy payment.
Uses no agent orbit/state generator; formulas are tested against actual gap insertion.
2026-10-11. Finite tests audit the analytic proof; no fitted asymptotic assertion.
"""
from collections import Counter
from math import log, ceil
from random import Random

def atom(s):
    return list(range(1,2*s,2))+list(range(0,2*s,2))

def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))

def insertion(x,q):
    y=x[:]; w=0; spans=[]
    for i in range(q,len(y)):
        j=i
        while j>=q and y[j-q]>y[j]:
            spans.append(y[j-q]-y[j]); y[j-q],y[j]=y[j],y[j-q]
            w+=1;j-=q
    return y,w,spans

def transition(s,q):
    if q>s:return [(2*s,s)],0
    a,r=divmod(s,q)
    pieces=[]
    for _ in range(a):
        if r:pieces.append((2*r,r))
        pieces.append((1,0))
        if q-r-1:pieces.append((2*(q-r-1),q-r-1))
        pieces.append((1,0))
    if r:pieces.append((2*r,r))
    return pieces,q*a*(a+1)//2

def concatenate(pieces):
    x=[];offset=0
    for size,s in pieces:
        block=atom(s) if s else [0]*size
        assert size==2*s or s==0 and size==1
        x.extend(offset+r for r in block);offset+=size
    return x

def entropy(pieces):
    return sum(size*log(size) for size,_ in pieces if size)

def main():
    transitions=events=words=passes=0
    for s in range(1,97):
        x=atom(s)
        for q in range(1,s+3):
            expected,cost=transition(s,q)
            y,w,spans=insertion(x,q)
            assert y==concatenate(expected) and w==cost
            assert inv(y)==sum(h*(h+1)//2 for _,h in expected)
            assert sum(size for size,_ in expected)==2*s
            if q<=s:
                a,r=divmod(s,q)
                assert max(spans)==2*(s-q)+1
                assert inv(x)-inv(y)<=(2*(s-q)+1)*w
                slack=2*((2*(s-q)+1)*w-inv(x)+inv(y))
                assert slack==a*((a-1)*((2*a+1)*q*q+2*q*r+q)+2*r*(r+1))
                drop=entropy([(2*s,s)])-entropy(expected)
                assert -1e-8<=drop<=4*log(5)*w+1e-8
                assert max([h for _,h in expected],default=0)<q
            transitions+=1;events+=w
    rng=Random(18720261011)
    for s in range(1,45):
        for _ in range(14):
            n=2*s+(s%3);x=atom(s)+list(range(2*s,n));pieces=[(2*s,s)]+[(1,0)]*(n-2*s)
            gaps=[rng.randrange(1,n) for _ in range(rng.randrange(5,55))]
            gaps.extend([1,rng.randrange(1,n),1])
            bound=s+1;b=0;total=0
            for q in gaps:
                out=[];cw=0
                for size,h in pieces:
                    if not h:out.append((size,0));continue
                    sub,sw=transition(h,q);out.extend(sub);cw+=sw
                previous=inv(x);y,w,spans=insertion(x,q)
                assert y==concatenate(out) and w==cw
                if q<bound:
                    b=max(b,bound-q);bound=q
                    assert previous-inv(y)<=(2*b-1)*w
                else:assert y==x and not w
                assert all(v<=2*b-1 for v in spans) if spans else True
                assert entropy(pieces)-entropy(out)<=4*log(5)*w+1e-8
                x=y;pieces=out;total+=w;passes+=1
            assert x==list(range(n))
            assert total>=s*log(2*s)/(2*log(5))-1e-8
            assert total*(2*b-1)>=s*(s+1)//2
            words+=1
        # One source admits a short schedule with O(s log s) cost.
        pieces=[(2*s,s)];x=atom(s);total=steps=0
        while (largest:=max([h for _,h in pieces],default=0)):
            q=(largest+1)//2;out=[];cw=0
            for size,h in pieces:
                if not h:out.append((size,0));continue
                sub,sw=transition(h,q);out.extend(sub);cw+=sw
                assert sw<=1.5*h
            y,w,_=insertion(x,q);assert y==concatenate(out) and w==cw
            assert w<=1.5*s and max([h for _,h in out],default=0)<=(largest-1)//2
            x=y;pieces=out;total+=w;steps+=1
        assert steps<=ceil(log(s+1,2)) and total<=1.5*s*ceil(log(s+1,2))
    for k in range(1,10):
        s=2**k-1;x=atom(s);w=0
        for q in [2**j for j in range(k-1,-1,-1)]:
            x,sw,_=insertion(x,q);w+=sw
        assert x==list(range(2*s)) and w==k*2**(k-1)
    print(dict(transitions=transitions,actual_events=events,arbitrary_words=words,actual_word_passes=passes,mersenne_exact_cases=9,all_checks_passed=True))
if __name__=='__main__':main()
