"""Exact verification of full cut-LP and integer acquisition optima at N20.

No optimization package or prior checker is imported. Enumerates every
additively closed bit mask directly, not just a discovered set of cuts.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json


def main():
    cert=json.loads(Path('scratch-root-oct28-matching-cut-fractional-certificate.json').read_text())
    n=cert['n'];assert n==20
    full=(1<<n)-1
    def closed(S):
        positives=S&~1
        while positives:
            bit=positives&-positives;g=bit.bit_length()-1
            if ((S<<g)&full)&~S:return False
            positives^=bit
        return True
    def fundamental(S):
        return [g for g in range(1,n) if not S>>g&1
                and all(t>=n or S>>t&1 for t in (2*g,3*g))]
    states=[(m<<1)|1 for m in range(1<<(n-1)) if closed((m<<1)|1)]
    proper=[S for S in states if not S&2]
    assert len(states)==2616 and len(proper)==2615
    primal=list(map(F,cert['primal']))
    assert len(primal)==n-1 and all(x>=0 for x in primal)
    for S in proper:
        assert sum(primal[g-1] for g in fundamental(S))>=1
    value=sum((n-g)*primal[g-1] for g in range(1,n))
    loads=[F(0)]*(n-1);dualvalue=F(0)
    for row in cert['dual']:
        S=row['state'];fg=row['gaps'];weight=F(row['weight'])
        assert S in proper and fg==fundamental(S) and weight>=0
        for g in fg:loads[g-1]+=weight
        dualvalue+=weight
    assert all(loads[g-1]<=n-g for g in range(1,n))
    assert dualvalue==value==F(951,8)==F(cert['value'])
    # Exact integer whole-history search, separate from the LP certificate.
    choices={}
    @lru_cache(None)
    def dp(S):
        assert closed(S)
        if S&2:return 0
        candidates=[]
        for g in fundamental(S):
            # Derive new closure by repeatedly adding g, not the shortcut.
            T=S
            while True:
                U=(T|T<<g)&full
                if U==T:break
                T=U
            candidates.append((n-g+dp(T),g,T))
        best=min(candidates);choices[S]=best[1:]
        return best[0]
    optimum=dp(1);assert optimum==121
    S=1;word=[]
    while not S&2:
        g,S=choices[S];word.append(g)
    assert sum(n-g for g in word)==optimum
    assert optimum-value==F(17,8)
    result=dict(status='PASS',n=n,all_semigroups=len(states),all_proper_cuts=len(proper),
                primal_value=str(value),dual_value=str(dualvalue),dual_rows=len(cert['dual']),
                integer_optimum=optimum,integer_word=word,dp_states=dp.cache_info().currsize,
                additive_gap=str(optimum-value),ratio=str(F(optimum)/value),
                scope='Exact finite relaxation gap only; no asymptotic integrality-gap claim')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':main()
