"""Independent all-word fixed-cut inequality and full common-word attainment.

No source/candidate/kernel/old verifier imports. Actual exchanges and
completed endpoint arrays separately measure cross traffic and rank TV.
"""
from pathlib import Path
from itertools import permutations
import random
import json


def profile(x,h):return [sum(a<r for a in x[:h]) for r in range(len(x)+1)]


def psi(x,h):return sum(x[:h])-h*(h-1)//2


def tv(f):return sum(abs(f[r+1]-f[r]) for r in range(len(f)-1))


def pas(x,q,h,stats,attainer=False):
    y=x[:];W=C=cross=span=0;f0=profile(x,h)
    touched=set()
    for e in range(q,len(x)):
        j=e
        while j>=q:
            C+=1
            if y[j-q]<y[j]:break
            i=j-q;A=y[i];B=y[j]
            before=psi(y,h);is_cross=i<h<=j
            if attainer:
                assert is_cross and A-B==1
                assert A not in touched and B not in touched
                touched.update([A,B])
            y[i],y[j]=y[j],y[i]
            assert before-psi(y,h)==(A-B if is_cross else 0)
            cross+=is_cross;span+=(A-B)*is_cross;W+=1;j-=q
            stats['actualRankExcessExchangeChecks']+=1
    f=[a-b for a,b in zip(profile(y,h),f0)]
    assert min(f)>=0 and tv(f)<=2*cross
    assert psi(x,h)-psi(y,h)==span and cross<=span
    if attainer:
        assert tv(f)==2*cross and psi(y,h)==psi(x,h)-cross
        assert y[:h]==sorted(y[:h]) and y[h:]==sorted(y[h:])
    stats['completeEndpointPassChecks']+=1
    return y,W,C,cross,tv(f)


def main():
    rng=random.Random(36220261014)
    stats=dict(actualRankExcessExchangeChecks=0,completeEndpointPassChecks=0,
               allInputCapacityArithmeticChecks=0,initialUnimodalProfileChecks=0,
               arbitrarySameWordHistories=0,actualTemporalBudgetChecks=0,
               commonWordExactAttainmentCases=0,constantCapacitySharpCases=0)
    for n in range(2,8):
        for x in permutations(range(n)):
            for h in range(1,n):
                c=sum(a>=h for a in x[:h]);lowmissing=sum(a<h for a in x[h:])
                assert c==lowmissing and 0<=psi(x,h)<=c*(n-c)
                K=[min(h,r)-sum(a<r for a in x[:h]) for r in range(n+1)]
                assert max(K)==c and tv(K)==2*c
                assert all(K[r+1]>=K[r] for r in range(h))
                assert all(K[r+1]<=K[r] for r in range(h,n))
                stats['initialUnimodalProfileChecks']+=1
                stats['allInputCapacityArithmeticChecks']+=1
    for trial in range(240):
        n=rng.randrange(3,31);h=rng.randrange(1,n);x=rng.sample(range(n),n)
        entry=x[:];c=sum(a>=h for a in x[:h]);P0=psi(x,h);V=W=0
        word=[rng.randrange(1,n+4) for _ in range(12)]
        if trial%2:word+=[1,3,1]
        for q in word:
            x,w,comp,cross,action=pas(x,q,h,stats)
            W+=cross;V+=action
            assert V<=2*W<=2*(P0-psi(x,h))<=2*c*(n-c)
            stats['actualTemporalBudgetChecks']+=1
        stats['arbitrarySameWordHistories']+=1
    for n in range(2,49):
        for h in range(1,n):
            for c in range(min(h,n-h)+1):
                x=list(range(c,h))+list(range(n-c,n))+list(range(c))+list(range(h,n-c))
                assert sorted(x)==list(range(n))
                assert x[:h]==sorted(x[:h]) and x[h:]==sorted(x[h:])
                assert sum(a>=h for a in x[:h])==c and psi(x,h)==c*(n-c)
                W=V=0
                for q in range(n-1,0,-1):
                    x,w,comp,cross,action=pas(x,q,h,stats,True)
                    assert w==cross;W+=w;V+=action
                assert x==list(range(n)) and W==c*(n-c) and V==2*c*(n-c)
                stats['commonWordExactAttainmentCases']+=1
                if c==1:stats['constantCapacitySharpCases']+=1
    audit=dict(scope='Sharp finite all-word fixed-cut temporal endpoint upper at fixed initial misplacement c, with one common-word attainment; NOT lower for every word or multi-cut candidate budget.',
               **stats)
    Path('scratch-root-sharp-fixed-cut-temporal-budget-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
