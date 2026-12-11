"""Independent whole-array q-sorted execution, real inert grids and density.

No frozen source/verifier imported. Source competition reference directly
counts current eligible neighbors including ALL selected grid edges.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from random import Random
import subprocess
import tempfile
import json

ROOT=Path(__file__).resolve().parent


def h(k):return sum((F(1,j) for j in range(1,k+1)),F(0))


def source(p,q):
    t=2*p;n=t*q
    return tuple(2*t*(q-1-i%q)+i//q for i in range(2*n))


def Sset(p,q):return tuple(sorted([4**j for j in range(p)]+[j*q for j in range(1,p+1)]))


def run(p,q,word,competition,counters):
    t=2*p;n=t*q;S=Sset(p,q);x=source(p,q)
    assert sorted(x)==list(range(2*n))
    base=tuple(list(range(2*q-2,-1,-2))+list(range(2*q-1,0,-2)))
    W=C=0;X=F(0);threshold=0
    for off in word:
        if competition:
            lower={i:sorted(x[n+i+a] for a in S if i+a<n and x[i]>x[n+i+a]) for i in range(n)}
            baseline={i:len(v) for i,v in lower.items()}
            for i in range(n-off):
                if x[i]>x[n+i+off]:baseline[i]=lower[i].index(x[n+i+off])
        y=list(x);fee=0;gap=n+off
        for i in range(gap,2*n):
            key=y[i];j=i
            while j>=gap:
                C+=1
                if y[j-gap]<key:break
                y[j]=y[j-gap];j-=gap;fee+=1
            y[j]=key
        if off>=q:
            assert fee==0;counters['realInertGridPassChecks']+=1
        else:
            active=off>threshold
            if active:threshold=2*off-threshold-1
            assert fee==(t*(q-off) if active else 0)
            z=list(base)
            for i in range(q-off):
                j=q+i+off
                if base[i]>base[j]:z[i],z[j]=base[j],base[i]
            base=tuple(z)
        for k in range(t):
            for r in range(q):
                assert y[k*q+r]==t*base[r]+k and y[n+k*q+r]==t*base[q+r]+k
                counters['sameWordRowSlotChecks']+=2
        assert all(y[i]<y[i+q] for i in range(2*n-q))
        counters['actualQSortedPrefixChecks']+=1
        if competition:
            for i in range(n):
                d=sum(y[i]>y[n+i+a] for a in S if i+a<n)
                assert d<=baseline[i]
                X+=h(baseline[i])-h(d);counters['actualSourceFeedbackChecks']+=1
        x=tuple(y);W+=fee
    assert C==2*p*n-q*p*(p+1)//2-(4**p-1)//3
    return W,X


def main():
    with tempfile.TemporaryDirectory(prefix='shell415-') as td:
        exe=Path(td)/'q-inert-reference.exe'
        subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'scratch-root-residue-inert-grid-numeric-reference.cpp'),'-o',str(exe)],
                       check=True,capture_output=True,text=True)
        proc=subprocess.run([str(exe)],check=True,capture_output=True,text=True)
    reports=[json.loads(s) for s in proc.stdout.splitlines()]
    for row in reports:
        p,q,t,N,num=row['p'],row['q'],row['t'],row['N'],row['completeWords']
        assert q==16**p and t==2*p and N==2*t*q and num==factorial(2*p)
        mean=t*sum((F(q-4**j,p-j) for j in range(p)),F(0))
        assert F(row['movesSum'],num)==mean
        assert row['comparisonSum']==num*(2*p*t*q-q*p*(p+1)//2-(4**p-1)//3)
    counters=dict(realInertGridPassChecks=0,sameWordRowSlotChecks=0,
                  actualQSortedPrefixChecks=0,actualSourceFeedbackChecks=0)
    fullwords=telescopes=0;small=[]
    for p in range(1,4):
        q=2*4**(p-1);S=Sset(p,q);W=X=F(0);num=0;t=2*p
        for word in permutations(S):
            w,x=run(p,q,word,True,counters);W+=w;X+=x;num+=1;fullwords+=1
        mean=t*sum((F(q-4**j,p-j) for j in range(p)),F(0))
        B=t*sum((F(q-4**j,j+1) for j in range(p)),F(0))
        exactX=t*sum((4**j*(F(1,p-j)-F(1,j+1)) for j in range(p)),F(0))
        assert W/num==mean and X/num==exactX==B-mean;telescopes+=1
        small.append(dict(p=p,q=q,completeWords=num,exactMean=str(mean),actualFeedback=str(exactX)))
    rng=Random(415);samples=0
    for p in [4,5]:
        q=2*4**(p-1);S=Sset(p,q)
        for _ in range(8):
            word=list(S);rng.shuffle(word);run(p,q,word,False,counters);samples+=1
    density=0
    for p in range(1,6):
        q=16**p;A=p*q;S=Sset(p,q)
        for s in range(A):
            tail=[a for a in S if a>s]
            terminal=sum(2*a-s-1>=A for a in tail)
            assert F(terminal,len(tail))>=F(1,4);density+=1
    scales=0
    for p in range(1,101):
        q=16**p;t=2*p;n=t*q;A=4**(p-1)
        assert A<q and 2*A<=q and max(Sset(p,q))==n//2
        assert F(t*4*A,3*n)==F(4*A,3*q)
        assert 2*p*n-q*p*(p+1)//2-(4**p-1)//3>0;scales+=1
    olderpasses=olderC=embeddedprefixes=0
    for p in range(1,4):
        q=2*4**(p-1);n=2*p*q;H=1
        while H<2*n:H*=2
        N=4*H;base=source(p,q);S=Sset(p,q);a=[None]*N
        a[:n]=base[:n];a[H:H+n]=base[n:]
        fillers=iter(range(2*n,N))
        for i in range(N):
            if a[i] is None:a[i]=next(fillers)
        assert sorted(a)==list(range(N))
        def globalpass(x,g):
            y=list(x);fee=cmp=0
            for i in range(g,len(x)):
                key=y[i];j=i
                while j>=g:
                    cmp+=1
                    if y[j-g]<key:break
                    y[j]=y[j-g];j-=g;fee+=1
                y[j]=key
            return y,fee,cmp
        cur=list(a)
        for g in range(N-1,2*H-1,-1):
            cur,w,c=globalpass(cur,g)
            assert cur==a and w==0;olderpasses+=1;olderC+=c
        for _ in range(12):
            word=list(S);rng.shuffle(word);y=cur.copy();local=list(base)
            for off in word:
                y,w,_=globalpass(y,H+off)
                # Separate original macro insertion, same selected color.
                local,cost,_=globalpass(local,n+off)
                assert w==cost
                assert y[:n]+y[H:H+n]==local
                assert y[n:H]==a[n:H] and y[H+n:]==a[H+n:]
                embeddedprefixes+=1
    audit=dict(scope='Numeric support density >=1/4 does not ensure arbitrary-input linear mean; actual q-sorted profile kills grid colors',
               leanVerified=False,cppCompleteSelectedWordHistories=sum(r['completeWords'] for r in reports),
               cppReports=reports,independentPythonCompleteWordHistories=fullwords,
               exactWholeInputFeedbackTelescopes=telescopes,smallFeedbackReports=small,
               largerSampledSelectedWords=samples,integerSupportTerminationDensityChecks=density,
               exactAsymptoticParameterChecks=scales,**counters,
               genuinelyCompletedOlderInertPasses=olderpasses,
               actualOlderKeyComparisons=olderC,
               selectedBandSameInputEmbeddedPrefixes=embeddedprefixes,
               allSizeActualMean='n h_p-2p sum_j4^j/(p-j)=Theta(N log log N)',
               sameSupportSourceContrast='E_n has mean<=4n via414, q-sorted source has unbounded mean/n',
               comparisonCount='2pn-q p(p+1)/2-(4^p-1)/3=Theta(N log N)',
               boundary='Random WORD support-law lower only; other order laws, all-input optimal schedules and uniform-INPUT average TOTAL OPEN')
    (ROOT/'scratch-root-residue-inert-grid-density-counterexample-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
