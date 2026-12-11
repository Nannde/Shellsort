"""Independent quadratic-class barrier / actual FULL macro fee audit.

No optimizer/discovery or frozen driver imports. Literal insertion
attributes comparisons to actual keys, retains all background moves,
checks rational supplied certificate on ALL masks and every word.
Writes445audit only. Different witness inputs never summed as costs.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,combinations
from math import isqrt
from pathlib import Path
from random import Random
import json

from scratch_root_quadratic_mask_budget_obstruction import (
    quadratic_drift_budget,check_supplied_fee_table,
    translated_position_envelope_floor,translated_source)
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit

ROOT=Path(__file__).resolve().parent


def run(x,H,word,marker=None):
    a=list(x);W=C=alpha=beta=0;route=[]
    for d in word:
        g=H+d
        for i in range(g,2*H):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                if key==marker:beta+=1
                if a[j-g]==marker:alpha+=1
                route.append((j-g,j,a[j-g],key))
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    assert C==H*(H+1)//2 # full macro chains length<=2
    return tuple(a),W,alpha,beta,route


def ordinary_marker_input(N,low,z):
    x=[None]*N;key=0
    for i in range(N):
        if low>>i&1:x[i]=key;key+=1
    marker=key;x[z]=key;key+=1
    for i in range(N):
        if x[i] is None:x[i]=key;key+=1
    assert sorted(x)==list(range(N))
    return tuple(x),marker


def full_fee_table(H,counts):
    N=2*H;words=tuple(permutations(range(H)));fees={}
    for low in range(1<<N):
        for z in range(N):
            if low>>z&1:continue
            x,marker=ordinary_marker_input(N,low,z);total=0
            for word in words:
                total+=run(x,H,word,marker)[2]
                counts['literalOrdinaryMarkedFullWordHistories']+=1
            fees[low,z]=F(total,len(words))
            counts['completeActualMaskMarkerFeeCells']+=1
    return fees


def main():
    counts=Counter();rng=Random(445)
    # Signed arbitrary coefficients, including nonzero endpoint: enumerate
    # every row mask, independently check cube extrema and pair variation.
    for N in range(1,10):
        for _ in range(24):
            linear=[F(rng.randrange(-12,13),rng.randrange(1,8)) for _ in range(N)]
            pairs={p:F(rng.randrange(-10,11),rng.randrange(1,6)) for p in combinations(range(N),2)}
            raw=quadratic_drift_budget(0,linear,pairs)
            c=max(F(0),-min(r['minimum'] for r in raw['rows']))+F(rng.randrange(5),3)
            info=quadratic_drift_budget(c,linear,pairs)
            assert info['status']=='nonnegative_drift_only'
            values=[]
            for z in range(N):
                row=[]
                for low in range(1<<N):
                    if low>>z&1:continue
                    value=c+linear[z]+sum((v for (i,j),v in pairs.items()
                        if (i==z and low>>j&1) or (j==z and low>>i&1)),F(0))
                    row.append(value)
                    counts['independentSignedAffineCubeCells']+=1
                rr=info['rows'][z]
                assert min(row)==rr['minimum'] and max(row)==rr['maximum']
                assert sum(row,F(0))/len(row)==rr['uniformMean']
                values.append(max(row))
            assert sum(values,F(0))<=2*info['totalCertificateBudget']
            # Endpoint normalization leaves EVERY drift unchanged.
            e=info['endpointDifference'];normalized=[v-e/N for v in linear]
            normalized_info=quadratic_drift_budget(c+e/N,normalized,pairs)
            assert normalized_info['endpointDifference']==0
            assert normalized_info['rows']==info['rows']
            counts['signedQuadraticEndpointNormalizationAndBudgetIdentities']+=1
    # Abstract algebraic factor2 sharpness: not a Shellsort fee table.
    fees={(0,0):0,(2,0):1,(0,1):0,(1,1):1}
    sharp=check_supplied_fee_table(F(1,2),[F(-1,2)]*2,{(0,1):1},fees)
    assert sharp['totalCertificateBudget']==1 and sharp['sumPositionEnvelopes']==2
    counts['abstractNonnegativeFieldFactorTwoSharpness']+=1
    tables={}
    for H in (1,2,3):tables[H]=full_fee_table(H,counts)
    # EXACT H3 supplied primal/dual, ALL192 actual fee cells independent
    # of discovery recursion, rational checks only (no SciPy involved).
    cert=json.loads((ROOT/'scratch-root-quadratic-mask-h3-certificate.json').read_text(encoding='utf-8'))
    assert cert['H']==3 and cert['status']=='exact';H=3;N=6
    primal=list(map(F,cert['primal']));c=primal[0];linear=primal[1:1+N]
    pairlist=list(map(tuple,cert['pairs']));pairs=dict(zip(pairlist,primal[1+N:]))
    result=check_supplied_fee_table(c,linear,pairs,tables[3])
    assert result['status']=='exact_relative_to_supplied_fee_table'
    assert result['totalCertificateBudget']==F(55,12)
    assert sum(linear,F(0))+sum(pairs.values(),F(0))==0
    mass=[F(0)]*N;pmass={p:F(0) for p in pairlist};weight=objective=F(0)
    for row in cert['dualRows']:
        low=row['low'];z=row['marker'];w=F(row['weight']);fee=tables[3][low,z]
        assert w>=0 and fee==F(row['scaledFee'],6)
        weight+=w;objective+=w*fee;mass[z]+=w
        for i in range(N):
            if low>>i&1:pmass[tuple(sorted((i,z)))]+=w
        counts['exactRationalDualActualFeeRows']+=1
    assert weight==1 and all(v==F(1,N) for v in mass+list(pmass.values()))
    assert objective==c==F(55,72)
    counts['exactRationalAllQuadraticMomentLowerCertificates']+=1
    # Independent TRUE same-input maximum and rank telescopes on every
    # input; certificate dual never used as an actual rank path.
    maxima={};attainers={}
    for H,table in tables.items():
        words=tuple(permutations(range(H)));best=F(-1)
        for x in permutations(range(2*H)):
            total=sum(run(x,H,word)[1] for word in words)
            mean=F(total,len(words));low=0;rank_sum=F(0)
            pos=[0]*(2*H)
            for i,key in enumerate(x):pos[key]=i
            for z in pos:rank_sum+=table[low,z];low|=1<<z
            assert mean==rank_sum
            if mean>best:best=mean;attainers[H]=x
            counts['allOrdinarySameInputRankPathAndWholeWordMeans']+=1
            counts['literalUnmarkedFullWordHistories']+=len(words)
        maxima[H]=str(best)
    assert maxima[3]=='4' and F(55,12)>4
    # Position envelopes, not numeric-rank envelopes, obey the theorem.
    for H,table in tables.items():
        M=[max(f for (low,z),f in table.items() if z==p) for p in range(2*H)]
        cc=sum(M,F(0))/(2*H);aa=[v-cc for v in M]
        linearcert=check_supplied_fee_table(cc,aa,{},table)
        assert linearcert['totalCertificateBudget']==sum(M,F(0))
        counts['completeActualFeeLinearEnvelopeUpperCertificates']+=1
    # Independent actual393/394 positional translation and reflection.
    # Literal all active EDGE words are restrictions of FULL uniformCOLOR
    # because each of the m^2 active colors is distinct. Dummy passes are
    # replayed in two full words as well; none is frozen.
    translated=[]
    for m in (1,2,3):
        H=2*m*m+2;harmonic=sum((F(1,k) for k in range(1,m+1)),F(0))
        active_words=tuple(permutations(range(1,m*m+1)))
        for k in (0,(H-1-m*m)//2,H-1-m*m):
            for reflect in (False,True):
                s=translated_source(H,m,k,reflect=reflect);x=s['input'];marker=s['markerRank']
                assert x[s['markerPosition']]==marker
                # Macrooffset colors are1..m^2, all other gates initially
                # ordered. Min/max monotonicity makes them forever inert.
                colors=[]
                for i in range(H):
                    for j in range(i,H):
                        if x[i]>x[H+j]:colors.append(j-i)
                assert sorted(colors)==list(range(1,m*m+1))
                sumalpha=sumW=0
                for word in active_words:
                    # Avoid O(H^2) literal whole pass on all9! words:
                    # execute actual matching of the specified fullgap.
                    a=list(x);alpha=w=0
                    for d in word:
                        for i in range(H-d):
                            j=H+i+d
                            if a[i]>a[j]:
                                alpha+=a[i]==marker;a[i],a[j]=a[j],a[i];w+=1
                    sumalpha+=alpha;sumW+=w
                    counts['translatedReflectedActualCompleteActiveWordHistories']+=1
                expected=(harmonic-1)/2 if reflect else (harmonic+1)/2
                assert F(sumalpha,len(active_words))==expected
                assert F(sumW,len(active_words))==2*m-harmonic
                for word in (tuple(range(H)),tuple(reversed(range(H)))):
                    actual=run(x,H,word,marker)
                    restricted=run(x,H,tuple(d for d in word if 1<=d<=m*m)+tuple(d for d in word if d==0 or d>m*m),marker)
                    assert actual[:4]==restricted[:4]
                    counts['translatedFullWordDummyPassRestrictionChecks']+=1
                if m<=2:
                    low=sum(1<<i for i,v in enumerate(x) if v<marker)
                    cc=expected_rank_credit(H,low,s['markerPosition'])
                    assert cc['status']=='exact' and F(cc['expectedLargerRankCredit'])==expected
                    counts['independentCurrentStateDPActualPositionalWitnessCrosschecks']+=1
                translated.append(dict(H=H,m=m,k=k,reflect=reflect,markerPosition=s['markerPosition'],
                                       exactMarginal=str(expected),sameInputWholeMean=str(2*m-harmonic)))
    # Uniform all-H selection uses integer sqrt to avoid a numerical
    # asymptotic premise. m^2<=H/2, h_m grows logarithmically.
    for H in list(range(3,2001))+[10**6,10**12,10**30]:
        m=isqrt((H-1)//2)
        assert 1<=m and H>=m*m+1 and H-m*m>=H//2
        if H<=2000:
            bound=translated_position_envelope_floor(H,m)
            assert bound['quadraticTotalBudgetLower']==bound['sumPositionEnvelopeLower']/2
            assert bound['normalizedPriceLower']==bound['quadraticTotalBudgetLower']/(2*H)
        counts['allParameterHarmonicCertificateObstructionChecks']+=1
    assert check_supplied_fee_table(1,[0]*6,{},tables[3],max_cells=1)['status']=='UNKNOWN'
    assert check_supplied_fee_table(0,[0]*6,{},tables[3])['status']=='VIOLATED'
    assert quadratic_drift_budget(0,[0,0],{(0,1):-1})['status']=='NEGATIVE_DRIFT'
    counts['limitsAndInvalidCertificateChecks']+=3
    audit=dict(section=445,leanVerified=False,
               scope='ALL fixed signed quadratic INITIAL LOW-mask per-rank certificates need Omega(HlogH) total price; no actual same-input asymptotic lower',
               counts=dict(counts),trueFiniteWholeInputMaxima=maxima,
               H3QuadraticCertificate=dict(normalizedPrice=str(c),totalBudget='55/12',trueWholeInputMaximum='4',dualRows=len(cert['dualRows'])),
               actualTranslatedPositionalWitnesses=translated)
    (ROOT/'scratch-root-quadratic-low-mask-obstruction-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=445,counts=dict(counts),trueFiniteWholeInputMaxima=maxima,
                          H3QuadraticCertificate=audit['H3QuadraticCertificate']),ensure_ascii=False))


if __name__=='__main__':main()
