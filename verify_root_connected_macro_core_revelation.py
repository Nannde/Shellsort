"""Independent full-support ordinary insertion and exposed-core audit.

No frozen drivers/optimizers. Complete core edge enumeration at m<=3,
full numeric words/threshold histories, initial graph cuts and exact
first-active color algebra. Writes only440 audit.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations,permutations
from math import factorial
from pathlib import Path
from random import Random
import json

from scratch_root_connected_macro_core_source import connected_macro_core_source

ROOT=Path(__file__).resolve().parent


def core_route(m,word):
    a=[1]+[2]*(m-1)+[0]*m;alpha=beta=0;route=[]
    for color in word:
        j=(color-1)//m+1;i=m*j-color
        assert 0<=i<m and 1<=j<=m
        z=m+j-1
        if a[i]>a[z]:
            if a[i]==1:alpha+=1;route.append('A')
            if a[z]==1:beta+=1;route.append('B')
            a[i],a[z]=a[z],a[i]
    return alpha,beta,''.join(route)


def one_color(code,H,d):
    a=list(code);alpha=beta=success=0
    for i in range(H-d):
        j=H+i+d
        if a[i]>a[j]:
            alpha+=a[i]==1;beta+=a[j]==1
            a[i],a[j]=a[j],a[i];success+=1
    return tuple(a),alpha,beta,success


def numeric_word(x,H,word,marker):
    a=list(x);alpha=beta=W=C=0;route=[]
    for d in word:
        g=H+d
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                high=a[j-g]
                if high==marker:alpha+=1;route.append('A')
                if key==marker:beta+=1;route.append('B')
                a[j]=high;j-=g;W+=1
            a[j]=key
    return tuple(a),alpha,beta,W,C,''.join(route)


def connected_after_deletion(P,Q,edges,deleted):
    verts=set(range(P+Q))-set(deleted)
    if not verts:return True
    adj=[[] for _ in range(P+Q)]
    for u,v in edges:
        if u in verts and v in verts:adj[u].append(v);adj[v].append(u)
    root=next(iter(verts));seen={root};todo=[root]
    while todo:
        u=todo.pop()
        for v in adj[u]:
            if v not in seen:seen.add(v);todo.append(v)
    return seen==verts


def main():
    counts=Counter();rng=Random(440);examples=[]
    for m in range(1,4):
        total=0;hist=Counter()
        for w in permutations(range(1,m*m+1)):
            alpha,beta,route=core_route(m,w)
            assert alpha-beta==1
            total+=alpha;hist[alpha]+=1
            counts['completeIndependentCoreRandomEdgeWords']+=1
        expected=(1+sum((Fraction(1,k) for k in range(1,m+1)),Fraction(0)))/2
        assert Fraction(total,factorial(m*m))==expected
        counts['independentExactCoreMarkerMeans']+=1
    for m,J in [(2,10),(2,16),(3,20),(3,81),(4,34),(4,256),
                (5,625),(6,1296),(7,2401),(8,4096)]:
        s=connected_macro_core_source(m,J);assert s['status']=='exact'
        H=s['H'];P=s['activeSourceCount'];Q=s['activeSinkCount']
        assert sorted(s['input'])==list(range(2*H))
        assert s['markerRank']==m*m+2*m
        assert tuple(0 if v<s['markerRank'] else 1 if v==s['markerRank'] else 2 for v in s['input'])==s['code']
        left=s['sources'];right=s['sinks'];edges=[];colors=Counter()
        for u,i in enumerate(left):
            for v,j in enumerate(right):
                if i<=j:edges.append((u,P+v));colors[j-i]+=1
        assert sorted(colors)==s['activeColors']
        assert len(colors)==J-m*m+3*m-2
        assert sum(colors.values())==m*m+m*P
        deg=Counter()
        for u,v in edges:deg[u]+=1;deg[v]+=1
        assert min(deg.values())==m and len(deg)==P+Q
        assert connected_after_deletion(P,Q,edges,())
        assert not connected_after_deletion(P,Q,edges,range(P+m,P+2*m))
        counts['exactHighlyConnectedGraphAndColorGeometries']+=1
        # Complete all cuts of size<m for the minimum-size examples.
        if J==2*m*m+2 and m<=4:
            for k in range(m):
                for removed in combinations(range(P+Q),k):
                    assert connected_after_deletion(P,Q,edges,removed)
                    counts['completeVertexConnectivityCutChecks']+=1
        # Explicit matching saturating ALL 2m sinks, not just existence
        # inferred from component size or degree.
        match=[(i,m*(i+1)) for i in range(m)]
        match += [(m*m+1+k,J+k) for k in range(m)]
        assert len({a for a,b in match})==len({b for a,b in match})==2*m
        assert all(a<=b and a in left and b in right for a,b in match)
        counts['allSinkSaturatingMatchingWitnesses']+=1
        good=s['goodFirstActiveColors'];corecolors=set(range(1,m*m+1))
        chosen=good if m<=4 else rng.sample(good,min(16,len(good)))
        for d in chosen:
            after,alpha,beta,W=one_color(s['code'],H,d)
            assert alpha==beta==0 and W==m and after[0]==1
            assert all(after[H+j]==2 for j in range(J,J+m))
            assert all(after[i]==s['code'][i] for i in range(m))
            assert all(after[H+j]==0 for j in range(m,m*m+1,m))
            # Every future active ternary edge is core-core and its
            # colors are EXACTLY the original complete-edge alphabet.
            active=[]
            for i in range(H):
                if after[i]==0:continue
                for j in range(i,H):
                    if after[i]>after[H+j]:active.append((i,j))
            assert active==[(i,m*k) for i in range(m) for k in range(1,m+1)]
            counts['literalGoodBatchRevealsCompleteUntouchedCore']+=1
            if m<=3:
                result=numeric_word(s['input'],H,(d,),s['markerRank'])
                proj=tuple(0 if v<s['markerRank'] else 1 if v==s['markerRank'] else 2 for v in result[0])
                assert proj==after and result[1]==result[2]==0
                counts['ordinaryNumericGoodBatchThresholdChecks']+=1
        # Full actual words with genuinely inactive earlier colors and
        # arbitrary interleaving of all other colors after the first good.
        if m<=4:
            for _ in range(40):
                d=rng.choice(good)
                inactive=list(set(range(H))-set(s['activeColors']));rng.shuffle(inactive)
                prefix=inactive[:rng.randrange(len(inactive)+1)]
                tail=list(set(range(H))-set(prefix)-{d});rng.shuffle(tail)
                word=prefix+[d]+tail
                assert sorted(word)==list(range(H))
                expected=core_route(m,[c for c in tail if c in corecolors])
                result=numeric_word(s['input'],H,word,s['markerRank'])
                assert result[1]==expected[0] and result[2]==expected[1] and result[5]==expected[2]
                assert result[4]==H*(H+1)//2
                counts['fullSupportSameWordNumericConditionalCoreRoutes']+=1
        # For m2 exhaust all core orders for each good first color,
        # with every other actual color still executed.
        if m==2:
            alpha_sum=0;n=0
            for d in good:
                for core in permutations(range(1,m*m+1)):
                    rest=sorted(set(range(H))-{d}-set(core))
                    result=numeric_word(s['input'],H,(d,)+core+tuple(rest),s['markerRank'])
                    expected=core_route(m,core)
                    assert (result[1],result[2],result[5])==expected
                    alpha_sum+=result[1];n+=1
                    counts['completeConditionalCoreOrderNumericRepresentatives']+=1
            assert Fraction(alpha_sum,n)==s['conditionalMarkerMean']
        examples.append(dict(m=m,J=J,H=H,P=P,Q=Q,connectivity=m,
                             goodColorCount=len(good),activeColorCount=len(colors),
                             goodProbability=str(s['goodProbability']),
                             conditionalMean=str(s['conditionalMarkerMean']),
                             unconditionalLower=str(s['markerMeanLower'])))
    harmonic=Fraction(1)
    for m in range(2,1001):
        harmonic+=Fraction(1,m);J=m**4
        p=Fraction(J-2*m*m-1,J-m*m+3*m-2)
        assert p>=1-Fraction(3,m*m)
        P=J-m*m+m;Q=2*m
        assert P>Q and P-Q==J-m*m-m
        comp_upper=(Fraction(Q,P-Q)+Fraction(Q+1,P))/2
        assert comp_upper<=Fraction(8,m**3)
        lower=p*(1+harmonic)/2
        if m>=3:assert p>=Fraction(1,2) and lower>=harmonic/4
        counts['allParameterProbabilityImbalanceAndCreditBounds']+=1
    limited=connected_macro_core_source(20,20**4,max_positions=100)
    assert limited['status']=='UNKNOWN' and 'input' not in limited
    counts['honestExplicitConstructionLimits']+=1
    audit=dict(section=440,leanVerified=False,
               randomness='One fixed ordinary INPUT, uniform WORD over ALL H macro colors',
               scope='Initial connected-pool imbalance/connectivity does not bound a rank by constant; whole-input linear mean still open',
               reusedTheorems=['392 first GLOBAL active-color law','393 complete random-edge marked mean'],
               counts=dict(counts),examples=examples)
    (ROOT/'scratch-root-connected-macro-core-revelation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=440,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
