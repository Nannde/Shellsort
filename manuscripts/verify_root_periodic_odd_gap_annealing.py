from fractions import Fraction
from itertools import permutations
from random import Random
from pathlib import Path
import json
from scratch_root_periodic_odd_gap_annealing import (
    validate_period,odd_gaps,positive_span_sum,trajectory,temperatures,
    sampled_word,pratt_below,period_annealed_bound)
from scratch_root_fast_affine_pass import step
from scratch_root_periodic_first_active_branching import to_inverse


def literal(a,word):
    a=list(a);W=C=0
    for g in word:
        for i in range(g,len(a)):
            v=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<v:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=v
    return tuple(a),W,C


def profiles(k,rng,count):
    for _ in range(count):
        perm=list(range(k));rng.shuffle(perm)
        z=[rng.randrange(-40,41) for _ in range(k-1)];z.append(-sum(z))
        v=tuple(perm[r]-r+k*z[r] for r in range(k))
        validate_period(v);yield v
    for amp in [1,7,50,1000]:
        z=[amp]*(k//2)+[-amp]*(k//2)
        yield tuple(k*x for x in z)


def main():
    rng=Random(495);A={}
    def add(key,n=1):A[key]=A.get(key,0)+n
    for h in [1,2,3,7,16,31,64]:
        for x in range(0,2000):
            m=max(0,(x+2*h-1)//(4*h))
            total=m*x-2*h*m*m
            assert Fraction(total)>=Fraction(x*x,8*h)-Fraction(h,2)
            add('exact_odd_lag_triangle_bounds')
    for k in [2,4,8,16]:
        for v in profiles(k,rng,35):
            Q=sum(x*x for x in v)
            cross=sum(max(0,v[i]-v[j])**2 for i in range(k) for j in range(k) if (i-j)%2)
            assert 2*cross>=k*Q
            add('parity_quadratic_coercivity')
            for h in [2*k,3*k+1,8*k]:
                after_sum=0
                for q in odd_gaps(h):
                    out,W,span=step(list(v),q)
                    independent=positive_span_sum(v,q)
                    assert span==independent
                    assert Q-sum(x*x for x in out)==2*q*independent
                    inv0=to_inverse(v);inv1=to_inverse(out)
                    E=Fraction(sum(abs(a-b) for a,b in zip(inv0,inv1)),q)
                    assert W<=E<=2*W
                    assert W<=Fraction(2,q)*(__import__('math').isqrt(k*Q)+1)
                    after_sum+=sum(x*x for x in out)
                    add('independent_rank_span_energy_and_footrule_passes')
                mean=Fraction(after_sum,len(odd_gaps(h)))
                assert mean<=Fraction(15,16)*Q+Fraction(k*h*h,4)
                add('complete_odd_band_quadratic_drift')
    # Exact conditional expectation for multiple high phases on small k.
    # Only two phases are expanded; thereafter no state resetting is done.
    for k in [2,4]:
        for v in profiles(k,rng,5):
            h=8*k;hnext=(63*h+63)//64
            mean=Fraction(0)
            for q in odd_gaps(h):
                mid,_,_=step(list(v),q)
                for r in odd_gaps(hnext):
                    out,_,_=step(mid,r)
                    mean+=Fraction(sum(x*x for x in out),len(odd_gaps(h))*len(odd_gaps(hnext)))
            Q=sum(x*x for x in v)
            bound=Fraction(15,16)**2*Q+Fraction(15,16)*Fraction(k*h*h,4)+Fraction(k*hnext*hnext,4)
            assert mean<=bound
            add('two_phase_actual_correlated_drift_integrals')
    # Independent ordinary finite complete insertion passes around a full
    # central period of KEYS. Outside the chosen window there can be no
    # inversions involving these keys. Check canonical infinite alignment,
    # actual successful shifts and inverse positions without affine sorting.
    for k in [2,4,8]:
        for _ in range(12):
            perm=list(range(k));rng.shuffle(perm)
            z=[rng.randrange(-5,6) for _ in range(k-1)];z.append(-sum(z))
            v=tuple(perm[r]-r+k*z[r] for r in range(k))
            for q in [1,3,5,7,11]:
                R=k*q*((max(map(abs,v))+k+q)//(k*q)+3)
                sites=list(range(-R,R));x=[i+v[i%k] for i in sites]
                before={a:i-R for i,a in enumerate(x) if 0<=a<k}
                fees=[0]*k
                for i in range(q,len(x)):
                    value=x[i];j=i
                    while j>=q and x[j-q]>value:
                        x[j]=x[j-q];j-=q
                        if 0<=value<k:fees[value]+=1
                    x[j]=value
                after={a:i-R for i,a in enumerate(x) if 0<=a<k}
                out,W,_=step(list(v),q)
                inv0=to_inverse(v);inv1=to_inverse(out)
                assert tuple(before[r]-r for r in range(k))==tuple(inv0)
                assert tuple(after[r]-r for r in range(k))==tuple(inv1)
                assert sum(fees)==W
                add('ordinary_complete_pass_central_key_periods')
    for cap in [513,1024,5000,100000]:
        for k in [2,4,8,16]:
            ts=temperatures(cap,k)
            if not ts:continue
            assert ts[-1]<Fraction(64,63)*max(128,4*k)
            for h,nxt in zip(ts,ts[1:]):
                assert 64*nxt>=63*h and 128*nxt<=127*h
                assert Fraction(15,16)*64+Fraction(1,4)<=64*Fraction(63,64)**2
            word=sampled_word(cap,k,cap+k)
            assert word['high'][-1]<256*k
            q=word['high'][-1];conductor=(k-1)*(q-1)
            assert conductor<256*k*k
            add('all_cap_temperature_and_conductor_bounds')
            for v in profiles(k,rng,3):
                if max(map(abs,v))>2*cap:continue
                out,W,E,hist=trajectory(v,word['word'])
                assert all(x==0 for x in out)
                start=len(word['high'])
                assert all(2*row['W']<=k for row in hist[start:])
                add('full_periodic_high_and_cleanup_histories')
    for N in range(1,65):
        for k in [2,4,8]:
            word=sampled_word(N,k,N+3*k)['word']
            for _ in range(8):
                # Entrance genuinely k-sorted.
                x=list(range(N));rng.shuffle(x)
                for r in range(min(k,N)):x[r::k]=sorted(x[r::k])
                assert literal(x,word)[0]==tuple(range(N))
                add('ordinary_finite_entrance_cleanup_sorting')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='exact drift and actual construction checks; no fitted rate')
    Path('scratch-root-periodic-odd-gap-annealing-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
