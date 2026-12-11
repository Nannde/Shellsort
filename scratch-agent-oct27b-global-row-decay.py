"""Fresh standalone OP residual-decay / true near-H table checks."""
import heapq
import itertools
import json
import math
from random import Random


def cd(x, y):
    return -((-x)//y)


def choose_t(h):
    return next(t for t in range(3, max(3, h)+1)
                if (1 << t) >= 2*cd(h, t)+1)


def S(j, k):
    if j == 0:
        return 1
    return sum((1 << z)*math.comb(j+z-1, z) for z in range(k+1))


def universal_rows(h, t):
    power, j, M = 1, 0, (1 << (h-1))-1
    while power <= M:
        power *= (1 << t)-2
        j += 1
    return j


def program(h, t, stats=None, rounds=None):
    H, B = 1 << h, 1 << t
    ell, p = B+3, B-3
    J0, Ju = cd(h, t), universal_rows(h, t)
    J = min(Ju, J0) if B >= 2*J0+1 else Ju
    if rounds is not None:
        J = rounds
    a = 0
    while 3**a < ell:
        a += 1
    old, c = [1 << v for v in range(h)], 1
    modules = []
    for j in range(1, J+1):
        previous_max_residual = max(old)-1
        cn = c*pow(-p, -1, H) % H
        new = [0]*h
        for v in range(h-1, -1, -1):
            r, rn, rf, ro = [co*(1 << vv) % H for co, vv in
                             ((cn, v), (cn, v+1), (cn, v+t), (c, v))]
            qn = new[v+1] if v+1 < h else 0
            qf = new[v+t] if v+t < h else 0
            k2 = (2*r-rn)//H
            ke = (ell*r-ro-2*rf)//H
            assert k2 >= 0 and ke >= -1
            q = max(1, cd(qn-k2, 2), cd(old[v]+2*qf-ke, ell))
            b = q-1
            bn = qn-1 if v+1 < h else 0
            bf = qf-1 if v+t < h else 0
            bo = old[v]-1
            # Integer envelope: no discarded ceil or additive residual.
            assert 2*b <= bn or B*b <= bo+2*bf
            k = (h-1-v)//t
            assert b*B**j <= (1 << v)*S(j, k)
            if B >= 2*j+1:
                assert S(j, k) <= B**k
                assert b*B**j <= H//2
            g, nxt, far, prev = H*q+r, H*qn+rn, H*qf+rf, H*old[v]+ro
            assert 2*g >= nxt and (2*g-nxt) % H == 0
            assert ell*g >= prev+2*far and (ell*g-prev-2*far) % H == 0
            modules.append((j, v, g, nxt, prev, far, a))
            new[v] = q
            if stats is not None:
                stats['exact_residual_nodes'] += 1
        assert max(new)-1 <= previous_max_residual//(B-2)
        assert max(new)-1 <= (H//2-1)//((B-2)**j)
        old, c = new, cn
    if J >= Ju or (J >= J0 and B >= 2*J0+1):
        assert old == [1]*h
    return H, B, ell, J, a, old, c, modules


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def rawpass(x, g):
    w = c = 0
    for i in range(g, len(x)):
        val, z = x[i], i
        while z >= g:
            c += 1
            if x[z-g] < val:
                break
            x[z] = x[z-g]
            z -= g
            w += 1
        x[z] = val
    return w, c, max(0, len(x)-g)


def apery(H, gens):
    inf = H*max(gens)+1
    w = [0]+[inf]*(H-1)
    queue = [(0, 0)]
    while queue:
        val, r = heapq.heappop(queue)
        if val != w[r]:
            continue
        for g in gens:
            s, nxt = (r+g) % H, val+g
            if nxt < w[s]:
                w[s] = nxt
                heapq.heappush(queue, (nxt, s))
    return w


def audit_history(source, h, stats):
    H, B, ell, J, a, qs, coefficient, modules = program(h, choose_t(h))
    x = list(source)
    n = len(x)
    for g in (H, H+1):
        stats['paid_entry_total'] += sum(rawpass(x, g))
    fee = [0, 0, 0]
    for j, v, g, nxt, prev, far, depth in modules:
        assert all(z == 0 or held(x, z) for z in (H, nxt, prev, far))
        assert held(x, 2*g) and held(x, ell*g)
        direct = x[:]
        rawpass(direct, g)
        for z in [g*3**b for b in range(depth-1, -1, -1)]:
            assert held(x, 2*z) and held(x, 3*z)
            w, c, scans = rawpass(x, z)
            assert w <= n//2 and c <= w+scans
            fee = [old+new for old, new in zip(fee, (w, c, scans))]
            stats['true_matching_passes'] += 1
        assert x == direct
        stats['exact_module_endpoints'] += 1
    targets = [H+(coefficient*(1 << v) % H) for v in range(h)]
    assert qs == [1]*h and all(held(x, g) for g in targets)
    positive_bound = sum(targets)-H+1
    assert all(held(x, g) for g in range(positive_bound, n))
    assert all(abs(val-i) < positive_bound for i, val in enumerate(x))
    sigma_num = sum(g*g-(1 << (2*v)) for v, g in enumerate(targets))
    assert sigma_num <= 4*((h-1)*H*H+H)
    assert 4*sum((val-i)**2 for i, val in enumerate(x)) <= n*sigma_num
    assert sum(fee) <= 3*n*h*J*a
    stats['ordinary_histories'] += 1
    for name, value in zip(('moves', 'comparisons', 'scans'), fee):
        stats[name] += value


def main():
    stats = dict(parameter_cases=0, exact_residual_nodes=0,
                 ordinary_histories=0, true_matching_passes=0,
                 exact_module_endpoints=0, moves=0, comparisons=0,
                 scans=0, paid_entry_total=0, independent_apery_checks=0)
    examples = []
    for h in list(range(3, 65))+[80, 96, 128, 160, 192, 256]:
        t0 = choose_t(h)
        for t in sorted(set((3, t0, min(h, t0+1), max(t0, h//3), h))):
            H, B, ell, J, a, qs, c, modules = program(h, t, stats)
            assert qs == [1]*h
            stats['parameter_cases'] += 1
            if t == t0 and h in (8, 16, 32, 64, 128, 256):
                examples.append(dict(h=h, t=t, rows=J, depth=a,
                                     passes=h*J*a, terminal_max_q=max(qs)))
    rng = Random(271027)
    for n in range(2, 8):
        for source in itertools.permutations(range(n)):
            audit_history(source, 3, stats)
    for h in range(3, 8):
        H = 1 << h
        for n in (H+1, 2*H+3, 5*H+7):
            sources = [list(range(n)), list(reversed(range(n)))]
            for _ in range(8):
                source = list(range(n))
                rng.shuffle(source)
                sources.append(source)
            for source in sources:
                audit_history(source, h, stats)
        _, _, _, _, _, _, c, _ = program(h, choose_t(h))
        gens = [H]+[H+c*(1 << v) % H for v in range(h)]
        w = apery(H, gens)
        assert max(w) <= sum(gens[1:])
        stats['independent_apery_checks'] += 1
    # Nonvacuous large entry histories with physical length H^2.
    for h in range(3, 7):
        H = 1 << h
        n = H*H
        bitreverse = [int(format(i % H, '0%db' % h)[::-1], 2)*H+i//H
                      for i in range(n)]
        sources = [bitreverse, list(reversed(range(n)))]
        for _ in range(2):
            source = list(range(n))
            rng.shuffle(source)
            sources.append(source)
        for source in sources:
            audit_history(source, h, stats)
    result = dict(stats=stats, examples=examples, status='all checks passed')
    with open('scratch-agent-oct27b-global-row-decay-audit.json', 'w', encoding='utf8') as out:
        json.dump(result, out, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
