"""Independent literal q-sorted full histories, reflection and conditional loss.

Writes455 audit only. No earlier mutating verifier invoked. All-size
proof uses classical sorted-half reflection plus OWN/external color
partition and actual retained-order preservation, not finite fitting.
"""
from itertools import permutations,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from random import Random
from pathlib import Path
import json
from scratch_root_retained_residue_reflection_budget import (
    reflection_edge_fee,sorted_half_reflection_energy,halfrotation_reflection_mean,
    retained_residue_reflection_energy,actual_uniform_color_budget,
    exact_two_sorted_macro_mean,two_sorted_halfrotation_source)

ROOT=Path(__file__).resolve().parent
counts=Counter()

def standard(values,word,*,matrix=False):
    a=list(values);W=C=0;D=defaultdict(int)
    for g in word:
        for i in range(g,len(a)):
            v=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                if matrix:
                    assert j==i
                    D[a[j-g],j-g,j]+=1;D[v,j-g,j]-=1
                a[j]=a[j-g];j-=g;W+=1
            a[j]=v
    if matrix:assert sum(d*d for d in D.values())==2*W
    return tuple(a),W,C,dict(D)

def qsorted_inputs(H,q):
    N=2*H;chains=[tuple(range(a,N,q)) for a in range(q)]
    def build(k,remaining,x):
        if k==q-1:
            y=list(x)
            for i,v in zip(chains[k],remaining):y[i]=v
            yield tuple(y);return
        for picked in combinations(remaining,len(chains[k])):
            chosen=set(picked);y=list(x)
            for i,v in zip(chains[k],picked):y[i]=v
            yield from build(k+1,tuple(v for v in remaining if v not in chosen),y)
    yield from build(0,tuple(range(N)),[None]*N)

def sample_qsorted(H,q,rng):
    x=list(rng.sample(range(2*H),2*H))
    for a in range(q):
        indices=tuple(range(a,2*H,q));vals=sorted(x[i] for i in indices)
        for i,v in zip(indices,vals):x[i]=v
    return tuple(x)

@lru_cache(None)
def independent_energy(x,q):
    # Literal local own-color words compute each block's future cost.
    # This reference uses NO f_h or sorted-half closed energy formula.
    H=len(x)//2;blocks=[];Phi=F(0)
    for a in range(q):
        L=tuple(range(a,H,q))
        for b in range(q):
            R=tuple(range(H+b,2*H,q));eps=int(a>b);s=min(len(L),len(R)-eps)
            if s<=0:continue
            U=L[:s];V=R[eps:eps+s];colors=tuple(b-a+q*(eps+c) for c in range(s))
            local=tuple(x[i] for i in U)+tuple(x[j] for j in V);total=0;number=0
            for word in permutations(range(s)):
                number+=1;out,w,C,D=standard(local,tuple(s+c for c in word));total+=w
            value=F(total,number);Phi+=value
            blocks.append((U,V,colors,value))
    return Phi,tuple(blocks)

def check_histories(x,q,*,with_dissipation=False,with_joint=False):
    H=len(x)//2;entry=retained_residue_reflection_energy(x,q)
    assert entry['status']=='proved_joint_residue_potential'
    if with_dissipation:
        reference,blocks=independent_energy(x,q);assert reference==entry['energy']
        counts['independentResidueLocalWordEnergyChecks']+=1
    words=tuple(permutations(range(H)));sumW=0;sumD=F(0);sums=defaultdict(int)
    for word in words:
        final,W,C,D=standard(x,tuple(H+c for c in word),matrix=with_joint)
        assert C==H*(H+1)//2
        assert all(final[i]<final[H+j] for i in range(H) for j in range(i,H))
        sumW+=W
        for k,v in D.items():sums[k]+=v
        if with_dissipation:
            a=x;paid=0;loss=F(0);remaining=list(word)
            for c in word:
                before,old=independent_energy(a,q)
                after,fee,cc,D=standard(a,(H+c,));post,new=independent_energy(after,q)
                localD=F(0)
                for one,two in zip(old,new):
                    if c not in one[2]:
                        assert one[3]>=two[3];localD+=one[3]-two[3]
                        counts['actualExternalSortedResidueEnergyMonotonicityChecks']+=1
                cert=actual_uniform_color_budget(a,q,tuple(remaining))
                assert cert['status']=='exact_conditional_global_color_budget'
                row=next(r for r in cert['events'] if r['color']==c)
                assert row['actualMoves']==fee and row['energyAfter']==post and row['externalDissipation']==localD
                assert sum((r['martingaleIncrement'] for r in cert['events']),F(0))==0
                counts['actualGlobalRemainingColorBudgetChecks']+=1
                remaining.remove(c);a=after;paid+=fee;loss+=localD
                assert all(a[i]<a[i+q] for i in range(2*H-q))
            assert independent_energy(a,q)[0]==0
            sumD+=loss
            counts['literalSameHistoryExternalDissipationTraces']+=1
        counts['literalFullGlobalColorWordHistories']+=1
    EW=F(sumW,len(words));assert EW<=entry['energy']
    if with_dissipation:
        assert EW+sumD/len(words)==entry['energy']
        counts['jointActualMovePlusExternalLossBudgetIdentities']+=1
    if q==2:
        cert=exact_two_sorted_macro_mean(x)
        assert EW==entry['energy']==cert['actualExpectedMoves']
        if with_dissipation:assert sumD==0
        counts['ALL2SortedExactMeanAndZeroDissipationChecks']+=1
    if with_joint:
        S=sum((F(v,len(words))**2 for v in sums.values()),F(0));V=2*EW-S
        assert 0<=S<=2*entry['energy'] and 0<=V<=2*entry['energy']
        if q==2:assert S+V<=2*halfrotation_reflection_mean((H+1)//2)
        counts['literalJointRankMatrixAndInnovationBudgetChecks']+=1
    return EW

def main():
    rng=Random(455);reports=[]
    # Independent local sorted-half Bellman equality and external
    # coordinate monotonicity on every side-rank word at small widths.
    for m in range(1,6):
        for Lranks in combinations(range(2*m),m):
            L=tuple(Lranks);R=tuple(v for v in range(2*m) if v not in L)
            value=sorted_half_reflection_energy(L,R)['energy'];total=0;number=0
            for word in permutations(range(m)):
                number+=1;out,W,C,D=standard(L+R,tuple(m+c for c in word));total+=W
            assert value==F(total,number)
            assert value<=halfrotation_reflection_mean(m)
            counts['allSideRankWordsSortedReflectionExactMeans']+=1
    for h in range(-2,80):
        delta=reflection_edge_fee(h)-reflection_edge_fee(h-1)
        assert delta>=0
        if h>=2 and h%2==0:assert delta==0
        counts['nonnegativeDiscreteGreenLossWeights']+=1
    # ALL q-sorted ordinary inputs at H<=4, every real global color word.
    for H in range(1,5):
        for q in range(1,H+1):
            best=F(0)
            for index,x in enumerate(qsorted_inputs(H,q)):
                withloss=H<=3 or (H==4 and index<2)
                EW=check_histories(x,q,with_dissipation=withloss,with_joint=H<=3 or index<2)
                best=max(best,EW)
                counts['ALLSmallRetainedQOrdinaryInputs']+=1
            if q==2:assert best==halfrotation_reflection_mean((H+1)//2)
    # Larger actual q-sorted histories, all NONDIVISIBLE H/q included.
    for H,q in ((5,2),(5,3),(5,4),(6,2),(6,3),(6,4),(6,5)):
        for _ in range(3):
            x=sample_qsorted(H,q,rng)
            check_histories(x,q,with_dissipation=True,with_joint=True)
            counts['largerLiteralRetainedQWholeWordCases']+=1
    # Literal q2 extremizers, descending quadratic and actual q2 prefix;
    # q2 output is preserved at EVERY real band pass.
    for H in range(1,41):
        source=two_sorted_halfrotation_source(H);x=source['values'];K=source['atomWidth']
        cert=exact_two_sorted_macro_mean(x)
        assert cert['actualExpectedMoves']==source['uniformMeanMoves']==halfrotation_reflection_mean(K)
        out,W,C,D=standard(x,tuple(H+c for c in reversed(range(H))))
        assert W==K*(K+1)//2 and C==H*(H+1)//2
        prefix,pw,pc,D=standard(x,(2,))
        assert prefix==x and pw==0 and pc==max(0,2*H-2)
        final,fw,fc,D=standard(out,(1,))
        assert final==tuple(range(2*H)) and W+fw>=K*(K+1)//2
        if H<=7:
            if H==1:
                assert W==cert['actualExpectedMoves']
            else:check_histories(x,2,with_joint=True)
            counts['literalAllFullWords2SortedExtremizers']+=1
        counts['allSize2SortedSourceAndActualFullSuffixChecks']+=1
        if H in (4,5,8,16,32,40):reports.append(dict(H=H,q=2,maximumMean=str(cert['actualExpectedMoves']),
            maximumOverWords=K*(K+1)//2,combinedEnergyUpper=str(2*cert['actualExpectedMoves'])))
    # Residue interaction graph lies INSIDE an interval order, no cycles:
    # each true inverse from chain a to b needs maxL_a>minR_b.
    for _ in range(120):
        H=rng.randrange(3,45);q=rng.randrange(2,H+1);x=sample_qsorted(H,q,rng)
        A={a:max(x[i] for i in range(a,H,q)) for a in range(q)}
        B={a:min(x[j] for j in range(H,2*H) if j%q==a) for a in range(q)}
        assert all(A[a]<B[a] for a in range(q))
        for i in range(H):
            for j in range(H+i,2*H):
                if x[i]>x[j]:
                    a=i%q;b=j%q
                    assert A[b]<B[b]<A[a]<B[a]
                    counts['actualResidueInteractionAcyclicIntervalOrderEdges']+=1
        counts['residueIntervalOrderOrdinaryInputs']+=1
    # 415/418's actual q-major source: static potential can be Theta(Hq),
    # central pass kills all edges with a large REAL external loss.
    for q in range(2,13):
        t=3;H=t*q;x=tuple(2*t*(q-1-i%q)+i//q for i in range(2*H))
        entry=retained_residue_reflection_energy(x,q)
        assert entry['energy']==F(q*(q-1),2)*halfrotation_reflection_mean(t)
        c=(q+1)//2;post,fee,C,D=standard(x,(H+c,))
        assert fee==t*(q//2) and all(post[i]<post[H+j] for i in range(H) for j in range(i,H))
        budget=actual_uniform_color_budget(x,q,max_sites=128,max_blocks=256)
        selected=next(row for row in budget['events'] if row['color']==c)
        assert selected['energyAfter']==0
        expectedloss=(F(q*(q-1),2)-(q-c))*halfrotation_reflection_mean(t)
        assert selected['externalDissipation']==expectedloss
        counts['actualQMajorStaticAndCentralPassExternalLossCalibrations']+=1
    for result in (retained_residue_reflection_energy((2,0,3,1),2,max_blocks=0),
                   actual_uniform_color_budget((2,0,3,1),2,max_sites=0),
                   exact_two_sorted_macro_mean((2,0,3,1),max_sites=0),
                   two_sorted_halfrotation_source(3,max_sites=0)):
        assert result['status']=='UNKNOWN' and 'energy' not in result and 'actualExpectedMoves' not in result and 'values' not in result
        counts['unknownWithoutEnergyCostOrSource']+=1
    assert actual_uniform_color_budget((2,0,3,1),2,())['status']=='NOT_APPLICABLE'
    counts['activeOmittedColorPremiseRejections']+=1
    assert retained_residue_reflection_energy((3,2,1,0),2)['status']=='NOT_APPLICABLE'
    counts['actualRetainedOrderPremiseRejections']+=1
    result=dict(section=455,counts=dict(counts),twoSortedExamples=reports,
                scope='ALL actual q-sorted entries: uniform GLOBAL macro mean W+external loss=joint reflection Phi, <=2H(q-1); q2 exact ALL-input mean maximum Eceil(H/2). No original INPUT average or free prefix; not Lean-verified')
    (ROOT/'scratch-root-retained-residue-reflection-budget-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
