"""Exact cap-extreme optimization of the registered 505 concave-fee ledger.

All prefixes, live loads, entries and lcm credits refer to the SAME input
and fixed gap word. The fee changes in the analysis; the schedule does not.
"""
from fractions import Fraction as F
from scratch_root_live_gap_clock_cover import shared_history


def cap_table(n,k):
    if n<2 or not 1<=k<n:raise ValueError('2<=size and 1<=cap<size required')
    return tuple(F(min(delta,k)) for delta in range(n))


def cap_mixture(phi):
    phi=tuple(map(F,phi));n=len(phi)
    if n<2 or phi[0]!=0 or phi[1]!=1:raise ValueError('normalized fee phi(0)=0, phi(1)=1 required')
    slopes=[phi[i]-phi[i-1] for i in range(1,n)]
    if any(a<0 for a in slopes) or any(a<b for a,b in zip(slopes,slopes[1:])):
        raise ValueError('nondecreasing concave fee required')
    extended=slopes+[F(0)]
    weights={k:extended[k-1]-extended[k] for k in range(1,n)}
    assert sum(weights.values(),F(0))==1
    assert all(a>=0 for a in weights.values())
    assert all(sum((weights[k]*min(delta,k) for k in weights),F(0))==phi[delta] for delta in range(n))
    return weights


def bound(x,word,phi):
    history=shared_history(x,word,phi)
    # A complete legal full word has a coefficient1 for every paid gap;
    # vacuous gaps contribute zero. All cap fees dominate actual moves.
    source=history.get('entry_upper',F(0))
    credit=history.get('intersection_credit',F(0))
    value=history['initial']-history['terminal']+source-credit
    moves=sum(row['W'] for row in history['rows'])
    assert value>=moves
    return dict(value=value,moves=moves,history=history)


def optimal_bound(x,word,max_size=64):
    n=len(x);word=tuple(word)
    if n<2:return dict(status='TRIVIAL',value=F(0),cap=None)
    if n>max_size:return dict(status='UNKNOWN',reason='exact multi-cap analysis work budget',value=None)
    rows=[dict(cap=k,**bound(x,word,cap_table(n,k))) for k in range(1,n)]
    best=min(rows,key=lambda row:(row['value'],row['cap']))
    return dict(status='EXACT_CONCAVE_FEE_OPTIMUM',value=best['value'],cap=best['cap'],
                moves=best['moves'],rows=rows,
                scope='complete 505 entry/refund ledger, not optimal gap schedule or optimal running time')
