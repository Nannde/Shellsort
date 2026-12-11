"""Finite full-support density certificates and same-input offset absorption."""
import json
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random


def density(n,word):
    support=set(word)
    best=[Fraction(0) for _ in range(n+1)]
    for mask in range(1,1<<n):
        sites=[i for i in range(n) if mask>>i&1]
        edges=sum(j-i in support for k,i in enumerate(sites) for j in sites[k+1:])
        best[len(sites)]=max(best[len(sites)],Fraction(edges,len(sites)))
    for k in range(1,n+1):best[k]=max(best[k],best[k-1])
    return best


def replay(x,word):
    a=list(x);spans=[];W=C=S=0
    for g in word:
        used=set();S+=max(0,len(a)-g)
        for i in range(g,len(a)):
            j=i
            while j>=g:
                C+=1
                if a[j-g]<a[j]:break
                assert a[j-g] not in used and a[j] not in used
                used.update((a[j-g],a[j]))
                spans.append((a[j-g],a[j],g));W+=1
                a[j-g],a[j]=a[j],a[j-g];j-=g
    assert a==sorted(x)
    return W,C,S,spans


def main():
    rng=Random(271068);histories=offsets=0;examples=[]
    for n in range(2,10):
        smooth=sorted({2**a*3**b for a in range(n.bit_length()) for b in range(n.bit_length()) if 2**a*3**b<n},reverse=True)
        for word in (list(range(n-1,0,-1)),smooth):
            f=density(n,word)
            inputs=list(permutations(range(n))) if n<=6 else [rng.sample(range(n),n) for _ in range(30)]
            for x in inputs:
                W,C,S,events=replay(x,word)
                D=sum(A-B for A,B,g in events)
                energy=sum((i-x[i])**2 for i in range(n))
                assert energy==sum(2*g*(A-B) for A,B,g in events)
                for d in range(1,n+2):
                    fd=f[min(n,2*d)];cross_sum=0
                    for o in range(d):
                        cross=sum((A-o)//d!=(B-o)//d for A,B,g in events)
                        assert W-cross<=2*(n+2*cross)*fd
                        cross_sum+=cross;offsets+=1
                    expected_cross=sum(min(d,A-B) for A,B,g in events)
                    assert cross_sum==expected_cross
                    exact=2*n*fd+(1+4*fd)*Fraction(cross_sum,d)
                    bound=2*n*fd+(1+4*fd)*Fraction(D,d)
                    energy_bound=2*n*fd+(1+4*fd)*Fraction(energy,2*min(word)*d)
                    assert W<=exact<=bound<=energy_bound
                histories+=1
            examples.append(dict(n=n,word=word,density=[str(v) for v in f]))
    out=dict(histories=histories,offset_checks=offsets,examples=examples,
             scope='Exact exhaustive subset density on finite support, actual matching ordinary histories, exact INPUT-rank offset count. No all-N support-density claim.')
    Path(__file__).with_name('scratch-root-oct27-density-phase-transfer-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(histories=histories,offset_checks=offsets)))


if __name__=='__main__':main()
