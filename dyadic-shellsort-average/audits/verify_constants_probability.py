"""Exact rational constants and finite conditional-sampling/weighted-Q audit.

All-size proofs are in documents. This does not infer them from tests.
No prior checker is imported. Uses only Python standard library.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from pathlib import Path
import importlib.util
import json

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('impl',ROOT/'implementation'/'dyadic.py')
impl=importlib.util.module_from_spec(spec);spec.loader.exec_module(impl)


def rational_constants(counts):
    out=[]
    for k,L0,eta,rho,A in [(3,4,F(1,512),F(121,200),2**57),(4,3,F(1,64),F(5,8),2**54)]:
        D,T,H,eps=2**20,2**26,2**30,F(1,16)
        zeta=F(1,2**12)
        P=2*L0*k+1;lam=1+2*P;kap=128*lam*(1+zeta);delta=F(1,2)-F(1,T)
        assert kap==F(208947,32)
        assert H>2*L0*k*(2*L0*k+1) and P==25 and lam==51
        assert F(D*P,H)+2*(1+eps)*F(D,T)==F(59,1024)<eps
        a=F(16*lam*(4*20+10),D)
        c=(1+zeta)*(1+eps)/(1-zeta)  # two-sided linear-term bound (4.3a)
        r=c*(1-delta)+(1+zeta)*a+eta
        beta=c*(4*delta*F(T**4,H**2)+F(T**2,H**2)/(2*zeta))+1/(2*zeta)+kap**2/(4*eta)
        assert r<rho and beta<2**46
        pbad=sum((F(comb(k,m+1))*F(m,L0*k)**(m+1) for m in range(1,k)),F(0))
        gamma=rho**k+pbad+F(k*2**47,A)
        assert gamma<(F(1,2)-F(1,H))**2
        su=2**((A.bit_length()-1+1)//2)
        head=k*(4*su+2);tail=4*su*H+60*k
        assert head<2**(33 if k==3 else 32)
        assert tail<2**(62 if k==3 else 60)
        assert 2*H+2*(30*k+1)<2**(62 if k==3 else 60)
        # High-frequency exact dyadic sum; finite partial <= infinite formula.
        for b in range(20,41):
            partial=sum((F(2*j+3,2**j) for j in range(b,b+80)),F(0))
            assert partial<F(4*b+10,2**b)
            counts['high_frequency_sum_checks']+=1
        out.append(dict(k=k,r=str(r),beta=str(beta),pbad=str(pbad),gamma=str(gamma),head_constant=head,tail_constant=tail))
    assert F(32)<(6-F(1,2**21))**2 and 36<4*43
    return out


def combinations_audit(counts):
    for n in range(4,22):
        for k in (3,4):
            L0=4 if k==3 else 3
            histories=defaultdict(Counter);bad_total=0
            pbad=sum((F(comb(k,m+1))*F(m,L0*k)**(m+1) for m in range(1,k)),F(0))
            for sample in combinations(range(n),k):
                word=tuple(reversed(sample));bad=False
                for j,next_index in enumerate(word):
                    prefix=word[:j];m=k-j;nj=n if j==0 else prefix[-1];threshold=m*n//(L0*k)
                    histories[prefix][next_index]+=1
                    if nj<threshold:
                        bad=True;assert sum(i<threshold for i in sample)>=m+1
                        if m==1:counts['last_step_bad_witnesses']+=1
                bad_total+=bad
                counts['subset_histories']+=1
            assert F(bad_total,comb(n,k))<=pbad
            for prefix,freq in histories.items():
                m=k-len(prefix);nj=n if not prefix else prefix[-1];den=sum(freq.values())
                law=[F(freq[i],den) for i in range(nj)]
                assert law==[F(comb(i,m-1),comb(nj,m)) for i in range(nj)]
                assert law==sorted(law) and max(law)==F(m,nj)
                counts['conditional_laws']+=1
    for h in range(601,2001):
        n=(h+1)//2
        for k,L0 in ((3,4),(4,3)):
            for m in range(1,k+1):
                threshold=m*n//(L0*k)
                assert F(m,threshold)<=F(2*L0*k+1,h)
                counts['floor_density_bounds']+=1
    # Every nondecreasing integer density through length6 and residue class.
    for n in range(1,7):
        for raw in product(range(3),repeat=n):
            if tuple(sorted(raw))!=raw or not sum(raw):continue
            p=[F(x,sum(raw)) for x in raw]
            for d in range(1,12,2):
                for residue in range(d):
                    assert sum(p[i] for i in range(n) if i%d==residue)<=F(1,d)+max(p)
                    counts['monotone_density_cases']+=1


def weighted_tree_audit(counts):
    # Construct a finite complete history tree with nontrivial predictable
    # good/bad statuses. Qchild=min(Qparent,rho*Qparent+noise) on good
    # edges and Qparent otherwise. This is a synthetic exact audit of the
    # conditioning algebra, NOT a substitute for Shellsort drift theorem.
    n=18;k=4;rho=F(5,8);noise=F(1,100);Q0=F(7)
    samples=list(combinations(range(n),k))
    for divisor in (2,3):
        records=[]
        for sample in samples:
            word=tuple(reversed(sample));q=Q0;nu=0;states=[]
            for j,index in enumerate(word):
                prefix=word[:j];m=k-j;nj=n if j==0 else prefix[-1]
                good=nj>=m*n//divisor
                old=q;oldnu=nu
                if good:q=min(q,rho*q+noise);nu+=1
                states.append((prefix,old,oldnu,q,nu,good))
            records.append((q,nu,states))
        groups=defaultdict(list)
        for q,nu,states in records:
            for state in states:groups[state[0]].append(state)
        for values in groups.values():
            _,old,oldnu,_,_,good=values[0]
            assert all(v[1]==old and v[2]==oldnu and v[5]==good for v in values)
            ev=sum((v[3]*rho**(-v[4]) for v in values),F(0))/len(values)
            assert ev<=old*rho**(-oldnu)+(rho**(-k)*noise if good else 0)
            counts['weighted_conditional_nodes']+=1
        EQ=sum((q for q,nu,st in records),F(0))/len(records)
        EV=sum((q*rho**(-nu) for q,nu,st in records),F(0))/len(records)
        bad=F(sum(nu!=k for q,nu,st in records),len(records))
        assert EV<=Q0+k*rho**(-k)*noise
        assert EQ<=rho**k*EV+bad*Q0<=(rho**k+bad)*Q0+k*noise
        counts['weighted_event_decompositions']+=1


def generator_audit(counts):
    for n in range(2,501):
        for k in (3,4):
            word=impl.schedule(n,k,seed=281028)
            assert word[-1]==1 and len(set(word))==len(word)
            assert all(a>b for a,b in zip(word,word[1:]))
            counts['actual_schedule_checks']+=1
    for n in (2**70+1,2**1024+1):
        for k in (3,4):
            word=impl.schedule(n,k,seed=281028)
            assert all(0<g<n for g in word) and len(word)<=k*n.bit_length()+1
            counts['huge_generation_only']+=1
    for n in range(3,8):
        for k in range(1,min(n,4)+1):
            freq=Counter()
            for draws in product(*(range(j+1) for j in range(n-k,n))):
                it=iter(draws);sample=impl.subset(n,k,lambda bound:next(it))
                freq[tuple(sorted(sample))]+=1
            assert len(freq)==comb(n,k) and len(set(freq.values()))==1
            counts['uniform_sampler_cases']+=1


def main():
    counts=Counter();table=rational_constants(counts)
    combinations_audit(counts);weighted_tree_audit(counts);generator_audit(counts)
    result=dict(status='PASS',constants=table,counts=dict(counts),scope='exact finite probability and constants; full proofs in documents; synthetic weighted tree is an algebra audit only')
    (ROOT/'audits'/'constants-probability-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
