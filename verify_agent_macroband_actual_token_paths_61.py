"""Closed actual token paths in both median macroband quadratic inputs."""

from verify_agent_macroband_median_parity_lower_61 import median_order, parity_input


def check(H, upper=False):
    M, parity = H//2, int(upper)
    left, right = parity_input(H, upper)
    initial = left+right
    actual = list(initial)
    paths = {rank: [p] for p, rank in enumerate(actual)}
    completed = 0
    swaps = 0
    for diagonal in median_order(H, upper):
        active_phase = diagonal % 2 == parity
        if active_phase:
            d = diagonal//2
            assert d == completed
        for i in range(H-diagonal):
            j = H+i+diagonal
            if actual[i] > actual[j]:
                a, b = actual[i], actual[j]
                assert active_phase and i % 2 == 0
                actual[i], actual[j] = b, a
                paths[a].append(j)
                paths[b].append(i)
                swaps += 1
        if active_phase:
            for t in range(2*M):
                rank = 3*M-1-t
                last = min(t, 2*M-1-t)
                expected_moves = min(d+1, last+1)
                assert len(paths[rank])-1 == expected_moves
                if d <= last:
                    if (t-d) % 2 == 0:
                        active_index = (t+d)//2
                        expected_position = H+2*active_index+parity
                    else:
                        active_index = (t-d-1)//2
                        expected_position = 2*active_index
                    assert paths[rank][-1] == expected_position
            completed += 1
    active_lengths = []
    for t in range(2*M):
        rank = 3*M-1-t
        path = paths[rank]
        moves = min(t, 2*M-1-t)+1
        assert len(path)-1 == moves
        assert len(path) == len(set(path))
        assert all((a<H) != (b<H) for a, b in zip(path, path[1:]))
        left_visits = [p//2 for p in path if p<H]
        right_visits = [(p-H-parity)//2 for p in path if p>=H]
        assert all(a>b for a,b in zip(left_visits,left_visits[1:]))
        assert all(a<b for a,b in zip(right_visits,right_visits[1:]))
        active_lengths.append(moves)
    for rank in list(range(M))+list(range(3*M,4*M)):
        assert len(paths[rank]) == 1
    expected = list(range(1,M+1))+list(range(M,0,-1))
    assert active_lengths == expected
    assert sum(active_lengths) == M*(M+1) == 2*swaps
    assert swaps == M*(M+1)//2
    long_rank = 2*M
    assert len(paths[long_rank])-1 == M
    return dict(H=H, upper=upper, swaps=swaps, max_token_moves=M,
                active_total_moves=sum(active_lengths),
                long_rank=long_rank, long_path=paths[long_rank])


if __name__ == '__main__':
    cases = swaps = 0
    for exponent in range(1,9):
        H = 2**exponent
        for upper in (False,True):
            result = check(H,upper)
            cases += 1
            swaps += result['swaps']
            if H in (4,8,16):
                print(result)
    print(f'PASS: {cases} actual macroband trajectories, {swaps} successful swaps')
    print('Closed self-avoiding actual paths; token lengths are linear for both median preorders.')
