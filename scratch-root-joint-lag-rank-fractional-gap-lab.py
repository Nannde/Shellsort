"""Exact rational point refuting a specific continuous checkpoint relaxation.

Keeps global position first moments, triple orientation inequalities, all
lag histograms/endpoint capacities, route congruence (relaxed), q sortedness,
and all two-level tail monotonicities. Integrality is essential.
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import json

PAIRS=[(1,0),(2,0),(2,1)]


def state(E,e,f):
    p=[F(a)+sum(E[b,a] for b in range(a+1,3))-sum(E[a,b] for b in range(a)) for a in range(3)]
    return dict(E=E,e=e,f=f,p=p)


def check(z):
    p,E,e,f=[z[k] for k in ['p','E','e','f']]
    assert all(0<=a<=2 for a in p)
    assert 0<=E[2,1]+E[1,0]-E[2,0]<=1
    for a,b in PAIRS:
        delta=p[b]-p[a]
        assert 1-3*(1-E[a,b])<=delta<=-1+3*E[a,b]
        assert sum(e[L,a,b] for L in (1,2))==E[a,b]
        assert sum(f[L,a,b] for L in (1,2))==1-E[a,b]
        for L in (1,2):
            assert abs(delta-L)<=6*(1-e[L,a,b])
            assert abs(-delta-L)<=6*(1-f[L,a,b])
    for L in (1,2):
        assert sum(e[L,a,b]+f[L,a,b] for a,b in PAIRS)==3-L
        for a in range(3):
            right=sum(e[L,a,b] for b in range(a))+sum(f[L,b,a] for b in range(a+1,3))
            left=sum(e[L,b,a] for b in range(a+1,3))+sum(f[L,a,b] for b in range(a))
            assert right<=1 and left<=1


def tail(z,L,u,v):
    return sum(z['e'][L,a,b] for a,b in PAIRS if a>=v and b<u)


def main():
    preE={(1,0):F(3,4),(2,0):F(1),(2,1):F(3,4)}
    epre={(L,a,b):(F(1,2) if L==1 else (F(1,2) if (a,b)==(2,0) else F(1,4)))
          for L in (1,2) for a,b in PAIRS}
    fpre={(L,a,b):(F(1,4) if L==1 and (a,b)!=(2,0) else F(0))
          for L in (1,2) for a,b in PAIRS}
    pre=state(preE,epre,fpre)
    postE={pair:F(1,2) for pair in PAIRS}
    epost={(L,a,b):(F(1,2) if L==1 else F(0)) for L in (1,2) for a,b in PAIRS}
    fpost={(L,a,b):(fpre[L,a,b] if L==1 else epre[L,a,b]) for L in (1,2) for a,b in PAIRS}
    post=state(postE,epost,fpost)
    end=state({pair:F(0) for pair in PAIRS},
              {(L,a,b):F(0) for L in (1,2) for a,b in PAIRS},
              {(L,a,b):F(int(a-b==L)) for L in (1,2) for a,b in PAIRS})
    for z in (pre,post,end):check(z)
    for old,new,q in [(pre,post,2),(post,end,1)]:
        routes=[(b-a)/q for a,b in zip(old['p'],new['p'])]
        assert all(abs(k)<=2//q for k in routes)
        assert all(new['e'][L,a,b]==0 for L in (1,2) if L%q==0 for a,b in PAIRS)
        for L in (1,2):
            for u in range(4):
                for v in range(u,4):assert tail(new,L,u,v)<=tail(old,L,u,v)
    # Initial fractional pair/lag marginals ARE a true mixture of finite inputs.
    mixture=[([2,1,0],F(1,2)),([2,0,1],F(1,4)),([1,2,0],F(1,4))]
    for pair in PAIRS:
        for L in (1,2):
            e=f=F(0)
            for x,weight in mixture:
                a,b=pair;pa,pb=x.index(a),x.index(b)
                e+=weight*int(pb-pa==L);f+=weight*int(pa-pb==L)
            assert e==epre[L,*pair] and f==fpre[L,*pair]
    # Post is not even a mixture of q=2-sorted true inputs: its lag1
    # inversions form a fractional triangle of total3/2; any true 2-sorted
    # three-key permutation has at most one inversion.
    relaxedW=sum(epre[2,a,b]+epost[1,a,b]+epost[2,a,b] for a,b in PAIRS)
    assert relaxedW==F(5,2)
    actual=[]
    for original in itertools.permutations(range(3)):
        x=list(original);W=0
        for q in [2,1]:
            for i in range(q,3):
                value,j=x[i],i
                while j>=q and x[j-q]>value:x[j]=x[j-q];j-=q;W+=1
                x[j]=value
        actual.append(W)
    assert max(actual)==2
    for x in itertools.permutations(range(3)):
        if x[0]<x[2]:assert sum(x[i]>x[i+1] for i in range(2))<=1
    result=dict(word=[2,1],exactWorstMoves=2,rationalRelaxedMoves=str(relaxedW),
                initialPositions=[str(a) for a in pre['p']],
                fractionalPostPositions=[str(a) for a in post['p']],
                initiallyCoherentMixture=[dict(permutation=x,weight=str(w)) for x,w in mixture],
                retainedConstraints=['global position first moments','three-rank inequalities',
                    'all lag histogram identities','individual left/right endpoint capacities',
                    'relaxed route congruence','output gap sortedness','all ordered twolevel tail monotonicities'],
                rejectedBy='Post q2-sorted rank matching odd-set constraint: total lag1 inversion mass <=1.',
                scope='Exact rational gap for the specified relaxation, not all possible polynomial relaxations.')
    Path('scratch-root-joint-lag-rank-fractional-gap-lab-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
