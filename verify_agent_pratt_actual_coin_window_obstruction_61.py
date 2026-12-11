"""Exact actual partner-reuse and terminal-source-consumption obstructions."""

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph


def partner_reuse():
    data = orbit(243)
    phases, final_slot = green_wire_graph(data)
    wire = dict(data['input'])
    state = dict(data['input'])
    events = []
    greens_for_four = []
    for snap in data['snapshots']:
        q = snap['q']
        for e in snap['events']:
            if e['green']:
                i, j = wire[e['u']], wire[e['v']]
                if 4 in (i, j):
                    greens_for_four.append(q)
                wire[e['u']], wire[e['v']] = wire[e['v']], wire[e['u']]
                state[e['u']], state[e['v']] = state[e['v']], state[e['u']]
        assert wire == phases[q]['wire']
        for e in snap['events']:
            if not e['green']:
                i, j = wire[e['u']], wire[e['v']]
                assert state[e['u']] == e['a'] and state[e['v']] == e['b']
                if 4 in (i, j) and q in (384, 288):
                    events.append(dict(q=q, u=e['u'], v=e['v'],
                                       a=e['a'], b=e['b'], left_wire=i, right_wire=j))
                state[e['u']], state[e['v']] = state[e['v']], state[e['u']]
        assert state == {p: r for r, p in snap['after'].items()}
    assert events == [dict(q=384, u=531, v=915, a=4, b=0, left_wire=4, right_wire=0),
                      dict(q=288, u=243, v=531, a=5, b=0, left_wire=5, right_wire=4)]
    assert not any(288 <= q <= 384 for q in greens_for_four)
    assert final_slot[4] == 531
    return events


def actual_source_consumption():
    data = orbit(1024)
    phases, final_slot = green_wire_graph(data)
    order = sorted(final_slot, key=final_slot.get)
    index = {w: k for k, w in enumerate(order)}
    y = list(order)
    positions = {r: k for k, r in enumerate(y)}
    born = {}
    births = deaths = transfers = primary = backwards = 0
    witness = None
    for snap in data['snapshots']:
        q, wire = snap['q'], phases[snap['q']]['wire']
        for e in snap['events']:
            if e['green']:
                continue
            a, b = e['a'], e['b']
            k, ell = index[wire[e['u']]], index[wire[e['v']]]
            assert y[k] == a and y[ell] == b
            killed, removed, added = [], [], []
            for pair in list(born):
                high, low = pair
                if pair == (a, b):
                    assert k < ell
                    killed.append(pair)
                    primary += 1
                    continue
                if high not in (a, b) and low not in (a, b):
                    continue
                c = low if high in (a, b) else high
                if not min(k, ell) < positions[c] < max(k, ell):
                    continue
                if k < ell:
                    if b < c < a:
                        killed.append(pair)
                    elif c < b and high == a:
                        removed.append(pair)
                        added.append((b, c))
                    elif c > a and low == b:
                        removed.append(pair)
                        added.append((c, a))
                else:
                    if c < b and high == b:
                        removed.append(pair)
                        added.append((a, c))
                    elif c > a and low == a:
                        removed.append(pair)
                        added.append((c, b))
            for pair in killed:
                origin = born.pop(pair)
                deaths += 1
                if pair == (83, 78):
                    assert origin == (1944, 9445, 11389, 94, 78)
                    assert (q, e['u'], e['v'], a, b) == (1458, 7180, 8638, 83, 41)
                    assert pair != (a, b)
                    witness = dict(origin=origin, pair=pair,
                                   death=(q, e['u'], e['v'], a, b), collateral=True)
            moved = [born.pop(pair, None) for pair in removed]
            for pair, origin in zip(added, moved):
                if origin is not None:
                    assert pair not in born
                    born[pair] = origin
                    transfers += 1
            if k > ell:
                backwards += 1
                new = [(a, b)]
                for c in range(b+1, a):
                    if ell < positions[c] < k:
                        new.extend(((a, c), (c, b)))
                for pair in new:
                    assert pair not in born
                    born[pair] = (q, e['u'], e['v'], a, b)
                    births += 1
            y[k], y[ell] = y[ell], y[k]
            positions[a], positions[b] = ell, k
            assert all(positions[high] < positions[low] for high, low in born)
        actual = snap['after']
        assert all(actual[y[index[w]]] == p for p, w in wire.items())
    assert (backwards, births, deaths, len(born), transfers, primary) == (2, 22, 12, 10, 0, 0)
    assert witness is not None
    return dict(backwards=backwards, births=births, deaths=deaths,
                terminal_survivors=len(born), primary_deaths=primary, witness=witness)


if __name__ == '__main__':
    print('PASS: actual fixed-wire monotonicity and all-terminal-source-survival obstructions')
    print(partner_reuse())
    print(actual_source_consumption())
    print('No global partner-reuse bound or universal absence of primary uptake asserted.')
