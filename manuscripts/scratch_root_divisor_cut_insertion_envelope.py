"""Shared actual-insertion envelope from all cyclic divisor cuts.

Only q Apéry states are needed, not the exponentially larger rank-ideal
graph.  Rational weights mix genuine retained residue constraints.  A
resource limit or disconnected mix returns UNKNOWN without a move bound.
The prime-product family has a separate O(k) exact arithmetic certificate.
No file writes.  Acquisition and all future scans remain paid.
"""
from fractions import Fraction as F
from heapq import heappop, heappush
from math import gcd, isqrt, prod
from scratch_root_deterministic_rank_state_cooling import moment, held_profile


def _probabilities(q, weights):
    if not isinstance(weights, dict) or not weights:
        raise ValueError('nonempty rational residue probability dictionary required')
    out = {}
    for u, p in weights.items():
        if type(u) is not int or not 1 <= u < q or not isinstance(p, (int, F)):
            raise ValueError('residues 1..q-1 and exact rational weights required')
        p = F(p)
        if p < 0:
            raise ValueError('negative probability')
        if p:
            out[u] = p
    if sum(out.values()) != 1:
        raise ValueError('probabilities must sum exactly to one')
    return out


def _divisors(q):
    small = []; large = []
    for d in range(1, isqrt(q)+1):
        if q % d == 0:
            small.append(d)
            if d*d != q:
                large.append(q//d)
    return tuple(small+large[::-1])


def _price(q, H, A1, A2):
    return (H/6+A1/4+A2/(12*H)+F(3*(q-1), 4)
            +F((q-1)*(q-2), 12*H))


def divisor_cut_capacity(q, gamma):
    """Exact weighted Cayley mincut, evaluated by proper subgroup atoms."""
    if type(q) is not int or q < 2:
        raise ValueError('integer modulus q>=2 required')
    if any(type(u) is not int or not 1 <= u < q or not isinstance(v, (int, F))
           or v < 0 for u, v in gamma.items()):
        raise ValueError('nonnegative exact rational residue capacities required')
    values = {d: sum((F(v) for u, v in gamma.items() if u % d), F(0))/d
              for d in _divisors(q) if d > 1}
    kappa = min(values.values())
    return dict(kappa=kappa, height=(1/kappa if kappa else None),
                divisor_values=values,
                bottlenecks=tuple(d for d, v in values.items() if v == kappa))


def semigroup_insertion_envelope(generators, weights, *, modulus=None,
                                 max_modulus=10000, max_work=1000000):
    gens = tuple(sorted(set(generators)))
    if not gens or any(type(g) is not int or g < 1 for g in gens):
        raise ValueError('positive retained generators required')
    q = min(gens) if modulus is None else modulus
    if type(q) is not int or q < 2 or q not in gens:
        raise ValueError('explicit retained modulus q>=2 must be among generators')
    ps = _probabilities(q, weights)
    unknown = lambda why: dict(status='UNKNOWN', move_bound=None, reason=why)
    if q > max_modulus:
        return unknown('Apéry modulus budget')
    common = q
    for u in ps:
        common = gcd(common, u)
    if common != 1:
        return unknown('selected residue mix is disconnected')
    common = 0
    for g in gens:
        common = gcd(common, g)
    if common != 1:
        return unknown('retained semigroup is not cofinite')
    ws = [None]*q; ws[0] = 0
    todo = [(0, 0)]; work = 0
    while todo:
        v, s = heappop(todo)
        if ws[s] != v:
            continue
        for g in gens:
            work += 1
            if max_work is not None and work > max_work:
                return unknown('Apéry relaxation budget')
            t = (s+g) % q
            if ws[t] is None or v+g < ws[t]:
                ws[t] = v+g
                heappush(todo, (v+g, t))
    assert all(v is not None for v in ws)
    alpha = {u: F(1, ws[u])+F(1, ws[-u]) for u in range(1, q)}
    gamma = {u: p*alpha[u] for u, p in ps.items()}
    cut = divisor_cut_capacity(q, gamma)
    if not cut['kappa']:
        return unknown('zero divisor capacity')
    H = cut['height']
    A1 = sum(p*F(ws[u]*ws[-u], ws[u]+ws[-u]) for u, p in ps.items())
    A2 = sum(p*ws[u]*ws[-u] for u, p in ps.items())
    upper = _price(q, H, A1, A2)
    return dict(status='PROVED_SHARED_DIVISOR_INSERTION_ENVELOPE', q=q,
                generators=gens, apery=tuple(ws), probabilities=ps,
                alpha=alpha, gamma=gamma, **cut, A1=A1, A2=A2,
                move_density_upper=upper, work=work,
                scope='ALL finite held inputs Inv<=N*upper; arbitrary future WORD '
                      'moves paid once by entry inversions; prefix and scans separate')


def cut_insertion_dual(state, height):
    q = len(state)
    if q < 2 or height <= 0 or any(type(v) is not int or v < 0 for v in state):
        raise ValueError('nonnegative counts, q>=2, positive height required')
    beta = [s+q*v for s, v in enumerate(state)]
    mean = F(sum(beta), q)
    return ((F(1, 2)-F(q-2, 2*height))*moment(state)
            +sum((v-mean)**3 for v in beta)/(6*q*height))


def check_shared_edge(envelope, state, residue):
    if envelope.get('status') != 'PROVED_SHARED_DIVISOR_INSERTION_ENVELOPE':
        return dict(status='UNKNOWN', slack=None)
    q = envelope['q']
    if len(state) != q or not 0 <= residue < q:
        raise ValueError('invalid state/residue')
    raw = tuple(v+int(s == residue) for s, v in enumerate(state))
    if not held_profile(state, envelope['generators']) or not held_profile(raw, envelope['generators']):
        raise ValueError('not an actual retained rank edge')
    fee = sum(max(0, state[residue]-state[s]+int(s < residue)) for s in range(q))
    H = envelope['height']
    slack = (envelope['move_density_upper']+cut_insertion_dual(raw, H)
             -cut_insertion_dual(state, H)-fee)
    assert slack >= 0
    return dict(status='PROVED_SHARED_ACTUAL_EDGE', slack=slack, fee=fee)


def check_density_weight_optimality(envelope, divisor_dual):
    """Exact LP dual for maximizing shared density, not for actual cost."""
    if envelope.get('status') != 'PROVED_SHARED_DIVISOR_INSERTION_ENVELOPE':
        return dict(status='UNKNOWN', bound=None)
    q = envelope['q']
    if (not isinstance(divisor_dual, dict) or sum(divisor_dual.values()) != 1
            or any(type(d) is not int or d <= 1 or q % d or not isinstance(y, (int, F))
                   or y < 0 for d, y in divisor_dual.items())):
        raise ValueError('rational probability on divisors d>1 required')
    dual = max(a*sum(F(y, d) for d, y in divisor_dual.items() if u % d)
               for u, a in envelope['alpha'].items())
    if dual != envelope['kappa']:
        return dict(status='NOT_TIGHT', density_upper=dual,
                    candidate=envelope['kappa'])
    return dict(status='PROVED_OPTIMAL_DENSITY_MIX', density=dual,
                height=envelope['height'],
                scope='optimal H among all rational residue mixes at this q and S; '
                      'not the exact ordinary inversion price')


def prime_product_envelope(primes, *, max_prime_checks=1000000):
    """Analytic all-divisor certificate without building q Apéry entries."""
    primes = tuple(primes)
    if not primes or len(set(primes)) != len(primes) or any(type(p) is not int or p < 2 for p in primes):
        raise ValueError('distinct integer primes required')
    work = 0
    for p in primes:
        for d in range(2, isqrt(p)+1):
            work += 1
            if max_prime_checks is not None and work > max_prime_checks:
                return dict(status='UNKNOWN', move_bound=None, reason='primality check budget')
            if p % d == 0:
                raise ValueError('composite parameter')
    q = prod(primes); k = len(primes)
    ds = [1-F(1, p*p) for p in primes]; D = sum(ds)
    H = F(q*q, k)*D
    A1 = q*sum(d*d for d in ds)/D
    A2 = q*q*sum(d*d*(p+1) for d, p in zip(ds, primes))/D
    weights = {q//p: d/D for p, d in zip(primes, ds)}
    gens = (q,)+tuple(q+q//p for p in primes)
    upper = _price(q, H, A1, A2)
    simple_upper = F(q*q, 6)+2*q+1
    assert upper <= simple_upper
    return dict(status='PROVED_PRIME_PRODUCT_SHARED_ENVELOPE', q=q, k=k,
                primes=primes, generators=gens, probabilities=weights,
                height=H, A1=A1, A2=A2, move_density_upper=upper,
                simple_upper=simple_upper,
                every_single_unit_height_lower=F(q*sum(gens[1:]), 2),
                every_single_unit_price_lower=F(k*q*q, 12),
                scope='ALL-N actual insertion upper, all divisor atoms certified analytically; '
                      'unit-method limitation concerns certificate price, not actual cost lower')


def future_word_budget(envelope, n, word):
    if envelope.get('status') not in ('PROVED_SHARED_DIVISOR_INSERTION_ENVELOPE',
                                      'PROVED_PRIME_PRODUCT_SHARED_ENVELOPE'):
        return dict(status='UNKNOWN', bound=None)
    word = tuple(word)
    if type(n) is not int or n < 1 or any(type(g) is not int or not 1 <= g < n for g in word):
        raise ValueError('positive length and legal gaps required')
    reserve = n*envelope['move_density_upper']
    scans = sum(n-g for g in word)
    return dict(status='PROVED_ONE_HISTORY_FUTURE_WORD_BUDGET',
                moves_upper=reserve, comparisons_upper=reserve+scans,
                scans=scans, total_upper=2*reserve+2*scans,
                scope='entry must truly hold generators; original prefix fee separate; '
                      'sharper moves<=reserve-Inv(actual output)')
