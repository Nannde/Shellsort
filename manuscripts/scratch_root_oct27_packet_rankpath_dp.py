"""Exact directed packet optimization on the common initial rank cube.

Uses section306's marked-rank idea with bit-packed actual gate histories.
Root comparison weights come from the original complete Shellsort word.
"""
import json
import math
from itertools import permutations
from pathlib import Path
from random import Random
from fractions import Fraction
from scratch_root_oct27_mixed_packet_router import compile_packets, kernel, evaluate
from scratch_root_oct27_coarse_pair_return_skeleton import literal


def binary_histories(d, program):
    histories = []
    weighted_gates = sum(chi << j for j, (_, _, chi) in enumerate(program))
    for initial in range(1 << d):
        state = initial
        events = 0
        for j, (left, right, _) in enumerate(program):
            if not (state >> left & 1) and state >> right & 1:
                state ^= (1 << left) | (1 << right)
                events |= 1 << j
        histories.append(events)
    return histories, weighted_gates


def optimize(d, program, alpha=1, beta=1, moments=False):
    history, weighted = binary_histories(d, program)
    full = (1 << d)-1
    value = [0] * (full+1)
    choice = [-1] * (full+1)
    factorials = [math.factorial(k) for k in range(d+1)]
    sums = [[0]*5 for _ in range(full+1)] if moments else None
    edges = 0
    for mask in range(full-1, -1, -1):
        rest = full ^ mask
        best = -1
        while rest:
            bit = rest & -rest; rest -= bit
            nxt = mask | bit
            # Lower threshold swaps, upper threshold does not: marked HIGH fee.
            charged = history[mask] & ~history[nxt]
            w = charged.bit_count()
            c = (charged & weighted).bit_count()
            score = alpha*w + beta*c + value[nxt]
            if score > best:
                best = score; choice[mask] = bit.bit_length()-1
            if moments:
                count = factorials[d-nxt.bit_count()]
                sw, sc, sw2, swc, sc2 = sums[nxt]
                out = sums[mask]
                out[0] += sw + w*count
                out[1] += sc + c*count
                out[2] += sw2 + 2*w*sw + w*w*count
                out[3] += swc + w*sc + c*sw + w*c*count
                out[4] += sc2 + 2*c*sc + c*c*count
            edges += 1
        value[mask] = best
    assignment = [None]*d
    mask = 0
    for rank in range(d):
        z = choice[mask]
        assignment[z] = rank
        mask |= 1 << z
    actual, _ = kernel(program, assignment)
    assert alpha*actual[0]+beta*actual[1] == value[0]
    # Verify every Bellman upper inequality and each stored equality.
    for mask in range(full):
        rest = full ^ mask
        while rest:
            bit = rest & -rest; rest -= bit
            nxt = mask | bit
            charged = history[mask] & ~history[nxt]
            score = alpha*charged.bit_count() + beta*(charged & weighted).bit_count() + value[nxt]
            assert value[mask] >= score
            if bit == 1 << choice[mask]:
                assert value[mask] == score
    result = dict(maximum=value[0], attainer=assignment, actual=actual,
                  states=full+1, edges=edges, gates=len(program))
    if moments:
        result['moment_sums'] = sums[0]
        result['count'] = factorials[d]
    return result


def optimize_fiber(coarse, word, width_limit=16):
    comp = compile_packets(coarse, word)
    source = [None]*len(coarse)
    offset = 0
    maximum = sum(comp['base'][:2])
    ew, ec = map(Fraction, comp['base'][:2])
    variance = Fraction(0)
    stats = []
    for color, sites in comp['sites'].items():
        assert len(sites) <= width_limit
        result = optimize(len(sites), comp['programs'][color], moments=True)
        for site, value in zip(sites, result['attainer']):
            source[site] = offset+value
        offset += len(sites)
        maximum += result['maximum']
        sw, sc, sw2, swc, sc2 = result['moment_sums']
        count = result['count']
        ew += Fraction(sw, count); ec += Fraction(sc, count)
        variance += Fraction(sw2+2*swc+sc2, count)-Fraction(sw+sc, count)**2
        stats.append({k:result[k] for k in ('states','edges','gates','maximum')})
    actual, endpoint = literal(source, word)
    assert evaluate(comp, source) == (actual, endpoint)
    assert actual[0]+actual[1] == maximum
    return dict(n=len(coarse), coarse=list(coarse), input=source, actual=actual,
                maximum_W_plus_C=maximum, maximum_TOTAL=maximum+comp['base'][2],
                uniform_input_conditional_mean_W=str(ew),
                uniform_input_conditional_mean_C=str(ec),
                uniform_input_conditional_variance_W_plus_C=str(variance),
                packets=stats, compatible_inputs=str(math.prod(math.factorial(len(s)) for s in comp['sites'].values())))


def main():
    rng = Random(271057)
    tests = 0
    # Independent brute permutation sums on arbitrary directed weighted programs.
    for d in range(2, 8):
        for _ in range(12):
            program = []
            for _ in range(3*d):
                a, b = rng.sample(range(d), 2)
                program.append((a, b, rng.randrange(2)))
            outcomes = [kernel(program, p)[0] for p in permutations(range(d))]
            for alpha, beta in ((1,0), (0,1), (1,1), (2,3)):
                r = optimize(d, program, alpha, beta, moments=True)
                assert r['maximum'] == max(alpha*w+beta*c for w,c in outcomes)
                assert r['moment_sums'] == [sum(w for w,c in outcomes),
                    sum(c for w,c in outcomes),sum(w*w for w,c in outcomes),
                    sum(w*c for w,c in outcomes),sum(c*c for w,c in outcomes)]
                tests += 1
    from scratch_root_oct27_gray_residue_record_compiler import word
    rows = []
    for n, bits, width in ((65,3,8), (129,5,10), (129,5,12)):
        x = list(range(n)); rng.shuffle(x)
        gaps = word(n,bits)[0]
        row = optimize_fiber([v//width for v in x], gaps)
        row.update(bits=bits, width=width)
        rows.append(row)
        print(json.dumps({k:row[k] for k in ('n','bits','width','maximum_W_plus_C','maximum_TOTAL','compatible_inputs')}), flush=True)
    Path(__file__).with_name('scratch-root-oct27-packet-rankpath-dp-audit.json').write_text(
        json.dumps(dict(brute_checks=tests, rows=rows,
                        scope='Exact JOINT conditional maxima and uniform-original-input conditional moments; coarse original arrangement fixed; not a global asymptotic bound.'), indent=2), encoding='utf-8')
    print(json.dumps(dict(brute_checks=tests)), flush=True)


if __name__ == '__main__':
    main()
