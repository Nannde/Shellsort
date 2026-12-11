"""Independent actual quotient/residue traffic, affine agreement and order bias.

No frozen kernel or verifier imported. C++ is ordinary full insertion;
Python independently handles optional grid and direct prefix cores.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from random import Random
from math import factorial
import tempfile
import subprocess
import json

ROOT=Path(__file__).resolve().parent


def insert(x,g):
    y=list(x);fee=C=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            C+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;fee+=1
        y[j]=key
    return y,fee,C


def trace(p,q,t,word,counters):
    K=p-1;R=4**(p-1);n=t*q
    non={((p-1-j)*q+4**j):j for j in range(p)}
    assert len(non)==p and max(non)<n
    x=[2*t*(q-1-i%q)+i//q for i in range(2*n)]
    ell=2*t*(q-1);v=ell+t;maximum=-1;records=0;steps=0;W=C=0
    for a in word:
        y,fee,c=insert(x,n+a);C+=c;W+=fee
        if a not in non:
            assert a%q==0 and fee==0;counters['realInertGridPassChecks']+=1
        else:
            j=non[a];k=a//q;r=a%q;b=2*t*r-k
            active=b>v-ell
            assert active==(j>maximum)
            if active:ell,v=v-b,ell+b;maximum=j;records+=1
            steps+=1
            assert abs(fee-n*int(active))<=(2*p+1)*(K*q+R*t)
            for u in range(steps*K,t-steps*K):
                for rr in range(steps*R,q-steps*R):
                    assert y[u*q+rr]==-2*t*rr+u+ell
                    assert y[n+u*q+rr]==-2*t*rr+u+v
                    counters['exactAffineCoreSlotChecks']+=2
        assert all(y[i]<y[i+q] for i in range(2*n-q));counters['actualQSortedPrefixChecks']+=1
        x=y
    error=p*(2*p+1)*(K*q+R*t)
    assert abs(W-n*records)<=error
    counters['wholeWordErrorChecks']+=1
    assert C==sum(n-a for a in word)
    return W,records


def main():
    with tempfile.TemporaryDirectory(prefix='shell417-') as td:
        exe=Path(td)/'quotient-residue.exe'
        subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'scratch-root-quotient-residue-numeric-reference.cpp'),'-o',str(exe)],
                       check=True,capture_output=True,text=True)
        proc=subprocess.run([str(exe)],check=True,capture_output=True,text=True)
    reports=[json.loads(s) for s in proc.stdout.splitlines()]
    for row in reports:
        p,n,num=row['p'],row['n'],row['completeWords']
        assert num==factorial(p)
        assert F(row['residueRecordsSum'],num)==sum((F(1,k) for k in range(1,p+1)),F(0))
        assert abs(row['numericDescendingMoves']-p*n)<=row['provedWordwiseError']
        assert abs(row['numericAscendingMoves']-n)<=row['provedWordwiseError']
        assert row['maxActualCoreError']<=row['provedWordwiseError']
    counters=dict(realInertGridPassChecks=0,exactAffineCoreSlotChecks=0,
                  actualQSortedPrefixChecks=0,wholeWordErrorChecks=0)
    full=sampled=0;rng=Random(417)
    for p in range(1,5):
        R=4**(p-1);q=(2*p+5)*R+1;t=(2*p+5)*(p-1)+5
        S=[(p-1-j)*q+4**j for j in range(p)]
        assert S==sorted(S,reverse=True)
        for word in permutations(S):trace(p,q,t,word,counters);full+=1
        # Optional true q-multiple grids are interspersed, never frozen.
        augmented=S+[k*q for k in range(1,p+1)]
        for _ in range(8):
            word=augmented.copy();rng.shuffle(word);trace(p,q,t,word,counters);sampled+=1
    # Real finite exact-parameter full words at the first two sizes.
    exact_parameter_words=0
    for p in [1,2]:
        q=t=16**p;S=[(p-1-j)*q+4**j for j in range(p)]
        for word in permutations(S):trace(p,q,t,word,counters);exact_parameter_words+=1
    scaling=0
    for p in range(1,101):
        q=t=16**p;R=4**(p-1);K=p-1;n=t*q
        S=[(p-1-j)*q+4**j for j in range(p)]
        assert S==sorted(S,reverse=True) and max(S)<n/2
        b=[2*t*4**j-(p-1-j) for j in range(p)]
        assert min(b)>t and all(b[j+1]>2*b[j] for j in range(p-1))
        error=p*(2*p+1)*(K*q+R*t)
        assert F(error,n)==p*(2*p+1)*(F(K,t)+F(R,q))
        count=2*p*n-p*p*q-(4**p-1)//3
        assert count==sum(n-a for a in S+[k*q for k in range(1,p+1)])
        scaling+=1
    audit=dict(scope='Quotient-sensitive effective offset reverses numeric gap order on a retained q-sorted input',
               leanVerified=False,independentCppCompleteNonmultipleWords=sum(r['completeWords'] for r in reports),
               cppReports=reports,independentPythonCompleteNonmultipleWords=full,
               optionalGridSampledFullWords=sampled,exactAsymptoticConstructorLiteralWords=exact_parameter_words,
               exactParameterScaleChecks=scaling,**counters,
               effectiveDisplacement='2t*(a mod q)-floor(a/q)',
               wordwiseBoundary='|W-n residueRecordCount|<=p(2p+1)((p-1)q+4^(p-1)t)',
               actualNumericOrderContrast='q=t=16^p: descending W=pn+o(n), ascending W=n+o(n)',
               actualUniformMean='n h_p+o(n)=Theta(N log log N)',
               boundary='One source/support family; no arbitrary descending-word lower or all-input ascending upper; main/secondary OPEN')
    (ROOT/'scratch-root-quotient-residue-order-reversal-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
