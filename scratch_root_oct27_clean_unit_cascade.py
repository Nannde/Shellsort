"""Recover clean same-block unit ancestry without discarding other traffic."""
import json
from collections import Counter
from scratch_root_oct27_unit_reservoir_transport import passes, valuation


def analyze(row):
    n, B = row['n'], row['B']
    a = row['input'][:]
    pos = [0]*n
    for i, z in enumerate(a):
        pos[z] = i
    touched = [-1]*n
    episodes = [None]*(n-1)
    for k in range(n-1):
        if pos[k+1] < pos[k]:
            episodes[k] = dict(parent=None, lag=pos[k]-pos[k+1],
                               block=None, lo=pos[k+1], hi=pos[k])
    events = []
    incoming = {}
    outgoing = Counter()
    components = {}
    stats = Counter()
    previous_unit = {}
    packet_samples = []
    for pid, (H, C, v, g) in enumerate(passes(n, B)):
        block = (H, v)
        for i in range(g, n):
            j = i
            while j >= g and a[j-g] > a[j]:
                left, right = j-g, j
                A, b = a[left], a[right]
                eid = len(events)
                events.append(dict(gap=g, span=A-b, block=block, pid=pid,
                                   lo=left, hi=right, upper=A, lower=b))
                if A == b+1:
                    stats['unit'] += 1
                    if b in previous_unit and previous_unit[b]['block'] == block:
                        packet = previous_unit[b]
                        assert sum(packet['neighbor_gaps']) == packet['gap']+g+packet['forcing']
                        stats['same_block_returns'] += 1
                        if not packet['nonunit_touches']:
                            length = len(packet['neighbor_gaps'])
                            assert 2 <= length <= 2*B-2 and length % 2 == 0
                            stats['unforced_returns'] += 1
                            stats['unforced_neighbor_impulses'] += length
                            if len(packet_samples) < 3:
                                packet_samples.append(dict(pair=b, H=H, valuation=v,
                                    old_gap=packet['gap'], new_gap=g,
                                    neighbor_gaps=packet['neighbor_gaps'][:]))
                    previous_unit[b] = dict(block=block, gap=g, neighbor_gaps=[],
                                            forcing=0, nonunit_touches=0)
                    for k in (b-1, b+1):
                        if k in previous_unit and previous_unit[k]['block'] == block:
                            previous_unit[k]['neighbor_gaps'].append(g)
                    ep = episodes[b]
                    assert ep is not None
                    parent = ep['parent']
                    if parent is not None:
                        pe = events[parent]
                        clean = max(touched[b], touched[b+1]) < parent
                        if pe['span'] == 1 and pe['block'] == block:
                            if ep['lag'] >= H and valuation(ep['lag']) == v:
                                stats['same_block_compatible_children'] += 1
                                if clean:
                                    assert g == ep['lag'] < pe['gap']
                                    assert (left, right) == (ep['lo'], ep['hi'])
                                    assert pe['lo'] <= left < right <= pe['hi']
                                    assert pe['pid'] < pid
                                    incoming[eid] = parent
                                    outgoing[parent] += 1
                                    stats['clean_edges'] += 1
                                    assert outgoing[parent] <= 2
                                else:
                                    stats['intervened_edges'] += 1
                            else:
                                stats['same_block_other_children'] += 1
                    root = components[incoming[eid]]['root'] if eid in incoming else eid
                    depth = components[incoming[eid]]['depth']+1 if eid in incoming else 0
                    components[eid] = dict(root=root, depth=depth)
                else:
                    touched[A] = touched[b] = eid
                    # r_k = pos(k+1)-pos(k). Record its exact signed
                    # forcing from a nonadjacent numeric transposition.
                    for k, change in ((A-1,g),(A,-g),(b-1,-g),(b,g)):
                        if k in previous_unit and previous_unit[k]['block'] == block:
                            previous_unit[k]['forcing'] += change
                            previous_unit[k]['nonunit_touches'] += 1
                changed = {k for z in (A, b) for k in (z-1, z) if 0 <= k < n-1}
                before = {k:pos[k+1]<pos[k] for k in changed}
                a[left], a[right] = b, A
                pos[b], pos[A] = left, right
                for k in changed:
                    after = pos[k+1] < pos[k]
                    if after and not before[k]:
                        episodes[k] = dict(parent=eid, lag=pos[k]-pos[k+1],
                                           block=block, lo=pos[k+1], hi=pos[k])
                    elif before[k] and not after:
                        episodes[k] = None
                j -= g
    sizes = Counter(c['root'] for c in components.values())
    branching = [e for e, degree in outgoing.items() if degree == 2]
    overlap = 0
    for parent in branching:
        ch = [e for e, p in incoming.items() if p == parent]
        x, y = (events[e] for e in ch)
        overlap += max(x['lo'], y['lo']) < min(x['hi'], y['hi'])
    assert a == list(range(n))
    return dict(n=n, B=B, **stats, components=len(sizes),
                largest_component=max(sizes.values(), default=0),
                maximum_depth=max((c['depth'] for c in components.values()), default=0),
                branching=len(branching), overlapping_branches=overlap,
                packet_samples=packet_samples)


if __name__ == '__main__':
    with open('scratch-root-oct27-gray-wholeword-witnesses.jsonl', encoding='utf-8-sig') as f:
        rows = [json.loads(line) for line in f]
    results = [analyze(row) for row in rows]
    with open('scratch-root-oct27-clean-unit-cascade-lab.json', 'w', encoding='utf-8') as f:
        json.dump(dict(results=results, scope='actual clean ancestry; no all-size component bound'), f, indent=2)
    print(json.dumps([r for r in results if r['n']==256]))
