"""Independent complete ALL-input static trace and component transfer audit.

Literal numerical min/max edge histories over COMPLETE word lists;
expected rank-edge matrices computed from actual swap endpoints, not
the balance helper. Whole-word conditional prefix checks separate.
Actual FULL Shellsort macro embeddings and shared-color components
retain all background. Writes450audit only. No general macro upper.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import permutations,combinations
from random import Random
from math import comb
from pathlib import Path
import json

from scratch_root_complete_rank_balance_energy import (
    complete_rank_static_step,complete_same_input_energy,certified_component_energy)

ROOT=Path(__file__).resolve().parent


def run(values,edges,word):
    a=list(values);log=[];N=len(a);D=[[0]*len(edges) for _ in range(N)]
    bycolor=defaultdict(list)
    for k,(i,j,c) in enumerate(edges):bycolor[c].append((k,i,j))
    for c in word:
        for k,i,j in bycolor[c]:
            if a[i]>a[j]:
                high,low=a[i],a[j];D[high][k]+=1;D[low][k]-=1
                log.append((k,high,low));a[i],a[j]=low,high
    return tuple(a),D,len(log)


def all_word_energy(values,edges,counts,prefix=False,complete_sides=None):
    N=len(values);E=len(edges);words=tuple(permutations(sorted({c for i,j,c in edges})))
    sums=[[0]*E for _ in range(N)];W=0;records=[];groups=defaultdict(list)
    for word in words:
        out,D,w=run(values,edges,word);W+=w
        for a in range(N):
            for e in range(E):sums[a][e]+=D[a][e]
        assert sum(d*d for row in D for d in row)==2*w
        if prefix:
            index=len(records);records.append((word,D))
            for t in range(len(word)+1):groups[word[:t]].append(index)
        counts['literalCompleteColoredWordHistories']+=1
    means=[[F(v,len(words)) for v in row] for row in sums]
    ranknorm=[sum(v*v for v in row) for row in means];static=sum(ranknorm,F(0));EW=F(W,len(words))
    innovation=2*EW-static
    assert innovation>=0
    if prefix:
        conditional={}
        for hist,ids in groups.items():
            conditional[hist]=tuple(F(sum(records[k][1][a][e] for k in ids),len(ids)) for a in range(N) for e in range(E))
        energy=F(0)
        for hist,ids in groups.items():
            if complete_sides is not None:
                current,pastD,pastW=run(values,edges,hist)
                valid=certified_component_energy(current,complete_sides,edges)
                assert valid['status']=='exact_component_edge_law'
                ct=valid['componentCount']
                assert sum(v*v for v in conditional[hist])==2*pastW+2*ct
                counts['actualConditionalPredictionNormAndCompletionClockChecks']+=1
            if len(hist)==len(words[0]):continue
            children=defaultdict(list)
            for k in ids:children[records[k][0][len(hist)]].append(k)
            gamma=F(0);current=conditional[hist];avg=[F(0)]*len(current)
            for c,child in children.items():
                probability=F(len(child),len(ids));nxt=conditional[hist+(c,)]
                for k,v in enumerate(nxt):avg[k]+=probability*v
                gamma+=probability*sum((v-u)**2 for v,u in zip(nxt,current))
            assert tuple(avg)==current
            if complete_sides is not None:
                state,_,wpast=run(values,edges,hist)
                ct=certified_component_energy(state,complete_sides,edges)['componentCount'];paid=F(0)
                for color,childids in children.items():
                    nxt,_,fee=run(state,edges,(color,))
                    cn=certified_component_energy(nxt,complete_sides,edges)['componentCount']
                    assert cn<=ct and fee+cn-ct>=0
                    paid+=F(len(childids),len(ids))*(fee+cn-ct)
                assert gamma==2*paid
                counts['exactConditionalNonterminalSuccessInnovationDensities']+=1
            energy+=F(len(ids),len(words))*gamma
            counts['independentFullPrefixJointMartingaleTraceChecks']+=1
        assert energy==innovation
        counts['explicitSameInputInnovationIsometryCrosschecks']+=1
    return static,EW,innovation,ranknorm


def edges_complete(P,Q):return tuple((i,P+j,i*Q+j) for i in range(P) for j in range(Q))


def main():
    counts=Counter();rng=Random(450);reports=[]
    # EVERY ordinary rank arrangement at these rectangular dimensions;
    # every actual edge word, not just every side-count path.
    for P,Q in ((1,1),(1,3),(3,1),(2,2),(2,3),(3,2),(1,5),(5,1)):
        E=edges_complete(P,Q);N=P+Q
        for x in permutations(range(N)):
            actual=all_word_energy(x,E,counts)
            closed=complete_same_input_energy(x[:P],x[P:])
            assert closed['status']=='exact_complete_edge_law'
            assert actual[0]==closed['rootMeanSquaredTrace']
            assert actual[1]==closed['actualExpectedMoves']
            assert actual[2]==closed['jointSharedWordInnovationEnergy']
            p=P;q=0
            for a in range(N):
                side='L' if x.index(a)<P else 'R'
                step=complete_rank_static_step(p,q,side)
                assert actual[3][a]==step['squaredMeanFee'];p,q=step['nextPools']
                counts['independentActualRankMeanNormVsBalanceVariationSteps']+=1
            counts['completeOrdinaryRectangularAllInputStaticTraceChecks']+=1
    # Arbitrary growingP/Q ALLside rank paths at small counts, and
    # large explicitly labelled sampled paths. Algebraic theorem allsize.
    for P in range(1,8):
        for Q in range(1,8):
            N=P+Q
            for Lranks in combinations(range(N),P):
                L=tuple(Lranks);R=tuple(v for v in range(N) if v not in L)
                cert=complete_same_input_energy(L,R)
                b=[row[2] for row in cert['poolBalancePath']]
                peak=max(b);variation=sum(abs(v-u) for u,v in zip(b,b[1:]))
                assert variation==2*peak==cert['rootMeanSquaredTrace']
                assert peak in (0,1)
                counts['completeRankSideWordsOnePeakBalanceIdentities']+=1
    for _ in range(150):
        P=rng.randrange(2,120);Q=rng.randrange(2,120);x=list(range(P+Q));rng.shuffle(x)
        cert=complete_same_input_energy(x[:P],x[P:]);assert cert['rootMeanSquaredTrace']==2
        assert 0<=cert['jointSharedWordInnovationEnergy']<2*(P+Q)-2
        counts['largerRankInterleavingExactClosedFormulaDiagnostics']+=1
    # Independent full-prefix trace energy (classical isometry) on
    # multiple genuinely interleaved arbitrary numeric inputs.
    for P,Q in ((2,2),(2,3),(3,2)):
        E=edges_complete(P,Q)
        for _ in range(6):
            x=list(range(P+Q));rng.shuffle(x);actual=all_word_energy(x,E,counts,prefix=True,complete_sides=P)
            cert=complete_same_input_energy(x[:P],x[P:]);assert actual[2]==cert['jointSharedWordInnovationEnergy']
    # Fixed initial components share exactly the SAME color word.
    # Their relative color order can be perfectly correlated; extra
    # ordered intercomponent edges are retained and really executed.
    for P0,Q0 in ((2,2),(2,3),(3,2)):
        for copies in (2,3):
            P=P0*copies;Q=Q0*copies;N=P+Q;E=[]
            for b in range(copies):
                for i in range(P0):
                    for j in range(Q0):E.append((b*P0+i,P+b*Q0+j,i*Q0+j))
            # Ordered extra edges use fresh matching colors, no false
            # assumption that hypothetical missing inverse edges cost.
            extra=[]
            for b in range(copies-1):extra.append((b*P0,P+(b+1)*Q0,P0*Q0))
            E=tuple(E+extra)
            for _ in range(10):
                x=[None]*N
                for b in range(copies):
                    base=list(range(P0+Q0));rng.shuffle(base)
                    for i in range(P0):x[b*P0+i]=b*(P0+Q0)+base[i]
                    for j in range(Q0):x[P+b*Q0+j]=b*(P0+Q0)+base[P0+j]
                cert=certified_component_energy(x,P,E);assert cert['status']=='exact_component_edge_law'
                actual=all_word_energy(x,E,counts,prefix=P0==Q0==2 and copies==2 and _==0,
                                       complete_sides=P if P0==Q0==2 and copies==2 and _==0 else None)
                assert actual[:3]==(cert['rootMeanSquaredTrace'],cert['actualExpectedMoves'],cert['jointSharedWordInnovationEnergy'])
                counts['actualSharedColorFixedComponentExactTransfers']+=1
    # Literal FULL standard Shellsort macro embedding of arbitrary
    # complete numeric rank arrangements: unique active gap differences.
    for P,Q in ((1,3),(2,3),(3,2),(3,3)):
        H=P*Q+1;N=2*H
        for _ in range(14):
            local=list(range(P+Q));rng.shuffle(local);x=[None]*N
            for i in range(P):x[i]=H-P+local[i]
            for j in range(Q):x[H+P*(j+1)]=H-P+local[P+j]
            low=iter(range(H-P));high=iter(range(H+Q,N))
            for i in range(H):
                if x[i] is None:x[i]=next(low)
            for i in range(H,N):
                if x[i] is None:x[i]=next(high)
            assert sorted(x)==list(range(N))
            offsets=list(range(H));rng.shuffle(offsets);arr=list(x);W=C=0
            for d in offsets:
                g=H+d
                for i in range(g,N):
                    key=arr[i];j=i
                    while j>=g:
                        C+=1
                        if arr[j-g]<key:break
                        arr[j]=arr[j-g];j-=g;W+=1
                    arr[j]=key
            E=tuple((i,P+j,P*(j+1)-i) for i in range(P) for j in range(Q))
            out,D,localW=run(local,E,tuple(d for d in offsets if 1<=d<=P*Q))
            assert W==localW and C==H*(H+1)//2
            assert tuple(arr[i]-(H-P) for i in range(P))==out[:P]
            assert tuple(arr[H+P*(j+1)]-(H-P) for j in range(Q))==out[P:]
            counts['literalFullShellsortCompleteInterleavingEmbeddingHistories']+=1
    # TRUE H3 full-macro component-cover input, repeated active color:
    # exact2-component formula fails but not a general2H bound.
    H=3;x=(3,4,0,5,1,2);E=tuple((i,H+j,H+j-i) for i in range(H) for j in range(i,H))
    actual=all_word_energy(x,E,counts,prefix=True)
    assert actual[:3]==(F(20,9),F(7,3),F(22,9))
    assert actual[3]==[F(0),F(1,2),F(11,18),F(11,18),F(1,2),F(0)]
    assert [run(x,E,w)[2] for w in permutations((3,4,5))]==[2,2,2,2,2,4]
    rejected=certified_component_energy(x,H,E)
    assert rejected['status']=='NOT_APPLICABLE' and rejected['reason']=='internal inverse edges share a color'
    reports.append(dict(kind='actualFULLmacroSharedInternalColorCounter',input=x,rootTrace=str(actual[0]),moves=str(actual[1]),innovation=str(actual[2])))
    # Local inversion cover is a separate necessary transfer premise.
    E=((0,2,0),(0,3,1),(1,3,2));x=(2,3,0,1)
    rejected=certified_component_energy(x,2,E)
    assert rejected['status']=='NOT_APPLICABLE' and rejected['reason']=='internal missing initial inversion'
    counts['separateColorAndLocalCoverPremiseRejections']+=2
    assert complete_same_input_energy((1,3),(2,4),max_entries=1)['status']=='UNKNOWN'
    assert certified_component_energy((2,3,0,1),2,edges_complete(2,2),max_edges=1)['status']=='UNKNOWN'
    counts['unknownWithoutExactEnergyLimits']+=2
    audit=dict(section=450,leanVerified=False,
               scope='ALL-input complete-EDGE root rank trace EXACT2 if any cross inversion else0; compatible shared-color initial component transfer and explicit true FULL-macro repeated-color boundary; not general macro bound',
               counts=dict(counts),boundaryExamples=reports,
               allSizeTheorem='sum_a||mu_a||^2=2*1_crossInv; innovation=2Phi-2*1_crossInv; certified components roottrace2c andinnovation2sumPhi-2c',
               finalBoundary='Arbitrary FULL diagonal macro roottrace<=2H and single-rank||mu||^2<=1 remain unproved; no original matching bound claimed.')
    (ROOT/'scratch-root-complete-rank-balance-energy-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
