"""Independent tests for the new scratch lifetime theorem only.

Writes only scratch-route-joint-budget-audit.json. No old verifier imported.
All-size proof is in the companion note; finite tests audit implementation.
"""
from fractions import Fraction as F
from itertools import permutations, product
from random import Random
from functools import lru_cache
from pathlib import Path
import importlib.util
import json

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('joint_budget_new',
                    ROOT/'scratch-route-joint-budget-transport.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
rng = Random(539007)
counts = dict(ordinary_histories=0, actual_passes=0,
              signed_drop_histories=0, abstract_supports=0,
              abstract_attainers=0, elementary_inequalities=0,
              long_switch_cases=0, ordinary_calibrations=0)


def compositions(J, total):
    if J == 1:
        yield (total,)
        return
    for a in range(total+1):
        for rest in compositions(J-1, total-a):
            yield (a,)+rest


def transitions(a, g):
    J = len(a)
    r = min(J, (g & -g).bit_length()-1)
    for total in range(sum(a)+1):
        for b in compositions(J, total):
            if a[:r] != b[:r]:
                continue
            if all(sum(b[j:]) <= sum(a[j:]) for j in range(J)):
                yield b


def brute_support(a, word, lam, alpha):
    J = len(a)
    @lru_cache(None)
    def solve(t, state):
        reward = sum(lam[t][j]*state[j] for j in range(J))
        if t == len(word):
            return reward
        return reward+max(alpha[t]*F(sum(state)-sum(nxt), 2*word[t])
                          + solve(t+1, nxt)
                          for nxt in transitions(state, word[t]))
    return solve(0, a)


for J in range(1, 5):
    for case in range(35):
        T = rng.randrange(1, 5)
        word = tuple(rng.randrange(1, 9) for _ in range(T))
        a = tuple(rng.randrange(3) for _ in range(J))
        lam = tuple(tuple(F(rng.randrange(-5,6), rng.randrange(1,4))
                          for j in range(J)) for t in range(T+1))
        alpha = tuple(F(rng.randrange(4), rng.randrange(1,4)) for t in range(T))
        d = mod.lifetime_dual(word, J, lam, alpha)
        direct = brute_support(a, word, lam, alpha)
        bound = sum(F(x)*v for x,v in zip(a, d['value'][0]))
        assert bound == direct
        counts['abstract_supports'] += 1
        assert mod.abstract_attainer(a, d)['objective'] == direct
        counts['abstract_attainers'] += 1


for n in range(2, 7):
    inputs = list(permutations(range(n)))
    words = [(1,), tuple(range(n-1,0,-1)), tuple(range(1,n))]
    words += [tuple(rng.randrange(1,n) for _ in range(rng.randrange(1,6)))
              for _ in range(6)]
    for x in inputs:
        for word in words:
            J = len(mod.ordinary_atoms(x))
            lam = tuple(tuple(F(rng.randrange(-3,4), 2)
                              for j in range(J)) for t in range(len(word)+1))
            alpha = tuple(F(rng.randrange(4), 3) for t in word)
            h = mod.ordinary_history(x, word, lam, alpha)
            assert h['objective'] <= h['bound']
            counts['ordinary_histories'] += 1
            counts['actual_passes'] += len(word)
            prices = tuple(tuple(F(rng.randrange(8), 3) for j in range(J))
                           for t in word)
            drop = sum(sum(p[j]*(a[j]-b[j]) for j in range(J))
                       for p,a,b in zip(prices, h['atoms'], h['atoms'][1:]))
            grad = mod.gradient_switch_bound(h['atoms'][0], prices)
            assert drop <= grad['bound']
            # The signed temporal Abel expression is exactly the same bill.
            checkpoint = [prices[0]]
            checkpoint += [tuple(prices[t][j]-prices[t-1][j] for j in range(J))
                           for t in range(1,len(word))]
            checkpoint += [tuple(-v for v in prices[-1])]
            dd = mod.lifetime_dual(word,J,checkpoint,(0,)*len(word))
            abstract = sum(a*v for a,v in zip(h['atoms'][0],dd['value'][0]))
            assert drop <= abstract <= grad['bound']
            counts['signed_drop_histories'] += 1


# Actual all-size theorem audits at varied unequal physical chain boundaries.
for case in range(100):
    n = rng.randrange(7,80)
    x = list(range(n)); rng.shuffle(x)
    word = tuple(rng.randrange(1,n) for _ in range(20))+(1,)
    J = len(mod.ordinary_atoms(x))
    h = mod.ordinary_history(x,word)
    assert h['output'] == tuple(range(n))
    counts['ordinary_histories'] += 1
    counts['actual_passes'] += len(word)
    # Pay each pass by a genuine increasing active step price.
    prices=[]
    for g in word:
        r=min(J,(g&-g).bit_length()-1)
        prices.append(tuple(F(0) if j<r else F(1,2*g) for j in range(J)))
    drop=sum(sum(p[j]*(a[j]-b[j]) for j in range(J))
             for p,a,b in zip(prices,h['atoms'],h['atoms'][1:]))
    grad=mod.gradient_switch_bound(h['atoms'][0],prices)
    assert sum(h['moves']) <= drop <= grad['bound']
    assert h['comparisons'] <= sum(h['moves'])+h['scans']
    counts['elementary_inequalities'] += 1


# Arbitrarily long signed switching: the exact abstract price is TWO,
# not the sum of the independently positive temporal changes.
long=[]
for T in (2,20,200,2000):
    prices=tuple((F(0),F(0),F(1)) if t%2==0
                 else (F(0),F(1),F(1)) for t in range(T))
    checkpoint=[prices[0]]
    checkpoint += [tuple(prices[t][j]-prices[t-1][j] for j in range(3))
                   for t in range(1,T)]
    checkpoint += [tuple(-v for v in prices[-1])]
    d=mod.lifetime_dual((3,)*T,3,checkpoint,(0,)*T)
    att=mod.abstract_attainer((0,0,1),d)
    analytic=mod.gradient_switch_bound((0,0,1),prices)['bound']
    assert att['objective'] == analytic == 2
    naive=sum(max(F(0),checkpoint[t][j]) for t in range(T+1) for j in range(3))
    long.append(dict(passes=T,exact_abstract=str(att['objective']),
                     initial_gradient_bank=str(analytic),positive_checkpoint_sum=str(naive)))
    counts['long_switch_cases'] += 1


cal_x=tuple(range(7,-1,-1))
cal_word=(7,3,6,2,5,1)
cal_prices=tuple(tuple(F(int(j>=t%3)) for j in range(3)) for t in range(6))
cal_lam=[cal_prices[0]]
cal_lam += [tuple(cal_prices[t][j]-cal_prices[t-1][j] for j in range(3))
            for t in range(1,6)]
cal_lam += [tuple(-v for v in cal_prices[-1])]
cal=mod.ordinary_history(cal_x,cal_word,cal_lam,(0,)*6)
cal_gradient=mod.gradient_switch_bound(cal['atoms'][0],cal_prices)['bound']
cal_positive=sum(max(F(0),c)*sum(cal['atoms'][0][j:])
                 for row in cal_lam for j,c in enumerate(row))
assert (cal['objective'],cal['bound'],cal_gradient,cal_positive)==(F(327,2),296,456,784)
assert cal['moves']==(1,3,0,2,0,0)
assert (cal['comparisons'],cal['scans'])==(26,24)
counts['ordinary_calibrations'] += 1
calibration=dict(input=cal_x,word=cal_word,moves=cal['moves'],
                 comparisons=cal['comparisons'],scans=cal['scans'],
                 actual_signed_bill=str(cal['objective']),
                 preservation_aware_bellman=str(cal['bound']),
                 spatial_gradient_bank=str(cal_gradient),
                 independently_positive_checkpoint_bound=str(cal_positive))


audit = dict(status='PASS', proof_scope='all-size proofs in companion note; '
             'finite tests do not establish ordinary sharpness', counts=counts,
             long_switches=long,ordinary_calibration=calibration,
             final_obligations=['small-gradient representation of 537 local-rank switches',
                                'growing fixed schedule with small all-input initial bank and scans',
                                'unrestricted optimum remains open'])
(ROOT/'scratch-route-joint-budget-audit.json').write_text(
    json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit,ensure_ascii=False,indent=2))
