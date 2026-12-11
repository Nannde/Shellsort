"""Independent exact finite audit; universal hypotheses stated in proof.

Does not import any earlier proof checker. No floating number certifies an
inequality. Complex Fourier checks are diagnostics with explicit tolerance.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd
from pathlib import Path
import cmath
import importlib.util
import json
import random

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('practical', HERE/'scratch-agent-oct28-dyadic-practical-small-k.py')
practical = importlib.util.module_from_spec(spec)
spec.loader.exec_module(practical)


def inv(x):
    return sum(a > b for i, a in enumerate(x) for b in x[i+1:])


def gsort(x, g):
    out = list(x)
    for r in range(min(g, len(x))):
        out[r::g] = sorted(out[r::g])
    return out


def Q(x):
    return sum((i-a)**2 for i, a in enumerate(x))


def constants():
    rows = []
    for k, L0, eta, rho, Aexp, total_exp in [
        (4, 3, F(1, 64), F(5, 8), 54, 60),
        (3, 4, F(1, 512), F(121, 200), 57, 62)]:
        D, T, H, eps = 2**20, 2**26, 2**30, F(1, 16)
        P = 2*L0*k+1
        lam = 1+2*P
        delta = F(1, 2)-F(1, T)
        a = F(16*lam*(4*20+10), D)
        kappa = 128*lam+5
        low = F(D*P, H)+2*(1+eps)*F(D, T)
        assert low <= eps and H > 2*L0*k*(2*L0*k+1)
        real_rho = (1+eps)*(1-delta)+a+eta
        noise = (1+eps)*4*delta*F(T**4, H**2)+F(kappa**2)/(4*eta)
        assert real_rho <= rho and noise < 2**46
        bad = sum((F(comb(k, m+1))*F(m, L0*k)**(m+1) for m in range(1, k)), F(0))
        group = rho**k+bad+F(k*2**47, 2**Aexp)
        gate = (F(1, 2)-F(1, H))**2
        assert group < gate
        sqrtA_upper = 2**((Aexp+1)//2)
        head = k*(4*sqrtA_upper+2)
        assert head < 2**(32 if k == 4 else 33)
        tail = 4*sqrtA_upper*H+2*k*30
        assert tail < 2**total_exp
        assert 2*H+2 <= 2**total_exp
        rows.append(dict(k=k, L0=L0, rho=str(rho), actual_rho=str(real_rho),
                         binary_noise=str(noise), bad=str(bad), group=str(group),
                         floor_gate=str(gate), A_exp=Aexp, head_constant=head,
                         tail_constant=tail))
    # Independently recover the supplied700-case and correct its sqrt step.
    D,T,H,k,lam=2**43,2**55,2**70,700,179201
    delta,eps,eta=F(1,174),F(1,696),F(1,1392)
    assert F(D*89600,H)+2*(1+eps)*F(D,T)<=eps
    a=F(237*lam*(4*43+10),D);kap=3792*lam+5
    assert (1+eps)*(1-delta)+a+eta <= 1-F(1,380)
    assert (1+eps)*F(81**2,174)+F(kap**2)/(4*eta)<2**68
    bad=F(comb(700,70),31**70)
    assert F(379,380)**630+bad+F(630*2**69,2**83)<(F(1,2)-F(1,H))**2
    assert (2**42)**2 < 4*2**83 < (2**43)**2
    # Use2sqrt(2^83)<(10/7)*2^42, sharper than the coarse2^43 rounding.
    Wupper=F(10,7)*2**42
    assert 4*2**83 < Wupper**2
    assert 700*(2*Wupper+2)<2**53 and 2*Wupper*H+2<2**114
    # PK2 numerical constants:4sqrt2+1/sqrtL<6<2sqrtz forL>=2^42,z>=43.
    assert F(32)<(6-F(1,2**21))**2 and 36<4*43
    return rows


def combinatorics(counts):
    for n in range(4, 17):
        for k in (3, 4):
            if k > n:
                continue
            L0 = 4 if k == 3 else 3
            groups = defaultdict(Counter)
            bad_histories = 0
            total = comb(n,k)
            for subset in combinations(range(n), k):
                descending = sorted(subset, reverse=True)
                bad = False
                for j, value in enumerate(descending):
                    top = tuple(descending[:j])
                    nj = n if j == 0 else top[-1]
                    m = k-j
                    threshold = m*n//(L0*k)
                    if nj < threshold:
                        bad = True
                        assert sum(i<threshold for i in subset)>=m+1
                    groups[top][value] += 1
                bad_histories += bad
            bad_bound = sum((F(comb(k,m+1))*F(m,L0*k)**(m+1) for m in range(1,k)),F(0))
            assert F(bad_histories,total)<=bad_bound
            for top, frequency in groups.items():
                nj = n if not top else top[-1]
                m=k-len(top)
                denominator=sum(frequency.values())
                probs=[F(frequency[i],denominator) for i in range(nj)]
                assert probs==[F(comb(i,m-1),comb(nj,m)) for i in range(nj)]
                assert max(probs)==F(m,nj) and probs==sorted(probs)
                counts['conditional_histories']+=1
            counts['good_event_populations']+=1
    for k,L0 in ((3,4),(4,3)):
        for h in range(601,2500):
            n=sum(g%2 for g in range(h,2*h))
            P=2*L0*k+1
            for m in range(1,k+1):
                threshold=m*n//(L0*k)
                assert F(m,threshold)<=F(P,h)
                counts['rounded_good_bounds']+=1
    # Exhaust the uniformity of Floyd's sampler by all equally likely draws.
    for n in range(3,8):
        for k in range(1,min(n,4)+1):
            law=Counter()
            for draws in product(*(range(j+1) for j in range(n-k,n))):
                it=iter(draws)
                output=practical.uniform_subset(n,k,lambda bound:next(it))
                law[tuple(sorted(output))]+=1
            assert len(law)==comb(n,k) and len(set(law.values()))==1
            counts['floyd_population_checks']+=1


def binary_checks(counts):
    for n in range(1,11):
        for x in product((0,1),repeat=n):
            old=inv(x)
            for g in range(1,n):
                after=gsort(x,g)
                for ell in range(1,n):
                    a=sum(x[i]>x[i+ell] for i in range(n-ell))
                    b=sum(after[i]>after[i+ell] for i in range(n-ell))
                    assert b<=a
                    counts['binary_monotonicities']+=1
                if g%2:
                    zeros=x.count(0)
                    f={i-zeros:int(value==0)-int(i<zeros) for i,value in enumerate(x)}
                    f={i:value for i,value in f.items() if value}
                    assert sum(f.values())==0
                    energy=sum(abs(i)*abs(v) for i,v in f.items())
                    m=sum(v==1 for v in f.values())
                    assert energy==old and m*m<=energy
                    fourier=sum(abs(sum(v*cmath.exp(2j*cmath.pi*i*a/g) for i,v in f.items()))**2 for a in range(1,g))
                    b=[sum(v for i,v in f.items() if i%g==r) for r in range(g)]
                    assert abs(fourier-g*sum(v*v for v in b))<1e-7
                    residue_linear=F(0)
                    for r,z in enumerate(b):
                        residue_linear+=(F(r)-F(g,2))*z
                    assert inv(after)==F(g,2)*sum(v*v for v in b)+residue_linear
                    assert abs(residue_linear)<=g*m
                    counts['fourier_residue_checks']+=1
            for T in range(4,n//2+1,2):
                G=list(range(T+1,2*T,2));J=G[:-1]
                drops={g:old-inv(gsort(x,g)) for g in G}
                for q in J:
                    endpoint=gsort(gsort(x,q),q+2)
                    C=q*q-1
                    assert all(endpoint[i]<=endpoint[i+C] for i in range(n-C))
                    assert inv(endpoint)<=C*C//4
                    assert drops[q]+drops[q+2]>=old-inv(endpoint)
                    counts['adjacent_pair_histories']+=1
                assert F(sum(drops.values()),len(G)) >= (F(1,2)-F(1,T))*(old-4*T**4)
                counts['reference_drifts']+=1


def executions(counts):
    rng=random.Random(281028)
    for n in range(2,8):
        for k in (3,4):
            for seed in (1,2):
                word=practical.schedule(n,k,seed)
                for x in permutations(range(n)):
                    y,cost=practical.sort_count(x,word)
                    assert y==sorted(x)
                    assert cost['moves']<=inv(x)
                    assert cost['scans']==sum(n-g for g in word)
                    assert cost['TOTAL']<=2*inv(x)+2*cost['scans']
                    counts['complete_histories']+=1
    rows=[]
    for n in (64,127,256,1024,4096):
        for k in (3,4):
            word=practical.schedule(n,k,281028)
            assert all(a>b for a,b in zip(word,word[1:]))
            costs=[]
            for x in [list(range(n)),list(range(n-1,-1,-1)),rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)]]:
                y,cost=practical.sort_count(x,word)
                assert y==sorted(x)
                assert cost['TOTAL']<=2*cost['moves']+2*cost['scans']
                costs.append({key:value for key,value in cost.items() if key!='per_pass'})
                counts['complete_histories']+=1
            rows.append(dict(n=n,k=k,word=word,costs=costs))
    for n in (2**70+1,2**1024+1):
        for k in (3,4):
            word=practical.schedule(n,k,281028)
            assert all(1<=g<n for g in word) and all(a>b for a,b in zip(word,word[1:]))
            assert len(word)<=k*n.bit_length()+1
            counts['huge_integer_generation_only']+=1
    return rows


def main():
    counts=Counter()
    table=constants()
    combinatorics(counts)
    binary_checks(counts)
    runs=executions(counts)
    output=dict(status='PASS',constants=table,counts=dict(counts),actual_runs=runs,
                caveat='Finite checks do not prove universal lemmaA or large sieve; Fourier check is numerical, all certificate constants exact rational.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',counts=dict(counts),constants=table)))


if __name__=='__main__':main()
