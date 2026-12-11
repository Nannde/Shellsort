"""Independent ordinary insertion/core/record and exact competition checks.

No frozen source/verifier imported. C++ numeric insertion is separate
from Python degree/affine references. Full words distinguished from samples.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from math import factorial
import tempfile
import subprocess
import json

ROOT=Path(__file__).resolve().parent


def h(k):return sum((F(1,j) for j in range(1,k+1)),F(0))


def trace(n,offsets,word,counters,competition=False):
    x=list(range(2*n-2,-1,-2))+list(range(2*n-1,0,-2))
    ell=2*n-2;r=2*n-1;A=max(offsets);p=len(offsets);maximum=0;records=0;W=0;X=F(0);recordcost=0
    for t,a in enumerate(word,1):
        s=(r-ell-1)//2;active=a>s
        assert active==(a>maximum)
        if active:ell,r=r-2*a,ell+2*a;records+=1;maximum=a;recordcost+=n-a
        assert maximum<=(r-ell-1)//2<=2*maximum-1
        if competition:
            neighbors={i:sorted(x[n+i+off] for off in offsets if i+off<n and x[i]>x[n+i+off]) for i in range(n)}
            baseline={i:len(v) for i,v in neighbors.items()}
            for i in range(n-a):
                if x[i]>x[n+i+a]:baseline[i]=neighbors[i].index(x[n+i+a])
        # Literal complete standard insertion, independent of affine fee.
        gap=n+a;y=list(x);fee=0
        for i in range(gap,2*n):
            key=y[i];j=i
            while j>=gap and y[j-gap]>key:
                y[j]=y[j-gap];j-=gap;fee+=1
            y[j]=key
        assert abs(fee-n*int(active))<=(2*p+1)*A
        if n>=2*A:
            assert fee==(n-a if active else 0)
            for i in range(n):
                u=y[i]-(2*n-2-2*i);v=y[n+i]-(2*n-1-2*i)
                assert 1-2*maximum<=u<=0 and 0<=v<=2*maximum-1
            counters['exactGlobalRecordColorChecks']+=1
        for i in range(t*A,n-t*A):
            assert y[i]==-2*i+ell and y[n+i]==-2*i+r
            counters['affineCoreSlotChecks']+=2
        if competition:
            for i in range(n):
                degree=sum(y[i]>y[n+i+off] for off in offsets if i+off<n)
                assert degree<=baseline[i]
                X+=h(baseline[i])-h(degree)
                counters['actualSourceDepletionChecks']+=1
        x=y;W+=fee;counters['ordinaryPrefixChecks']+=1
    assert abs(W-n*records)<=p*(2*p+1)*A
    if n>=2*A:assert W==recordcost
    counters['wordwiseRecordCostChecks']+=1
    return W,records,X


def main():
    with tempfile.TemporaryDirectory(prefix='shell412-') as td:
        exe=Path(td)/'lacunary-reference.exe'
        subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'scratch-root-lacunary-color-numeric-reference.cpp'),'-o',str(exe)],
                       check=True,capture_output=True,text=True)
        proc=subprocess.run([str(exe)],check=True,capture_output=True,text=True)
    reports=[json.loads(s) for s in proc.stdout.splitlines()]
    for row in reports:
        p,n,words=row['p'],row['n'],row['words']
        assert n==16**p and words==factorial(p)
        assert F(row['recordsSum'],words)==h(p)
        assert F(row['movesSum'],words)==sum((F(n-4**j,p-j) for j in range(p)),F(0))
        assert abs(F(row['movesSum'],words)-n*h(p))<=row['provedWordwiseError']
        assert row['comparisonSum']==words*(p*n-(4**p-1)//3)
    counters=dict(affineCoreSlotChecks=0,actualSourceDepletionChecks=0,
                  ordinaryPrefixChecks=0,wordwiseRecordCostChecks=0,exactGlobalRecordColorChecks=0)
    full=competitionlaws=0;smallreports=[]
    for p in range(1,5):
        offsets=[4**j for j in range(p)]
        for n in sorted({max(offsets)+2,2*max(offsets),8*max(offsets)+p,64 if p<=3 else 256}):
            if n<=max(offsets):continue
            W=R=X=F(0);num=0
            for word in permutations(offsets):
                w,r,x=trace(n,offsets,word,counters,competition=True)
                W+=w;R+=r;X+=x;num+=1;full+=1
            B=sum((h(sum(i+a<n for a in offsets)) for i in range(n)),F(0))
            assert W/num==B-X/num
            assert 0<=X/num<=p*(2*p+1)*max(offsets)
            assert R/num==h(p)
            assert (n-max(offsets))*h(p)<=B<=n*h(p)
            if n>=2*max(offsets):
                exact=sum((F(n-a,p-j) for j,a in enumerate(offsets)),F(0))
                exactB=sum((F(n-a,j+1) for j,a in enumerate(offsets)),F(0))
                exactX=sum((a*(F(1,p-j)-F(1,j+1)) for j,a in enumerate(offsets)),F(0))
                assert W/num==exact and B==exactB and X/num==exactX
                assert exactX<F(4*max(offsets),3)
            competitionlaws+=1
            smallreports.append(dict(p=p,n=n,wordMean=str(W/num),initialHarmonic=str(B),actualCompetitionLoss=str(X/num)))
    rng=Random(412);samples=0
    for p in [5,6,7]:
        offsets=[4**j for j in range(p)];n=8*max(offsets)+10
        for _ in range(8):
            word=offsets.copy();rng.shuffle(word);trace(n,offsets,word,counters);samples+=1
    scalars=0
    for p in range(1,9):
        offsets=[4**j for j in range(p)];words=permutations(offsets) if p<=7 else [rng.sample(offsets,p) for _ in range(200)]
        total=count=0
        for word in words:
            s=0;maximum=0;r=0
            for a in word:
                assert (a>s)==(a>maximum)
                if a>s:s=2*a-s-1;maximum=a;r+=1
                assert maximum<=s<=2*maximum-1
                scalars+=1
            total+=r;count+=1
        if p<=7:assert F(total,count)==h(p)
    scaling=0
    for p in range(1,101):
        n=16**p;A=4**(p-1);error=p*(2*p+1)*A
        assert F(error,n)==F(p*(2*p+1),4**(p+1))
        assert p*n-(4**p-1)//3>0;scaling+=1
    for n in range(2,1001):
        p=1
        while 2*4**p<=n:p+=1
        A=4**(p-1)
        assert 2*A<=n<8*A
        assert sum((F(4**j,p-j) for j in range(p)),F(0))<=F(2*n,3)
    audit=dict(scope='Actual sparse lacunary macro WORD law synchronizes harmonic records; unrestricted linear graph budget FALSE',
               leanVerified=False,independentCppCompleteWordHistories=sum(r['words'] for r in reports),
               cppExactReports=reports,independentPythonCompleteWordHistories=full,
               exactCompetitionTelescopes=competitionlaws,smallCompetitionReports=smallreports,
               largerSampledNumericHistories=samples,scalarRecordTransitions=scalars,
               exactParameterScalingChecks=scaling,**counters,
               allEvenLengthConstructorChecks=999,
               exactFiniteMean='sum_j (n-4^j)/(p-j), valid n>=2*4^(p-1)',
               exactCompetitionLoss='sum_j 4^j*(1/(p-j)-1/(j+1)) <4A/3',
               allSizeCost='E_WORD W=n h_p+o(n)=Theta(N log log N), N=2*16^p',
               actualCompetitionLoss='0<=E X<=p(2p+1)4^(p-1)=o(N)',
               comparisons='pn-(4^p-1)/3=Theta(N log N) per word',
               boundary='Sparse support only; full-support macro linear mean, deterministic optimum and uniform-INPUT average TOTAL remain OPEN')
    (ROOT/'scratch-root-lacunary-color-synchronized-record-cost-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    compact={k:v for k,v in audit.items() if k!='smallCompetitionReports'}
    print(json.dumps(compact,ensure_ascii=False))


if __name__=='__main__':main()
