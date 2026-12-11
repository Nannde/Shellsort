"""Independent arbitrary-support numeric orbit, conditional tails and grid repair.

Imports only NEW threshold oracle under test. Direct numerical insertion
and independent suffix enumeration are references. No frozen verifiers.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations,combinations
from collections import Counter
from random import Random
import tempfile
import subprocess
import json
from scratch_root_support_threshold_oracle import expected_threshold_cost,uniform_grid,lacunary_grid_support

ROOT=Path(__file__).resolve().parent


def h(k):return sum((F(1,j) for j in range(1,k+1)),F(0))


def color(x,n,a):
    y=list(x);fee=0;gap=n+a
    for i in range(gap,2*n):
        key=y[i];j=i
        while j>=gap and y[j-gap]>key:y[j]=y[j-gap];j-=gap;fee+=1
        y[j]=key
    return tuple(y),fee


def source(n):return tuple(list(range(2*n-2,-1,-2))+list(range(2*n-1,0,-2)))


def numeric_law(n,S):
    moves=events=F(0);hist=Counter();words=0
    for word in permutations(S):
        x=source(n);s=0;W=count=0
        for a in word:
            y,w=color(x,n,a)
            if a>s:
                assert w==n-a;s=2*a-s-1;count+=1
            else:assert w==0
            x=y;W+=w
        moves+=W;events+=count;hist[count]+=1;words+=1
    return moves/words,events/words,hist,words


def main():
    with tempfile.TemporaryDirectory(prefix='shell414-') as td:
        exe=Path(td)/'arbitrary-support.exe'
        subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'scratch-root-support-threshold-numeric-reference.cpp'),'-o',str(exe)],
                       check=True,capture_output=True,text=True)
        proc=subprocess.run([str(exe)],check=True,capture_output=True,text=True)
    cpp=[json.loads(line) for line in proc.stdout.splitlines()]
    small=cpp[0];assert small['allSmallSupports']==255
    numericwords=lpstates=conditionals=0;arithmetic=0
    for width in range(1,6):
        for r in range(1,width+1):
            for S in combinations(range(1,width+1),r):
                n=2*width;W,T,dist,words=numeric_law(n,S);numericwords+=words
                report=expected_threshold_cost(n,S);assert report['status']=='exact'
                assert report['meanMoves']==W and report['meanEffectivePasses']==T;lpstates+=1
                # Full exposed first-prefix suffix law independently checks
                # the effective-tail average: removed colors below s inert.
                if len(S)<=4:
                    for a in S:
                        x,fee=color(source(n),n,a);s=2*a-1;total=count=0
                        remaining=[v for v in S if v!=a]
                        for suffix in permutations(remaining):
                            y=x;cost=0
                            for b in suffix:y,c=color(y,n,b);cost+=c
                            total+=cost;count+=1
                        tail=[b for b in S if b>s]
                        if tail:
                            values=[]
                            for b in tail:
                                y,c=color(x,n,b);cost=F(0);num=0
                                for rest in permutations([v for v in tail if v!=b]):
                                    z=y;w=0
                                    for d in rest:z,f=color(z,n,d);w+=f
                                    cost+=w;num+=1
                                values.append(c+cost/num)
                            assert F(total,count)==sum(values,F(0))/len(values)
                        else:assert total==0
                        conditionals+=1
    f=[]
    for k in range(100):f.append(1+sum((f[2*d-k-1] for d in range(k+1) if 2*d-k-1>=0),F(0))/(k+1))
    for q in [1,2,5,11]:
        for p in range(1,21):
            n=2*p*q;report=expected_threshold_cost(n,[q*j for j in range(1,p+1)])
            assert report['status']=='exact' and report['meanEffectivePasses']==f[p-1]<2
            assert report['meanMoves']<2*n;arithmetic+=1
    density=0;aggregate=[]
    for p in range(1,9):
        A=4**(p-1);G=set(uniform_grid(A,p));S=lacunary_grid_support(p)
        assert len(G)==p and len(S)<=2*p and max(S)==A
        worst=F(1)
        for s in range(A):
            tail=[a for a in S if a>s];terminal=[a for a in tail if 2*a-s-1>=A]
            ratio=F(len(terminal),len(tail));assert ratio>=F(3,16)
            worst=min(worst,ratio);density+=1
        report=expected_threshold_cost(16**p,S,max_states=200000)
        assert report['status']=='exact'
        assert report['meanEffectivePasses']<=F(16,3) and report['meanMoves']<=F(16*16**p,3)
        B=sum((F(16**p-a,j+1) for j,a in enumerate(S)),F(0))
        X=B-report['meanMoves'];assert X>=0
        aggregate.append(dict(p=p,A=A,support=list(S),worstTerminationFraction=str(worst),
                              exactPassMean=str(report['meanEffectivePasses']),exactMoveMean=str(report['meanMoves']),
                              exactSourceHarmonic=str(B),exactCompetitionLoss=str(X),memoStates=report['states']))
    for row in cpp[1:]:
        S=lacunary_grid_support(row['p']);report=expected_threshold_cost(row['n'],S)
        assert report['status']=='exact'
        assert report['meanMoves']==F(row['movesSum'],row['words'])
        assert report['meanEffectivePasses']==F(row['effectivePassSum'],row['words'])
    geometric=0
    for p in range(1,4):
        S=lacunary_grid_support(p);n=2*max(S);W,T,dist,num=numeric_law(n,S)
        for k in range(1,len(S)+2):
            assert F(sum(v for count,v in dist.items() if count>=k),num)<=F(13,16)**(k-1)
            geometric+=1
    unknown=expected_threshold_cost(32,[1,4,16],max_states=0)
    assert unknown['status']=='unknown' and 'meanMoves' not in unknown and 'meanEffectivePasses' not in unknown
    audit=dict(scope='Exact arbitrary support finite-child law, density sufficient bound and sparse grid repair on ONE input family',
               leanVerified=False,completeCppSmallSupportSets=small['allSmallSupports'],
               completeCppSmallSupportWordHistories=small['completeSupportWordHistories'],
               cppCompleteAugmentedSupportReports=cpp[1:],
               independentPythonWordHistories=numericwords,exactThresholdOracleCrosschecks=lpstates,
               completeConditionalSuffixTailLaws=conditionals,
               exactArithmeticScalingChecks=arithmetic,roundedGridThresholdDensityChecks=density,
               exactAugmentedThresholdReports=aggregate,
               completeSmallGeometricTailChecks=geometric,forcedLimitUnknownWithoutValue=True,
               allSizeGridUpper='E W<=16n/3, at most2p passes and comparisons<=2pn',
               boundary='ONE designed input, random WORD; arbitrary other inputs/sorting suffix/main worst-case/secondary INPUT total remain OPEN')
    (ROOT/'scratch-root-support-threshold-density-sparse-repair-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    compact={k:v for k,v in audit.items() if k!='exactAugmentedThresholdReports'}
    compact['augmentedPassMeans']=[dict(p=r['p'],mean=r['exactPassMean'],memoStates=r['memoStates']) for r in aggregate]
    print(json.dumps(compact,ensure_ascii=False))


if __name__=='__main__':main()
