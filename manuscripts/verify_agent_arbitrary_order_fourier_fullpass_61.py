"""Small exact actual-pass audit of AF1--AF4, not a growth-rate search."""
import cmath
import itertools
import math
import json
from pathlib import Path


def potential(values,z):
    return sum(value*z**(i+1) for i,value in enumerate(values))


def fullpass(values,h):
    x=list(values); moves=0
    inversions=sum(x[i]>x[j] for i in range(len(x)) for j in range(i+h,len(x),h))
    for end in range(h,len(x)):
        j=end
        while j>=h and x[j-h]>x[j]:
            x[j-h],x[j]=x[j],x[j-h]; moves+=1;j-=h
    assert moves==inversions
    return x,moves


def check_pass(values,h):
    n=len(values); output,w=fullpass(values,h)
    ksum=isum=cells=0
    for m in range(2,n+1):
        for residue in range(min(h,n)):
            chain=list(range(residue,n,h))
            bits=[int(values[i]>=m) for i in chain]
            zeros=bits.count(0)
            k=sum(bits[:zeros])
            inv=sum(bits[i]>bits[j] for i in range(len(bits)) for j in range(i+1,len(bits)))
            assert k*k<=inv
            ksum+=k; isum+=inv; cells+=1
    assert isum<=n*w and 2*ksum<=2*n*math.sqrt(h*w)+1e-10
    return output,w


def main():
    pass_checks=word_checks=scalar_checks=0
    max_n=6
    for n in range(2,max_n+1):
        identity=list(range(1,n+1))
        phases=(1/n,0.5,0.25)
        words=[]
        for length in range(3):
            words.extend(prefix+(1,) for prefix in itertools.product(range(2,n),repeat=length))
        # Both gap order directions and repetitions occur among these words.
        for values in itertools.permutations(identity):
            cache={h:check_pass(values,h) for h in range(1,n)}
            for h,(output,w) in cache.items():
                for r in phases:
                    z=cmath.exp(2j*math.pi*r)
                    delta=abs(1-z**h)
                    change=abs(potential(values,z)-potential(output,z))
                    assert change<=2*n*math.sqrt(h*w)+1e-8
                    if delta>1e-10:
                        assert abs(potential(output,z))<=2*n*h/delta+1e-8
                        assert abs(potential(output,z)-potential(identity,z))<=4*n*h/delta+1e-8
                    pass_checks+=1
            for word in words:
                x=list(values);total=0
                for h in word:
                    x,w=fullpass(x,h);total+=w
                assert x==identity
                for r in phases:
                    z=cmath.exp(2j*math.pi*r)
                    p=abs(potential(values,z)-potential(identity,z))
                    for cutoff in (0.5,1.5,n/2+0.25,n+0.25):
                        d=max((abs(1-z**h) for h in word if h>cutoff),default=0)
                        opt=10*n*cutoff/p if p>1e-10 else 1.0
                        for epsilon in (max(d,0.125),max(d,opt),max(d,2.5)):
                            rhs=max(0,p/(n*epsilon)-5*cutoff/epsilon**2)
                            assert total+1e-8>=rhs
                            scalar_checks+=1
                        word_checks+=1
    result=dict(max_n=max_n,pass_spectral_checks=pass_checks,
                word_cutoff_checks=word_checks,scalar_certificate_checks=scalar_checks,
                all_checks_passed=True)
    Path('scratch-agent-arbitrary-order-fourier-fullpass-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
