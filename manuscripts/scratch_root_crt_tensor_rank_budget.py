"""Exact CRT maximum rank variance, actual cycles, and paid prefix atoms.

Pairwise coprime radices, not necessarily prime. Scalar theorems take
O(k) arithmetic operations and no q-array. Expanded witnesses have honest
size/work limits. No file writes, no rank-state graph or optimization
oracle. New suffix prices do not pay the unrestricted acquisition prefix.
"""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from scratch_root_deterministic_rank_state_cooling import moment, held_profile
from scratch_root_divisor_cut_insertion_envelope import cut_insertion_dual


def _parameters(radices):
    ms = tuple(radices)
    if not ms or any(type(m) is not int or m < 2 for m in ms):
        raise ValueError('nonempty integer radices >=2 required')
    running = 1
    for m in ms:
        if gcd(running, m) != 1:
            raise ValueError('radices must be pairwise coprime')
        running *= m
    q = running
    hs = tuple(q+q//m for m in ms)
    return ms, q, hs


def _floor_sqrt(value):
    value = F(value)
    if value < 0:
        raise ValueError('nonnegative rational square required')
    return isqrt(value.numerator//value.denominator)


def _ceil_sqrt(value):
    k = _floor_sqrt(value)
    return k+int(k*k < value)


def tensor_rank_budget(radices):
    ms, q, hs = _parameters(radices)
    V = sum((F(h*h*(m*m-1), 12) for h, m in zip(hs, ms)), F(0))
    root = F(q*q-1, 12)
    span = sum((m-1)*h for m, h in zip(ms, hs))
    genus = F(span-q+1, 2)
    assert genus.denominator == 1
    A = V+F((q-1)*(q-2), 12)
    H = _ceil_sqrt(8*A)
    cubic = F(H, 8)+A/H+F(3*(q-1), 4)
    # The half-genus upper is registered prior art within this project.
    upper = min(cubic, genus/2)
    move_lower = max(F(0), F(_floor_sqrt(V/6))-F(q-1, 2))
    energy_lower = max(F(0), V+root-q*_ceil_sqrt(V/2))
    energy_upper = V-root
    assert 0 <= move_lower <= upper and 0 <= energy_lower <= energy_upper
    return dict(status='PROVED_CRT_TENSOR_RANK_BUDGET', radices=ms, q=q,
                generators=(q,)+hs, maximum_rank_variance=V,
                maximum_rank_moment=(V-root)/2, apery_span=span,
                initial_height=span//q, initial_bridge=q*(span//q),
                genus=int(genus), conductor=span-q+1,
                cubic_height=H, cubic_move_upper=cubic,
                move_density_upper=upper, move_density_lower=move_lower,
                energy_density_upper=energy_upper,
                energy_density_lower=energy_lower,
                scope='ALL finite held inputs, scalar without q-state expansion; '
                      'intrinsic lower has an explicit genuine rank cycle, prefix paid')


def expanded_apery_cycle(radices, *, max_modulus=20000, max_work=1000000):
    data = tensor_rank_budget(radices)
    ms, q = data['radices'], data['q']
    if q > max_modulus or (max_work is not None and q*(len(ms)+q.bit_length()) > max_work):
        return dict(status='UNKNOWN', cycle=None, reason='explicit CRT/cycle budget')
    hs = data['generators'][1:]
    us = [q//m for m in ms]
    inverses = [pow(u, -1, m) for u, m in zip(us, ms)]
    ws = tuple(sum(((s*iv) % m)*h for iv, m, h in zip(inverses, ms, hs))
               for s in range(q))
    assert all((w-s) % q == 0 for s, w in enumerate(ws))
    initial = tuple((w-s)//q for s, w in enumerate(ws))
    assert min(initial) == 0 and held_profile(initial, data['generators'])
    mean = F(sum(ws), q)
    V = sum((w-mean)**2 for w in ws)/q
    assert V == data['maximum_rank_variance']
    order = tuple(sorted(range(q), key=lambda s: ws[s]))
    # Exact insertion fees use a Fenwick tree of already incremented residues.
    tree = [0]*(q+1)
    previous_counts = 0
    fees = []; moments = []
    curM = moment(initial)
    pair_distance = 0
    prefix_w = 0
    for t, s in enumerate(order):
        j = s; below = 0
        while j:
            below += tree[j]; j -= j & -j
        fee = t*initial[s]-previous_counts+below-t
        assert fee >= 0
        fees.append(fee)
        previous_counts += initial[s]
        j = s+1
        while j <= q:
            tree[j] += 1; j += j & -j
        curM += ws[s]-mean-t+F(q-1, 2)
        assert curM >= 0 and curM.denominator == 1
        moments.append(int(curM))
        pair_distance += t*ws[s]-prefix_w
        prefix_w += ws[s]
    assert curM == moment(initial)
    Kcycle = F(2*sum(moments), q)
    assert Kcycle == V+F(q*q-1, 12)-F(pair_distance, q)
    Dcycle = F(sum(fees), q)
    assert data['move_density_lower'] <= Dcycle <= data['move_density_upper']
    assert data['energy_density_lower'] <= Kcycle <= data['energy_density_upper']
    return dict(status='EXACT_CRT_APERY_REAL_CYCLE', initial_state=initial,
                colors=order, fees=tuple(fees), moments=tuple(moments), apery=ws,
                move_density=Dcycle, energy_density=Kcycle,
                pair_distance=pair_distance, height=max(initial), scalar=data)


def checked_tensor_edge(radices, state, residue):
    data = tensor_rank_budget(radices); q = data['q']
    if len(state) != q or not 0 <= residue < q:
        raise ValueError('invalid state or residue')
    raw = tuple(v+int(s == residue) for s, v in enumerate(state))
    if not held_profile(state, data['generators']) or not held_profile(raw, data['generators']):
        raise ValueError('not a true retained rank edge')
    beta = [s+q*v for s, v in enumerate(state)]
    mean = F(sum(beta), q)
    V = sum((v-mean)**2 for v in beta)/q
    assert V <= data['maximum_rank_variance']
    fee = sum(max(0, state[residue]-state[s]+int(s < residue)) for s in range(q))
    H = data['cubic_height']
    slack = (data['cubic_move_upper']+cut_insertion_dual(raw, H)
             -cut_insertion_dual(state, H)-fee)
    assert slack >= 0
    return dict(status='PROVED_TENSOR_ACTUAL_EDGE', fee=fee, slack=slack,
                variance=V)


def finite_tensor_source(n, radices, *, max_size=1000000,
                         max_modulus=20000, max_work=1000000):
    if type(n) is not int or n < 1:
        raise ValueError('positive finite source length required')
    if n > max_size:
        return dict(status='UNKNOWN', input=None, reason='finite source size budget')
    scalar = tensor_rank_budget(radices)
    q = scalar['q']; T = scalar['initial_height']
    if n < q*T:
        return dict(status='EXACT_FINITE_CRT_TENSOR_SOURCE', input=tuple(range(n)),
                    repeated_cycles=0, bridge=q*T, bridge_with_tail=q*(T+1),
                    moves_lower=F(0), energy_lower=F(0),
                    moves_upper=n*scalar['move_density_upper'],
                    energy_upper=n*scalar['energy_density_upper'], scalar=scalar)
    cycle = expanded_apery_cycle(radices, max_modulus=max_modulus, max_work=max_work)
    if cycle['status'] != 'EXACT_CRT_APERY_REAL_CYCLE':
        return dict(status='UNKNOWN', input=None, reason=cycle['reason'])
    data = cycle['scalar']; q = data['q']; initial = cycle['initial_state']
    T = cycle['height']; ell = max(0, n//q-T)
    assert T == scalar['initial_height']
    if n < q*T:
        x = tuple(range(n))
    else:
        x = [None]*n; counts = [0]*q; rank = 0
        for site in range(q*T):
            if site//q < initial[site % q]:
                x[site] = rank; rank += 1; counts[site % q] += 1
        for _ in range(ell):
            for s in cycle['colors']:
                site = s+q*counts[s]
                assert site < n and x[site] is None
                x[site] = rank; rank += 1; counts[s] += 1
        for site in range(n):
            if x[site] is None:
                x[site] = rank; rank += 1
        x = tuple(x)
        assert rank == n
    assert all(x[i] < x[i+g] for g in data['generators'] for i in range(n-g))
    return dict(status='EXACT_FINITE_CRT_TENSOR_SOURCE', input=x,
                repeated_cycles=ell, bridge=q*T, bridge_with_tail=q*(T+1),
                moves_lower=ell*q*cycle['move_density'],
                energy_lower=ell*q*cycle['energy_density'],
                moves_upper=n*data['move_density_upper'],
                energy_upper=n*data['energy_density_upper'], scalar=data)


def prefix_atom_profiles(radices):
    ms, q, hs = _parameters(radices)
    cumulative = 1
    out = []
    for j, m in enumerate(ms, 1):
        cumulative *= m
        d = q//cumulative
        quotient = tensor_rank_budget(ms[:j])
        assert tuple(g//d for g in (q,)+hs[:j]) == quotient['generators']
        out.append(dict(prefix_length=j+1, divisor=d,
                        actual_prefix=(q,)+hs[:j], quotient=quotient))
    return tuple(out)


def paid_sorting_word_bound(n, radices):
    if type(n) is not int or n < 1:
        raise ValueError('positive length required')
    data = tensor_rank_budget(radices)
    prefix = tuple(g for g in data['generators'] if g < n)
    word = prefix+((1,) if n > 1 else ())
    acquisition = 0
    for g in prefix:
        rows, tail = divmod(n, g)
        acquisition += tail*(rows+1)*rows//2+(g-tail)*rows*(rows-1)//2
    scans = sum(n-g for g in word)
    W = acquisition+n*data['move_density_upper']
    return dict(status='PROVED_PAID_CRT_SORTING_WORD', word=word,
                prefix=prefix, acquisition_move_upper=acquisition,
                moves_upper=W, comparisons_upper=W+scans,
                scans=scans, total_upper=2*W+2*scans,
                scope='concrete ALL-N fixed legal sorter; classical acquisition cap '
                      'fully paid, not a claim to improve unrestricted Pratt bound')
