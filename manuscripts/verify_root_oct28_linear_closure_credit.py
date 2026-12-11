"""Exact rational primal/dual audit; no numerical optimizer is used."""
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json

N=12
FULL=(1<<N)-1


def transitions(S):
    if S&2:return []
    return [(g,(S|S<<g)&FULL) for g in range(1,N)
            if not S>>g&1 and all(k>=N or S>>k&1 for k in (2*g,3*g))]


def states():
    words={1:[]};q=deque([1])
    while q:
        S=q.popleft()
        for g,T in transitions(S):
            if T not in words:
                words[T]=words[S]+[g];q.append(T)
    return words


def check_prefix(word):
    S={0}
    for g in word:
        assert g not in S
        assert all(k>=N or k in S for k in (2*g,3*g))
        S.add(g)
        for k in range(g,N):
            if k-g in S:S.add(k)
    return sum(1<<k for k in S)


def optimum(kind):
    @lru_cache(None)
    def dp(S):
        if S&2:return 0
        return min((1 if kind=="passes" else N-g)+dp(T)
                   for g,T in transitions(S))
    return dp(1)


def certify(kind, primal, dual, words):
    # Dual entries: weight, reachable pre-state, chosen gap.
    fee=lambda g:F(1 if kind=="passes" else N-g)
    inequalities=0
    for S in words:
        for g,T in transitions(S):
            indices=[i for i in range(1,N) if (T^S)>>i&1]
            assert sum(primal[i-1] for i in indices)<=fee(g)
            inequalities+=1
    coverage=[F(0)]*(N-1); bound=F(0);witnesses=[]
    for weight,S,g in dual:
        assert weight>=0 and S in words
        assert check_prefix(words[S])==S
        Ts={h:T for h,T in transitions(S)}
        assert g in Ts
        removed=[i for i in range(1,N) if (Ts[g]^S)>>i&1]
        for i in removed:coverage[i-1]+=weight
        bound+=weight*fee(g)
        witnesses.append(dict(weight=str(weight),prefix=words[S],
                              gap=g,newly_held=removed,price=str(fee(g))))
    # Equality is essential: this also controls arbitrary NEGATIVE weights.
    assert coverage==[F(1)]*(N-1)
    assert bound==sum(primal)
    return dict(kind=kind,linear_optimum=str(bound),
                actual_model_optimum=optimum(kind),
                primal=[str(x) for x in primal],
                checked_transition_inequalities=inequalities,dual=witnesses)


def main():
    words=states()
    passes=certify("passes",list(map(F,[
        "1","2/3","1/3","2/3","1/3","1","1/3","2/3","1/3","0","0"])),
        [(F(a),S,g) for a,S,g in [
            ("1",4093,1),("2/3",4057,2),("1/3",1,6),
            ("1/3",3953,2),("1",3681,3),("2/3",273,6),
            ("1/3",2889,4),("2/3",1441,4),("1/3",1365,5)]],words)
    scans=certify("scans",list(map(F,[11,8,5,6,2,6,2,4,2,0,0])),
        [(F(a),S,g) for a,S,g in [
            ("1",4093,1),("1/2",4057,2),("1/2",3925,3),
            ("1/2",1,8),("1/2",3681,3),("1/2",3537,2),
            ("1/2",273,6),("1/2",2889,4),("1/2",1057,6),
            ("1/2",1441,4)]],words)
    assert passes["actual_model_optimum"]==7
    assert scans["actual_model_optimum"]==51
    record=dict(status="PASS",N=N,reachable_states=len(words),
                scope="finite fixed-linear-potential class only",
                passes=passes,scans=scans)
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(status="PASS",N=N,reachable_states=len(words),
                         linear_pass_bound=passes["linear_optimum"],
                         minimum_passes=7,linear_scan_bound=46,
                         minimum_scans=51,
                         transition_checks=passes["checked_transition_inequalities"]
                         +scans["checked_transition_inequalities"])))


if __name__=="__main__":main()
