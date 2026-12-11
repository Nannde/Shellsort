"""Fresh literal checks: sharp quotient count and exact column packages."""
import itertools
import json
import math
from random import Random


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def rawpass(x, g):
    w = c = 0
    n = len(x)
    for i in range(g, n):
        value = x[i]
        j = i
        while j >= g:
            c += 1
            if x[j-g] < value:
                break
            x[j] = x[j-g]
            j -= g
            w += 1
        x[j] = value
    return w, c, max(0, n-g)


def direct(x, g):
    y = x[:]
    for r in range(min(g, len(x))):
        y[r::g] = sorted(y[r::g])
    return y


def edge(e, q):
    d = (e + (q-1)//2)//q
    return (-1 if d % 2 else 1)*(e-q*d), d


def witness(n, j):
    m = n//2
    colors = [1]*j + [z for _ in range(m-j) for z in (0, 1)]
    colors += [0]*(j+n%2)
    buckets = [[], []]
    for rank, color in enumerate(colors):
        buckets[color].append(rank)
    x = [0]*n
    x[::2] = buckets[0]
    x[1::2] = buckets[1]
    return x


def check_word(n, word, stats):
    m, M = n//2, n//4
    small = [q for q in word if q % 2 and q <= m]
    signatures = set()
    actions = []
    for original in range(M+1):
        e = original
        digits = []
        for q in word:
            if not q % 2:
                continue
            new, d = edge(e, q)
            assert abs(new) <= abs(e)
            if q <= m:
                digits.append(d)
            else:
                assert new == e and d == 0
            e = new
        assert e == 0
        recovered = 0
        for q, d in reversed(list(zip(small, digits))):
            recovered = q*d + (-1 if d % 2 else 1)*recovered
        assert recovered == original
        assert tuple(digits) not in signatures
        signatures.add(tuple(digits))
        actions.append(sum(map(abs, digits)))
        stats['fold_trajectories'] += 1
    P, A = len(small), max(actions)
    exact = sum(math.comb(P,k)*2**k*math.comb(A,k)
                for k in range(min(P,A)+1))
    assert M+1 <= exact <= 2**A*math.comb(P+A,A) <= 2**(P+2*A)
    j = max(range(M+1), key=actions.__getitem__)
    x = witness(n, j)
    assert held(x, 2)
    fees = [0, 0, 0]
    for q in word:
        fee = rawpass(x, q)
        fees = [a+b for a,b in zip(fees, fee)]
        assert held(x, 2)
    assert x == list(range(n))
    assert fees[0] >= (m-M)*A
    assert fees[1] >= fees[0]
    assert fees[1] >= fees[2] >= (n-m)*P
    stats['literal_witnesses'] += 1
    stats['witness_moves'] += fees[0]


def columns(n, B):
    powers = [1]
    while powers[-1] < n:
        powers.append(powers[-1]*B)
    for j in range(len(powers)-2, -1, -1):
        d = powers[j]
        yield d, [powers[s]+d for s in range(len(powers)-2,j,-1)
                  if powers[s]+d < n] + ([d] if d < n else [])


def check_columns(original, B, stats):
    x = original[:]
    n = len(x)
    for d, word in columns(n,B):
        assert x == direct(original, B*d)
        entry = x[:]
        for r in range(min(d,n)):
            runner = entry[r::d]
            assert held(runner,B)
        for g in word:
            assert held(x,B*g) and held(x,(B+1)*g)
            before = x[:]
            w,c,s = rawpass(x,g)
            if B == 2:
                assert w <= n//2
                assert w == sum(before[i] > before[i+g] for i in range(n-g))
            assert c <= w+s
            stats['actual_parent_checks'] += 1
            stats['column_moves'] += w
        assert x == direct(entry,d) == direct(original,d)
        stats['exact_column_exits'] += 1
    assert x == sorted(original)
    stats['whole_column_histories'] += 1


def check_uniform(n, word, stats):
    m = n//2
    count = math.comb(n,m)
    actions = []
    for original in range(m+1):
        e, fee = original, 0
        for q in word:
            if q % 2:
                e,d = edge(e,q)
                fee += abs(d)
        assert e == 0
        actions.append(fee)
    mu_num = []
    for e in range(1,m+1):
        if n % 2:
            mu_num.append(2*sum(math.comb(n,m-j) for j in range(e,m+1)))
        else:
            mu_num.append(math.comb(n,m-e)
                          +2*sum(math.comb(n,m-j) for j in range(e+1,m+1)))
    actual = [0,0,0]
    allranks = set(range(n))
    for oddranks in itertools.combinations(range(n),m):
        odd = set(oddranks)
        x = [0]*n
        x[::2] = sorted(allranks-odd)
        x[1::2] = sorted(odd)
        for q in word:
            fee = rawpass(x,q)
            actual = [a+b for a,b in zip(actual,fee)]
        assert x == list(range(n))
        stats['uniform_original_histories'] += 1
    exactmoves = sum(mu*act for mu,act in zip(mu_num,actions[1:]))
    assert exactmoves == actual[0]
    P = sum(q % 2 and q <= m for q in word)
    assert actual[1] >= count*(n-m)*P
    L = math.isqrt(m)//2
    r = L//2
    if m >= 16:
        assert all(2*mu >= count*L for mu in mu_num[:r])
    for a in range(1,8):
        Z = sum(math.comb(P,k)*2**k*math.comb(a-1,k)
                for k in range(min(P,a-1)+1))
        assert sum(actions[1:r+1]) >= a*(r-min(r,Z))
    stats['uniform_exact_profiles'] += 1


def main():
    stats = dict(fold_trajectories=0, literal_witnesses=0, witness_moves=0,
                 actual_parent_checks=0, column_moves=0, exact_column_exits=0,
                 whole_column_histories=0, signed_vector_enumerations=0)
    stats.update(uniform_original_histories=0,uniform_exact_profiles=0)
    for P in range(7):
        for A in range(7):
            exact = sum(math.comb(P,k)*2**k*math.comb(A,k)
                        for k in range(min(P,A)+1))
            if P <= 4 and A <= 5:
                literal = sum(sum(map(abs,z)) <= A
                              for z in itertools.product(range(-A,A+1),repeat=P))
                assert exact == literal
                stats['signed_vector_enumerations'] += literal
            assert exact <= 2**A*math.comb(P+A,A) <= 2**(P+2*A)
    for n in range(4,31):
        odd = list(range(3,n+1,2))
        if len(odd) <= 8:
            for mask in range(1 << len(odd)):
                word = [q for i,q in reversed(list(enumerate(odd))) if mask >> i & 1]
                check_word(n,word+[1],stats)
    rng = Random(20261027194)
    for _ in range(500):
        n = rng.randrange(4,120)
        word = [rng.randrange(1,2*n+1) for _ in range(rng.randrange(1,14))]
        word.insert(rng.randrange(len(word)+1),1)
        check_word(n,word,stats)
    for n in range(1,8):
        for source in itertools.permutations(range(n)):
            for B in range(2,7):
                check_columns(list(source),B,stats)
    for n in (8,9,16,17,31,32,33,64,65,127,193):
        for B in (2,3,4,5,8,16):
            for _ in range(8):
                source = list(range(n))
                rng.shuffle(source)
                check_columns(source,B,stats)
    for n in range(4,15):
        for _ in range(8):
            word = [rng.randrange(1,2*n+1) for _ in range(rng.randrange(1,9))]
            word.insert(rng.randrange(len(word)+1),1)
            check_uniform(n,word,stats)
    with open('scratch-agent-oct27-global-build-column-package-audit.json','w',encoding='utf8') as f:
        json.dump(stats,f,indent=2)
    print(json.dumps(stats,indent=2))


if __name__ == '__main__':
    main()
