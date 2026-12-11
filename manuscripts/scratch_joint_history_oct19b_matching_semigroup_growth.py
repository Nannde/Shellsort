"""Fresh constructive growth: smallest legal all-input matching gap first."""
from math import log


def construct(n,offset=0):
    held=bytearray(n)
    held[0]=1
    gaps=[]
    while not held[1]:
        candidates=[]
        for g in range(1,n):
            if not held[g] and (2*g>=n or held[2*g]) and (3*g>=n or held[3*g]):
                candidates.append(g)
                if len(candidates)>offset:break
        assert candidates
        g=candidates[min(offset,len(candidates)-1)]
        gaps.append(g)
        for v in range(g,n):
            held[v]|=held[v-g]
    return gaps


if __name__=='__main__':
    for n in (16,32,64,128,256,512,1024,2048,4096,8192,16384):
        gaps=construct(n)
        pratt=[2**a*3**b for a in range(n.bit_length())
               for b in range(n.bit_length()) if 2**a*3**b<n]
        print(dict(N=n,gaps=len(gaps),pratt=len(pratt),
                   budget=sum(n-g for g in gaps),
                   normalized_budget=sum(n-g for g in gaps)/(n*log(n)**2),
                   nonmonotone=sum(b>a for a,b in zip(gaps,gaps[1:])),
                   word=gaps if n<=128 else None),flush=True)
