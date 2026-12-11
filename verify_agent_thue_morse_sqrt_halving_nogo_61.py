"""Exact inverse lemma and all-visible-history witness checks."""

from math import gcd, isqrt


def sign(j):
    return 1 if j.bit_count()%2 == 0 else -1


def inverse_even(m,epsilon):
    assert m >= 16 and m%2 == 0 and epsilon in (-1,1)
    def function(n):
        return n+epsilon*isqrt(2*n)
    lo,hi = 0,2*m+4*isqrt(2*m)+20
    while lo < hi:
        middle = (lo+hi)//2
        if function(middle) <= m:
            lo = middle+1
        else:
            hi = middle
    n = lo-1
    assert function(n) == m
    q = 2*n
    assert q > m and q//2+epsilon*isqrt(q) == m
    return q


def inverse_word(jj,epsilon_at=sign):
    q = [None]*(jj+1)
    q[jj] = 16
    for j in range(jj,1,-1):
        q[j-1] = inverse_even(q[j],epsilon_at(j))
    q[0] = 2*q[1]+1
    n = 4*q[1]
    assert gcd(q[0],q[1]) == 1
    assert all(0<q[j+1]<q[j]<n for j in range(jj))
    assert all(q[j]%2 == 0 for j in range(1,jj+1))
    for j in range(2,jj+1):
        assert q[j-1] > 16
        assert q[j] == q[j-1]//2+epsilon_at(j)*isqrt(q[j-1])
        assert 4*q[j] <= 3*q[j-1]
    return n,q+[8,4,2,1]


def insertion(values,gap):
    values = list(values)
    moves = 0
    for i in range(gap,len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j-gap] > key:
            values[j] = values[j-gap]
            j -= gap
            moves += 1
        values[j] = key
    return values,moves


def witness(m):
    values = [0]*(4*m)
    for block in range(2):
        base = block*2*m
        for a in range(m):
            values[base+2*a] = base+m+a
            values[base+2*a+1] = base+a
    assert sorted(values) == list(range(4*m))
    return values


def main():
    inverse_cases = 0
    for m in range(16,4097,2):
        for epsilon in (-1,1):
            inverse_even(m,epsilon)
            inverse_cases += 1
    skipped = []
    previous = 0
    for n in range(1,10000):
        current = n+isqrt(2*n)
        if current-previous == 2:
            skipped.append(previous+1)
        assert current-previous in (1,2)
        previous = current
    assert all(value%2 for value in skipped)
    assert len(skipped) == isqrt(19998)
    forward_cases = 0
    for jj in range(2,257):
        inverse_word(jj)
        forward_cases += 1
    general_sign_cases = 0
    # Each rule is fixed for all J, rather than chosen per inverse instance.
    fixed_rules = (lambda j: 1, lambda j: -1,
                   lambda j: 1 if j%2 else -1,
                   lambda j: 1 if j%7 in (0,1,4) else -1)
    for rule in fixed_rules:
        for jj in range(2,65):
            inverse_word(jj,rule)
            general_sign_cases += 1
    literal_sizes = []
    total_moves = 0
    for jj in range(2,7):
        n,word = inverse_word(jj)
        m = n//4
        values = witness(m)
        original = values[:]
        for gap in word[:-1]:
            assert all(values[i]<values[i+gap] for i in range(n-gap))
            values,moves = insertion(values,gap)
            assert values == original and moves == 0
        values,moves = insertion(values,1)
        assert values == list(range(n))
        assert moves == m*(m+1) == n*n//16+n//4
        literal_sizes.append(n)
        total_moves += moves
    print(f"passed {inverse_cases} exact even inverse cases and "
          f"{forward_cases} complete inverse/forward chains through J=256")
    print(f"passed {general_sign_cases} further chains for four other fixed "
          "infinite index sign rules")
    print(f"all visible prefix passes literally no-op at lengths {literal_sizes}; "
          f"final1 costs exactly D^2/16+D/4, {total_moves} moves replayed")
    print("scope: arbitrary-D extension, not an infinite power-of-two claim")


if __name__ == '__main__':
    main()
