"""Finite shared-state optimizer audit, with independent scope boundaries.

Complete global crosscheck H<=4; H5..10 reported finite maxima come from
the algorithm under test. Independent full-word replay at all witnesses
proves attaining LOWER values only, not a second global upper at H5..10.
"""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,comb
from random import Random
from itertools import permutations
import tempfile
import subprocess
import json

ROOT=Path(__file__).resolve().parent


def call(exe,args):
    p=subprocess.run([str(exe),*map(str,args)],check=True,capture_output=True,text=True)
    return json.loads(p.stdout)


def direct_rank_credit(H,mask,pos):
    initial=[0 if mask>>i&1 else 1 if i==pos else 2 for i in range(2*H)]
    total=0;words=0
    for word in permutations(range(H)):
        x=list(initial)
        for d in word:
            for i in range(H-d):
                j=H+i+d
                if x[i]>x[j]:
                    total+=x[i]==1 and x[j]==0
                    x[i],x[j]=x[j],x[i]
        words+=1
    return F(total,words),words


def sorted_envelope(H):
    k=H//2;c=F(comb(2*k,k),4**k)
    return (4*k+1)*(1-c) if H%2==0 else 4*k+3-(4*k+2)*c


def main():
    expected=[None,F(1),F(5,2),F(4),F(45,8),F(29,4),F(143,16),
              F(4463,420),F(1581,128),F(1703903,120960),F(960803,60480)]
    rng=Random(401);rows=[];all_small_inputs=all_small_histories=0
    marginalcases=marginalwords=pathcases=pathwords=witnesswords=0
    with tempfile.TemporaryDirectory(prefix='shell401-') as td:
        opt=Path(td)/'shared-optimizer.exe';ref=Path(td)/'numeric-reference.exe'
        for name,exe in [('scratch-root-shared-state-macro-rank-optimizer.cpp',opt),
                         ('scratch-root-shared-state-macro-numeric-reference.cpp',ref)]:
            subprocess.run(['g++','-O3','-std=c++17',str(ROOT/name),'-o',str(exe)],
                           check=True,capture_output=True,text=True)
        for H in range(1,11):
            row=call(opt,[H,40]);assert row['status']=='exact'
            assert F(row['scaledJointMaximum'],row['factorialScale'])==expected[H]
            assert row['factorialScale']==factorial(H)
            assert row['sharedMarginalStates']==2*H*2**(2*H-1)
            x=row['worstExpectedInput'];path=row['rankPath']
            assert sorted(x)==list(range(2*H)) and [x[p] for p in path]==list(range(2*H))
            replay=call(ref,[H,*x])
            assert replay['movesSum']==row['scaledJointMaximum']
            witnesswords+=replay['allWordCount']
            if H<=4:
                independent=call(ref,[H])
                assert independent['maxSum']==row['scaledJointMaximum']
                all_small_inputs+=independent['allInputCount']
                all_small_histories+=independent['allInputCount']*independent['wordsPerInput']
            row['reportedExactMean']=str(expected[H])
            row['sortedHalfEnvelopeFrom198']=str(sorted_envelope(H))
            row['attainedExcessOverSortedHalfEnvelope']=str(expected[H]-sorted_envelope(H))
            row['independentUpperScope']='Complete independent global crosscheck' if H<=4 else 'No second independent global upper; all-word witness lower replay only'
            rows.append(row)
        # Small complete marginal entry sets; chosen H4..6 ordinary states.
        for H in range(1,7):
            entries=[(mask,pos) for pos in range(2*H) for mask in range(1<<(2*H)) if not(mask>>pos&1)] if H<=2 else []
            if H>=3:
                for _ in range(12):
                    pos=rng.randrange(2*H);mask=rng.randrange(1<<(2*H))&~(1<<pos)
                    entries.append((mask,pos))
            for mask,pos in entries:
                r=call(opt,[H,'--fee',mask,pos])
                value,num=direct_rank_credit(H,mask,pos)
                assert F(r['scaledFee'],r['factorialScale'])==value
                marginalcases+=1;marginalwords+=num
        # SAME original input threshold path fees telescope to real cost.
        for H in range(1,6):
            for _ in range(8):
                x=list(range(2*H));rng.shuffle(x);scaled=0;mask=0
                for a in range(2*H):
                    pos=x.index(a);r=call(opt,[H,'--fee',mask,pos])
                    scaled+=r['scaledFee'];mask|=1<<pos
                replay=call(ref,[H,*x]);assert scaled==replay['movesSum']
                pathcases+=1;pathwords+=replay['allWordCount']
        unknown=call(opt,[8,1e-9])
        assert unknown['status']=='unknown'
        assert not any(k in unknown for k in ['scaledJointMaximum','meanNumerator','meanDenominator','worstExpectedInput'])
    report=dict(scope='Finite shared-current-state rank-path optimizer through H10; no all-H macro upper',
                rows=rows)
    (ROOT/'scratch-root-shared-state-macro-rank-optimizer-lab.json').write_text(
        json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    audit=dict(scope=report['scope'],leanVerified=False,exactOptimizerReports=len(rows),
               independentGlobalUpperInputPermutations=all_small_inputs,
               independentGlobalUpperInputWordHistories=all_small_histories,
               independentAttainingWitnessWordHistories=witnesswords,
               independentTernaryMarginalCases=marginalcases,
               independentTernaryMarginalWordHistories=marginalwords,
               independentSameInputRankPaths=pathcases,
               independentSameInputRankWordHistories=pathwords,
               forcedLimitUnknownWithoutValue=True,
               largerGlobalUpperBoundary='H5..10 algorithm reports, no second independent global upper; independent full-word witnesses are lower evidence',
               unresolved='All-size compatible linear macroband mean, deterministic word transfer and main/secondary final goals')
    (ROOT/'scratch-root-shared-state-macro-rank-optimizer-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
