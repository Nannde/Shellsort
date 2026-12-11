"""Independent exact audit of the all-k flagged nondivisor tail proof.

No laboratory, old constructor, DP, or other verifier is imported.
This writes its own audit; do not rerun after registration freezes it.
The analytic proof is in scratch-root-exact-flagged-nondivisor-tail.md.
"""
from pathlib import Path
from itertools import product, permutations
import json
import random
import sympy as sp


def valid(s,k):
    a,b,c,d,A,B=s
    return (0<=B<=A<=1 and all(0<=t<=k for t in (a,b,c,d))
            and A<=a and B<=b and a-A<=k-1 and b-B<=k-1
            and b<=a and d<=c and d<=a and b<=c+B)


def base2(a,b,c,d):
    # Independent derivation from the old backward U's fourfold polynomial.
    if a+b<c+d:
        a,b,c,d=c,d,a,b
    delta=a+b-c-d
    u4=-a*a+c*c+b*b+d*d-2*(a*b+a*c+a*d+b*c+c*d)+2*b*d
    if a<c:
        u4+=4*(a-c)*(c-b+d)
    elif b<d:
        u4+=2*(b-d)**2
    numerator=-u4-delta*delta
    assert numerator%2==0
    return numerator//2


def potential2(s,k):
    a,b,c,d,A,B=s;delta=a+b-c-d
    numerator=(a+c-abs(b-d)-abs(delta)) if not B else (
        4*k-a-c-3*abs(b-d)+abs(delta))
    assert numerator%2==0
    return base2(a,b,c,d)+numerator//2


def edges(s,k):
    a,b,c,d,A,B=s;delta=a+b-c-d
    for j in range(4):
        for anchor in ([False,True] if j<2 else [False]):
            z=list(s);z[j]+=1;loss=0
            if j==0:
                if anchor:
                    if A:continue
                    z[4]=1
                else:loss=A
            elif j==1:
                if anchor:
                    if B or not A:continue
                    z[5]=1
                else:loss=B
            z=tuple(z)
            if not valid(z,k):continue
            si=max(-delta,0) if j<2 else max(delta-1,0)
            ci=b if j==0 else d if j==2 else 0
            yield z,si+ci-loss,j,anchor


def symbolic_audit():
    a,b,c,d,k,A=sp.symbols('a b c d k A')
    delta=a+b-c-d
    u4=-a*a+c*c+b*b+d*d-2*(a*b+a*c+a*d+b*c+c*d)+2*b*d
    u4s=[u4,u4+4*(a-c)*(c-b+d),u4+2*(b-d)**2]
    pos=[sp.expand(-(u+delta**2)/2) for u in u4s]
    swap={a:c,b:d,c:a,d:b}
    neg=[v.subs(swap,simultaneous=True) for v in pos]
    # Seven boundary equalities cover the six regions and their intersection.
    identities=[(pos[0]-pos[1]).subs(a,c),(pos[0]-pos[2]).subs(b,d),
                (neg[0]-neg[1]).subs(a,c),(neg[0]-neg[2]).subs(b,d),
                (pos[1]-neg[2]).subs(a,c+d-b),
                (pos[2]-neg[1]).subs(a,c+d-b),
                (pos[0]-neg[0]).subs({a:c,b:d},simultaneous=True)]
    assert all(sp.expand(v)==0 for v in identities)
    expected={
        (1,0,0):[A+c+d-b,c-b-1,1,c-b+1],
        (1,0,1):[A+c+d-b,c-b,0,c-b+1],
        (1,1,0):[A,a-b-1,2*c+d-a-b+2,2*c-a-b+1],
        (1,1,1):[A,a-b,2*c+d-a-b+1,2*c-a-b+1],
        (1,2,0):[A+c+d-b,c+d-2*b-1,1,c-d],
        (1,2,1):[A+c+d-b,c+d-2*b+1,0,c-d-1],
        (-1,0,0):[A,a-d,a+b-d,a-d-1],
        (-1,0,1):[A-1,a-d+1,a+b-d,a-d-1],
        (-1,1,0):[A+2*a+b-c-d+1,2*a-c-d,0,c-d-1],
        (-1,1,1):[A+2*a+b-c-d,2*a-c-d+1,0,c-d-1],
        (-1,2,0):[A,a-b-1,a+b-d,a+b-2*d-1],
        (-1,2,1):[A-1,a-b-1,a+b-d,a+b-2*d],
    }
    h0=[c-b+d,c-b+d,c]
    h1=[2*k-c-b+d,2*k-c-b+d,2*k-c+2*b-2*d]
    checked=0
    for sign in [1,-1]:
        for r in range(3):
            v=(pos if sign==1 else neg)[r]
            for beta in [0,1]:
                h=(h0 if beta==0 else h1)[r]
                if sign==-1:h=h.subs(swap,simultaneous=True)
                p2=v+h
                for j,x in enumerate([a,b,c,d]):
                    si=(0 if j<2 else delta-1) if sign==1 else (-delta if j<2 else 0)
                    ci=b if j==0 else d if j==2 else 0
                    penalty=A if j==0 else beta if j==1 else 0
                    residual=sp.expand((p2.subs(x,x+1)-p2)/2-si-ci+penalty)
                    assert sp.expand(residual-expected[(sign,r,beta)][j])==0
                    checked+=1
    assert sp.expand(pos[0].subs({a:k,b:k,c:k,d:k})-3*k*k)==0
    # Exceptional B0 birth: before b=c, then b=c+1 in positive P.
    p0=pos[0]+h0[0];p1=pos[0]+h1[0]
    born=sp.expand((p1.subs(b,b+1)-p0).subs(b,c)/2)
    assert sp.expand(born-(k-c-1))==0
    return dict(polynomialEdgeIdentities=checked,branchBoundaryIdentities=len(identities),
                symbolicAnchorCarryIdentity=True)


def count_edge_audit():
    rows=[];total=0;anchor_carries=0;states=0
    for k in [*range(1,17),20]:
        count=0;statecount=0;carry=0
        assert potential2((0,0,0,0,0,0),k)==0
        assert potential2((k,k,k,k,1,1),k)==3*k*k+k
        for counts in product(range(k+1),repeat=4):
            for A,B in [(0,0),(1,0),(1,1)]:
                s=(*counts,A,B)
                if not valid(s,k):continue
                statecount+=1;start=potential2(s,k)
                for z,w,j,anchor in edges(s,k):
                    assert potential2(z,k)-start>=2*w,(k,s,z,w)
                    if j==1 and anchor and z[1]==z[2]+1:
                        assert (potential2(z,k)-start-2*w)==2*(k-s[2]-1)
                        carry+=1
                    count+=1
        rows.append(dict(k=k,states=statecount,edges=count,exceptionalAnchorBirths=carry))
        total+=count;states+=statecount;anchor_carries+=carry
    return dict(rows=rows,admissibleIntegerStates=states,admissibleIntegerEdges=total,
                exceptionalAnchorBirths=anchor_carries)


def insertion(values,g):
    y=list(values);moves=comparisons=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            comparisons+=1
            if y[j-g]<=key:break
            y[j]=y[j-g];j-=g;moves+=1
        y[j]=key
    return y,moves,comparisons


def inv(values):
    return sum(values[i]>values[j] for i in range(len(values)) for j in range(i+1,len(values)))


def original_audit(x,k):
    n=4*k
    assert sorted(x)==list(range(n))
    assert all(x[i]<x[i+g] for g in [2*k,2*k+1] for i in range(n-g))
    y,R,_=insertion(x,2);z,S,_=insertion(y,1)
    assert S==inv(y) and z==list(range(n))
    C=sum(x[j]<x[i] for i in range(2*k) for j in range(2*k,n) if (i-j)%2==0)
    layers=[list(range(p,2*k,2)) for p in [0,1]]+[
        list(range(2*k+p,n,2)) for p in [0,1]]
    losses=sum(x[i]<x[j] for layer in layers for r,i in enumerate(layer) for j in layer[r+1:])
    L0=sum(x[0]<x[i] for i in range(2,2*k,2))+sum(x[2*k]<x[i] for i in range(2*k+2,n,2))
    assert losses>=L0 and R==2*k*(k-1)-losses+C
    s=(0,0,0,0,0,0);sr=cr=lr=0;rankedges=0
    for token in sorted(range(n),key=x.__getitem__):
        a,b,c,d,A,B=s;delta=a+b-c-d
        first=token<2*k;even=token%2==0
        j=(0 if first else 1) if even else (2 if first else 3)
        si=max(-delta,0) if even else max(delta-1,0)
        ci=b if j==0 else d if j==2 else 0
        anchor=token in [0,2*k]
        li=(A if j==0 else B if j==1 else 0) if not anchor else 0
        after=list(s);after[j]+=1
        if token==0:after[4]=1
        if token==2*k:after[5]=1
        after=tuple(after)
        assert valid(s,k) and valid(after,k)
        assert any(z==after and w==si+ci-li and cat==j and anc==anchor
                   for z,w,cat,anc in edges(s,k))
        assert potential2(after,k)-potential2(s,k)>=2*(si+ci-li)
        sr+=si;cr+=ci;lr+=li;s=after;rankedges+=1
    assert (sr,cr,lr)==(S,C,L0) and s==(k,k,k,k,1,1)
    target=(3*k*k+k)//2
    assert S+C-L0<=target and R+S<=(7*k*k-3*k)//2
    return R,S,C,L0,rankedges


def attainer(k):
    tokens=list(range(2*k-1,0,-2))
    for i in range(k-1,-1,-1):tokens.extend([2*i,2*k+2*i+1])
    tokens.extend(range(4*k-2,2*k-1,-2))
    assert len(tokens)==4*k and len(set(tokens))==4*k
    x=[None]*(4*k)
    for rank,site in enumerate(tokens):x[site]=rank
    return x


def random_compatible(k,rng):
    n=4*k;pred=[set() for _ in range(n)]
    for r in range(2*k):
        pred[2*k+r].add(r)
        if r:pred[2*k+r].add(r-1)
    available=set(range(n));selected=set();x=[None]*n
    for rank in range(n):
        choices=[v for v in sorted(available) if pred[v]<=selected]
        site=rng.choice(choices);selected.add(site);available.remove(site);x[site]=rank
    return x


def literal_audit():
    rng=random.Random(20261014);compatible=rankedges=equality=fullwords=0
    for k in [1,2]:
        for p in permutations(range(4*k)):
            if all(p[i]<p[i+g] for g in [2*k,2*k+1] for i in range(4*k-g)):
                rankedges+=original_audit(p,k)[4];compatible+=1
    for k in range(1,65):
        R,S,C,L0,e=original_audit(attainer(k),k);compatible+=1;rankedges+=e
        assert (R,S,C,L0)==(2*k*(k-1),(3*k*k+k)//2,0,0)
        equality+=1
    for k in range(1,49):
        for _ in range(8):
            rankedges+=original_audit(random_compatible(k,rng),k)[4];compatible+=1
    # Arbitrary full-word inputs: literal prefix, checkpoint, tail, fees.
    for k in range(1,33):
        for _ in range(8):
            x=list(range(4*k));rng.shuffle(x);current=x;W=C=prefix=0
            for j,g in enumerate([2*k+1,2*k,2,1]):
                current,w,c=insertion(current,g);W+=w;C+=c
                if j<2:prefix+=w
                if j==1:
                    assert all(current[i]<current[i+h] for h in [2*k,2*k+1]
                               for i in range(4*k-h))
                    tail=original_audit(current,k)
                    assert tail[0]+tail[1]<=(7*k*k-3*k)//2
            assert current==list(range(4*k)) and prefix<=4*k-1
            assert W<=(7*k*k+5*k-2)//2 and W<=C<=W+12*k-4
            fullwords+=1
    return dict(originalCompatibleInputs=compatible,originalRankPathEdges=rankedges,
                allKEqualityWitnesses=equality,arbitraryCompleteWords=fullwords)


def main():
    result=dict(scope='Analytic all-k conditional tail theorem; no unrestricted optimum or exact paid-prefix maximum.',
                leanVerified=False,symbolic=symbolic_audit(),counts=count_edge_audit(),literal=literal_audit())
    Path('scratch-root-exact-flagged-nondivisor-tail-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:result[key] for key in ['scope','symbolic','literal']},ensure_ascii=False))
    print(json.dumps({key:result['counts'][key] for key in ['admissibleIntegerStates',
          'admissibleIntegerEdges','exceptionalAnchorBirths']},ensure_ascii=False))


if __name__=='__main__':main()
