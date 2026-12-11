"""Independent literal numeric histories and complete-prefix prediction audit.

Writes451 audit only. No old mutating verifier invoked. Finite diagnostics
do not prove the all-size clock or two-color family algebra.
"""
from itertools import permutations
from collections import defaultdict,Counter
from fractions import Fraction as F
from random import Random
from pathlib import Path
import json
from scratch_root_actual_numeric_prediction_clock import (
    actual_numeric_prediction_clock,connected_two_color_path_calibration)

ROOT=Path(__file__).resolve().parent
counts=Counter()

def execute(x,E,word):
    a=list(x);D=defaultdict(int);fee=0
    for c in word:
        for e,(i,j,cc) in enumerate(E):
            if cc==c and a[i]>a[j]:
                D[a[i],e]+=1;D[a[j],e]-=1
                a[i],a[j]=a[j],a[i];fee+=1
    assert sum(v*v for v in D.values())==2*fee
    return tuple(a),dict(D),fee

def components(x,E):
    adj=defaultdict(set)
    for i,j,c in E:
        if x[i]>x[j]:adj[i].add(j);adj[j].add(i)
    unseen=set(adj);number=0
    while unseen:
        number+=1;stack=[next(iter(unseen))];seen=set(stack)
        while stack:
            for w in adj[stack.pop()]-seen:seen.add(w);stack.append(w)
        unseen-=seen
    return number

def vector_mean(rows):
    sums=defaultdict(int)
    for row in rows:
        for k,v in row.items():sums[k]+=v
    return {k:F(v,len(rows)) for k,v in sums.items() if v}

def norm(u):return sum((v*v for v in u.values()),F(0))
def distance(u,v):return sum(((u.get(k,0)-v.get(k,0))**2 for k in u.keys()|v.keys()),F(0))
def full_edges(H):return tuple((i,j,j-i) for i in range(H) for j in range(H,2*H) if j-i>=H)

def literal(x,P,E,*,prefix=False):
    words=tuple(permutations(sorted({c for i,j,c in E})))
    records=[execute(x,E,w) for w in words];mu=vector_mean([r[1] for r in records])
    S=norm(mu);W=F(sum(r[2] for r in records),len(words));V=2*W-S
    cert=actual_numeric_prediction_clock(x,P,E,max_states=30000,timeout_seconds=30)
    assert cert['status']=='exact'
    for a,row in enumerate(cert['meanSignedFutureRankEdgeMatrix']):
        for e,v in enumerate(row):assert v==mu.get((a,e),0)
    assert (cert['rootMeanSquaredTrace'],cert['actualExpectedMoves'],cert['jointSharedWordInnovationEnergy'])==(S,W,V)
    assert cert['activeComponentCount']==components(x,E)
    counts['independentJointNumericRootChecks']+=1;counts['literalWholeColorWordHistories']+=len(words)
    if prefix:
        groups=defaultdict(list)
        for k,w in enumerate(words):
            for t in range(len(w)+1):groups[w[:t]].append(k)
        predictions={h:vector_mean([records[k][1] for k in ids]) for h,ids in groups.items()}
        total=F(0)
        for h,ids in groups.items():
            current,past,paid=execute(x,E,h)
            future=vector_mean([execute(current,E,words[k][len(h):])[1] for k in ids])
            assert not (set(past)&set(future))
            assert norm(predictions[h])==2*paid+norm(future)
            counts['actualPrefixPredictionNormDecompositions']+=1
            if len(h)==len(words[0]):continue
            children=defaultdict(list)
            for k in ids:children[words[k][len(h)]].append(k)
            c=components(current,E);delta=norm(future)-2*c
            gamma=F(0);clock=F(0);drift=F(0)
            for color,childids in children.items():
                prob=F(len(childids),len(ids));childh=h+(color,)
                childstate,_,fee=execute(current,E,(color,))
                childfuture=vector_mean([execute(childstate,E,words[k][len(childh):])[1] for k in childids])
                cn=components(childstate,E)
                assert fee+cn-c>=0
                gamma+=prob*distance(predictions[childh],predictions[h])
                clock+=prob*(fee+cn-c)
                drift+=prob*(norm(childfuture)-2*cn-delta)
                counts['pathwiseComponentDeletionSplitClocks']+=1
            assert gamma==2*clock+drift
            total+=F(len(ids),len(words))*gamma
            counts['conditionalSignedDefectInnovationIdentities']+=1
        assert total==V;counts['independentFullPrefixJointIsometries']+=1
    return S,W,V

def standard(x,word):
    a=list(x);W=C=0
    for g in word:
        for i in range(g,len(a)):
            value=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=value:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=value
    return tuple(a),W,C

def standardized(x):
    rank={v:k for k,v in enumerate(sorted(x))}
    return tuple(rank[v] for v in x)

def lift(x,k):
    h=len(x)//2;H=h*k
    return tuple(2*h*b+x[i] for b in range(k) for i in range(h))+tuple(2*h*b+x[h+j] for b in range(k) for j in range(h))

def main():
    rng=Random(451);reports=[]
    for H in (1,2,3):
        E=full_edges(H)
        for x in permutations(range(2*H)):
            literal(x,H,E,prefix=H<=2 or rng.randrange(72)==0)
    for P,Q in ((2,3),(3,3),(3,4),(4,4)):
        for t in range(25):
            E=tuple((i,P+j,(i+j)%max(P,Q)) for i in range(P) for j in range(Q) if rng.randrange(4)>0)
            x=tuple(rng.sample(range(P+Q),P+Q));literal(x,P,E,prefix=t<4)
    # A real FULL negative clock defect, every original gap retained.
    negative=(0,4,3,5,2,1);H=3;E=full_edges(H)
    S,W,V=literal(negative,H,E,prefix=True)
    assert (S,W,V)==(F(3,2),F(3,2),F(3,2)) and components(negative,E)==1
    costs=[]
    for w in permutations(range(H,2*H)):
        out,D,fee=execute(negative,E,w);arr,ws,cs=standard(negative,w)
        assert arr==out and ws==fee and cs==6
        costs.append(fee);counts['ordinaryFullWordNegativeBoundaryHistories']+=1
    reports.append(dict(model='actual FULL H3',input=negative,rootTrace=str(S),moves=str(W),innovation=str(V),defect='-1/2',wordCosts=costs))
    # Separately: LOCALCOVER holds on this complete proper-color model.
    # Cyclic colors are explicitly NOT claimed to be diagonal Shell gaps.
    x=(3,7,1,6,4,0,5,2);P=Q=4
    E=tuple((i,P+j,(i+j)%4) for i in range(P) for j in range(Q))
    S,W,V=literal(x,P,E,prefix=True)
    assert S==F(7,4) and components(x,E)==1
    reports.append(dict(model='abstract complete cyclic COLOR; not diagonal gaps',input=x,rootTrace=str(S),moves=str(W),innovation=str(V),defect='-1/4'))
    # ALL-H family uses actual two active colors; all others really inert.
    for H in range(1,41):
        x=standardized(tuple(2*i+3 for i in range(H))+tuple(2*j for j in range(H)))
        E=full_edges(H);cert=connected_two_color_path_calibration(H)
        actualwords=((H,),) if H==1 else ((H,H+1),(H+1,H))
        rows=[];fees=[]
        for w in actualwords:
            out,D,fee=execute(x,E,w);rows.append(D);fees.append(fee)
            assert components(out,E)==0
        assert fees==([1] if H==1 else [H,2*H-1])
        S=norm(vector_mean(rows));W=F(sum(fees),len(fees));V=2*W-S
        assert (S,W,V)==(cert['rootMeanSquaredTrace'],cert['actualExpectedMoves'],cert['jointSharedWordInnovationEnergy'])
        assert components(x,E)==1
        if H>=2:
            dot=sum(v*rows[1].get(k,0) for k,v in rows[0].items());assert dot==2
            state,_,fee=execute(x,E,(H+1,))
            assert fee==H-1 and components(state,E)==H
            counts['literalConnectedPathSplitAndEndpointOverlapChecks']+=1
        if H<=12:
            c=actual_numeric_prediction_clock(x,H,E,timeout_seconds=30)
            assert c['status']=='exact' and c['firstGlobalActiveInnovation']==V
            assert c['rootMeanSquaredTrace']==S
            counts['actualPathJointDPCalibrations']+=1
        for t in range(4):
            w=list(range(H,2*H));rng.shuffle(w)
            arr,ws,cs=standard(x,w);out,D,fee=execute(x,E,w)
            assert arr==out and ws==fee and cs==H*(H+1)//2
            expected=H if H==1 or w.index(H)<w.index(H+1) else 2*H-1
            assert ws==expected
            counts['ordinaryAllColorConnectedPathWholeHistories']+=1
        counts['allSizeFamilyExactNumericDiagnostics']+=1
    # SAME shared-word true block lift, not independently resampled copies.
    for base in (negative,(2,4,5,0,1,3)):
        bS,bW,bV=literal(base,3,full_edges(3))
        for k in range(1,13):
            H=3*k;x=lift(base,k);E=full_edges(H)
            rows=[];fees=[]
            for w in ((H,H+1),(H+1,H)):
                out,D,fee=execute(x,E,w);rows.append(D);fees.append(fee)
            S=norm(vector_mean(rows));W=F(sum(fees),2)
            assert S==k*bS and W==k*bW and 2*W-S==k*bV
            assert components(x,E)==k
            for t in range(4):
                w=list(range(H,2*H));rng.shuffle(w)
                a=list(x);local=list(base)
                for g in w:
                    a,fee,C=standard(a,(g,));a=list(a);d=g-H
                    if d<3:local,_,_=standard(local,(3+d,))
                    assert tuple(a)==lift(local,k)
                    counts['sameGlobalWordLiftAllPassCheckpoints']+=1
                counts['sameGlobalWordLiftWholeHistories']+=1
            counts['sharedWordExactStaticEnergyLiftChecks']+=1
    # Both finite limits are UNKNOWN and publish no numeric answer.
    for kwargs in (dict(max_states=0),dict(max_coordinates=0)):
        c=actual_numeric_prediction_clock(negative,3,full_edges(3),**kwargs)
        assert c['status']=='UNKNOWN' and 'actualExpectedMoves' not in c and 'rootMeanSquaredTrace' not in c
        counts['unknownWithoutEnergyOrCost']+=1
    for E in (((0,2,0),(0,3,0)),((0,2,0),(0,2,1))):
        try:actual_numeric_prediction_clock((3,2,1,0),2,E)
        except ValueError:counts['invalidGraphPremiseRejections']+=1
        else:raise AssertionError('Invalid graph accepted')
    result=dict(section=451,counts=dict(counts),boundaryExamples=reports,
                scope='Exact actual numeric conditional clock plus all-H connected two-color FULL family and signed-debt calibrations; no general energy upper, no final asymptotic claim; not Lean-verified')
    (ROOT/'scratch-root-actual-numeric-prediction-clock-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
