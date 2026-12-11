from itertools import permutations,combinations
from fractions import Fraction
from math import factorial
from random import Random
from pathlib import Path
import json
from scratch_root_odd_radix_grouped_schedule import (
    full_word,merger_word,abs_digit_sum,abs_digit,merger_move_mean,
    exact_full_move_mean,leading,fixed_family_optimality_certificate)
from scratch_root_binary_block_inherited_law import expected_profile


def literal(a,word,b=None,check_orders=False):
    a=list(a);W=C=R=0
    for g in word:
        old=list(a)
        if check_orders:
            assert all(a[i]<a[i+2*g] for i in range(max(0,len(a)-2*g)))
            assert all(a[i]<a[i+b*g] for i in range(max(0,len(a)-b*g)))
        records=0
        for r in range(min(g,len(a))):
            minimum=None
            for i in range(r,len(a),g):
                if minimum is None or a[i]<minimum:
                    minimum=a[i];records+=1
        w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        assert c==w+len(a)-records
        if check_orders:
            assert records<=2*g
            assert 4*w<=len(a)*(b-1)
        W+=w;C+=c;R+=records
    return tuple(a),W,C,R


def inputs2(N):
    for choice in combinations(range(N),(N+1)//2):
        chosen=set(choice);x=[None]*N;x[::2]=choice
        x[1::2]=[v for v in range(N) if v not in chosen]
        yield tuple(x)


def fold_action(e,word):
    total=0
    for q in word:
        d=(e+(q-1)//2)//q;total+=abs(d)
        e=(-1 if d%2 else 1)*(e-q*d)
    assert e==0
    return total


def main():
    rng=Random(491)
    counts=dict(balanced_digit_fold_identities=0,uniform_binary_histories=0,
                original_complete_histories=0,exact_original_move_means=0,
                exact_actual_comparison_means=0,large_actual_sorting_histories=0,
                digit_period_mean_checks=0,weighted_Abel_checks=0,
                record_and_worst_bounds=0)
    bases=(3,5,7,9,11,13)
    for b in bases:
        for N in range(1,14):
            word=merger_word(N,b);total=0;count=0
            for x in inputs2(N):
                out,W,C,R=literal(x,word)
                assert out==tuple(range(N));total+=W;count+=1
                counts['uniform_binary_histories']+=1
            assert Fraction(total,count)==merger_move_mean(N,b)
        for N in range(2,300):
            for e in range(N//2+1):
                assert fold_action(e,merger_word(N,b))==abs_digit_sum(e,b)
                counts['balanced_digit_fold_identities']+=1
        for N in range(1,9):
            word=full_word(N,b)
            assert len(set(word))==len(word) and all(1<=g<N for g in word)
            totalW=totalC=0
            for x in permutations(range(N)):
                out,W,C,R=literal(x,word,b,True)
                assert out==tuple(range(N))
                assert C==W+N*len(word)-R
                totalW+=W;totalC+=C
                counts['original_complete_histories']+=1
            exact=exact_full_move_mean(N,b)
            assert Fraction(totalW,factorial(N))==exact['value']
            counts['exact_original_move_means']+=1
            # True child pushforward plus marked-bridge C mean, not W+scan.
            d=1;meanC=Fraction(0)
            while d<N:
                n,s=divmod(N,d)
                for size,mult in [(n,d-s),(n+1,s)]:
                    if not mult:continue
                    pr=expected_profile(size,0,size,merger_word(size,b))
                    meanC+=mult*sum(pr['C'])
                d*=2
            assert meanC==Fraction(totalC,factorial(N))
            counts['exact_actual_comparison_means']+=1
        # Exact period means and weighted Abel discrepancy bounds.
        digit_average=Fraction(b*b-1,4*b);s=(b-1)//2
        for j in range(4):
            p=b**(j+1)
            values=[abs_digit(e,b,j) for e in range(p)]
            assert sum(values)==p*digit_average
            pref=Fraction(0)
            for v in values:
                pref+=v-digit_average
                assert abs(pref)<=s*p
            counts['digit_period_mean_checks']+=1
        from scratch_root_uniform_binary_occupation_lower import coefficients
        for N in [20,51,100,201,400]:
            den,nums=coefficients(N);mu=[Fraction(v,den) for v in nums]
            S=sum(mu);m=N//2
            for j in range(4):
                p=b**(j+1)
                actual=sum(mu[e]*abs_digit(e,b,j) for e in range(1,m+1))
                assert abs(actual-digit_average*S)<=s*p*mu[1]
                counts['weighted_Abel_checks']+=1
        for N in [9,11,16,25,57,128,257,500]:
            word=full_word(N,b)
            for _ in range(12):
                x=list(range(N));rng.shuffle(x)
                out,W,C,R=literal(x,word,b,True)
                assert out==tuple(range(N))
                assert C==W+N*len(word)-R and R<=2*sum(word)
                assert 4*W<=N*(b-1)*len(word)
                counts['large_actual_sorting_histories']+=1
                counts['record_and_worst_bounds']+=len(word)
    cert=fixed_family_optimality_certificate()
    counts['rational_log_optimality_certificates']=3
    result=dict(status='passed',counts=counts,lean_verified=False,
                optimal_fixed_odd_radices={k:cert[k] for k in ['C_radix','WC_radix','W_radix']},
                numerical_leading_constants=[{k:v for k,v in leading(b).items()
                                             if isinstance(v,(int,float,str))} for b in bases])
    Path('scratch-root-odd-radix-grouped-schedule-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
