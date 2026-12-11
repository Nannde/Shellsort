"""Exact finite threshold reductions and a failed smooth-hole potential."""
from functools import lru_cache
from pathlib import Path
import json
import time


def pratt(n):
    return {2**a*3**b for a in range(n.bit_length())
            for b in range(n.bit_length()) if 2**a*3**b<n}


def closed_word(n, word):
    S={0}
    for g in word:
        assert g<n and g not in S
        assert all(h>=n or h in S for h in (2*g,3*g))
        S.add(g)
        for k in range(g,n):
            if k-g in S:S.add(k)
    assert S==set(range(n))


def minimum_passes(n, state_limit=200000):
    full=(1<<n)-1; choice={};calls=0;deadline=time.monotonic()+15
    @lru_cache(None)
    def dp(S):
        nonlocal calls
        calls+=1
        if calls>state_limit or time.monotonic()>deadline:
            raise TimeoutError
        if S&2:return 0
        options=[]
        for g in range(1,n):
            if S>>g&1 or any(h<n and not S>>h&1 for h in (2*g,3*g)):
                continue
            options.append((1+dp((S|S<<g)&full),g))
        best=min(options);choice[S]=best[1];return best[0]
    try:value=dp(1)
    except TimeoutError:return dict(n=n,status="UNKNOWN",states=calls)
    S=1;word=[]
    while not S&2:
        g=choice[S];word.append(g);S=(S|S<<g)&full
    closed_word(n,word)
    return dict(n=n,status="EXACT_WITHIN_MODEL",passes=value,word=word,
                pratt_passes=len(pratt(n)),states=calls)


def main():
    rows=[minimum_passes(n) for n in range(2,31)]
    assert all(r["status"]!="UNKNOWN" for r in rows)
    restricted=extensions=0
    for r in rows:
        n=r["n"]
        for m in range(2,n+1):
            w=[g for g in r["word"] if g<m]
            closed_word(m,w)
            assert len(w)>=rows[m-2]["passes"]
            restricted+=1
        assert sum(n-g for g in r["word"]) == sum(
            sum(g<m for g in r["word"]) for m in range(2,n+1))
        N=n+5
        # Any redundant high requests can be dropped as they are encountered.
        S={0};lift=[]
        for g in list(range(N-1,n-1,-1))+r["word"]:
            if g in S:continue
            assert all(k>=N or k in S for k in (2*g,3*g))
            lift.append(g);S.add(g)
            for k in range(g,N):
                if k-g in S:S.add(k)
        closed_word(N,lift)
        assert sum(g<n for g in lift)==r["passes"]
        extensions+=1
    # Reachable counter to a tempting unpriced smooth-hole potential.
    n=12;prefix=[8,6,7,4];S={0}
    for g in prefix:
        assert all(k>=n or k in S for k in (2*g,3*g))
        S.add(g)
        for k in range(g,n):
            if k-g in S:S.add(k)
    assert S=={0,4,6,7,8,10,11}
    before=sum(n-h for h in pratt(n) if h not in S)
    g=2;afterS=S|{s+g for s in S if s+g<n}
    after=sum(n-h for h in pratt(n) if h not in afterS)
    assert before-after==13>n-g==10
    closed_word(n,prefix+[2,3,1])
    record=dict(status="PASS",scope="finite fundamental model, not Shellsort optimum",
                exact_sizes=len(rows),restriction_checks=restricted,
                extension_checks=extensions,potential_counter=dict(
                    n=n,prefix=prefix,next_gap=g,removed_smooth=[2,9],
                    potential_drop=before-after,scan=n-g),
                rows=rows)
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in record.items() if k!="rows"}))


if __name__=="__main__":main()
