"""Actual three-anchor entry and ascending symmetric digital suffix probe."""
from math import log
from scratch_joint_acquisition_oct19b_direct_probe import gap


def ramp(K, rows, amplitude):
    heights = [min(c, K-1-c, amplitude) for c in range(K)]
    order = sorted(range(K*rows), key=lambda i: (i//K-heights[i%K], i))
    a = [0]*len(order)
    for rank, i in enumerate(order):
        a[i] = rank
    return a


def probe(K, rows, amp, B, mode):
    a = ramp(K, rows, amp)
    entry = a.copy()
    pre = [gap(a, g) for g in (K-1, K, K+1)]
    assert not any(pre), (K,rows,amp,pre)
    p=1
    fees=[]
    while p<K:
        for s in ((1,-1) if mode=='symmetric' else (1,)):
            g=K+s*p
            fees.append((g,gap(a,g)))
        p*=B
    F0=sum(abs(v-i) for i,v in enumerate(entry))
    F1=sum(abs(v-i) for i,v in enumerate(a))
    N=len(a)
    return dict(K=K,rows=rows,amp=amp,B=B,mode=mode,N=N,
                F0_NK=round(F0/N/K,3),F1_NK=round(F1/N/K,3),
                W_N=round(sum(f for _,f in fees)/N,4),fees=fees)


if __name__=='__main__':
    for K in (64,256,1024):
        for rows in (16,64,256):
            if K*rows>262144: continue
            for B in (2,4,16):
                for mode in ('positive','symmetric'):
                    print(probe(K,rows,min(rows//2,K//4),B,mode),flush=True)
