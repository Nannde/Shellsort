"""Actual mixed-rank successor traffic. New scratch audit only.

No existing validator/registration is run. All events are ordinary insertion
swaps on the same original input, including paid zero-residue prefixes.
"""
import json
from collections import Counter
from itertools import permutations
from random import Random

from scratch_root_oct27_gray_residue_record_compiler import (
    bands, gray_rank, helpers, word,
)


def requests(n, bits, dyadic_top=True):
    for H, C, bi in bands(n, bits, dyadic_top):
        candidates = {H * (1 << v) for v in range(bi)}
        candidates.update(3 * H * (1 << v) for v in range(bi - 1))
        for r in range(1, min(H, n-H)):
            qs = [1] if r.bit_count() % 2 else [1 << v for v in range(bi)]
            candidates.update(q*H+r for q in qs if q*H+r < n)
        for g in sorted((g for g in candidates if g < n),
                        key=lambda g: gray_rank(g, C)):
            for h in helpers(g, C):
                if h < n:
                    yield H, C, g, h


def literal(a, g, first_id):
    events = []
    comparisons = 0
    used = set()
    for i in range(g, len(a)):
        j = i
        while j >= g:
            comparisons += 1
            if a[j-g] < a[j]:
                break
            A, b = a[j-g], a[j]
            # This is a checked property of the compiled history.
            assert A not in used and b not in used
            used.update((A, b))
            events.append(dict(id=first_id+len(events), A=A, b=b,
                               delta=A-b, i=j-g, j=j))
            a[j-g], a[j] = b, A
            j -= g
    return events, comparisons


def analyze(source, bits, dyadic_top=True):
    a = list(source)
    n = len(a)
    stats = Counter()
    inflow = Counter()
    successors = set()
    large_events = set()
    thick_successors = set()
    pending = None
    frozen = []
    sample = None
    description = list(requests(n, bits, dyadic_top))
    assert [h for H,C,g,h in description] == word(n,bits,dyadic_top)[0]
    for H, C, original, g in description:
        q, r = divmod(g, H)
        eligible = (g == original and r != 0 and r.bit_count() % 2 == 0)
        if eligible:
            assert q & (q-1) == 0
            assert all(a[i] < a[i+H] for i in range(n-H))
        events, comparisons = literal(a, g, stats['moves'])
        stats['moves'] += len(events)
        stats['comparisons'] += comparisons
        stats['scans'] += n-g
        stats['passes'] += 1
        positions={key:site for site,key in enumerate(a)}
        still_frozen=[]
        v=(g & -g).bit_length()-1
        for item in frozen:
            if item['block'] != (H,v):
                continue
            A,b=item['A'],item['b']
            if positions[A] < positions[b]:
                assert (positions[A],positions[b]) == item['positions']
                stats['frozen_continuations'] += 1
                still_frozen.append(item)
            else:
                stats['compressed_episode_deaths'] += 1
        frozen=still_frozen
        if eligible:
            for e in events:
                if 4*e['delta'] >= q:
                    large_events.add(e['id'])
        if pending is not None:
            oldH, oldr, oldq, oldevents = pending
            assert eligible and H == oldH and r == oldr and q*2 == oldq
            bykey = {k:e for e in events for k in (e['A'],e['b'])}
            for e in oldevents:
                m = oldq//2
                if e['delta'] >= m:
                    continue
                stats['forced_source_events'] += 1
                left_child, right_child = bykey[e['b']], bykey[e['A']]
                assert left_child['id'] != right_child['id']
                assert left_child['A'] == e['b']
                assert right_child['b'] == e['A']
                assert left_child['i'] == e['i']
                assert right_child['j'] == e['j']
                assert positions[e['A']] == e['i']+m*H
                assert positions[e['b']] == e['i']+m*H+r
                frozen.append(dict(A=e['A'],b=e['b'],block=(H,v),
                                   positions=(positions[e['A']],positions[e['b']])))
                for child in (left_child, right_child):
                    assert child['delta'] >= m-e['delta']
                    inflow[child['id']] += 1
                    assert inflow[child['id']] <= 2
                if 4*e['delta'] < oldq:
                    stats['quotient_thin_sources'] += 1
                    for child in (left_child,right_child):
                        assert 4*child['delta'] >= q
                        successors.add(child['id'])
                if oldq >= 4*H and e['delta'] < H:
                    stats['high_quotient_rank_thin'] += 1
                    for child in (left_child,right_child):
                        assert child['delta'] >= H
                        thick_successors.add(child['id'])
                if sample is None:
                    sample = dict(H=H, r=r, previous_quotient=oldq,
                                  source=e, successors=[left_child,right_child])
        pending = (H,r,q,events) if eligible and q >= 2 else None
    assert pending is None
    assert a == list(range(n))
    assert stats['quotient_thin_sources'] <= len(successors) <= len(large_events)
    assert stats['high_quotient_rank_thin'] <= len(thick_successors)
    return dict(n=n,bits=bits,dyadic_top=dyadic_top,**stats,
                distinct_successors=len(successors),
                distinct_thick_successors=len(thick_successors),sample=sample)


def main():
    rng = Random(271037)
    results=[]
    for n in range(2,8):
        for x in permutations(range(n)):
            results.append(analyze(x,2))
    exhaustive = len(results)
    for n in (17,33,64,65,128,256,512,1024):
        for bits in (2,3,4,5,7):
            for _ in range(4):
                x=list(range(n));rng.shuffle(x)
                results.append(analyze(x,bits))
    # All earlier requests are even on this 2-sorted entry. Its first
    # odd request is g=N/2+3 at H=4. Many of its actual swaps have span1.
    # These explicitly exercise the high-quotient implication, which
    # uniform random inputs above rarely reach.
    constructed=[]
    for exponent in range(7,13):
        n=1<<exponent
        g=n//2+3
        raw=[i+g+1 if i%2==0 else i for i in range(n)]
        ranks={v:j for j,v in enumerate(sorted(raw))}
        x=[ranks[v] for v in raw]
        row=analyze(x,exponent-2)
        assert row['high_quotient_rank_thin'] > 0
        constructed.append(row)
        results.append(row)
    with open('scratch-root-oct27-gray-wholeword-witnesses.jsonl',encoding='utf-8-sig') as f:
        for line in f:
            row=json.loads(line)
            results.append(analyze(row['input'],row['B'].bit_length()-1,False))
    totals={key:sum(row.get(key,0) for row in results) for key in (
        'moves','forced_source_events','quotient_thin_sources','high_quotient_rank_thin',
        'frozen_continuations','compressed_episode_deaths')}
    out=dict(scope='actual forward rank inflation and bounded shared incidence; no optimal-order claim',
             exhaustive_histories=exhaustive,histories=len(results),totals=totals,
             examples=[row for row in results if row.get('forced_source_events',0)][:6],
             constructed=constructed)
    with open('scratch-root-oct27-mixed-span-successors-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps({key:value for key,value in out.items() if key not in ('examples','constructed')}))


if __name__ == '__main__':
    main()
