"""UNREGISTERED fixed dyadic-priority word on ALL translated D_K intervals."""
from fractions import Fraction as F
import json

def word(H):
    M=1<<(H-1).bit_length()
    return tuple(x for level in range(M.bit_length()-1,-1,-1) for x in range((1<<level)-1,M,1<<(level+1)) if x<H)

def cost(H,l,K):
    width=K;start=l;paid=0;events=[]
    for d in word(H):
        if not start<=d<start+width:continue
        a=d-start;fee=width-a;paid+=fee
        J=max(width-2*a-1,2*a-width,0)
        events.append((start,width,d,fee,J))
        if width-2*a-1>0:start+=2*a+1
        width=J
    assert width==0
    return paid,events

for H in (8,16,32,64,128,256):
    best=(F(0),None)
    for K in range(1,H+1):
        for l in range(H-K+1):
            w,events=cost(H,l,K)
            if F(w,K)>best[0]:best=(F(w,K),(l,K,w,events))
    print(json.dumps(dict(H=H,maxRatio=str(best[0]),witness=best[1])),flush=True)
