"""Same-original-input obstruction to all aligned terminal replacements."""
from pathlib import Path
import json


def action(e, word):
    paid = 0
    for g in word:
        d = (e+g//2)//g
        paid += abs(d)
        e = (-1 if d % 2 else 1)*(e-g*d)
    assert e == 0
    return paid


def attainer(m, j, odd=False):
    colors = [1]*j+[c for _ in range(m-j) for c in [0, 1]]+[0]*(j+odd)
    a = [0]*len(colors)
    positions = [0, 1]
    for rank, c in enumerate(colors):
        a[positions[c]] = rank
        positions[c] += 2
    assert all(a[i] < a[i+2] for i in range(len(a)-2))
    return a


def literal(a, word):
    a = list(a)
    W = C = B = 0
    for g in word:
        for i in range(g, len(a)):
            B += 1
            key, j = a[i], i
            while j >= g:
                C += 1
                if a[j-g] <= key:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
            a[j] = key
    assert a == list(range(len(a)))
    assert W <= C <= W+B
    return W, C, B


def main():
    counts = dict(profile_identities=0, aligned_coarse_words=0,
                  literal_histories=0, same_input_strict_inequalities=0)
    examples = []
    for k in range(2, 7):
        L = 3**k
        r = L//2
        q = 3*L+2
        fine = [3**j for j in range(k-1, -1, -1)]
        original = [q, L]+fine
        S = k*3**(k-1)
        oldarea = ((4*k+7)*L+4*k+11)//2
        minarea = ((4*k+7)*L+11)//2
        assert sum(action(e, original) for e in range(1, q+1)) == oldarea
        assert action(q, original) == action(L, original) == 1
        counts['profile_identities'] += 3
        for mask in range(64):
            u = [g for g in range(13, 1, -2) if mask >> ((g-3)//2) & 1]+[1]
            aligned = [L*g for g in u]+fine
            a3 = action(3, u)
            assert a3 in [1, 3]
            area = sum(action(e, aligned) for e in range(1, q+1))
            assert area == 6*S+3*L+3+(r+3)*a3
            assert action(q, aligned) == a3+2
            assert area >= minarea
            counts['aligned_coarse_words'] += 1
            for m in [q+k+1, 2*q]:
                lower = minarea+3*(m-q)
                old = oldarea+(m-q)
                assert lower-old == 2*(m-q-k) > 0
                assert area+(m-q)*action(q, aligned) >= lower
                counts['same_input_strict_inequalities'] += 1
                if k <= 4 and mask < 8:
                    for odd in [False, True]:
                        x = attainer(m, q, odd)
                        assert literal(x, original)[0] == old
                        assert literal(x, aligned)[0] == area+(m-q)*(a3+2)
                        counts['literal_histories'] += 2
        # The ternary coarse tail attains the lower against ALL aligned words.
        optimal_aligned = [3*L, L]+fine
        assert sum(action(e, optimal_aligned) for e in range(1, q+1)) == minarea
        m = q+k+1
        if k <= 4:
            x = attainer(m, q)
            original_cost = literal(x, original)
            aligned_cost = literal(x, optimal_aligned)
            assert aligned_cost[0]-original_cost[0] == 2
            assert original_cost[2] == aligned_cost[2]-2
            examples.append(dict(k=k, L=L, q=q, n=2*m,
                                 original_word=original,
                                 best_aligned_word=optimal_aligned,
                                 original_W_C_scans=original_cost,
                                 best_aligned_W_C_scans=aligned_cost))
    result = dict(status='PASS', counts=counts, examples=examples,
                  scope='all-size analytic move domination obstruction; no worst-envelope or comparison optimum')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
