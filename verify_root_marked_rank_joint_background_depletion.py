"""Independent actual rank depletion, frozen-path counter and marginal audit.

No old rank/reflection kernel or verifier imported. C++ rows read as DATA;
complete marginal cross-exhaustion only H<=4, larger witnesses ALLwords.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
import json


def numeric_run(x,H,word,counters=None):
    a=list(x);N=len(a);alpha=[0]*N;beta=[0]*N;U=[0]*N;W=0
    pos={v:r for r,v in enumerate(a)}
    side=[int(pos[t]<H) for t in range(N)]
    initial=[sum(v<t for v in a[H:]) for t in range(N)]
    highinitial=[sum(v>t for v in a[:H]) for t in range(N)]
    visited=[{pos[t]} for t in range(N)]
    rightgain0=sum(a[H:])
    for delta in word:
        for i in range(H-delta):
            j=H+i+delta
            if a[i]>a[j]:
                upper,lower=a[i],a[j];alpha[upper]+=1;beta[lower]+=1;W+=1
                for t in range(lower+1,upper):U[t]+=1
                assert j not in visited[upper] and i not in visited[lower]
                visited[upper].add(j);visited[lower].add(i)
                a[i],a[j]=lower,upper;pos[upper]=j;pos[lower]=i
            if counters is not None:
                for t in range(N):
                    b=sum(v<t for v in a[H:])
                    high=sum(v>t for v in a[:H])
                    assert alpha[t]+U[t]+b==initial[t]
                    assert beta[t]+U[t]+high==highinitial[t]
                    assert alpha[t]-beta[t]==side[t]-int(pos[t]<H)
                    assert b-high-int(pos[t]<H)==t-H
                    counters['prefixRankBalances']+=1
    gain=sum(a[H:])-rightgain0
    assert sum(alpha)==W and W==gain-sum(U)
    return alpha,beta,U,W,gain,a


def ternary_run(x,H,word,freeze=False):
    a=list(x);alpha=beta=background=0;initial=a[H:].count(0);highinitial=a[:H].count(2)
    firstside=int(a.index(1)<H);visited={a.index(1)}
    for delta in word:
        for i in range(H-delta):
            j=H+i+delta
            if freeze and a[i]!=1 and a[j]!=1:continue
            if a[i]>a[j]:
                left,right=a[i],a[j]
                if left==1 and right==0:
                    alpha+=1;assert j not in visited;visited.add(j)
                elif left==2 and right==1:
                    beta+=1;assert i not in visited;visited.add(i)
                elif left==2 and right==0:background+=1
                a[i],a[j]=right,left
            assert alpha+background+a[H:].count(0)==initial
            assert beta+background+a[:H].count(2)==highinitial
            assert alpha-beta==firstside-int(a.index(1)<H)
    return alpha,beta,background,a


def ordinary_from_ternary(state):
    low=state.count(0);nextlow=0;nexthigh=low+1;out=[]
    for color in state:
        if color==0:out.append(nextlow);nextlow+=1
        elif color==1:out.append(low)
        else:out.append(nexthigh);nexthigh+=1
    return out,low


def main():
    counters={'prefixRankBalances':0};numeric_histories=0;projectedcredits=0
    for H in range(1,4):
        words=list(permutations(range(H)))
        for x in permutations(range(2*H)):
            for word in words:
                alpha,beta,U,W,gain,output=numeric_run(x,H,word,counters)
                for t in range(2*H):
                    state=[0 if v<t else 1 if v==t else 2 for v in x]
                    A,B,V,final=ternary_run(state,H,word)
                    assert [A,B,V]==[alpha[t],beta[t],U[t]]
                    assert final==[0 if v<t else 1 if v==t else 2 for v in output]
                    projectedcredits+=1
                numeric_histories+=1

    data=json.loads(Path('scratch-root-macro-rank-credit-envelope-lab.json').read_text())['rows']
    marginal_states=marginal_histories=witness_histories=0;expectation_comparisons=0
    for report in data:
        H=report['H'];N=2*H;words=list(permutations(range(H)))
        reference=[0]*N
        if H<=4:
            for u in range(N):
                for low in range(1<<N):
                    if low>>u&1:continue
                    state=[0 if low>>r&1 else 1 if r==u else 2 for r in range(N)]
                    total=frozen=0
                    for word in words:
                        total+=ternary_run(state,H,word)[0]
                        frozen+=ternary_run(state,H,word,True)[0];marginal_histories+=1
                    reference[low.bit_count()]=max(reference[low.bit_count()],total)
                    # Bounded EXPECTATION dominance observed here only.
                    assert total<=frozen;expectation_comparisons+=1;marginal_states+=1
            assert reference==[r['maxCreditSum'] for r in report['rows']]
        for item in report['rows']:
            u=item['markedInitialPosition'];low=item['lowMask'];t=item['rank']
            state=[0 if low>>r&1 else 1 if r==u else 2 for r in range(N)]
            assert state.count(0)==t
            x,rank=ordinary_from_ternary(state);total=0
            for word in words:
                alpha,_,_,_,_,_=numeric_run(x,H,word)
                total+=alpha[rank];witness_histories+=1
            assert total==item['maxCreditSum']

    H=4;state=[2,2,1,2,0,2,0,0];word=(1,2,3,0)
    actual=ternary_run(state,H,word);frozen=ternary_run(state,H,word,True)
    x,rank=ordinary_from_ternary(state)
    assert x==[4,5,3,6,0,7,1,2] and rank==3
    a,b,U,W,gain,out=numeric_run(x,H,word,counters)
    assert a[3]==actual[0]==2 and frozen[0]==1

    A=[Fraction(0)]*257;B=[Fraction(0)]*257
    for m in range(257):
        A[m]=1+sum((B[r] for r in range(m-1,-1,-2)),Fraction(0))/(m+1)
        B[m]=sum((A[r] for r in range(m-1,-1,-2)),Fraction(0))/(m+1)
        assert A[m]+B[m]<2 and A[m]<Fraction(3,2) and B[m]<1
    reflection_histories=0
    for H in range(1,8):
        x=list(range(H,2*H))+list(range(H));totals=[0,0];words=list(permutations(range(H)))
        for word in words:
            alpha,_,_,_,_,_=numeric_run(x,H,word)
            totals[0]+=alpha[H];totals[1]+=alpha[H-1];reflection_histories+=1
        assert Fraction(totals[0],len(words))==A[H-1]
        assert Fraction(totals[1],len(words))==B[H-1]
    quadratic=0
    for H in range(1,65):
        x=list(range(H,2*H))+list(range(H))
        alpha,beta,U,W,gain,out=numeric_run(x,H,[0]+list(range(1,H)))
        assert W==H and gain==H*H and sum(U)==H*H-H
        assert alpha[H]==1 and U[H]==H-1
        quadratic+=1

    audit=dict(scope='Exact marked/background RIGHT-low depletion and alternating roles; '
                     'freezing pointwise counterexample. General constant marginal expectation UNPROVED.',
               leanVerified=False,allOrdinarySmallMacroHistories=numeric_histories,
               actualPrefixRankBalanceChecks=counters['prefixRankBalances'],
               exactNumericTernaryProjectedCredits=projectedcredits,
               allSmallMarginalEntryStates=marginal_states,
               allSmallMarginalWordHistories=marginal_histories,
               independentlyReplayedMarginalWitnessHistories=witness_histories,
               boundedObservedMeanFreezeComparisons=expectation_comparisons,
               exactReflectionMarkedHistories=reflection_histories,
               exactRoleReflectionRecurrenceLaws=len(A),
               quadraticBackgroundDepletionCases=quadratic,
               pointwiseFreezeCounterexample=dict(H=4,input=[4,5,3,6,0,7,1,2],
                    markedRank=3,diagonals=[1,2,3,0],actualCredit=2,frozenCredit=1),
               note='Finite mean-freeze comparisons and H<=7 marginal maxima are not all-H bounds.')
    Path('scratch-root-marked-rank-joint-background-depletion-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
