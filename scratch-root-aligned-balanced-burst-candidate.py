"""A residue-aligned bad family inside the balanced cell layout.

Input-independent alternative constructor; frozen fixed-seed balanced word
unchanged. Count and scan orders agree, actual complexity need not agree.
"""


def parameters(n):
    assert n>=2
    H=(n-1).bit_length();K=1
    while (K+1)*(1<<(K+1))<=H:K+=1
    return H,K,(H+K-1)//K


def candidate(n):
    H,K,R=parameters(n);d=1<<max(1,H//4)
    gaps={1};choices=[]
    for j in range(H):
        M=1<<(H-j)
        for g in [M,M-1]:
            if g<n:gaps.add(g)
        if j%K:continue
        width=M//2;count=min(R,width)
        for t in range(count):
            lo=width+t*width//count;hi=width+(t+1)*width//count
            aligned=((lo+d-1)//d)*d
            g=aligned if aligned<hi else lo
            assert lo<=g<hi
            choices.append(dict(j=j,M=M,t=t,lo=lo,hi=hi,g=g))
            if g<n:gaps.add(g)
    return sorted(gaps,reverse=True),dict(H=H,K=K,R=R,d=d,cells=choices,
        scope='Input-independent residue-aligned BAD family; not the frozen fixed-seed candidate.')
