"""Independent actual live-anchor certificate budget and residual-class audit."""

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word


def check(h):
    d = orbit(h)
    nodes = {n['rank_lo']: n for n in d['nodes']}
    assert set(nodes) == set(range(h))
    initial = {rank: position for position, rank in d['input'].items()}
    visits = {r: [initial[r]] for r in nodes}
    steps = {r: 0 for r in nodes}
    transport = {r: 0 for r in nodes}
    live_green = live_extra = dead_extra = audits = 0
    for snap in d['snapshots']:
        q = snap['q']
        for r, n in nodes.items():
            if q > n['cut']:
                assert snap['before'][r] in n['positions']
                assert snap['after'][r] in n['positions']
                assert snap['after'][r] <= snap['before'][r]
                audits += 1
        for e in snap['events']:
            a, b = e['a'], e['b']
            assert a > b and q <= nodes[a]['cut']
            if q > nodes[b]['cut']:
                assert snap['after'][b] == snap['before'][b] - q
                visits[b].append(snap['after'][b])
                steps[b] += 1
                transport[b] += q
                live_green += e['green']
                live_extra += not e['green']
            elif not e['green']:
                assert q <= nodes[a]['cut'] and q <= nodes[b]['cut']
                dead_extra += 1
    for r, n in nodes.items():
        assert len(visits[r]) == len(set(visits[r]))
        assert all(x > y for x, y in zip(visits[r], visits[r][1:]))
        assert steps[r] <= len(n['T']) - 1
        assert transport[r] <= max(n['T'])
    assert live_green + live_extra <= d['certificate']
    sum_maxima = sum(max(n['T']) for n in nodes.values())
    assert sum(transport.values()) <= sum_maxima <= d['weighted_certificate']
    assert live_extra + dead_extra == sum(not e['green'] for e in d['swaps'])
    assert len(d['swaps']) <= 2*d['certificate'] - live_green + dead_extra
    return dict(h=h, C=d['certificate'], live_green=live_green,
                live_extra=live_extra, dead_extra=dead_extra,
                live_transport=sum(transport.values()), maxima=sum_maxima,
                Green_transport=d['weighted_certificate'], audits=audits)


def main():
    cases = audits = 0
    for h in pratt_word(146):
        if h == 1:
            continue
        result = check(h)
        cases += 1
        audits += result['audits']
    small = check(64)
    assert small['live_extra'] == 1 and small['dead_extra'] == 5
    print(f'PASS: {cases} complete recursive inputs, {audits} live-anchor phases')
    print(small)
    print(check(243))
    print('Exact live-anchor ceiling; both-retired-anchor activation remains open.')


if __name__ == '__main__':
    main()
