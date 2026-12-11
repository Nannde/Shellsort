"""Actual GS contraction and signed cross-column ledger for unit rectangles."""
import json
from random import Random


def held(a, g):
    return all(a[i] < a[i + g] for i in range(max(0, len(a) - g)))


def stocks(a, h):
    return [sum(max(0, a[i] - a[i + (1 << v)])
                for i in range(len(a) - (1 << v))) for v in range(h)]


def rawpass(a, g, matching=False):
    w = c = 0
    used = set()
    for root in range(g, len(a)):
        i = root
        while i >= g:
            c += 1
            if a[i - g] < a[i]:
                break
            if matching:
                assert i not in used and i - g not in used
            used.update((i, i - g))
            a[i - g], a[i] = a[i], a[i - g]
            w += 1
            i -= g
    return w, c, max(0, len(a) - g)


def reverse_bits(x, h):
    return int(format(x, '0' + str(h) + 'b')[::-1], 2)


def run(source, h, b, family, sign=1):
    H, B = 1 << h, 1 << b
    n = len(source)
    assert n <= H * B
    a = source[:]
    prefix = rawpass(a, H)
    assert held(a, H)
    initial = stocks(a, h)
    old = initial[:]
    good_drop = [0] * h
    recharge = [0] * h
    own_w = [0] * h
    rows = []
    W = C = scans = parent_checks = cross_checks = 0
    exponents = range(b - 1, -1, -1) if sign == 1 else range(b, 0, -1)
    for exponent in exponents:
        q = 1 << exponent
        row_w = 0
        for v in range(h - 1, -1, -1):
            d = 1 << v
            g = q * H + sign * d
            if g >= n:
                continue
            assert held(a, 2 * g) and held(a, 3 * g)
            parent_checks += 2
            assert held(a, g - d) and held(a, g + d)
            cross_checks += 2
            w, c, s = rawpass(a, g, matching=True)
            new = stocks(a, h)
            assert w <= old[v] - new[v]
            good_drop[v] += old[v] - new[v]
            own_w[v] += w
            for j in range(h):
                if j != v:
                    recharge[j] += new[j] - old[j]
            old = new
            W += w; C += c; scans += s; row_w += w
        rows.append(dict(q=q, moves=row_w))
    for v in range(h):
        assert good_drop[v] == initial[v] - old[v] + recharge[v]
        assert own_w[v] <= good_drop[v]
    assert W <= sum(initial) - sum(old) + sum(recharge)
    # Terminal PLUS unit orders make all old special s_v matching without
    # the old exceptional 3-power chain or its rectangle.
    bridge_w = bridge_c = bridge_s = 0
    for v in range(h - 1, -1, -1) if sign == 1 else ():
        d = 1 << v
        g = H + 3 * d
        if g >= n:
            continue
        assert held(a, 2 * g) and held(a, 3 * g)
        w, c, s = rawpass(a, g, matching=True)
        assert w <= n // 2
        bridge_w += w; bridge_c += c; bridge_s += s
    assert all(held(a, (H + (1 << v)) if sign == 1 else (2 * H - (1 << v)))
               for v in range(h))
    if sign == 1:
        assert all(held(a, H + 3 * (1 << v)) for v in range(h))
    return dict(family=family, sign=sign, n=n, H=H, B=B, prefix=list(prefix),
                rectangle_moves=W, rectangle_comparisons=C, rectangle_scans=scans,
                initial_stocks=initial, final_stocks=old, own_moves=own_w,
                good_drop=good_drop, signed_recharge=recharge,
                common_signed_bound=sum(initial)-sum(old)+sum(recharge),
                row_moves=rows, special_bridge=[bridge_w, bridge_c, bridge_s],
                parent_checks=parent_checks, cross_checks=cross_checks)


def main():
    rng = Random(27102752)
    results = []
    for h in range(1, 7):
        for b in (2, 4, 6, 8):
            H, B = 1 << h, 1 << b
            n = H * B
            for family in ('bitrev', 'reverse_residue', 'random'):
                if family == 'bitrev':
                    a = [B * reverse_bits(i % H, h) + i // H for i in range(n)]
                elif family == 'reverse_residue':
                    a = [B * (H - 1 - i % H) + i // H for i in range(n)]
                else:
                    a = list(range(n)); rng.shuffle(a)
                results.append(run(a, h, b, family))
                results.append(run(a, h, b, family, sign=-1))
    result = dict(scope='all-input legal unit acquisition and exact signed GS ledger; no small joint bound',
                  seed=27102752, histories=results)
    with open('scratch-agent-oct27-global-build-unit-stock-audit.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(json.dumps(dict(histories=len(results),
                         parent_checks=sum(r['parent_checks'] for r in results),
                         cross_checks=sum(r['cross_checks'] for r in results),
                         moves=sum(r['rectangle_moves'] for r in results),
                         bitrev=[dict(h=r['H'].bit_length()-1,b=r['B'].bit_length()-1,
                                      W=r['rectangle_moves'],n=r['n'],
                                      bound=r['common_signed_bound'],
                                      signed_recharge=sum(r['signed_recharge']),
                                      sign=r['sign'])
                                 for r in results if r['family']=='bitrev'
                                 and r['H']>=16 and r['B']>=64])))


if __name__ == '__main__':
    main()
