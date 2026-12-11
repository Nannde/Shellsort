"""All-N runner recursion with actual special seeds and explicit final cleanup.

Two different fixed words: compiled seeds (proved baseline), literal seeds
(legal but known potentially expensive). Never mix their W/C/scans.
"""
import json
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_gray_residue_record_compiler import gray_rank


@lru_cache(None)
def program(ell,compiled=True):
    if ell<=1:return ((1,'base',ell,1),) if ell else ()
    C=1<<ell
    h=min(ell-1,max(1,(ell-1).bit_length()))
    H=1<<h
    out=[(H*g,kind,level,H*cap) for g,kind,level,cap in program(ell-h,compiled)]
    # Root node starts with old tail C vacuous. The recursive prefix establishes
    # H-order on every real H-runner, including shorter runners.
    for r in sorted(range(1,H),key=lambda r:gray_rank(r,H)):
        g=H+r
        special=(r==H//2 or r==3*(r&-r))
        if special and compiled:
            powers=[];v=g
            while v<C:powers.append(v);v*=3
            out.extend((v,'special_helper' if v!=g else 'special',ell,H) for v in powers[::-1])
        else:
            out.append((g,'special' if special else 'general',ell,H))
    out.append((1,'cleanup',ell,H))
    return tuple(out)


def run(source,compiled=True):
    n=len(source);ell=(n-1).bit_length();a=list(source);stats=Counter();rootstats=Counter()
    for g,kind,level,H in program(ell,compiled):
        if g>=n:continue
        if kind in ('special','special_helper','general') and level==ell:
            assert all(a[i]<a[i+H] for i in range(n-H))
        if kind=='general' or (compiled and kind in ('special','special_helper')):
            assert all(a[i]<a[i+d] for d in (2*g,3*g) for i in range(max(0,n-d)))
            stats['parent_checks']+=2
        if kind=='cleanup' and level==ell:
            assert all(a[i]<a[j] for i in range(n) for j in range(i+H,n))
        used=set();w=c=0
        for i in range(g,n):
            j=i
            while j>=g:
                c+=1
                if a[j-g]<a[j]:break
                if kind=='general' or (compiled and kind in ('special','special_helper')):
                    assert a[j-g] not in used and a[j] not in used
                    used.update((a[j-g],a[j]))
                a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
        stats['moves']+=w;stats['comparisons']+=c;stats['scans']+=n-g;stats['passes']+=1
        if level==ell:
            rootstats[kind+'_moves']+=w;rootstats[kind+'_C']+=c;rootstats[kind+'_scans']+=n-g
            if kind=='cleanup':assert w<=n*(H-1)
    assert a==list(range(n))
    assert stats['comparisons']<=stats['moves']+stats['scans']
    return dict(n=n,compiled=compiled,**dict(stats),root=dict(rootstats))


def normalized_upper(ell):
    """Safe uniform per-real-key TOTAL bound, valid also for shorter arrays."""
    if ell<=1:return 4*ell
    h=min(ell-1,max(1,(ell-1).bit_length()));H=1<<h
    # At most h special chains, each <=ell+1 matching passes.
    # all general passes <=H, each TOTAL<=3n. Cleanup TOTAL<=2nH.
    return normalized_upper(ell-h)+3*(H+h*(ell+1))+2*H


def main():
    rows=[];stats=Counter();rng=Random(271071)
    for n in range(2,9):
        for x in permutations(range(n)):
            for mode in (True,False):
                r=run(x,mode)
                if mode:assert r['moves']+r['comparisons']+r['scans']<=n*normalized_upper((n-1).bit_length())
                stats['exhaustive_histories']+=1
                for k in ('moves','comparisons','scans','parent_checks'):stats[k]+=r.get(k,0)
    for n in (9,17,31,33,65,127,129,257,513):
        for _ in range(2):
            x=list(range(n));rng.shuffle(x)
            for mode in (True,False):rows.append(run(x,mode))
    # Compile capacity words once but check every shorter n in a range.
    for ell in range(1,13):
        assert normalized_upper(ell)<=100*(ell+1)**2
    out=dict(counts=dict(stats),larger=rows,
             scope='Two actual fixed words, literal inputs, matching premises and explicit finishing. Compiled baseline O(Nlog^2N); literal special variant has no claimed small move bound.')
    Path(__file__).with_name('scratch-root-oct27-recursive-seed-sorter-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(counts=stats,larger_histories=len(rows),examples=rows[-2:])),flush=True)


if __name__=='__main__':main()
