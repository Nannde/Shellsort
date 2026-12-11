"""Exact finite scan optimization over chronological fundamental acquisitions.

No descending-order restriction. State limits return UNKNOWN, never optimal.
This is a construction probe, not an asymptotic result.
"""
from functools import lru_cache
from pathlib import Path
import json
import time


def solve(n, state_limit=200000, seconds=15):
    mask=(1<<n)-1
    deadline=time.monotonic()+seconds
    choice={}
    calls=0
    def held(S,k):
        return k>=n or (S>>k)&1
    @lru_cache(None)
    def dp(S):
        nonlocal calls
        calls+=1
        if calls>state_limit or time.monotonic()>deadline:
            raise TimeoutError
        if S&2:
            return 0
        best=None
        for g in range(1,n):
            if held(S,g) or not held(S,2*g) or not held(S,3*g):
                continue
            # All kg, k>=2, are already held, so this is exact closure.
            new=(S|(S<<g))&mask
            v=n-g+dp(new)
            if best is None or (v,g)<best:
                best=(v,g)
        assert best is not None
        choice[S]=best[1]
        return best[0]
    try:
        bill=dp(1)
    except TimeoutError:
        return dict(n=n,status="UNKNOWN",states=calls)
    S=1; word=[]
    while not S&2:
        g=choice[S];word.append(g);S=(S|(S<<g))&mask
    assert S==mask and sum(n-g for g in word)==bill
    return dict(n=n,status="OPTIMAL_IN_FUNDAMENTAL_MODEL",states=calls,
                scan=bill,total_upper=3*bill,word=word)


def validate(row):
    n=row["n"];S={0};checks=[]
    for g in row["word"]:
        assert g not in S and all(k>=n or k in S for k in (2*g,3*g))
        old=S.copy()
        # Independent repeated positive-sum closure; not the DP bit update.
        S.add(g)
        for k in range(g,n):
            if k-g in S:
                S.add(k)
        assert S==old|{a+g for a in old if a+g<n}
        checks.append(dict(g=g,parent2=(2*g in old or 2*g>=n),
                           parent3=(3*g in old or 3*g>=n)))
    assert S==set(range(n))
    return checks


def main():
    rows=[]
    for n in [4,6,8,10,12,14,16,18,20,22,24,26,28,30,32]:
        r=solve(n)
        if r["status"]!="UNKNOWN":
            r["parents"]=validate(r)
        rows.append(r)
        print(json.dumps({k:v for k,v in r.items() if k!="parents"}),flush=True)
        if r["status"]=="UNKNOWN":
            break
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(dict(scope="finite fundamental scan model only",rows=rows),
                   indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
