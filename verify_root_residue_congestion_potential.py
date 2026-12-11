"""Independent residue-batch map and static congestion certificates."""
from collections import deque
from itertools import product
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def ceildiv(a, b):
    return -((-a)//b)


def interval(lo, hi, residue, mod):
    return 0 if hi < lo else (hi-residue)//mod-(lo-1-residue)//mod


def coprime_map(a, q):
    k = len(a)
    assert gcd(k, q) == 1
    out = [0]*k
    inv = 0 if k == 1 else pow(q, -1, k)
    for t in range(min(k, q)):
        root_count = (q-1-t)//k+1
        terms = [k*a[(t+q*j) % k]+(t+q*j) % k-q*j for j in range(k)]
        cuts = {0, root_count}
        for value in terms:
            breakpoint = value % (k*q)
            if t < breakpoint < q:
                assert (breakpoint-t) % k == 0
                cuts.add((breakpoint-t)//k)
        cuts = sorted(cuts)
        for lo, hi in zip(cuts, cuts[1:]):
            s = t+k*lo
            charge = sum(ceildiv(value-s, k*q) for value in terms)
            assert charge >= 0
            for r in range(k):
                jr = 0 if k == 1 else (r-t)*inv % k
                out[r] += (hi-lo)*interval(0, charge-1, jr, k)
    assert sum(out) == sum(a)
    return tuple(out)


def batch_map(a, q):
    k = len(a)
    g = gcd(k, q)
    out = [0]*k
    for u in range(g):
        b = coprime_map(tuple(a[r] for r in range(u, k, g)), q//g)
        for r, amount in zip(range(u, k, g), b):
            out[r] = amount
    return tuple(out)


def physical_map(a, q):
    k = len(a)
    chains = [0]*q
    for r, amount in enumerate(a):
        for i in range(amount):
            chains[(r+k*i) % q] += 1
    out = [0]*k
    sites = []
    for s, amount in enumerate(chains):
        for j in range(amount):
            p = s+q*j
            out[p % k] += 1
            sites.append(p)
    assert sorted(sites) == sorted(r+k*i for r, amount in enumerate(out) for i in range(amount))
    return tuple(out)


def rank_action(a, r, q):
    k = len(a)
    p = r+k*a[r]
    moves = 0
    for t, amount in enumerate(a):
        g = gcd(k, q)
        if (p-t) % g:
            continue
        mod = q//g
        residue = 0 if mod == 1 else ((p-t)//g)*pow(k//g, -1, mod) % mod
        moves += interval(max(0, (p-t)//k+1), amount-1, residue, mod)
    return moves


def fee(a, r, word):
    w = 0
    for q in word:
        w += rank_action(a, r, q)
        ap = list(a)
        ap[r] += 1
        b = batch_map(a, q)
        bp = batch_map(tuple(ap), q)
        delta = tuple(y-x for x, y in zip(b, bp))
        assert sum(delta) == 1 and delta.count(1) == 1
        r = delta.index(1)
        a = b
    return w


def normalize(a):
    return tuple(v-min(a) for v in a)


def admissible(a, p):
    k = len(a)
    return all(a[(r+p) % k] <= a[r]+(r+p)//k for r in range(k))


def graph(k, p, word):
    origin = (0,)*k
    states = [origin]
    ix = {origin: 0}
    queue = deque([origin])
    edges = []
    while queue:
        a = queue.popleft()
        for r in range(k):
            b = list(a)
            b[r] += 1
            if not admissible(b, p):
                continue
            b = normalize(b)
            if b not in ix:
                ix[b] = len(states)
                states.append(b)
                queue.append(b)
            edges.append((ix[a], ix[b], r, fee(a, r, word)))
    return states, edges


def certificate(k, p, word, rate, denominator=1):
    states, edges = graph(k, p, word)
    potential = [0]*len(states)
    for iteration in range(len(states)):
        changed = False
        for a, b, r, w in edges:
            value = potential[a]+denominator*w-rate
            if value > potential[b]:
                potential[b] = value
                changed = True
        if not changed:
            break
    assert not changed, ('positive-cycle or insufficient iterations', k, p, word, rate)
    assert all(denominator*w <= rate+potential[b]-potential[a] for a, b, r, w in edges)
    adj = [[] for _ in states]
    for a, b, r, w in edges:
        if denominator*w == rate+potential[b]-potential[a]:
            adj[a].append((b, r, w))
    seen = set()
    active = {}
    path = []
    found = None
    def visit(a):
        nonlocal found
        seen.add(a)
        active[a] = len(path)
        for b, r, w in adj[a]:
            path.append((a, b, r, w))
            if b in active:
                found = path[active[b]:]
                return True
            if b not in seen and visit(b):
                return True
            path.pop()
        del active[a]
        return False
    for a in range(len(states)):
        if a not in seen and visit(a):
            break
    assert found and denominator*sum(e[3] for e in found) == rate*len(found)
    parents = {0: None}
    queue = deque([0])
    while found[0][0] not in parents:
        a = queue.popleft()
        for aa, b, r, w in edges:
            if aa == a and b not in parents:
                parents[b] = (a, r)
                queue.append(b)
    prefix = []
    z = found[0][0]
    while parents[z] is not None:
        z, r = parents[z]
        prefix.append(r)
    prefix.reverse()
    terminals = []
    for remainder in range(k):
        terminal = normalize(tuple(int(r < remainder) for r in range(k)))
        j = states.index(terminal)
        terminals.append(potential[j]-potential[0])
    return dict(k=k, p=p, word=list(word), rate_numerator=rate, rate_denominator=denominator,
                states=len(states), edges=len(edges),
                relaxations=iteration+1, potential_range=[min(potential), max(potential)],
                terminal_corrections=terminals,
                critical_cycle_prefix=prefix,
                state_potentials=[dict(state=list(a), h=h) for a, h in zip(states, potential)],
                critical_cycle=[dict(source=list(states[a]), target=list(states[b]), color=r, moves=w)
                                for a, b, r, w in found])


def arrays(n, k):
    caps = tuple(len(range(r, n, k)) for r in range(k))
    def walk(a, x, rank):
        if rank == n:
            yield tuple(x)
            return
        for r in range(k):
            if a[r] < caps[r]:
                b = list(a)
                y = list(x)
                y[r+k*b[r]] = rank
                b[r] += 1
                yield from walk(tuple(b), y, rank+1)
    yield from walk((0,)*k, [None]*n, 0)


def insertion(x, word):
    y = list(x)
    moves = 0
    for q in word:
        for i in range(q, len(y)):
            v = y[i]
            j = i
            while j >= q and y[j-q] > v:
                y[j] = y[j-q]
                j -= q
                moves += 1
            y[j] = v
    return tuple(y), moves


def comparisons(x, word):
    y = list(x)
    moves = cost = 0
    for q in word:
        for i in range(q, len(y)):
            v = y[i]
            j = i
            while j >= q:
                cost += 1
                if y[j-q] < v:
                    break
                y[j] = y[j-q]
                j -= q
                moves += 1
            y[j] = v
    return tuple(y), moves, cost


def from_colors(colors, k):
    a = [0]*k
    x = [None]*len(colors)
    for rank, r in enumerate(colors):
        x[r+k*a[r]] = rank
        a[r] += 1
    assert None not in x
    return tuple(x)


def actual_fee(x, k, word):
    a = [0]*k
    total = 0
    for rank, pos in sorted((v, i) for i, v in enumerate(x)):
        total += fee(tuple(a), pos % k, word)
        a[pos % k] += 1
    return total


def main():
    rng = random.Random(20261011)
    checks = dict(batch_maps=0, huge_gap_maps=0, actual_runs=0,
                  critical_cycle_attainers=0, direct_four_family=0, binary_plateau_checks=0)
    for _ in range(4000):
        k = rng.randrange(1, 15)
        a = tuple(rng.randrange(25) for _ in range(k))
        q = rng.randrange(1, 110)
        assert batch_map(a, q) == physical_map(a, q)
        checks['batch_maps'] += 1
    for _ in range(1000):
        k = rng.randrange(1, 18)
        a = tuple(rng.randrange(30) for _ in range(k))
        q = 10**9+rng.randrange(1000)
        assert batch_map(a, q) == a
        checks['huge_gap_maps'] += 1
    certificates = [certificate(3, 4, (1,), 4, 3),
                    certificate(3, 4, (2, 1), 1),
                    certificate(4, 9, (6, 3, 2, 1), 2),
                    certificate(4, 27, (18, 9, 6, 3, 2, 1), 3)]
    finite = []
    for cert, bound_n in zip(certificates, (12, 12, 9, 8)):
        k, p, word = cert['k'], cert['p'], tuple(cert['word'])
        numerator, denominator = cert['rate_numerator'], cert['rate_denominator']
        for n in range(1, bound_n+1):
            worst = 0
            count = 0
            for x in arrays(n, k):
                if any(x[i] > x[i+p] for i in range(n-p)):
                    continue
                y, w = insertion(x, word)
                assert y == tuple(range(n))
                assert w == actual_fee(x, k, word)
                assert denominator*w <= numerator*n+cert['terminal_corrections'][n % k]
                worst = max(worst, w)
                count += 1
                checks['actual_runs'] += 1
            finite.append(dict(k=k, p=p, n=n, actual_inputs=count, worst_moves=worst))
    for cert in certificates:
        k, p, word = cert['k'], cert['p'], tuple(cert['word'])
        deficits = []
        witnesses = []
        for repeats in (1, 2, 5, 20, 100):
            colors = cert['critical_cycle_prefix']+[e['color'] for e in cert['critical_cycle']]*repeats
            a = [colors.count(r) for r in range(k)]
            target = max(a)
            while min(a) < target:
                r = min((r for r in range(k) if a[r] < target), key=lambda r:r+k*a[r])
                colors.append(r)
                a[r] += 1
            x = from_colors(colors, k)
            assert all(x[i] < x[i+p] for i in range(len(x)-p))
            _, w = insertion(x, word)
            assert w == actual_fee(x, k, word)
            deficit = cert['rate_numerator']*len(x)-cert['rate_denominator']*w
            deficits.append(deficit)
            witnesses.append(dict(repeats=repeats, n=len(x), moves=w, scaled_deficit=deficit))
            checks['critical_cycle_attainers'] += 1
        assert len(set(deficits)) == 1
        cert['actual_periodic_attainers'] = witnesses
    for _ in range(200):
        n = rng.randrange(8, 250)
        x = list(range(n))
        rng.shuffle(x)
        for r in range(4):
            values = sorted(x[r::4])
            x[r::4] = values
        gaps = []
        q = 1
        while q < n:
            gaps.append(q)
            q *= 3
        word = tuple(reversed(gaps))
        y, w, c = comparisons(x, word)
        assert y == tuple(range(n))
        assert 3*w <= 4*n*len(word)
        assert 3*c <= 7*n*len(word)-3*sum(word)
        checks['direct_four_family'] += 1
    for n in (32, 64, 128, 256, 512, 1024):
        m = n//2
        gaps = []
        q = 1
        while q < n:
            gaps.append(q)
            q *= 3
        for t in range(1, 8):
            j = (3**t-1)//2
            if j > m:
                continue
            x = from_colors([1]*j+[0,1]*(m-j)+[0]*j, 2)
            y, w, c = comparisons(x, tuple(reversed(gaps)))
            assert y == tuple(range(n))
            assert w >= (m-j)*t
            assert c >= n*len(gaps)+w-2*sum(gaps)
            checks['binary_plateau_checks'] += 1
    names = ['scratch-root-residue-congestion-potential.md', 'verify_root_residue_congestion_potential.py', 'verify_agent_residue_congestion_61.py', 'scratch-agent-residue-congestion-audit-61.json']
    out = dict(status='PASS', checks=checks, certificates=certificates, finite_actual=finite,
               scope='Fast exact count map; static fixed local-word potentials; no schedule-choice oracle or matching upper.',
               hashes={name:hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in names if Path(name).exists()})
    Path('scratch-root-residue-congestion-potential-audit.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(status=out['status'], checks=checks,
                         certificates=[{key:v for key,v in c.items() if key not in ('state_potentials','critical_cycle')} for c in certificates],
                         critical_cycles=[c['critical_cycle'] for c in certificates])))


if __name__ == '__main__':
    main()
