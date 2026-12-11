"""Fresh same-history checks of OA's exact orthogonal-source identity."""
import numpy as np
from random import Random


def run(a,gaps):
    n=len(a)
    physical_mu=np.arange(n,dtype=float)
    numeric_mu=np.array(a,dtype=float)
    physical_var=numeric_var=0.0
    physical_diss=numeric_diss=span2=0.0
    q0=sum((p-v)**2 for p,v in enumerate(a))
    moves=0
    for g in gaps:
        for i in range(g,n):
            j=i
            while j>=g and a[j-g]>a[j]:
                left,right=j-g,j
                hi,lo=a[left],a[right]
                delta=hi-lo
                ep=physical_mu[left]-hi-(physical_mu[right]-lo)
                en=numeric_mu[left]-hi-(numeric_mu[right]-lo)
                physical_diss+=ep*ep
                numeric_diss+=en*en
                span2+=delta*delta
                physical_var+=(physical_mu[left]-physical_mu[right])**2/2
                numeric_var+=(numeric_mu[left]-numeric_mu[right])**2/2
                physical_mu[left]=physical_mu[right]=(physical_mu[left]+physical_mu[right])/2
                numeric_mu[left]=numeric_mu[right]=(numeric_mu[left]+numeric_mu[right])/2
                a[left],a[right]=a[right],a[left]
                moves+=1
                j-=g
        physical_error=sum((physical_mu[i]-a[i])**2 for i in range(n))
        numeric_error=sum((numeric_mu[i]-a[i])**2 for i in range(n))
        assert abs(physical_error+physical_diss/2-q0-span2/2)<1e-6
        assert abs(numeric_error+numeric_diss/2-span2/2)<1e-6
        assert physical_var<=2*q0+2*span2+1e-6
        assert numeric_var<=2*span2+1e-6
    return moves


if __name__=='__main__':
    rng=Random(619215)
    runs=moves=0
    for n in (8,16,32,64,128):
        for trial in range(30):
            a=list(range(n));rng.shuffle(a)
            gaps=[rng.randrange(1,n) for _ in range(20)]+[1]
            moves+=run(a,gaps)
            assert a==list(range(n))
            runs+=1
    print(dict(complete_actual_histories=runs,successful_gates=moves,
               exact_physical_and_numeric_source_identities=True),flush=True)
