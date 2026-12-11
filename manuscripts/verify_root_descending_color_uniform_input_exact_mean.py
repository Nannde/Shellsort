"""Independent numeric causal rectangles and true uniform-INPUT means.

No old sources/verifiers imported. References are direct rectangular
min/max and literal standard insertion with distinct ordinary keys.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from random import Random
from math import factorial
import json


def rectangle(x,a,b):
    y=list(x);last=False
    # Local coordinates left0..a-1 and right0..b-1. Descending(j-i)
    # gives the same wavefront restriction; negative colors permitted
    # only inside this ANALYTICAL rectangle, not as Shellsort gaps.
    for d in range(b-1,-a,-1):
        for i in range(a):
            j=i+d
            if 0<=j<b:
                success=y[i]>y[a+j]
                if i==a-1 and j==0:last=success
                if success:y[i],y[a+j]=y[a+j],y[i]
    return last,y


def macro(x,H):
    a=list(x);fees={};total=0
    for gap in range(2*H-1,H-1,-1):
        for i in range(gap,2*H):
            key=a[i];j=i
            while j>=gap and a[j-gap]>key:
                # These chains have length2; record the real location.
                fees[j-gap,j-H]=1
                a[j]=a[j-gap];j-=gap;total+=1
            a[j]=key
    return fees,total


def main():
    rectcases=rectprob=0
    for a in range(1,5):
        for b in range(1,5):
            if a+b>7:continue
            count=successes=0
            for x in permutations(range(a+b)):
                last,y=rectangle(x,a,b)
                predicted=x[a-1]>=a and x[a]<a
                assert last==predicted
                assert all(y[i]<y[a+j] for i in range(a) for j in range(b))
                count+=1;successes+=last;rectcases+=1
            assert F(successes,count)==F(a*b,(a+b)*(a+b-1));rectprob+=1
    inputwords=gateprobs=causal=0;reports=[]
    for H in range(1,5):
        counts={(i,j):0 for i in range(H) for j in range(i,H)}
        total=inputs=0
        for x in permutations(range(2*H)):
            fees,cost=macro(x,H);total+=cost;inputs+=1
            for i,j in counts:
                observed=(i,j) in fees
                counts[i,j]+=observed
                local=list(x[:i+1])+list(x[H+j:])
                last,_=rectangle(local,i+1,H-j)
                assert last==observed;causal+=1
            inputwords+=1
        assert inputs==factorial(2*H)
        assert F(total,inputs)==F(H*(H+5),12)
        for (i,j),count in counts.items():
            a=i+1;b=H-j
            assert F(count,inputs)==F(a*b,(a+b)*(a+b-1));gateprobs+=1
        reports.append(dict(H=H,uniformInputPermutations=inputs,movesSum=total,
                            exactInputMean=str(F(total,inputs))))
    rng=Random(400);largecausal=0
    for H in [5,8,15,30]:
        for _ in range(20):
            x=list(range(2*H));rng.shuffle(x)
            fees,_=macro(x,H)
            for i in range(H):
                for j in range(i,H):
                    local=list(x[:i+1])+list(x[H+j:])
                    last,_=rectangle(local,i+1,H-j)
                    assert last==((i,j) in fees);largecausal+=1
    algebra=0
    for H in range(1,501):
        v=sum((F(n+1,6) for n in range(2,H+2)),F(0))
        assert v==F(H*(H+5),12);algebra+=1
    for n in range(2,201):
        assert sum((F(a*(n-a),n*(n-1)) for a in range(1,n)),F(0))==F(n+1,6)
        algebra+=1
    audit=dict(scope='Fixed descending macro word; uniform INPUT expected successful shifts exactly H(H+5)/12',
               leanVerified=False,completeRectangularNumericPermutations=rectcases,
               exactRectangularSuccessProbabilities=rectprob,
               completeUniformInputPermutations=inputwords,
               completeGateProbabilityIdentities=gateprobs,
               completeInputCausalRectangleChecks=causal,
               largerNumericCausalRectangleChecks=largecausal,
               exactRationalSummationChecks=algebra,exactInputMeanReports=reports,
               allSizeGateProbability='ab/((a+b)(a+b-1))',
               consequence='Every word beginning with (2H-1,...,H) has uniform-INPUT expected moves Omega(H^2)',
               boundary='No arbitrary preprocessing distribution or other gap words covered; main and secondary existence goals OPEN')
    Path('scratch-root-descending-color-uniform-input-exact-mean-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
