"""Actual insertion moves for the retained class <q, a*q-1, b*q+1>.

No state-graph enumeration or file writes.  The uniform all-edge cubic
dual and a real packed cycle give matching leading MOVE density.  Prefix
acquisition and scans remain paid.  Fixed-a,b asymptotics are not uniform
when those parameters also grow; the finite formulas remain valid.
"""
from fractions import Fraction as F
from scratch_root_deterministic_rank_state_cooling import moment, held_profile
from scratch_root_bounded_queue_three_generator_energy import (
    _parameters, packed_rank_cycle, finite_packed_source,
)


def insertion_sandwich(q, a=2, b=2):
    r, cap, g = _parameters(q, a, b)
    height = F(r*g, cap)
    upper = (height/6 + height/(4*q) + F(cap, 12)
             + F(3*(q-1), 4) + F((q-1)*(q-2), 12*height))
    lower = max(F(0), height/6-height/q-F(cap, 8)-(q-1))
    return dict(status='PROVED_ACTUAL_INSERTION_SANDWICH', q=q, a=a, b=b,
                generators=(q, r, g), capacity=cap, height=height,
                move_density_lower=lower, move_density_upper=upper,
                leading_coefficient=F(a*b, 6*cap),
                scope='ALL finite retained inputs W_1<=N*upper; '
                      'packed actual rank cycle has density>=lower; prefix paid')


def insertion_dual(state, a=2, b=2):
    q = len(state)
    data = insertion_sandwich(q, a, b)
    if any(type(v) is not int or v < 0 for v in state):
        raise ValueError('nonnegative integer rank counts required')
    H = data['height']
    boundary = [s+q*v for s, v in enumerate(state)]
    mean = F(sum(boundary), q)
    centered = [v-mean for v in boundary]
    return ((F(1, 2)-F(q-2, 2*H))*moment(state)
            + sum(v**3 for v in centered)/(6*q*H))


def smaller_endpoint_fee(state, residue):
    q = len(state)
    if not 0 <= residue < q:
        raise ValueError('invalid active residue')
    # This equals the literal binary LOW-set fee for the complete 1 pass.
    return sum(max(0, state[residue]-state[s]+int(s < residue))
               for s in range(q) if s != residue)


def checked_insertion_edge(state, residue, a=2, b=2):
    data = insertion_sandwich(len(state), a, b)
    gens = data['generators']
    if not held_profile(state, gens):
        raise ValueError('entry rank ideal violates retained orders')
    if not 0 <= residue < len(state):
        raise ValueError('invalid active residue')
    raw = tuple(v+int(i == residue) for i, v in enumerate(state))
    if not held_profile(raw, gens):
        raise ValueError('rank addition violates retained orders')
    fee = smaller_endpoint_fee(state, residue)
    slack = (data['move_density_upper'] + insertion_dual(raw, a, b)
             - insertion_dual(state, a, b) - fee)
    assert slack >= 0
    return dict(status='PROVED_ACTUAL_INSERTION_EDGE', fee=fee, slack=slack,
                next_state=raw)


def packed_insertion_cycle(q, a=2, b=2, *, max_work=1000000):
    cycle = packed_rank_cycle(q, a, b, max_work=max_work)
    if cycle['status'] != 'EXACT_REAL_PACKED_RANK_CYCLE':
        return dict(status='UNKNOWN', cycle=None, density=None,
                    reason=cycle['reason'])
    fees = tuple(smaller_endpoint_fee(state, residue)
                 for state, residue, after, energy in cycle['cycle'])
    density = F(sum(fees), q)
    data = insertion_sandwich(q, a, b)
    assert data['move_density_lower'] <= density <= data['move_density_upper']
    for state, residue, after, energy in cycle['cycle']:
        checked_insertion_edge(state, residue, a, b)
    return dict(status='EXACT_ACTUAL_INSERTION_PACKED_CYCLE',
                density=density, fees=fees, cycle=cycle,
                height=cycle['height'], **{'scalar': data})


def inversion_count(x):
    """Fenwick count on an already ordinary rank permutation; no sorting."""
    n = len(x)
    if any(type(v) is not int or not 0 <= v < n for v in x) or len(set(x)) != n:
        raise ValueError('ordinary rank permutation required')
    tree = [0]*(n+1)
    total = 0
    for v in reversed(x):
        j = v
        while j:
            total += tree[j]
            j -= j & -j
        j = v+1
        while j <= n:
            tree[j] += 1
            j += j & -j
    return total


def finite_insertion_source(n, q, a=2, b=2, *, max_size=1000000,
                            max_work=1000000):
    src = finite_packed_source(n, q, a, b, max_size=max_size, max_work=max_work)
    if src['status'] != 'EXACT_ORDINARY_PACKED_SOURCE':
        return dict(status='UNKNOWN', input=None, moves=None, reason=src['reason'])
    cycle = packed_insertion_cycle(q, a, b, max_work=max_work)
    assert cycle['status'] == 'EXACT_ACTUAL_INSERTION_PACKED_CYCLE'
    data = cycle['scalar']
    W = inversion_count(src['input'])
    lower = src['repeated_cycles']*q*cycle['density']
    upper = n*data['move_density_upper']
    assert lower <= W <= upper
    return dict(status='EXACT_FINITE_ACTUAL_INSERTION_SOURCE', input=src['input'],
                moves=W, lower=lower, upper=upper, Q=src['Q'],
                actual_rankspan_sum=F(src['Q'], 2), excess_refund=F(src['Q'], 2)-W,
                repeated_cycles=src['repeated_cycles'],
                bridge_length=src['bridge_length'], cycle_density=cycle['density'],
                scope='SAME ordinary source, real final1 moves and rankspan refund')


def divisor_insertion_bound(n, divisor, q, a=2, b=2):
    if any(type(v) is not int for v in (n, divisor)) or n < 1 or divisor < 1:
        raise ValueError('positive length and divisor required')
    data = insertion_sandwich(q, a, b)
    W = n*data['move_density_upper']
    scans = max(0, n-divisor)
    return dict(status='PROVED_ACTUAL_DIVISOR_INSERTION_BOUND',
                held_generators=tuple(divisor*s for s in data['generators']),
                moves_upper=W, comparisons_upper=W+scans, scans=scans,
                total_upper=2*W+2*scans,
                scope='actual divisor pass on ALL held inputs; entry fee separate')
