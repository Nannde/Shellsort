"""Unregistered actual finite Fix(3) word exploration with witness replay.

One query is exact for its fixed word, never a universal asymptotic upper.
Search optimum claims require exhaustive canonical enumeration, not annealing.
"""
from pathlib import Path
from itertools import permutations
from functools import lru_cache
from collections import Counter
import json,random,subprocess,sys,time


class Oracle:
    def __init__(self,N):
        self.N=N
        self.process=subprocess.Popen(
            [str(Path("scratch_root_three_sorted_word_oracle.exe").resolve()),str(N)],
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        ready=self.process.stdout.readline().strip()
        if not ready.startswith("READY "):
            raise RuntimeError(ready)
        self.cache={}
    def evaluate(self,word):
        word=tuple(word)
        if word in self.cache:return self.cache[word]
        self.process.stdin.write(" ".join(map(str,word))+"\n");self.process.stdin.flush()
        answer=self.process.stdout.readline().strip().split()
        if not answer or answer[0]!="EXACT":raise RuntimeError(answer)
        value=dict(W=int(answer[1]),C=int(answer[2]),x=tuple(map(int,answer[3].split(","))))
        assert len(value["x"])==self.N
        assert all(value["x"][i]<value["x"][i+3] for i in range(self.N-3))
        y,w,c=insert(value["x"],word)
        assert y==tuple(range(self.N)) and w==value["W"] and c<=value["C"]
        self.cache[word]=value
        return value
    def close(self):
        self.process.stdin.close()
        self.process.wait(timeout=15)
        assert self.process.returncode==0,self.process.stderr.read()


def insert(x,word):
    a=list(x);W=C=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C


def held_entries(N):
    caps=[len(range(r,N,3)) for r in range(3)]
    left=caps[:];used=[0]*3;x=[0]*N
    def visit(rank):
        if rank==N:yield tuple(x);return
        for r in range(3):
            if left[r]:
                x[r+3*used[r]]=rank;used[r]+=1;left[r]-=1
                yield from visit(rank+1)
                used[r]-=1;left[r]+=1
    yield from visit(0)


def canonical(N,word):
    yes=[False]*N;yes[0]=True
    for i in range(3,N,3):yes[i]=True
    out=[]
    for g in word:
        if not 0<g<N or yes[g]:continue
        out.append(g)
        for i in range(g,N):
            if yes[i-g]:yes[i]=True
        if g==1:break
    if not out or out[-1]!=1:out.append(1)
    return tuple(out)


def verify():
    rng=random.Random(484);checks=0;histories=0
    for N in range(3,10):
        oracle=Oracle(N);xs=list(held_entries(N))
        try:
            for trial in range(40):
                raw=tuple(rng.randrange(1,N) for _ in range(rng.randrange(1,10)))+(1,)
                w=canonical(N,raw);v=oracle.evaluate(w)
                wm=cm=0
                for x in xs:
                    y,W,C=insert(x,w)
                    yy,WW,CC=insert(x,raw)
                    assert y==yy==tuple(range(N)) and W==WW
                    wm=max(wm,W);cm=max(cm,C);histories+=1
                assert (v["W"],v["C"])==(wm,cm)
                checks+=1
        finally:oracle.close()
    result=dict(fixed_word_ALL_entry_optima=checks,literal_histories=histories,
                status="finite oracle independently checked")
    Path("scratch-root-three-sorted-oracle-verification.json").write_text(
        json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result),flush=True)


def explore(N,rng):
    oracle=Oracle(N);best=None;bw=None
    pool=[g for g in range(2,N) if g%3]
    baseline=[];g=1
    while g<N:baseline.append(g);g*=2
    try:
        for restart in range(14):
            current=(canonical(N,reversed(baseline)) if not restart else
                     canonical(N,rng.sample(pool,min(len(pool),rng.randrange(1,12)))+[1]))
            value=oracle.evaluate(current)["W"]
            for t in range(600):
                candidate=list(current[:-1])
                move=rng.randrange(4)
                if move==0 and candidate:del candidate[rng.randrange(len(candidate))]
                elif move==1 and len(candidate)>1:
                    i,j=rng.sample(range(len(candidate)),2);candidate[i],candidate[j]=candidate[j],candidate[i]
                elif move==2 and candidate:candidate[rng.randrange(len(candidate))]=rng.choice(pool)
                else:candidate.insert(rng.randrange(len(candidate)+1),rng.choice(pool))
                candidate=canonical(N,candidate+[1]);v=oracle.evaluate(candidate)["W"]
                temperature=.5*(1-t/600)+.01
                import math
                if v<=value or rng.random()<math.exp(min(0,(value-v)/temperature)):
                    current=candidate;value=v
                if best is None or value<best or (value==best and len(current)<len(bw)):
                    best=value;bw=current
        result=dict(N=N,W=best,W_over_N=best/N,word=bw,
                    C_for_same_word=oracle.evaluate(bw)["C"],
                    witness=oracle.evaluate(bw)["x"],exact_fixed_words=len(oracle.cache),
                    status="heuristic candidate; no all-word optimum claim")
        print(json.dumps(result),flush=True)
        return result
    finally:oracle.close()


if __name__=="__main__":
    if sys.argv[1:]==["verify"]:verify()
    else:
        rng=random.Random(4841)
        ans=[explore(int(N),rng) for N in sys.argv[1:]]
        Path("scratch-root-three-sorted-word-search.json").write_text(
            json.dumps(ans,indent=2),encoding="utf-8")
