"""Finite actual three-color return search, never an asymptotic proof."""
import json
import math
from pathlib import Path
from random import Random
from scratch_root_oct27_coarse_pair_return_skeleton import marked_return, literal
from scratch_root_oct27_gray_residue_record_compiler import word


def prepare(n, gaps):
    passes = []
    for g in gaps:
        masks, prefixes = [], []
        for r in range(min(g, n)):
            prefix = [0]
            for i in range(r, n, g):
                prefix.append(prefix[-1] | (1 << i))
            masks.append(prefix[-1]); prefixes.append(prefix)
        passes.append((g, masks, prefixes))
    return passes


def fast(low, markers, passes, trace=False):
    p, q = markers
    last = None
    rw = rc = 0
    contacts = []
    for pass_index, (g, masks, prefixes) in enumerate(passes):
        rp, rq = p % g, q % g
        if rp == rq:
            target = int(q > p)
            chi = int(bool(low & masks[rp] & ((1 << max(p, q))-1)))
            if last is not None and target != last:
                rw += 1; rc += chi
            if trace:
                contacts.append((pass_index, g, p, q, target, chi))
            last = target
        counts = [(low & mask).bit_count() for mask in masks]
        p, q = (rp+g*(counts[rp]+int(rp == rq and q < p)),
                rq+g*(counts[rq]+int(rp == rq and p < q)))
        low = 0
        for r, count in enumerate(counts):
            low |= prefixes[r][count]
    return (rw, rc, contacts) if trace else rw


def source_colors(n, low, marks):
    return [1 if i in marks else 0 if low & (1 << i) else 2 for i in range(n)]


def search(n, bits, steps, rng):
    gaps = word(n, bits)[0]
    passes = prepare(n, gaps)
    low = rng.getrandbits(n)
    marks = tuple(rng.sample(range(n), 2))
    low &= ~sum(1 << i for i in marks)
    value = fast(low, marks, passes)
    best = (value, low, marks)
    for step in range(steps):
        candidate_low, candidate_marks = low, marks
        if rng.randrange(4) == 0:
            which = rng.randrange(2)
            other = rng.randrange(n)
            if other in marks:
                continue
            old = marks[which]
            pair = list(marks); pair[which] = other
            candidate_marks = tuple(pair)
            bit = bool(low & (1 << other))
            candidate_low &= ~(1 << other)
            if bit:
                candidate_low |= 1 << old
            else:
                candidate_low &= ~(1 << old)
        else:
            other = rng.randrange(n)
            if other in marks:
                continue
            candidate_low ^= 1 << other
        new_value = fast(candidate_low, candidate_marks, passes)
        temperature = .2 + .5*(1-(step % 1000)/1000)
        if new_value >= value or rng.random() < math.exp((new_value-value)/temperature):
            value, low, marks = new_value, candidate_low, candidate_marks
        if value > best[0]:
            best = (value, low, marks)
    value, low, marks = best
    colors = source_colors(n, low, marks)
    independent = marked_return(colors, 1, gaps)
    rw, rc, contacts = fast(low, marks, passes, True)
    assert rw == value == independent['reversals_w']
    assert rc == independent['reversals_c']
    # Construct an ordinary compatible input making its first meeting swap.
    rank = 0; source = [None]*n
    for color in (0, 1, 2):
        sites = [i for i, c in enumerate(colors) if c == color]
        if color == 1:
            high = next(i for i in sites if i != independent['first_high'])
            for i in sites:
                source[i] = rank + int(i == high)
        else:
            for j, i in enumerate(sites): source[i] = rank+j
        rank += len(sites)
    fees, endpoint = literal(source, gaps)
    assert endpoint == list(range(n))
    return dict(n=n, bits=bits, proposals=steps, attained_reversals=value,
                comparison_reversals=rc, coarse=colors,
                contacts=contacts, input=source, actual_fees=fees)


def main():
    rng = Random(271056)
    rows = []
    for n in (16, 32, 64, 128):
        for bits in (2, 4):
            row = search(n, bits, 5000, rng)
            rows.append(row)
            print(json.dumps({k:row[k] for k in ('n','bits','attained_reversals','comparison_reversals','actual_fees')}), flush=True)
    Path(__file__).with_name('scratch-root-oct27-marker-return-search.json').write_text(
        json.dumps(dict(scope='Finite attained lower witnesses only; not maxima or asymptotic conclusions.', rows=rows), indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
