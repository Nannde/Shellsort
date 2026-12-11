"""Preselected adaptive periodic masks on actual complete Shellsort words."""

from collections import Counter
from itertools import combinations

from verify_agent_budget_dyadic_router_poonen_limit_61 import routed_word
from verify_agent_dyadic_router_growing_mesh_lower_61 import binary_pass, binary_inv, largest_mesh
from verify_agent_nearhalf_phase_union_transport_61 import signed_residue, tagged_pass


def sumset(X, Y, d):
    return {(x+y) % d for x in X for y in Y}


def connector_sumset(residues, k, d):
    S = layer = {0}
    for _ in range(k):
        layer = sumset(layer, residues, d)
        S |= layer
    return S


def adaptive_mask(d, S, D):
    doubled = sumset(S, S, d)
    t = len(doubled)
    assert d >= 8*t and 16*t*D <= d
    u = d//(2*t)-4*D
    U = set(range(u))
    E = set(range(-D, D+1))
    A = sumset(sumset(U, S, d), E, d)
    collision = sumset(sumset(U, doubled, d), range(-2*D, 2*D+1), d)
    V = set(range(d))-collision
    assert 8*t*len(U) >= d
    assert 2*len(V) >= d
    assert 16*t*len(U)*len(V) >= d*d
    assert sumset(sumset(U, S, d), E, d) <= A
    assert not sumset(sumset(V, {-s for s in S}, d), E, d) & A
    return U, V, A, t


def rank_refinement(binary):
    cutoff = binary.count(0)
    lo, hi = 0, cutoff
    ranks = []
    for bit in binary:
        if bit:
            ranks.append(hi)
            hi += 1
        else:
            ranks.append(lo)
            lo += 1
    assert sorted(ranks) == list(range(len(binary)))
    return ranks, cutoff


def numerical_pass(ranks, cutoff, q):
    moves = crossing = 0
    for i in range(q, len(ranks)):
        p = i
        while p >= q and ranks[p-q] > ranks[p]:
            crossing += (ranks[p-q] >= cutoff) != (ranks[p] >= cutoff)
            ranks[p-q], ranks[p] = ranks[p], ranks[p-q]
            p -= q
            moves += 1
    return moves, crossing


def trajectory(n, d, gaps, connectors, beta, totals, fixed_half_fails=True):
    gaps = sorted(set(gaps) | set(connectors), reverse=True)
    connectors = set(connectors)
    assert gaps[-1] == 1 and max(gaps) < n
    prefix = [q for q in gaps if q >= beta]
    assert connectors <= set(prefix)
    G = min(connectors)
    k = (n-1)//G
    residues = {signed_residue(q, d) for q in connectors}
    S = connector_sumset(residues, k, d)
    D = sum(((n-1)//q)*abs(signed_residue(q, d))
            for q in prefix if q not in connectors)
    U, V, A, t = adaptive_mask(d, S, D)
    E = range(-D, D+1)
    half = set(range(d//2))
    half_U = {r for r in range(d)
              if all((r+s+e) % d in half for s in S for e in E)}
    half_V = {r for r in range(d)
              if all((r-s+e) % d not in half for s in S for e in E)}
    if fixed_half_fails:
        assert not half_U or not half_V
    high = [int(p % d in A) for p in range(n)]
    tags = list(range(n))
    ranks, cutoff = rank_refinement(high)
    bg_phase = [0]*n
    connector_phase = [0]*n
    steps = [0]*n
    for q in prefix:
        old = [0]*n
        for p, tag in enumerate(tags):
            old[tag] = p
        moves, crossings = numerical_pass(ranks, cutoff, q)
        binary_crossings = tagged_pass(tags, high, q)
        assert crossings == binary_crossings
        assert [int(rank >= cutoff) for rank in ranks] == [high[tag] for tag in tags]
        rho = signed_residue(q, d)
        for p, tag in enumerate(tags):
            delta = p-old[tag]
            assert delta % q == 0
            net = delta//q
            assert abs(net) <= (n-1)//q
            assert (net >= 0 if high[tag] else net <= 0)
            if q in connectors:
                steps[tag] += abs(net)
                connector_phase[tag] += net*rho
                assert steps[tag] <= k
                assert (connector_phase[tag] if high[tag]
                        else -connector_phase[tag]) % d in S
            else:
                bg_phase[tag] += net*rho
                assert abs(bg_phase[tag]) <= D
            assert (p-tag-bg_phase[tag]-connector_phase[tag]) % d == 0
        totals['actual_rank_prefix_passes'] += 1
        totals['actual_rank_prefix_moves'] += moves
        totals['prefix_threshold_crossings'] += crossings
    binary = [high[tag] for tag in tags]
    for p, bit in enumerate(binary):
        if p % d in U:
            assert bit == 1
        if p % d in V:
            assert bit == 0
    middle = n//2
    H_U = sum(p % d in U for p in range(middle))
    L_V = sum(p % d in V for p in range(middle, n))
    assert H_U >= (n//(2*d))*len(U)
    assert L_V >= (n//(2*d))*len(V)
    assert sum(binary[:middle]) >= H_U
    assert sum(1-bit for bit in binary[middle:]) >= L_V
    inventory = binary_inv(binary)
    assert inventory >= H_U*L_V
    assert 16*t*inventory >= (n//(2*d))**2*d*d
    if n % (2*d) == 0:
        assert 64*t*inventory >= n*n
    paid = 0
    previous = inventory
    for q in gaps:
        if q >= beta:
            continue
        crossings = binary_pass(binary, q)
        current = binary_inv(binary)
        assert previous-current == q*crossings
        previous = current
        paid += crossings
        totals['all_gap_tail_passes'] += 1
    assert binary == [0]*cutoff + [1]*(n-cutoff)
    assert beta*paid >= inventory >= H_U*L_V
    totals['actual_adaptive_source_trajectories'] += 1
    totals['tail_threshold_crossings'] += paid
    totals['fixed_half_mask_failures'] += int(not half_U or not half_V)
    totals['connector_tag_steps'] += sum(steps)
    totals['nonaligned_cases'] += int(n % (2*d) != 0)
    totals['general_k_cases'] += int(k > 1)
    print(f'N={n}, d={d}, connectors={len(connectors)}, k={k}, '
          f'|S|={len(S)}, t={t}, D={D}, |U|={len(U)}, |V|={len(V)}, '
          f'physical forced counts={H_U}/{L_V}, actual Inv={inventory}, '
          f'exact tail crossings={paid}')


def exhaustive_small_masks(totals):
    d = 64
    for c1, c2 in combinations(range(1, d), 2):
        S = {0, c1, c2}
        adaptive_mask(d, S, 0)
        totals['arbitrary_phase_mask_cases'] += 1
    for m in (3, 4, 5):
        d = m*m
        S = set(range(m)) | {m*j for j in range(m)}
        assert len(S) == 2*m-1
        assert sumset(S, S, d) == set(range(d))
        for u in range(d):
            assert sumset({u}, sumset(S, S, d), d) == set(range(d))
        totals['additive_basis_obstructions'] += 1


def family_parameters(totals):
    for s in range(7, 11):
        exponent = 2**s
        n = 2**exponent
        K = exponent//s
        d = largest_mesh(n, K)
        h = exponent*exponent//s
        t_bound = (h+1)**2
        assert d >= 128*exponent**4 >= 128*t_bound
        beta = 64*t_bound*(n//d)
        assert beta <= n//2
        D = sum((n-1)//(2**a-1) for a in range(2, exponent)
                if 2**a-1 >= beta)
        assert 16*t_bound*D < d
        assert d*3**K <= n//d < beta
        assert 4*d*d*3**K > n
        totals['original_family_parameter_cases'] += 1
        print(f'family s={s}, log2(N)={exponent}, hmax={h}, '
              f'tbound={t_bound}, log2(d)={d.bit_length()-1}: '
              f'cutoff and background drift certified')


def main():
    totals = Counter()
    exhaustive_small_masks(totals)
    family_parameters(totals)
    for n, d, phases, beta, base in (
        (65536, 256, (128,), 32768, 32768),
        (65536, 256, (128, 1, 73), 32768, 32768),
        (262144, 512, (256, 7, 111), 65536, 131072),
        (262144, 512, (256, 17, 93, 177), 65536, 131072),
        (262144, 512, (256, 3), 65536, 65536),
    ):
        trajectory(n, d, routed_word(n, 0),
                   {base+c for c in phases}, beta, totals)
    trajectory(4097, 257,
               (1542, 1285, 1028, 771, 257, 129, 65, 33, 17, 9, 5, 3, 1),
               (2056+128, 2056+7, 2056+33), 512, totals)
    print('PASS:', ', '.join(f'{name}={count}' for name, count in sorted(totals.items())))


if __name__ == '__main__':
    main()
