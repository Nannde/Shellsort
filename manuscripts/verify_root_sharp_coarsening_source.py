"""New535 ordinary sharp sources: independent ranks, insertion and boundaries."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
from scratch_root_sharp_coarsening_source import (
    sharp_source_parameters,sharp_coarsening_source,lifted_sharp_source,
)


def energy(x,d):
    ranks=[0]*len(x);q=0
    for r in range(min(d,len(x))):
        chain=x[r::d];rr={v:j for j,v in enumerate(sorted(chain))}
        for j,v in enumerate(chain):
            ranks[r+d*j]=rr[v];q+=(j-rr[v])**2
    return F(d*q,2),ranks


def run(x,word):
    x=list(x);w=c=b=0
    for g in word:
        assert 1<=g<len(x)
        for i in range(g,len(x)):
            b+=1;key=x[i];j=i
            while j>=g:
                c+=1
                if x[j-g]<key:break
                x[j]=x[j-g];j-=g;w+=1
            x[j]=key
    return tuple(x),w,c,b


def main():
    out=dict(status='passed');periods=bulk_keys=0
    for m in range(2,25):
        for L in range(3,2*m+6,2):
            if gcd(m,L)!=1:continue
            z=sharp_source_parameters(m,L);P=z['period'];D=z['displacement'];h=(L-1)//2
            p=[];charge=0
            for a in range(P):
                j,k=divmod(a,L);pos=j*L+D-m*k
                p.append(pos%P);charge+=pos//P
                after=j*L+D-m*(L-1)+m*k
                u=(pos-after)//m;v=after-a
                assert u==2*(h-k) and 2*v==-(m-1)*u
                bulk_keys+=1
            assert sorted(p)==list(range(P)) and charge==0
            assert z['coarse_density']==z['factor']*z['fine_density']
            periods+=1
    out.update(periodicBijectionsAndBalancedCharges=periods,exactBulkVectorKeys=bulk_keys)

    inputs=rankchecks=boundary=literalF=fullwords=prefixes=0
    parameter_sets=[(m,2*m+1) for m in range(2,11)]
    parameter_sets +=[(m,L) for m in range(2,9) for L in (3,5,7) if gcd(m,L)==1]
    for m,L in parameter_sets:
        P=m*L
        sizes=set(range(1,min(2*P+5,180)))
        sizes.update((P-1,P,P+1,3*P+1,7*P+3,23*P+11))
        for n in sorted(sizes):
            z=sharp_coarsening_source(n,m,L);x=z['input'];data=z['parameters'];D=data['displacement']
            assert sorted(x)==list(range(n));core=z['core_length']
            E1,_=energy(x,1);Em,ranks=energy(x,m)
            assert (E1,Em)==(z['coarse_energy'],z['fine_energy']);rankchecks+=2
            U=inner=orth=0
            for i,a in enumerate(x):
                u=i//m-ranks[i];v=i%m+m*ranks[i]-a
                U+=u*u;inner+=u*v;term=2*v+(m-1)*u;orth+=term*term
                if 2*D<=i<core-2*D:assert term==0
                if i>=core:assert term==0
                boundary+=1
            assert F(inner)+F(m-1,2)*U==0
            assert F(orth,8)==z['remainder']
            if n<=65:
                for i in range(n):
                    for j in range(i+m,n,m):
                        if x[i]>x[j]:assert x[i]-x[j]==ranks[i]-ranks[j]
                literalF+=1
            if core:
                raw=z['raw_core'];rank={v:j for j,v in enumerate(sorted(raw))}
                left_missing=sum((a//L)*L+D-m*(a%L)<0 for a in range(D))
                assert sum(a<0 for a in raw)==left_missing
                for a in raw:
                    assert abs(rank[a]-a)<=D
                    if D<=a<=core-D:assert rank[a]==a
            if m<n:
                y,w,c,b=run(x,(m,))
                assert (w,c,b)==(z['fine_moves'],z['fine_comparisons'],z['fine_scans'])
                assert energy(y,m)[0]==0 and E1-energy(y,1)[0]==Em
                assert energy(y,1)[0]==(data['factor']-1)*Em+z['remainder']
            else:assert z['fine_moves']==z['fine_comparisons']==z['fine_scans']==0
            if P<n:
                y,w,c,b=run(x,(P,))
                assert y==x and w==0 and c==b==n-P;prefixes+=1
            if n<=100 and n>m:
                word=((P,) if P<n else ())+ (m,1)
                y,w,c,b=run(x,word)
                assert y==tuple(range(n))
                assert b==sum(n-g for g in word) and 0<=c-w<=b
                fullwords+=1
            assert abs(E1-n*data['coarse_density'])<=9*D**3
            assert abs(Em-n*data['fine_density'])<=5*D**3
            assert 0<=z['remainder']<=50*D**3
            inputs+=1
    out.update(allNVariedFiniteOrdinarySources=inputs,independentLocalRankEnergyChecks=rankchecks,
               boundaryAndExactVectorKeys=boundary,literalZeroForeignRankPairChecks=literalF,
               actualPaidHeldPrefixPasses=prefixes,actualCompletedSortingWords=fullwords)

    lifts=0
    for e in (1,2,3,5,8):
        for m in (2,3,4,7):
            for n in (1,e-1 if e>1 else 2,e+1,39,80,157,421,1003):
                z=lifted_sharp_source(n,e,e*m);x=z['input']
                assert sorted(x)==list(range(n))
                Ee,_=energy(x,e);Ed,_=energy(x,e*m)
                assert (Ee,Ed)==(z['coarse_energy'],z['fine_energy'])
                assert Ee-z['parameters']['factor']*Ed==z['remainder']>=0
                assert z['remainder']<=50*e*min(e,n)*z['parameters']['displacement']**3
                if e*m<n:
                    y,w,c,b=run(x,(e*m,))
                    assert energy(y,e*m)[0]==0 and Ee-energy(y,e)[0]==Ed
                    assert c>=w and b==n-e*m
                lifts+=1
    out['unequalPhysicalChainLiftsAndActualHistories']=lifts

    convergence=thresholds=0
    for m in range(2,11):
        p=sharp_source_parameters(m);P=p['period'];D=p['displacement'];k=p['factor'];b=p['fine_density']
        previous=None
        for copies in (5,20,80,320):
            z=sharp_coarsening_source(P*copies,m)
            gap=z['coarse_energy']/z['fine_energy']-k
            assert gap>=0
            if previous is not None:assert gap<previous
            previous=gap;convergence+=1
        # A proved finite N, rather than a guessed large enough numerical scale.
        delta=k/4
        n=(int((50*D**3+5*delta*D**3)/(delta*b))//P+2)*P
        z=sharp_coarsening_source(n,m)
        assert z['status']=='EXACT_FINITE_SHARP_COARSENING_SOURCE'
        E1=z['coarse_energy'];Em=z['fine_energy']
        assert Em>0 and (k+delta)*Em-E1>0
        assert k*Em-E1<=0 and (k-delta)*Em-E1<0
        thresholds+=3
    out.update(exactRationalConvergenceScales=convergence,finiteSharpPriceFrontierChecks=thresholds)

    unknowns=0
    for result in (sharp_coarsening_source(100,2,max_size=99),
                   sharp_coarsening_source(100,2,max_work=1),
                   lifted_sharp_source(100,2,6,max_size=99),
                   lifted_sharp_source(100,2,6,max_work=1)):
        assert result['status']=='UNKNOWN' and result['input'] is None;unknowns+=1
    invalid=0
    for fn in (lambda:sharp_source_parameters(1),lambda:sharp_source_parameters(2,4),
               lambda:sharp_source_parameters(3,3),lambda:sharp_coarsening_source(0,2),
               lambda:lifted_sharp_source(10,3,8)):
        try:fn()
        except ValueError:invalid+=1
        else:raise AssertionError('invalid source accepted')
    huge=sharp_source_parameters(2**1000)
    assert huge['period'].bit_length()>2000 and huge['factor']>1
    out.update(noPartialWitnessUnknowns=unknowns,invalidInputsRejected=invalid,hugeScalarParameterChecks=1)
    Path('scratch-root-sharp-coarsening-source-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out))


if __name__=='__main__':main()
