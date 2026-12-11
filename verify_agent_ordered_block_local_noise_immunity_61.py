"""Full actual ordered-block orbits with arbitrary large added gap noise."""

from collections import Counter

from verify_agent_budget_dyadic_router_poonen_limit_61 import routed_word
from verify_agent_dyadic_router_growing_mesh_lower_61 import (
    largest_mesh, rank_of_position, binary_pass, binary_inv,
)


def rank_pass(x, q, block_size):
    moves = crosses = guards = 0
    for i in range(q, len(x)):
        p = i
        while p >= q:
            if (p-q)//block_size != p//block_size:
                assert x[p-q] < x[p]
                guards += 1
                break
            if x[p-q] <= x[p]:
                break
            crosses += ((x[p-q] % block_size >= block_size//2)
                        != (x[p] % block_size >= block_size//2))
            x[p-q], x[p] = x[p], x[p-q]
            p -= q
            moves += 1
    return moves, crosses, guards


def trajectory(n, L, K, totals):
    assert n % L == 0 and n > L
    copies = n//L
    d = largest_mesh(L, K)
    assert d >= 128
    beta = 64*(L//d)
    original = set(routed_word(n, K))
    noise = {L, L+1, L+17, L+333, L+L//3, 2*L-1,
             n//2+1, n-1, n-17}
    noise = {q for q in noise if L <= q < n}
    gaps = sorted(original | noise, reverse=True)
    local_word = {q for q in original if q < L}
    assert local_word == set(routed_word(L, K)) | {L-1}
    assert L-1 in local_word
    drift = sum((L-1)//q for q in local_word
                if q >= beta and q % d)
    assert 16*drift < d
    for q in local_word:
        if q >= beta and q % d:
            assert q+1 & q == 0 and q % d == d-1
    local = [rank_of_position(p, L, d) for p in range(L)]
    global_rank = [j*L+r for j in range(copies) for r in local]
    binary = [int(r >= L//2) for r in local]
    local_moves = global_moves = tail_crossings = 0
    inventory = None
    previous = binary_inv(binary)
    for q in gaps:
        if q < beta and inventory is None:
            inventory = previous
            assert inventory >= L*L//64
            for p, bit in enumerate(binary):
                if d//8 <= p % d < 3*d//8:
                    assert bit == 1
                if 5*d//8 <= p % d < 7*d//8:
                    assert bit == 0
        moves, crosses, guards = rank_pass(global_rank, q, L)
        global_moves += moves
        totals['ordered_cross_block_guards'] += guards
        if q >= L:
            assert moves == crosses == 0
            totals['inert_large_passes'] += 1
            if q in noise:
                totals['inert_added_noise_passes'] += 1
        else:
            ref_moves, ref_crosses, _ = rank_pass(local, q, L)
            bin_crosses = binary_pass(binary, q)
            assert ref_crosses == bin_crosses
            assert binary == [int(r >= L//2) for r in local]
            current = binary_inv(binary)
            assert previous-current == q*ref_crosses
            previous = current
            assert moves == copies*ref_moves
            assert crosses == copies*ref_crosses
            local_moves += ref_moves
            totals['all_original_local_passes'] += 1
            if q < beta:
                tail_crossings += ref_crosses
                totals['all_local_tail_passes'] += 1
        for p, r in enumerate(global_rank):
            assert r//L == p//L
            assert r == (p//L)*L+local[p % L]
        totals['actual_global_passes'] += 1
    assert global_rank == list(range(n))
    assert local == list(range(L))
    assert inventory is not None and beta*tail_crossings >= inventory
    assert 4096*tail_crossings >= L*d
    assert global_moves == copies*local_moves
    assert 4096*global_moves >= n*d
    totals['actual_ordered_block_trajectories'] += 1
    totals['actual_global_successful_moves'] += global_moves
    totals['local_tail_crossings'] += tail_crossings
    totals['extra_local_router_cases'] += 1
    print(f'N={n}, L={L}, K={K}, copies={copies}, dL={d}, '
          f'prefix router drift={drift}, local entry Inv={inventory}, '
          f'local tail crossings={tail_crossings}, global actual moves={global_moves}')


def family_parameters(totals):
    for s, numerator, denominator in ((6, 1, 2), (9, 1, 4), (16, 1, 8)):
        exponent = 2**s
        n = 2**exponent
        K = exponent//s
        B = exponent*numerator//denominator
        L = 2**B
        d = largest_mesh(L, K)
        assert d >= 128 and n % L == 0
        assert L**denominator <= n**numerator < (2*L)**denominator
        beta = 64*(L//d)
        assert beta <= L//2
        drift = sum((L-1)//(2**a-1) for a in range(2, B+1)
                    if 2**a-1 >= beta)
        assert 16*drift < d
        assert d*3**K <= L//d < beta
        assert 4*d*d*3**K > L
        totals['original_family_local_parameter_cases'] += 1
        print(f'family s={s}, epsilon={numerator}/{denominator}, '
              f'log2(N)={exponent}, log2(L)={B}, K={K}, '
              f'log2(dL)={d.bit_length()-1}: exact local parameters certified')


def main():
    totals = Counter()
    family_parameters(totals)
    trajectory(65536, 16384, 0, totals)
    trajectory(131072, 65536, 1, totals)
    print('PASS:', ', '.join(f'{name}={count}' for name, count in sorted(totals.items())))


if __name__ == '__main__':
    main()
