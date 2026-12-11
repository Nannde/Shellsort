"""Construct actual fundamental-gap compression words on Fix(q,q+1).

Finite constructive search only. Conductors and parent membership are exact;
no growing order bound or free acquisition of the two entry anchors is claimed.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import time


def initial(q):
    n=q*(q-1)
    raw=bytearray((n+7)//8)
    for i in range(n):
        if i//q>=i%q:
            raw[i//8]|=1<<(i%8)
    return n,int.from_bytes(raw,"little")


def compress(q, samples=256, seed=0, genus_weight=0.4, target_factor=4):
    n,bits=initial(q)
    mask=(1<<n)-1
    rng=random.Random(seed)
    target=math.ceil(target_factor*q*math.log2(q))
    word=[];record=[];start=time.monotonic()
    while (mask^bits).bit_length()>target:
        c=(mask^bits).bit_length()
        raw=bits.to_bytes((n+7)//8,"little")
        def held(k):
            return k>=n or bool(raw[k//8]&(1<<(k%8)))
        candidates=set()
        for _ in range(50*samples):
            g=rng.randrange(1,c)
            if not held(g) and held(2*g) and held(3*g):
                candidates.add(g)
                if len(candidates)>=samples:break
        # Include the canonical minimum fundamental gap for calibration.
        first=next(g for g in range(1,c) if not held(g) and held(2*g) and held(3*g))
        candidates.add(first)
        options=[]
        for g in candidates:
            new=(bits|(bits<<g))&mask
            holes=mask^new
            nc=holes.bit_length()
            genus=holes.bit_count()
            score=-math.log(max(1,nc))-genus_weight*math.log(max(1,genus))
            options.append((score,-nc,-genus,-g,g,new))
        _,_,_,_,g,bits=max(options)
        word.append(g)
        record.append(((mask^bits).bit_length(),(mask^bits).bit_count()))
        assert len(word)<q*q
    return {"q":q,"target_conductor":target,"final_conductor":(mask^bits).bit_length(),
            "passes":len(word),"word":word,"conductor_genus_history":record,
            "seconds":time.monotonic()-start,"seed":seed,"genus_weight":genus_weight}


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--q",type=int,default=256)
    p.add_argument("--samples",type=int,default=256);p.add_argument("--seed",type=int,default=0)
    p.add_argument("--genus-weight",type=float,default=0.4)
    a=p.parse_args()
    print(json.dumps(compress(a.q,a.samples,a.seed,a.genus_weight)),flush=True)
