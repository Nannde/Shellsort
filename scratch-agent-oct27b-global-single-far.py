"""Standalone true single-far row word: exact arithmetic and literal audit."""
import heapq
import itertools
import json
import math
from random import Random


def cd(x, d):
    return -((-x)//d)


def construct(h, ts):
    H = 1 << h
    c, old, modules = 1, [1 << v for v in range(h)], []
    product = 1
    for j, t in enumerate(ts, 1):
        B, ell = 1 << t, (1 << t)+3
        assert 1 <= t <= h
        a = 0
        while 3**a < ell:
            a += 1
        cn = c*pow(3-B, -1, H) % H
        new = [0]*h
        M = max(old)-1
        for v in range(h-1, -1, -1):
            r, rn, rf, ro = [coef*(1 << z) % H for coef, z in
                             ((cn, v), (cn, v+1), (cn, v+t+1), (c, v))]
            qn = new[v+1] if v+1 < h else 0
            qf = new[v+t+1] if v+t+1 < h else 0
            k2, kL = (2*r-rn)//H, (ell*r-ro-rf)//H
            assert k2 >= 0 and kL >= -1
            q = max(1, cd(qn-k2, 2), cd(old[v]+qf-kL, ell))
            bo = old[v]-1
            bn = qn-1 if v+1 < h else 0
            bf = qf-1 if v+t+1 < h else 0
            assert 2*(q-1) <= bn or (B+1)*(q-1) <= bo+bf
            g, nxt, far, prev = H*q+r, H*qn+rn, H*qf+rf, H*old[v]+ro
            assert 2*g >= nxt and (2*g-nxt) % H == 0
            assert ell*g >= prev+far and (ell*g-prev-far) % H == 0
            modules.append((j, v, g, nxt, prev, far, ell, a))
            new[v] = q
        product *= B
        assert max(new)-1 <= M//B
        assert max(new)-1 <= (H//2-1)//product
        old, c = new, cn
    if product > H//2-1:
        assert old == [1]*h
    return dict(h=h, H=H, ts=ts, modules=modules, c=c, q=old,
                product=product, baseline=sum(m[-1] for m in modules))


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
    pq = [(0, 0)]
    while pq:
        value, r = heapq.heappop(pq)
        if value != w[r]:
            continue
        for g in gens:
            s, candidate = (r+g) % H, value+g
            if candidate < w[s]:
                w[s] = candidate
                heapq.heappush(pq, (candidate, s))
    return w


def adjoin(w, H, g):
    d = math.gcd(H, g)
    for start in range(d):
        r, value = start, w[start]
        for _ in range(2*(H//d)):
            r, value = (r+g) % H, value+g
            if w[r] < value:
                value = w[r]
            else:
                w[r] = value


def prune(p):
    H = p['H']
    w = [r*(H+1) for r in range(H)]
    word, rows = [], [0]*len(p['ts'])
    for j, v, g, nxt, prev, far, ell, a in p['modules']:
        for z in [g*3**b for b in range(a-1, -1, -1)]:
            if z >= w[z % H]:
                continue
            assert 2*z >= w[2*z % H] and 3*z >= w[3*z % H]
            word.append(z)
            rows[j-1] += 1
            adjoin(w, H, z)
        assert g >= w[g % H]
    return word, rows, w


def history(source, p, stats):
    x, H = list(source), p['H']
    n, fee = len(x), [0, 0, 0]
    for z in (H, H+1):
        stats['paid_entry_total'] += sum(rawpass(x, z))
    for j, v, g, nxt, prev, far, ell, a in p['modules']:
        assert all(z == 0 or held(x, z) for z in (H, nxt, prev, far))
        assert held(x, 2*g) and held(x, ell*g)
        direct = x[:]
        rawpass(direct, g)
        for z in [g*3**b for b in range(a-1, -1, -1)]:
            assert held(x, 2*z) and held(x, 3*z)
            w, c, scans = rawpass(x, z)
            assert w <= n//2 and c <= w+scans
            fee = [a+b for a,b in zip(fee, (w, c, scans))]
            stats['matching_passes'] += 1
        assert x == direct
        stats['macro_endpoints'] += 1
    assert p['q'] == [1]*p['h']
    targets = [H+p['c']*(1 << v) % H for v in range(p['h'])]
    assert all(held(x, g) for g in targets)
    C = sum(targets)-H+1
    assert all(abs(val-i) < C for i,val in enumerate(x))
    variance_num = sum(g*g-4**v for v,g in enumerate(targets))
    assert variance_num <= 4*((p['h']-1)*H*H+H)
    assert 4*sum((val-i)**2 for i,val in enumerate(x)) <= n*variance_num
    assert sum(fee) <= 3*n*p['baseline']
    stats['histories'] += 1
    for key,value in zip(('moves', 'comparisons', 'scans'), fee):
        stats[key] += value


def main():
    rng = Random(2710272)
    stats = dict(parameter_words=0, arithmetic_nodes=0, histories=0,
                 matching_passes=0, macro_endpoints=0, moves=0,
                 comparisons=0, scans=0, paid_entry_total=0,
                 independent_apery_checks=0)
    examples = []
    for h in list(range(3, 97))+[128, 160, 192, 256]:
        for t in sorted(set((1, 2, 3, min(h, h.bit_length()), max(1,h//3), h))):
            p = construct(h, [t]*cd(h, t))
            stats['parameter_words'] += 1
            stats['arithmetic_nodes'] += len(p['modules'])
        for _ in range(3):
            ts, total = [], 0
            while total < h:
                t = rng.randint(1, min(h, max(2, h.bit_length())))
                ts.append(t)
                total += t
            p = construct(h, ts)
            stats['parameter_words'] += 1
            stats['arithmetic_nodes'] += len(p['modules'])
    psmall = construct(3, [3])
    for n in range(2, 8):
        for source in itertools.permutations(range(n)):
            history(source, psmall, stats)
    for h in range(3, 8):
        for ts in ([3]*cd(h, 3), [1]*h, [min(h, 2), max(1,h-2)]):
            p = construct(h, ts)
            H = p['H']
            word, rows, w = prune(p)
            assert apery(H, [H, H+1]+word) == w
            stats['independent_apery_checks'] += 1
            for n in (2*H+3, H*H):
                for _ in range(3):
                    source = list(range(n))
                    rng.shuffle(source)
                    history(source, p, stats)
    for h in (8, 10, 12, 14, 16):
        t = max(3, h.bit_length()-1)
        p = construct(h, [t]*cd(h,t))
        word, rows, w = prune(p)
        examples.append(dict(h=h,t=t,baseline=p['baseline'],
                             pruned=len(word),rowcounts=rows,
                             conductor=max(w)-p['H']+1))
    result = dict(stats=stats, examples=examples, status='all checks passed')
    with open('scratch-agent-oct27b-global-single-far-audit.json', 'w', encoding='utf8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
