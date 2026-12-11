"""Independent finite audit of an all-size exact weighted-ray compiler.

The mathematical reduction is in the companion note. Finite agreement does
not establish an asymptotic bound. All arithmetic and optimization are exact.
"""
from collections import deque
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import json


def closure(S, g, n):
    T = set(S)
    T.add(g)
    for x in range(g, n):
        if x-g in T:
            T.add(x)
    return frozenset(T)


def ready(S, g, n):
    return g not in S and all(x >= n or x in S for x in (2*g, 3*g))


def compile_macro(S, g, n):
    missing = [h for h in range(g, n, g) if h not in S]
    Q = sum(n-h for h in missing)
    T = S
    word = list(reversed(missing))
    for h in word:
        # Descending targets cannot become redundant: all new generators
        # so far are larger than this h, and all summands are nonnegative.
        assert ready(T, h, n)
        U = closure(T, h, n)
        assert U == T | {x+h for x in T if x+h < n}
        T = U
    assert T == closure(S, g, n)
    assert sum(n-h for h in word) == Q
    return word, Q, T


def states(n):
    start = frozenset({0})
    words = {start: []}
    q = deque([start])
    while q:
        S = q.popleft()
        for g in range(1, n):
            if ready(S, g, n):
                T = closure(S, g, n)
                if T not in words:
                    words[T] = words[S]+[g]
                    q.append(T)
    return words


def run_pass(a, h, base=None):
    a = list(a)
    n = len(a)
    w = c = surplus = 0
    for i in range(h, n):
        j = i
        while j >= h:
            c += 1
            if a[j-h] <= a[j]:
                break
            if base is not None:
                assert h % base == 0
                surplus += 2*sum(a[j] < a[k] < a[j-h]
                                 for k in range(j-h+base, j, base))
            a[j-h], a[j] = a[j], a[j-h]
            j -= h
            w += 1
    return a, w, c, n-h, surplus


def audit(n, literal=False):
    words = states(n)
    full = frozenset(range(n))

    @lru_cache(None)
    def fundamental(S):
        if S == full:
            return 0
        return min(n-g+fundamental(closure(S, g, n))
                   for g in range(1, n) if ready(S, g, n))

    @lru_cache(None)
    def arbitrary(S):
        if S == full:
            return 0
        return min(sum(n-h for h in range(g, n, g) if h not in S)
                   + arbitrary(closure(S, g, n))
                   for g in range(1, n) if g not in S)

    macros = runs = binary_runs = 0
    for S, prefix in words.items():
        assert fundamental(S) == arbitrary(S)
        for g in range(1, n):
            if g in S:
                continue
            expanded, Q, T = compile_macro(S, g, n)
            assert T in words
            assert fundamental(S)-fundamental(T) <= Q
            macros += 1
            if not literal:
                continue
            for original in permutations(range(n)):
                entry = list(original)
                for h in prefix:
                    entry = run_pass(entry, h)[0]
                out, W, C, B, _ = run_pass(entry, g)
                assert W <= Q and C <= Q+B
                assert W+C+B <= 4*Q
                a = entry
                wc = cc = bc = surplus = 0
                for h in expanded:
                    a, w, c, b, extra = run_pass(a, h, base=g)
                    assert w+c+b <= 3*b
                    wc += w
                    cc += c
                    bc += b
                    surplus += extra
                assert a == out and wc <= W and bc == Q
                assert W-wc == surplus
                assert wc+cc+bc <= 3*Q
                runs += 1
            # Threshold commutation is checked independently on every binary
            # raw input, with the same acquired prefix and same fixed macro.
            for bits in range(1 << n):
                entry = [(bits >> i) & 1 for i in range(n)]
                for h in prefix:
                    entry = run_pass(entry, h)[0]
                direct = run_pass(entry, g)
                a = entry
                wc = 0
                for h in expanded:
                    result = run_pass(a, h)
                    a = result[0]
                    wc += result[1]
                assert a == direct[0] and wc <= direct[1]
                binary_runs += 1
    return dict(n=n, states=len(words), macros=macros,
                common_optimum=fundamental(frozenset({0})),
                permutation_macro_checks=runs, binary_macro_checks=binary_runs)


def main():
    rows = [audit(n, literal=(n <= 6)) for n in range(2, 16)]
    record = dict(status="PASS", scope="exact compiler and certificate-model equality",
                  rows=rows)
    Path(__file__).with_suffix('.json').write_text(
        json.dumps(record, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(status="PASS", sizes=len(rows),
                          states=sum(r['states'] for r in rows),
                          macros=sum(r['macros'] for r in rows),
                          permutation_checks=sum(r['permutation_macro_checks'] for r in rows),
                          binary_checks=sum(r['binary_macro_checks'] for r in rows))))


if __name__ == '__main__':
    main()
