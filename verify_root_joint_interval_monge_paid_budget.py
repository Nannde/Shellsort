"""Independent direct joint potentials, actual complete histories and Hall.

No candidate, prior source, kernel or frozen verifier import. Analytic proof
is the local third-key case split; audits check genuine finite executions.
"""
from itertools import permutations,combinations
from pathlib import Path
import random
import json


def pairs(x):
    return [(x[j],x[i],i,j) for i in range(len(x)) for j in range(i+1,len(x)) if x[i]>x[j]]


def potential(x,U,V):return sum(U(b,a)*V(i,j) for b,a,i,j in pairs(x))


def upset(features):
    # Max of nonnegative interval-containment prices is an interval upset,
    # including non-additive one-coordinate unions. It is not assumed to
    # have a nonnegative rectangle expansion within that coordinate.
    return lambda l,r:max([0]+[w for a,b,w in features if l<=a<b<=r])


def run(initial,word,U,V,stats):
    x=list(initial);entry=potential(x,U,V);paid=0;W=C=0
    for q in word:
        before=potential(x,U,V);stagepaid=0
        for i in range(q,len(x)):
            j=i
            while j>=q:
                C+=1
                if x[j-q]<x[j]:break
                a,b=x[j-q],x[j];old=potential(x,U,V)
                fee=U(b,a)*V(j-q,j)
                x[j-q],x[j]=x[j],x[j-q]
                new=potential(x,U,V)
                assert old-new>=fee
                paid+=fee;stagepaid+=fee;W+=1;j-=q
                stats['actualWeightedExchangeChecks']+=1
        assert stagepaid+potential(x,U,V)<=before
        assert paid+potential(x,U,V)<=entry
        stats['completePrefixPaidReserveChecks']+=1
    return x,W,C,paid


def main():
    rng=random.Random(35720261014)
    stats=dict(elementaryProductChecks=0,separatedRectangleChecks=0,
               actualWeightedExchangeChecks=0,completePrefixPaidReserveChecks=0,
               wholeOriginalHistories=0,actualMoves=0,actualComparisons=0,
               jointHallFailures=0,jointUpperSetGrowthChecks=0,
               exactRectangleFactorChecks=0,changedPotentialTelescopes=0)
    # Every inversion exchange for all N<=6, nonlinear individual upsets.
    for n in range(2,7):
        feats=list(combinations(range(n),2))
        Us=[lambda l,r:r-l,
            upset([(a,b,1+(a+2*b)%4) for a,b in feats]),
            upset([(0,1,2),(n-2,n-1,3)])]
        Vs=[lambda l,r:1,
            lambda l,r:(r-l)**2,
            upset([(a,b,1+(2*a+b)%3) for a,b in feats])]
        for x in permutations(range(n)):
            for i,j in feats:
                a,b=x[i],x[j]
                if a<b:continue
                y=list(x);y[i],y[j]=y[j],y[i]
                for U,V in zip(Us,Vs):
                    assert potential(x,U,V)-potential(y,U,V)>=U(b,a)*V(i,j)
                    stats['elementaryProductChecks']+=1
                if n<=4:
                    for u,v in feats:
                        U=lambda l,r,u=u,v=v:int(l<=u<v<=r)
                        for s,t in feats:
                            V=lambda l,r,s=s,t=t:int(l<=s<t<=r)
                            before=potential(x,U,V);after=potential(y,U,V)
                            assert before-after>=U(b,a)*V(i,j)
                            fact=sum(z>=v for z in x[:s+1])*sum(z<=u for z in x[t:])
                            assert fact==before
                            stats['separatedRectangleChecks']+=1
                            stats['exactRectangleFactorChecks']+=1
    for trial in range(160):
        n=rng.randrange(4,19);x=rng.sample(range(n),n)
        def randfeatures():
            return [(a,b,rng.randrange(1,7)) for a,b in rng.sample(list(combinations(range(n),2)),min(8,n))]
        U,V=upset(randfeatures()),upset(randfeatures())
        word=[rng.randrange(1,n+4) for _ in range(12)]
        if trial%2:word+=[1,3,1]
        y,W,C,p=run(x,word,U,V,stats)
        stats['wholeOriginalHistories']+=1;stats['actualMoves']+=W;stats['actualComparisons']+=C
        # Actual same-source reprice identity; constant weights ensure unit
        # coverage, while other positive products vary between true blocks.
        parts=[word[:4],word[4:8],word[8:]]
        states=[x[:]];costs=[];pots=[]
        for h,part in enumerate(parts):
            scale=h+1;Ur=lambda b,a:1+(a-b)*scale;Vr=lambda i,j:1+(j-i)*(3-h)
            start=states[-1];finish,w,c,paid=run(start,part,Ur,Vr,stats)
            pots.append((Ur,Vr));states.append(finish);costs.append(w)
            assert w<=paid
        right=potential(states[0],*pots[0])
        for h in range(2):right+=potential(states[h+1],*pots[h+1])-potential(states[h+1],*pots[h])
        assert sum(costs)+potential(states[-1],*pots[-1])<=right
        stats['changedPotentialTelescopes']+=1
    # Complete-pass Hall obstruction (all parent rectangles explicitly listed).
    x=[3,0,2,1];y,W,C,_=run(x,[2],lambda b,a:1,lambda i,j:1,stats)
    assert y==[2,0,3,1] and W==1
    old=pairs(x);targets=[(1,2,0,3),(1,3,2,3)]
    parent=[]
    for b,a,i,j in targets:
        parent.append([z for z,(bo,ao,io,jo) in enumerate(old) if bo<=b<a<=ao and io<=i<j<=jo])
    assert parent[0]==parent[1] and len(parent[0])==1
    stats['jointHallFailures']+=1
    def J(b,a,i,j):return int(any(b<=bb<aa<=a and i<=ii<jj<=j for bb,aa,ii,jj in targets))
    stock0=sum(J(*z) for z in old);stock1=sum(J(*z) for z in pairs(y))
    assert (stock0,stock1)==(1,2);stats['jointUpperSetGrowthChecks']+=1
    audit=dict(scope='All-input actual-exchange product-upset paid budget and complete-pass joint-lineage counterexample; NOT a small complexity budget.',
               **stats,hallWitness=dict(input=x,gap=2,output=y,oldRectangles=old,
                                       targets=targets,parentIndexes=parent,
                                       jointUpperSetBefore=stock0,jointUpperSetAfter=stock1))
    Path('scratch-root-joint-interval-monge-paid-budget-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='hallWitness'}),flush=True)


if __name__=='__main__':main()
