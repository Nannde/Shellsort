"""Closed-profile infinite-family actual bit-reversal macroband lower."""


def bitreverse_order(H):
    assert H >= 1 and H & (H-1) == 0
    if H == 1:
        return [0]
    smaller = bitreverse_order(H//2)
    return [2*d for d in smaller]+[2*d+1 for d in smaller]


def profile(H):
    return [H-1-d for d in bitreverse_order(H)]


def check(H):
    order, P = bitreverse_order(H), profile(H)
    left, right = [2*p+1 for p in P], [2*p for p in P]
    assert sorted(left+right) == list(range(2*H))
    m = H//2
    moves = even_moves = odd_moves = 0
    odd_first = False
    half = profile(m) if m else []
    for d in order:
        if d % 2:
            if not odd_first:
                assert d == 1
                assert [left[2*a] for a in range(m)] == [2*m+p for p in half]
                assert [right[2*a] for a in range(m)] == [3*m+p for p in half]
                assert [left[2*a+1] for a in range(m)] == half
                assert [right[2*a+1] for a in range(m)] == [m+p for p in half]
            first = not odd_first
        for i in range(H-d):
            j = i+d
            successful = left[i] > right[j]
            if d % 2:
                assert successful == (first and i % 2 == 0)
            if successful:
                left[i], right[j] = right[j], left[i]
                moves += 1
                if d % 2:
                    odd_moves += 1
                else:
                    even_moves += 1
        if d % 2:
            odd_first = True
            assert max(left[::2]) < min(right[1::2])
            assert max(left[1::2]) < min(right[::2])
    exponent = H.bit_length()-1
    expected = H+(H//2)*exponent
    assert moves == expected
    if H >= 2:
        assert odd_moves == m
        assert even_moves == 2*(m+(m//2)*(exponent-1))
    assert left == P and right == [H+p for p in P]
    relative_left = [sorted([2*p+1 for p in P]).index(2*p+1) for p in P]
    relative_right = [sorted([2*p for p in P]).index(2*p) for p in P]
    assert relative_left == relative_right == P
    return dict(H=H,moves=moves,even_moves=even_moves,odd_moves=odd_moves,
                formula=expected,closed_profile=True)


if __name__ == '__main__':
    cases = total = 0
    for exponent in range(10):
        result = check(2**exponent)
        cases += 1
        total += result['moves']
        if exponent in (1,2,3,4,8,9):
            print(result)
    print(f'PASS: {cases} complete actual trajectories, {total} successful swaps')
    print('Exact closed recurrence T(2m)=2T(m)+m; no all-input upper asserted.')
