"""Deterministic balanced cells with a directed-residue inventory guarantee.

No all-input actual-cost upper. Frozen fixed-seed candidate unchanged.
"""


def candidate(n):
    assert n>=2
    H=(n-1).bit_length();K=1
    while (K+1)*(1<<(K+1))<=H:K+=1
    R=(H+K-1)//K;B=1<<K;gaps={1};cells=[]
    for j in range(H):
        M=1<<(H-j)
        for g in [M,M-1]:
            if 0<g<n:gaps.add(g)
        if j%K:continue
        width=M//2;count=min(R,width)
        for t in range(count):
            lo=width+t*width//count;hi=width+(t+1)*width//count
            target=lo+((1-lo)%B)
            g=target if target<hi else lo
            assert lo<=g<hi
            cells.append(dict(j=j,M=M,t=t,lo=lo,hi=hi,g=g))
            if g<n:gaps.add(g)
    return sorted(gaps,reverse=True),dict(H=H,K=K,R=R,B=B,cells=cells,
        scope='All-N directed power-of-two inventory guarantee ONLY; all-input actual fees unproved.')
