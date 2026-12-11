"""Independent actual record-loss/bonus/completed-comparison audit.

No frozen verifier imports. Writes the new audit JSON only.
"""
from collections import Counter
from itertools import permutations
from fractions import Fraction
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def rec(x):
    least=None;total=0
    for v in x:
        if least is None or v<least:least=v;total+=1
    return total

def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))

def F(x):return inv(x)+len(x)-rec(x)

def insertion_reference(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];W+=1;j-=g
        a[j]=key
    return tuple(a),W,C

def actual_swaps(x,g,stats):
    a=list(x);W=C=B=roots=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            u=j-g;high=a[u];low=a[j]
            M=sum(low<a[k]<high for k in range(u+1,j))
            oldR=rec(a)
            was_record=all(a[k]>high for k in range(u))
            if u>=g:assert a[u-g]<high and not was_record
            a[u],a[j]=a[j],a[u]
            loss=oldR-rec(a)
            assert loss<=M+int(was_record)
            assert loss<=M+int(u<g)
            W+=1;B+=M;roots+=int(u<g);j-=g
            stats['actualMicroRecordBounds']+=1
    return tuple(a),W,C,B,roots

def check_pass(x,g,stats):
    N=len(x);rg=sum(rec(x[r::g]) for r in range(g))
    y,W,C,B,roots=actual_swaps(x,g,stats)
    assert (y,W,C)==insertion_reference(x,g)
    assert roots==rg-g
    assert inv(x)-inv(y)==W+2*B
    assert C==W+N-rg
    assert rec(x)-rec(y)<=B+rg-g
    K=2*B+rg-g+rec(y)-rec(x)
    assert K>=B>=0
    assert C+F(y)==F(x)+N-g-K
    _,_,tail=insertion_reference(y,1)
    assert C+tail-F(x)<=N-g-B
    stats['actualWholePassCompletionIdentities']+=1
    return y,W,C,B,K

def main():
    stats=Counter()
    # Every inversion swap, independently of insertion's special order.
    for N in range(2,8):
        for x in permutations(range(N)):
            before=rec(x)
            for i in range(N):
                for j in range(i+1,N):
                    if x[i]<x[j]:continue
                    M=sum(x[j]<x[k]<x[i] for k in range(i+1,j))
                    oldrecord=all(x[k]>x[i] for k in range(i))
                    y=list(x);y[i],y[j]=y[j],y[i]
                    assert before-rec(y)<=M+int(oldrecord)
                    stats['arbitraryInvertedSwapRecordBounds']+=1
            for g in range(1,N):check_pass(x,g,stats)

    # Arbitrary orders/repetitions, actual checkpoints, and full payment.
    for N in range(3,25):
        sources=[tuple(range(N)),tuple(reversed(range(N))),
                 tuple(range(N//2,N))+tuple(range(N//2)),
                 tuple(sorted(range(N),key=lambda k:(k%3,-k)))]
        words=[tuple(range(1,N)),tuple(range(N-1,0,-1)),
               (N-1,1,N-1,2,1),
               tuple(range(2,N,2))+tuple(range(1,N,2))]
        for x in sources:
            for P in words:
                y=x;paid=scan=credit=bonus=0
                for g in P:
                    y,_,c,b,k=check_pass(y,g,stats)
                    paid+=c;scan+=N-g;credit+=k;bonus+=b
                    assert paid+F(y)==F(x)+scan-credit
                    assert credit>=bonus
                    stats['sameHistoryCheckpointTelescopes']+=1
                _,_,tail=insertion_reference(y,1)
                assert paid+tail==F(x)+scan-credit
                stats['completePaidWordIdentities']+=1

    for N in range(3,129):
        x=tuple(reversed(range(N)));g=N-1
        y,_,_,B,K=check_pass(x,g,stats)
        assert K==B==N-2
        assert rec(x)-rec(y)==B+1
        s=tuple(range(N));_,_,c,B,K=check_pass(s,g,stats)
        assert B==K==0 and c==N-g
        stats['sharpBothBoundsFamilies']+=1
    birth=(2,3,0,4,1)
    y,_,_,_,_=check_pass(birth,3,stats)
    assert y==(2,1,0,4,3) and (rec(birth),rec(y))==(2,3)
    stats['completePassRecordBirthWitnesses']=1

    # Exact original uniform-INPUT mean of the residual, no image reset.
    for N in range(2,8):
        total=0;count=0
        for x in permutations(range(N)):total+=F(x);count+=1
        harmonic=sum((Fraction(1,k) for k in range(1,N+1)),Fraction())
        assert Fraction(total,count)==Fraction(N*(N-1),4)+N-harmonic
        stats['uniformOriginalResidualMeanChecks']+=1

    result=dict(scope='Actual record-loss bound and nonnegative paid comparison-completion credit for arbitrary legal passes/words',
                leanVerified=False,**dict(stats))
    (ROOT/'scratch-root-record-loss-paid-completion-potential-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
