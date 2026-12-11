"""Independent literal FULL insertion histories and actual prefix residuals.

Writes452 audit only. Symbolic finite polynomial sums supplement literal
mean matrices. No finite sample promoted to a uniform full-word theorem.
"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import permutations
from math import factorial,isqrt
from pathlib import Path
import json
import sympy as sp
from scratch_root_random_prefix_ascending_tail import (
    random_prefix_ascending_tail_mean,random_prefix_residual_distribution,
    cyclic_ascending_energy,cyclic_edge_rank_mean,cyclic_odd_central_rank_energy)

ROOT=Path(__file__).resolve().parent
counts=Counter()

def source(H):return tuple(range(2*H-1,0,-2))+tuple(range(2*H-2,-1,-2))

def standard(values,gaps,*,matrix=False):
    a=list(values);W=C=0;D=defaultdict(int)
    for g in gaps:
        for i in range(g,len(a)):
            value=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=value:break
                if matrix:
                    assert j==i # actual macro chain at most2
                    D[a[j-g],j-g,j]+=1;D[value,j-g,j]-=1
                a[j]=a[j-g];j-=g;W+=1
            a[j]=value
    if matrix:assert sum(v*v for v in D.values())==2*W
    return tuple(a),W,C,dict(D)

def active_colors(values,H):
    return {j-i for i in range(H) for j in range(i,H) if values[i]>values[H+j]}

def symbolic_energy_sums():
    m,b=sp.symbols('m b',integer=True,positive=True)
    def even(a,t):return 2*a*t*t+2*t*a*(a-1)+sp.Rational(1,3)*a*(a-1)*(2*a-1)
    def odd(a,t):return (2*a+1)*t*t+2*t*a*a+sp.Rational(1,3)*a*(2*a*a+1)
    c0even=m*(m+1)*(2*m+1)/3
    c0odd=(m+1)*(2*m*m+4*m+3)/3
    Teven=c0even+sp.summation(even(m-b,b)+2*(m-b),(b,1,m-1))+sp.summation(odd(m-b-1,b+1)+2*(m-b)-1,(b,0,m-1))
    Todd=c0odd+sp.summation(odd(m-b,b)+2*(m-b)+1,(b,1,m))+sp.summation(even(m-b,b+1)+2*(m-b),(b,0,m-1))
    targeteven=m*(3*m**3-m*m+12*m-2)/3
    targetodd=(3*m**4+5*m**3+15*m*m+10*m+3)/3
    assert sp.expand(Teven-targeteven)==0 and sp.expand(Todd-targetodd)==0
    counts['symbolicAllSizeParityPolynomialIdentities']+=2
    return str(sp.factor(Teven)),str(sp.factor(Todd))

def main():
    reports=[]
    # Every possible ordered uniform prefix at each k. Residual width
    # extracted from literal current inverse colors, NOT K(d) formulas.
    for H in range(1,9):
        x=source(H)
        for k in range(H+1):
            distribution=Counter();prefixfee=tailfee=0;number=0
            for prefix in permutations(range(H),k):
                number+=1
                current,pw,pc,_=standard(x,tuple(H+c for c in prefix))
                remaining=tuple(c for c in range(H) if c not in prefix)
                end,tw,tc,_=standard(current,tuple(H+c for c in remaining))
                R=len(active_colors(current,H));distribution[R]+=1
                assert tw==R*(R+1)//2
                assert not active_colors(end,H) and pc+tc==H*(H+1)//2
                prefixfee+=pw;tailfee+=tw
                counts['literalCompleteInsertionPrefixTailHistories']+=1
            assert number==factorial(H)//factorial(H-k)
            closed=random_prefix_ascending_tail_mean(H,k)
            assert F(prefixfee,number)==closed['actualExpectedPrefixMoves']
            assert F(tailfee,number)==closed['actualExpectedAscendingTailMoves']
            assert F(prefixfee+tailfee,number)==closed['actualExpectedTotalMoves']
            law=random_prefix_residual_distribution(H,k)
            assert {r:F(n,number) for r,n in distribution.items()}==dict(law['probabilities'])
            counts['allOrderedPrefixesExactFeeAndResidualDistributionChecks']+=1
    # Separate finite Markov chain: at t exposures, EACH j<K gets
    # mass1/(H-t), not a uniform effective jump at every full exposure.
    for H in range(1,33):
        masses={H:F(1)}
        for k in range(H+1):
            law=random_prefix_residual_distribution(H,k)
            assert masses==dict(law['probabilities'])
            mean=sum((r*p for r,p in masses.items()),F(0))
            factorialtwo=sum((r*(r-1)*p for r,p in masses.items()),F(0))
            closed=random_prefix_ascending_tail_mean(H,k)
            assert mean==closed['expectedResidualWidth'] and factorialtwo/2==closed['excessOverUniformFullWord']
            counts['independentFullExposureSizeChainDistributionsAndMoments']+=1
            if k==H:break
            nxt=defaultdict(F);den=H-k
            for r,p in masses.items():
                nxt[r]+=p*F(den-r,den)
                for j in range(r):nxt[j]+=p/F(den)
            masses={r:p for r,p in nxt.items() if p}
    # Whole matrices of literal cyclic FULLwords, plus independent
    # k1-prefix+ASC matrices; all colors really run, including inert.
    for H in range(1,42):
        x=source(H);sums=defaultdict(int);W=0
        for d in range(H):
            offsets=tuple(range(d,H))+tuple(range(d))
            out,w,c,D=standard(x,tuple(H+r for r in offsets),matrix=True)
            offsets2=(d,)+tuple(r for r in range(H) if r!=d)
            out2,w2,c2,D2=standard(x,tuple(H+r for r in offsets2),matrix=True)
            assert out==out2 and w==w2 and D==D2 and c==c2==H*(H+1)//2
            for key,value in D.items():sums[key]+=value
            W+=w
            counts['literalCyclicAndUniformFirstAscendingTailNumericMatrixPairs']+=1
        means={key:F(v,H) for key,v in sums.items() if v};S=sum((v*v for v in means.values()),F(0))
        cert=cyclic_ascending_energy(H)
        assert F(W,H)==cert['actualExpectedMoves'] and S==cert['rootMeanSquaredTrace']
        assert 2*F(W,H)-S==cert['jointSharedWordInnovationEnergy']
        predicted={}
        for c in range(H):
            for i in range(H-c):
                for rank,value in cyclic_edge_rank_mean(H,i,c):predicted[rank,i,H+i+c]=value
                counts['independentPhysicalEdgeActualEndpointMeanChecks']+=1
        assert predicted==means
        if H%2:
            m=H//2;expected={}
            for r in range(m+1):expected[m-r,H+m+r]=F(m+1 if r==0 else m,H)
            for r in range(m):expected[m-r-1,H+m+r]=F(-m,H)
            for d in range(1,m+1):expected[m,H+m+d]=F(1,H)
            central={(i,j):value for (rank,i,j),value in means.items() if rank==H}
            assert central==expected
            centralS=sum((v*v for v in central.values()),F(0))
            centralcert=cyclic_odd_central_rank_energy(H)
            assert centralS==centralcert['meanSquaredNorm']
            assert sum(abs(v) for v in central.values())==centralcert['expectedGrossRankTraffic']
            counts['allCentralRankActualPathAndMeanMultiplicityChecks']+=1
        counts['cyclicJointStaticAndInnovationTraceClosedFormulaChecks']+=1
        if H in (3,5,11,21,41):
            reports.append(dict(H=H,cyclicMoves=str(F(W,H)),cyclicStatic=str(S),cyclicInnovation=str(2*F(W,H)-S),centralStatic=str(cyclic_odd_central_rank_energy(H)['meanSquaredNorm'])))
    polynomials=symbolic_energy_sums()
    # Larger exact rational parameter calibrations, not ALL-input evidence.
    for H in (100,10000,1000000,10**12):
        for k in (0,1,isqrt(H),min(H,2*isqrt(H)),H//2,H-1,H):
            cert=random_prefix_ascending_tail_mean(H,k)
            assert cert['actualExpectedTotalMoves']>=H
            if k>=isqrt(H) and k>=1:assert cert['actualExpectedTotalMoves']<=3*H
            counts['largeExactPrefixThresholdFormulaDiagnostics']+=1
        counts['largeExactCyclicQuadraticFormulaDiagnostics']+=1
        c=cyclic_ascending_energy(H)
        assert c['rootMeanSquaredTrace']>F(H*H,9)
    unknown=random_prefix_residual_distribution(20,2,max_terms=3)
    assert unknown['status']=='UNKNOWN' and 'probabilities' not in unknown
    counts['unknownWithoutDistribution']+=1
    for args in ((0,0),(3,4),(3,-1)):
        try:random_prefix_ascending_tail_mean(*args)
        except ValueError:counts['invalidModelRejections']+=1
        else:raise AssertionError('Invalid sizes accepted')
    result=dict(section=452,counts=dict(counts),cyclicExamples=reports,
                exactParitySumPolynomials=polynomials,
                scope='ALL-H/k explicit D_H word-law formulas; sharp sqrt(H) random-prefix threshold for ASCENDING tail ONLY; no full-uniform-word static counter, no ALL-schedules lower, no uniform-INPUT result; not Lean-verified')
    (ROOT/'scratch-root-random-prefix-ascending-tail-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
