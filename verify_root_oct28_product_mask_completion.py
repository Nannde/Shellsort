"""Paid endpoint-identical completion of arbitrary coprime product masks."""
from fractions import Fraction
from pathlib import Path
from random import Random
import json


def insertion(x, g):
    W = C = 0
    for i in range(g, len(x)):
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]; j -= g; W += 1
        x[j] = key
    return W, C, max(0,len(x)-g)


def run(x, word):
    total = [0,0,0]
    for g in word:
        f = insertion(x,g)
        total = [a+b for a,b in zip(total,f)]
    return total


def grid(n,A,B):
    out = set(); u = 1
    while u < n:
        v = u
        while v < n:
            out.add(v); v *= B
        u *= A
    return out


def source(n,A,B,m,K):
    R = A**m; v = []
    for i in range(R):
        z = i
        for b in range(K-1,-1,-1):
            q = B**b
            z += q*((B-1)*(R-1)//2 -
                    (B-1)*(pow(B*q,-1,R)*z % R))
        v.append(z-i)
    raw = [i+v[i % R] for i in range(n)]
    assert len(set(raw)) == n
    ranks = {z:i for i,z in enumerate(sorted(raw))}
    return [ranks[z] for z in raw]


def compile_blocks(n,A,B,word):
    alphabet = grid(n,A,B)
    seen = set(); blocks = []
    def acquire(g, block):
        if g >= n or g in seen:
            return
        acquire(A*g,block); acquire(B*g,block)
        block.append(g); seen.add(g)
    for g in word:
        if g not in alphabet:
            blocks.append([g])
            continue
        block = []; acquire(g,block); blocks.append(block)
    assert seen == grid(n,A,B)
    return blocks


def check(A,B,m,K,mode,rng):
    R,P = A**m,B**K; n = 10*R*P+7
    x0 = source(n,A,B,m,K)
    support = grid(n,A,B)
    original = sorted(support,reverse=True)
    if mode == 0:
        original = [1]
    elif mode == 1:
        original.reverse()
    elif mode >= 2:
        original = [g for g in original if g == 1 or rng.randrange(3)==0]
        if mode >= 5:
            original += [R+P, 2*R+P, R+2*P]
        rng.shuffle(original)
        original += [rng.choice(original) for _ in range(3)]
    first = original.index(1)
    trimmed = original[:first+1]
    missing = sorted(support-set(trimmed),reverse=True)
    saturated = trimmed[:-1]+missing+[1]
    blocks = compile_blocks(n,A,B,saturated)
    orig_state=x0[:]; trimmed_state=x0[:]
    original_cost=run(orig_state,original)
    assert run(trimmed_state,trimmed)[0] == original_cost[0]
    assert orig_state == list(range(n))
    sat_state=x0[:]; comp_state=x0[:]
    sc=[0,0,0]; cc=[0,0,0]; boundaries=0
    for g,block in zip(saturated,blocks):
        f=insertion(sat_state,g)
        sc=[a+b for a,b in zip(sc,f)]
        before_w=cc[0]
        for h in block:
            if h in support:
                for parent in (A*h,B*h):
                    assert all(comp_state[i]<comp_state[i+parent]
                               for i in range(n-parent))
            cost=insertion(comp_state,h)
            if h not in support:
                assert cost[0] == 0
            cc=[a+b for a,b in zip(cc,cost)]
        assert comp_state == sat_state
        assert cc[0]-before_w <= f[0]
        boundaries += 1
    assert comp_state == list(range(n))
    assert cc[0] <= sc[0] <= original_cost[0]
    # ell independently from base inverse finite outgoing inversion list.
    center=(B-1)*(A-1)//2
    v=[center-(B-1)*(pow(B,-1,A)*i % A) for i in range(A)]
    ell=sum(v[i]-v[(i+k)%A]>k for i in range(A)
            for k in range(1,max(v)-min(v)+1))
    lower=Fraction(n*m*K*ell,2*A)
    assert cc[0] >= lower
    return dict(A=A,B=B,m=m,K=K,n=n,mode=mode,
                original_cost=original_cost,saturated_cost=sc,compiled_cost=cc,
                lower_numerator=lower.numerator,lower_denominator=lower.denominator,
                original_passes=len(original),compiled_passes=sum(map(len,blocks)),
                refinement_boundaries=boundaries)


def main():
    rng=Random(281034)
    rows=[check(A,B,m,K,mode,rng)
          for A,B,m,K in [(2,3,3,2),(3,2,2,3),(4,3,2,2),
                          (5,2,2,2),(4,9,2,1),(6,5,2,1)]
          for mode in range(8)]
    result=dict(status="PASS",histories=len(rows),
                refinement_boundaries=sum(r["refinement_boundaries"] for r in rows),
                compiled_passes=sum(r["compiled_passes"] for r in rows),
                rows=rows)
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"}))


if __name__=="__main__":
    main()
