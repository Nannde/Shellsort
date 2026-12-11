"""Independent shared-word edge-innovation audit: explicit all-prefix laws.

No frozen drivers or new DP internals imported. Numerical insertion
attributes each actual matching gate to both thresholds, groups COMPLETE
word histories by actual prefix, checks vector martingale variation and
same-input rank trace. Writes449audit only. No general energy bound.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import json

from scratch_root_shared_word_edge_innovation import (
    shared_word_innovation,complete_edge_future_mean,balanced_complete_innovation_law)

ROOT=Path(__file__).resolve().parent


def numeric_trace(values,edges,colors):
    a=list(values);bycolor=defaultdict(list)
    for k,(i,j,c) in enumerate(edges):bycolor[c].append((k,i,j))
    log=[]
    for c in colors:
        swaps=[]
        for k,i,j in bycolor[c]:
            if a[i]>a[j]:swaps.append((k,a[i],a[j]));a[i],a[j]=a[j],a[i]
        log.append(swaps)
    return tuple(a),log


def enumerate_marked(P,Q,edges,code,counts):
    x=tuple(code);colors=tuple(sorted({c for i,j,c in edges}));dim=len(edges)
    records=[];prefix_groups=defaultdict(list);marker=x.index(1)
    # Ordinary refinement makes every threshold route a real numeric
    # input. Within-class gates are allowed and kept in numeric_trace.
    numeric=[None]*(P+Q);rank=0
    for value in (0,1,2):
        for i in range(P+Q):
            if x[i]==value:numeric[i]=rank;rank+=1
    marker_rank=numeric[marker]
    for word in permutations(colors):
        out,log=numeric_trace(numeric,edges,word);D=[0]*dim;alpha=beta=0
        for batch in log:
            for k,a,b in batch:
                if a==marker_rank:D[k]+=1;alpha+=1
                if b==marker_rank:D[k]-=1;beta+=1
        assert all(d in (-1,0,1) for d in D) and sum(d*d for d in D)==alpha+beta
        index=len(records);records.append((word,tuple(D),alpha,beta))
        for t in range(len(word)+1):prefix_groups[word[:t]].append(index)
        counts['completeOrdinarySharedWordMarkedHistories']+=1
    means={}
    for prefix,ids in prefix_groups.items():
        means[prefix]=tuple(sum((F(records[k][1][e]) for k in ids),F(0))/len(ids) for e in range(dim))
    root=means[()];norm=sum(v*v for v in root)
    energy=F(0);first=F(0)
    for prefix,ids in prefix_groups.items():
        if len(prefix)==len(colors):continue
        children=defaultdict(list)
        for k in ids:children[records[k][0][len(prefix)]].append(k)
        current=means[prefix];average=[F(0)]*dim;gamma=F(0)
        for c,childids in children.items():
            value=means[prefix+(c,)];prob=F(len(childids),len(ids))
            for e in range(dim):average[e]+=prob*value[e]
            gamma+=prob*sum(((u-v)**2 for u,v in zip(value,current)),F(0))
        assert tuple(average)==current
        probability=F(len(ids),len(records));energy+=probability*gamma
        if not prefix:first=gamma
        counts['explicitFullPrefixVectorMartingaleAndVarianceChecks']+=1
    alpha=sum((F(r[2]) for r in records),F(0))/len(records)
    beta=sum((F(r[3]) for r in records),F(0))/len(records)
    assert alpha+beta==norm+energy
    counts['exactSameWordMeanVsRecourseVarianceIdentities']+=1
    return dict(mean=root,norm=norm,variance=energy,alpha=alpha,beta=beta,first=first,
                words=len(records))


def complete_edges(P,Q):return tuple((i,P+j,i*Q+j) for i in range(P) for j in range(Q))


def first_complete_gamma(P,Q,code,return_types=False):
    E=complete_edges(P,Q);x=tuple(code);u=complete_edge_future_mean(P,Q,x);events=[];bytype=defaultdict(set)
    for k,(i,j,c) in enumerate(E):
        a,b=x[i],x[j]
        if a<=b:continue
        nxt=list(x);nxt[i],nxt[j]=b,a;delta=[F(0)]*len(E)
        if (a,b)==(1,0):delta[k]=1
        elif (a,b)==(2,1):delta[k]=-1
        else:assert (a,b)==(2,0)
        child=complete_edge_future_mean(P,Q,nxt)
        value=tuple(d+v for d,v in zip(delta,child));events.append(value)
        bytype['marker' if any(delta) else 'background'].add(sum((a-b)**2 for a,b in zip(value,u)))
    if not events:return F(0)
    assert all(sum((v[k] for v in events),F(0))/len(events)==u[k] for k in range(len(E)))
    gamma=sum((sum(((a-b)**2 for a,b in zip(v,u)),F(0)) for v in events),F(0))/len(events)
    return (gamma,dict(bytype)) if return_types else gamma


def harmonic(n):return sum((F(1,k) for k in range(1,n+1)),F(0))


def main():
    counts=Counter();rng=Random(449);reports=[]
    # Explicit ordinary numeric histories and EVERY actual full-prefix
    # conditional law; second independent check versus safe event DP.
    cases=[]
    for k in (1,2):
        cases.append((k,k,complete_edges(k,k),(1,)+(2,)*(k-1)+(0,)*k,'L'))
        if k<=2:cases.append((k,k+1,complete_edges(k,k+1),(2,)*k+(1,)+(0,)*k,'R'))
    for H in (2,3,4):
        edges=tuple((i,H+j,j-i) for i in range(H) for j in range(i,H))
        for _ in range(12):
            z=rng.randrange(2*H);code=[rng.choice((0,2)) for _ in range(2*H)];code[z]=1
            cases.append((H,H,edges,tuple(code),'macro'))
    for P,Q,E,code,kind in cases:
        exact=enumerate_marked(P,Q,E,code,counts)
        dp=shared_word_innovation(P,Q,E,code);assert dp['status']=='exact'
        assert tuple(dp['meanSignedFutureDifference'])==exact['mean']
        assert dp['meanVectorSquaredNorm']==exact['norm']
        assert dp['accumulatedInnovationEnergy']==exact['variance']
        assert dp['largerCredit']==exact['alpha'] and dp['smallerCredit']==exact['beta']
        if kind in ('L','R'):
            k=P;law=balanced_complete_innovation_law(k,kind)
            assert exact['norm']==law['meanVectorSquaredNorm']
            assert exact['variance']==law['accumulatedInnovationEnergy']
            assert (exact['alpha']+exact['beta'])/2==law['centeredCredit']
            assert tuple(complete_edge_future_mean(P,Q,code))==exact['mean']
            assert first_complete_gamma(P,Q,code)==law['firstEventInnovation']
            counts['independentCompleteCoreAllWordClosedEnergyChecks']+=1
        counts['independentExplicitPrefixVsBackgroundEventDPChecks']+=1
    # ALLk first-active-event formulas and true two-type recurrences,
    # exact rational. No complete k^2! word enumeration is claimed.
    for k in range(1,81):
        L=balanced_complete_innovation_law(k,'L');R=balanced_complete_innovation_law(k,'R')
        h=harmonic(k)
        assert L['accumulatedInnovationEnergy']==h-F(1,k)
        assert R['accumulatedInnovationEnergy']==h-F(1,k+1)
        if k==1:
            assert L['firstEventInnovation']==0 and R['firstEventInnovation']==F(1,2)
            assert L['accumulatedInnovationEnergy']==0 and R['accumulatedInnovationEnergy']==F(1,2)
        else:
            lm=balanced_complete_innovation_law(k-1,'L');rm=balanced_complete_innovation_law(k-1,'R')
            assert L['accumulatedInnovationEnergy']==L['firstEventInnovation']+F(1,k)*rm['accumulatedInnovationEnergy']+F(k-1,k)*lm['accumulatedInnovationEnergy']
            assert R['accumulatedInnovationEnergy']==R['firstEventInnovation']+F(1,k+1)*L['accumulatedInnovationEnergy']+F(k,k+1)*rm['accumulatedInnovationEnergy']
        if k<=12:
            codeL=(1,)+(2,)*(k-1)+(0,)*k
            codeR=(2,)*k+(1,)+(0,)*k
            assert first_complete_gamma(k,k,codeL)==L['firstEventInnovation']
            assert first_complete_gamma(k,k+1,codeR)==R['firstEventInnovation']
            g,types=first_complete_gamma(k,k,codeL,return_types=True)
            gg,typesR=first_complete_gamma(k,k+1,codeR,return_types=True)
            if k==1:
                assert types=={'marker':{F(0)}}
                assert typesR=={'marker':{F(1,2)},'background':{F(1,2)}}
            else:
                assert types=={'marker':{F(1)},'background':{F(1,k*(k-1))}}
                assert typesR=={'marker':{F(1)-F(1,k*(k+1))},'background':{F(k+2,k*k*(k+1))}}
            counts['directConditionalMarkerVsBackgroundSquaredJumpFormulas']+=2
            counts['directAllActiveEdgeVectorConditionalGammaChecks']+=2
        counts['growingParameterExactBothRoleInnovationRecurrences']+=2
    # Exact generic complete-vector conditional law beyond balanced pools.
    for P,Q in ((1,3),(2,3),(3,2),(3,3)):
        E=complete_edges(P,Q)
        for _ in range(8):
            z=rng.randrange(P+Q);code=[rng.choice((0,2)) for _ in range(P+Q)];code[z]=1
            dp=shared_word_innovation(P,Q,E,code);assert dp['status']=='exact'
            assert tuple(dp['meanSignedFutureDifference'])==complete_edge_future_mean(P,Q,code)
            counts['allRoleRectangularCompleteMeanVectorCrosschecks']+=1
    # SAME entire separated-core input rank path, retaining ONE shared
    # edge word. Exact all-prefix matrix trace instead of independent
    # rankwise maxima. UniformEDGE is allowed ONLY on this unique-color
    # core, which393 embeds as literal FULL macro colors.
    for m in (1,2):
        E=complete_edges(m,m);x=tuple(range(m,2*m))+tuple(range(m));colors=tuple(range(m*m))
        allwords=tuple(permutations(colors));word_data=[];groups=defaultdict(list)
        for word in allwords:
            out,log=numeric_trace(x,E,word);D=[[0]*len(E) for _ in range(2*m)];W=0
            for batch in log:
                for e,a,b in batch:D[a][e]+=1;D[b][e]-=1;W+=1
            assert sum(sum(d*d for d in row) for row in D)==2*W
            index=len(word_data);word_data.append((word,D,W))
            for t in range(len(word)+1):groups[word[:t]].append(index)
            counts['completeSameInputWholeRankMatrixWordHistories']+=1
        means={}
        for prefix,ids in groups.items():
            means[prefix]=tuple(F(sum(word_data[k][1][a][e] for k in ids),len(ids))
                                for a in range(2*m) for e in range(len(E)))
        root=means[()];norm=sum(v*v for v in root);energy=F(0)
        for prefix,ids in groups.items():
            if len(prefix)==len(colors):continue
            sub=defaultdict(list)
            for k in ids:sub[word_data[k][0][len(prefix)]].append(k)
            gamma=F(0)
            for c,childids in sub.items():
                value=means[prefix+(c,)];gamma+=F(len(childids),len(ids))*sum((a-b)**2 for a,b in zip(value,means[prefix]))
            energy+=F(len(ids),len(allwords))*gamma
            counts['sameInputJointRankMatrixFullPrefixTraceChecks']+=1
        EW=F(sum(r[2] for r in word_data),len(word_data))
        assert norm==2 and EW==2*m-harmonic(m)
        assert energy==4*m-2*harmonic(m)-2 and norm+energy==2*EW
        reports.append(dict(m=m,actualWholeMean=str(EW),jointStaticMeanSquaredNorm=str(norm),jointInnovationEnergy=str(energy)))
    # Larger SAME original input rank path: the independent closed
    # complete-edge mean formula is checked against the exact event DP
    # for EACH rank, then energies summed along this ONE input.
    for m in (3,4,5):
        E=complete_edges(m,m);x=tuple(range(m,2*m))+tuple(range(m));norm=energy=EW=F(0)
        for marker in range(2*m):
            code=tuple(0 if key<marker else 1 if key==marker else 2 for key in x)
            dp=shared_word_innovation(m,m,E,code,max_states=100000,max_edges=100,timeout_seconds=20)
            assert dp['status']=='exact'
            u=complete_edge_future_mean(m,m,code)
            assert tuple(dp['meanSignedFutureDifference'])==u
            assert sum(a*a for a in u)==F(1,m)
            norm+=dp['meanVectorSquaredNorm'];energy+=dp['accumulatedInnovationEnergy'];EW+=dp['centeredCredit']
            counts['largerOneInputCompatibleRankEventDPAndClosedMeanChecks']+=1
        assert norm==2 and EW==2*m-harmonic(m)
        assert energy==4*m-2*harmonic(m)-2
        reports.append(dict(m=m,actualWholeMean=str(EW),jointStaticMeanSquaredNorm=str(norm),jointInnovationEnergy=str(energy),
                            evidence='Exact common-input rank event-DP/independent complete-mean formula; NOT complete word-prefix enumeration'))
    # Literal macro realization of selected unique-color core words;
    # every other FULL color pass truly inert numerically, not frozen.
    for m in (1,2,3):
        H=m*m+1;N=2*H;x=[None]*N
        for i in range(m):x[i]=H+i
        for j in range(m):x[H+m*(j+1)]=H-m+j
        small=iter(range(H-m));large=iter(range(H+m,N))
        for i in range(H):
            if x[i] is None:x[i]=next(small)
        for j in range(H,N):
            if x[j] is None:x[j]=next(large)
        assert sorted(x)==list(range(N));marker=H
        for _ in range(20):
            word=list(range(H));rng.shuffle(word);a=list(x);p=b=0;W=0;C=0
            for d in word:
                g=H+d
                for j in range(g,N):
                    C+=1;i=j-g
                    if a[i]>a[j]:p+=a[i]==marker;b+=a[j]==marker;a[i],a[j]=a[j],a[i];W+=1
            assert C==H*(H+1)//2
            local=[m+i for i in range(m)]+list(range(m));edgecolors=[]
            for i in range(m):
                for j in range(m):edgecolors.append((i,m+j,m*(j+1)-i))
            _,log=numeric_trace(local,edgecolors,tuple(d for d in word if 1<=d<=m*m))
            localW=sum(len(batch) for batch in log)
            assert localW==W
            counts['literalFullMacroOrdinaryUniqueColorEmbeddingChecks']+=1
    # Explicit resource limits return UNKNOWN with no energy/fee values.
    E=complete_edges(3,3);code=(1,2,2,0,0,0)
    unknown=shared_word_innovation(3,3,E,code,max_states=0)
    assert unknown['status']=='UNKNOWN' and 'centeredCredit' not in unknown and 'accumulatedInnovationEnergy' not in unknown
    assert shared_word_innovation(3,3,E,code,max_edges=1)['status']=='UNKNOWN'
    counts['unknownWithoutFeeOrEnergyResourceChecks']+=2
    audit=dict(section=449,leanVerified=False,
               scope='ALL-size edge-local mean l1=1 versus shared-word recourse h_m; exact actual-filtration innovation identity and SAME-input complete-core linear joint trace, not general macro budget',
               counts=dict(counts),sameInputJointEnergyCalibrations=reports,
               allSizeCentralLaw='||E D||_1=1, ||E D||_2^2=1/m, E||D||_1=h_m, innovation=h_m-1/m',
               finalBoundary='General SAME-input joint innovation upper remains open; local mean action differences are insufficient if absolute value taken after averaging. WORD not INPUT; comparisons/scans still paid.')
    (ROOT/'scratch-root-shared-word-edge-innovation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
