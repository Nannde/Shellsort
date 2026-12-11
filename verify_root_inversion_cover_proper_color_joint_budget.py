"""Independent complete-color and sparse inversion-cover joint-budget audit.

No old source, optimizer or frozen verifier imports. All calculations use
direct numeric swaps, weighted-pair Phi and exact full color permutations.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json


def phi(x,P):
    return sum((F(1,max(p,j)) for p,a in enumerate(sorted(x[:P],reverse=True),1)
                for j,b in enumerate(sorted(x[P:]),1) if a>b),F(0))


def step(x,P,edges):
    y=list(x);fee=0;individual=F(0);old=phi(x,P)
    assert len({v for e in edges for v in e})==2*len(edges)
    for i,j in edges:
        if x[i]>x[j]:
            z=list(x);z[i],z[j]=z[j],z[i]
            individual+=old-phi(z,P)
            y[i],y[j]=y[j],y[i];fee+=1
    rebate=old-phi(y,P)-individual
    assert rebate>=0
    return tuple(y),fee,rebate


def covered(x,P,colors):
    E={e for c in colors for e in c}
    return all(x[i]<x[j] or (i,j) in E for i in range(P) for j in range(P,len(x)))


def check_state(x,P,colors,counters):
    assert covered(x,P,colors)
    v=phi(x,P);fe=F(0);de=F(0);re=F(0)
    for c in colors:
        y,fee,R=step(x,P,c)
        assert covered(y,P,colors)
        fe+=fee;de+=v-phi(y,P);re+=R
    assert fe-de+re==0
    counters['conditionalColorJointDrifts']+=1


def all_words(x,P,colors,counters):
    n=0;feeSum=F(0);rebateSum=F(0)
    for word in permutations(range(len(colors))):
        a=tuple(x);fee=0;rebate=F(0);remaining=list(range(len(colors)))
        for d in word:
            # The SAME prefix/state, with uniform unprocessed color.
            v=phi(a,P);drift=F(0)
            for c in remaining:
                z,f,r=step(a,P,colors[c])
                drift+=f+phi(z,P)+r-v
            assert drift==0
            counters['exposedPrefixMartingaleChecks']+=1
            a,cost,R=step(a,P,colors[d]);fee+=cost;rebate+=R
            remaining.remove(d)
        assert phi(a,P)==0
        feeSum+=fee;rebateSum+=rebate;n+=1
        counters['completeColorWordHistories']+=1
    assert (feeSum+rebateSum)/n==phi(x,P)
    assert feeSum/n<=phi(x,P)
    counters['completeExpectedRebateIdentities']+=1


def main():
    counters=dict(conditionalColorJointDrifts=0,exposedPrefixMartingaleChecks=0,
                  completeColorWordHistories=0,completeExpectedRebateIdentities=0)
    complete_inputs=sparse_inputs=0
    for P,Q in [(1,1),(1,3),(2,2),(2,3),(3,2),(3,3)]:
        edges=[(i,P+j) for i in range(P) for j in range(Q)]
        singleton=[[e] for e in edges]
        cyclic=[[(i,P+j) for i in range(P) for j in range(Q) if (i+j)%max(P,Q)==d]
                for d in range(max(P,Q))]
        for x in permutations(range(P+Q)):
            check_state(x,P,singleton,counters)
            check_state(x,P,cyclic,counters);complete_inputs+=1
            if P*Q<=4:all_words(x,P,singleton,counters)
            all_words(x,P,cyclic,counters)
    for H in [1,2,3,4]:
        colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
        for x in permutations(range(2*H)):
            if covered(x,H,colors):
                check_state(x,H,colors,counters)
                all_words(x,H,colors,counters);sparse_inputs+=1
    # Non-complete proper-colored graphs with input-dependent cover, chosen
    # before executing any word; enumerated all small graph subfamilies.
    graph_cases=0
    P=Q=2;E=[(i,P+j) for i in range(P) for j in range(Q)]
    for mask in range(1<<len(E)):
        colors=[[e] for k,e in enumerate(E) if mask>>k&1]
        for x in permutations(range(4)):
            if covered(x,P,colors):
                check_state(x,P,colors,counters)
                all_words(x,P,colors,counters);graph_cases+=1
    rng=Random(402);large=0
    for H in [5,8,15]:
        colors=[[(i,H+j) for i in range(H) for j in range(H) if (i+j)%H==d]
                for d in range(H)]
        for _ in range(10):
            x=list(range(2*H));rng.shuffle(x)
            check_state(x,H,colors,counters);large+=1
    for H in range(1,51):
        x=list(range(2*H-1,0,-2))+list(range(2*H-2,-1,-2))
        colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
        assert covered(x,H,colors)
    audit=dict(scope='All-size joint linear budget for every inversion-covering properly colored fixed-role graph',
               leanVerified=False,completeGraphNumericInputs=complete_inputs,
               sparseMacroInversionCoveredInputs=sparse_inputs,
               independentlyEnumeratedSparseGraphInputCases=graph_cases,
               largerCompleteColorStates=large,descendingParityCoverParameters=50,
               **counters,
               exactIdentity='E_COLOR W + E accumulated actual batch rebates = Phi(initial)',
               uniformUpper='E_COLOR W <= Phi(initial) < |L|+|R|',
               missingCase='Arbitrary macro inputs can have missing initial inverse edges; their signed geometry debt remains OPEN')
    Path('scratch-root-inversion-cover-proper-color-joint-budget-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
