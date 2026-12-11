"""Independent exact arithmetic audit of the strict narrow-band proof.

Does not pretend to simulate astronomical production arrays or enumerate
the exact mean-minimizer's complete support. Existing frozen audits untouched.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import random
from scratch_root_oct28_strict_narrow_schedule import K,D,T,H,ENERGY_A,NUMERIC_NOISE,odd_count,odd_multiple_count,bands,word


def constants():
    delta=F(1,777);eps=F(10,D)
    high=F(81920*K*(4*128+10),D)
    assert eps+high<=delta/4
    assert (1+eps)*delta*282**2<=256
    assert 1310720*K+6<=2**21*K
    assert 256+777*(2**21*K)**2 < 2**85
    assert delta/2>=F(1,2048)
    alpha=1-F(2,K)
    assert 1-F(1,2048)+F(NUMERIC_NOISE,ENERGY_A)<=alpha**2
    assert ENERGY_A>=9
    return dict(delta_reference=str(delta),epsilon=str(eps),
                high_coefficient=str(high),binary_noise=2**85,
                cutoff_bits=H.bit_length(),checks=7)


def weights():
    count=0;rng=random.Random(288)
    for k in [1,2,3,7,16,64,K]:
        for _ in range(100):
            h=rng.randrange(4*k,100*k+1);lo=h;hi=h+h//k
            m=odd_count(lo,hi)
            assert m==sum(x%2 for x in range(lo,hi))
            assert 4*k*m>=h
            for d in [1,3,5,7,11,29,2*h-1]:
                c=odd_multiple_count(lo,hi,d)
                assert c==sum(x%d==0 for x in range(lo|1,hi,2))
                w=F(c,m)
                assert w<=F(1,d)+F(4*k,h)
                assert w<=F(10*k,d)
                count+=1
    # Production low denominators: exact counting without materializing band.
    for h in [H,H+1,H+K-1,2*H+77,10**100]:
        m=odd_count(h,h+h//K)
        for d in [3,5,7,65537,D//2+1,D-1]:
            wn=F(odd_multiple_count(h,h+h//K,d),m)
            wr=F(odd_multiple_count(T,2*T,d),odd_count(T,2*T))
            assert wn<=F(1,d)+F(4*K,h)
            assert wr>=F(1,d)-F(3,T)
            assert wn<=(1+F(10,D))*wr
            count+=1
    return count


def cooling():
    rng=random.Random(289);checks=0
    for _ in range(500):
        h=H+rng.getrandbits(rng.randrange(1,400))
        hn=K*h//(K+1)
        assert hn+hn//K<=h
        assert F(hn,h)>=1-F(2,K)
        assert 0<hn<h
        # Exact invariant for every possible normalized entry z in[0,1].
        for z in [F(0),F(1,7),F(1)]:
            assert (1-F(1,2048))*ENERGY_A*h*h*z+NUMERIC_NOISE*h*h<=ENERGY_A*hn*hn
            checks+=1
    return checks


def full_word(n):
    rng=random.Random(290);last=n;count=0;scans=0;digest=hashlib.sha256()
    for g in word(n,rng):
        assert 1<=g<last<n+1
        last=g;count+=1;scans+=n-g
        digest.update((str(g)+'\n').encode())
    assert last==1 and count<=2**17*n.bit_length()+1
    return dict(n=str(n),passes=count,scans=str(scans),sha256=digest.hexdigest())


def small_literal():
    # Exact ordinary input calculations for the ACTUAL production base branch.
    # The high branch is NOT activated by substituting unproved toy constants.
    histories=0
    for n in range(2,9):
        assert list(word(n,random.Random(1)))==[1]
        for bits in product([0,1],repeat=n):
            a=list(bits);w=c=0
            for i in range(1,n):
                key=a[i];j=i
                while j:
                    c+=1
                    if a[j-1]<=key:break
                    a[j]=a[j-1];j-=1;w+=1
                a[j]=key
            assert a==sorted(bits)
            assert w<=c<=w+n-1 and c>=n-1
            assert w+c+n-1<=n*(n+1)
            histories+=1
    return histories


if __name__=='__main__':
    result=dict(status='PASS',scope='narrow weight transfer, cooling and full-word geometry',
                constants=constants(),weight_checks=weights(),cooling_checks=cooling(),
                production_words=[full_word(n) for n in [2*H,2*H+1,2*H+2,1<<276,1<<280]],
                literal_base_histories=small_literal())
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['constants','production_words']}))
    print(json.dumps(result['production_words']))
