"""Same-source arbitrary rank packets, with exact moves/comparison kernels.

Imports only pure literal insertion from the paired-rank continuation.
No existing audit or registration is executed.
"""
import json
from collections import Counter
from itertools import permutations, product
from pathlib import Path
from random import Random
from scratch_root_oct27_coarse_pair_return_skeleton import literal


def compile_packets(coarse, word):
    n = len(coarse)
    colors = sorted(set(coarse))
    assert colors == list(range(len(colors)))
    sites = {c: [i for i, v in enumerate(coarse) if v == c] for c in colors}
    wire_index = {i: j for c in colors for j, i in enumerate(sites[c])}
    programs = {c: [] for c in colors}
    a, wires = list(coarse), list(range(n))
    for g in word:
        assert g > 0
        for i in range(g, n):
            for right in range(i, g-1, -g):
                left = right-g
                if a[left] > a[right]:
                    a[left], a[right] = a[right], a[left]
                    wires[left], wires[right] = wires[right], wires[left]
                elif a[left] == a[right]:
                    c = a[left]
                    programs[c].append((wire_index[wires[left]],
                                        wire_index[wires[right]], int(left >= g)))
    base, endpoint = literal(coarse, word)
    assert a == endpoint
    return dict(sites=sites, programs=programs, base=base, final_wires=wires)


def kernel(program, values):
    values = list(values)
    w = c = 0
    for left, right, chi in program:
        if values[left] > values[right]:
            values[left], values[right] = values[right], values[left]
            w += 1
            c += chi
    return (w, c), values


def evaluate(compiled, source):
    w, c, s = compiled['base']
    final_values = {}
    for color, sites in compiled['sites'].items():
        fee, out = kernel(compiled['programs'][color], [source[i] for i in sites])
        w += fee[0]; c += fee[1]
        final_values.update(zip(sites, out))
    endpoint = [final_values[i] for i in compiled['final_wires']]
    return (w, c, s), endpoint


def local_spectra(compiled):
    laws = {}
    witnesses = {}
    for color, sites in compiled['sites'].items():
        law = Counter()
        wit = {}
        for p in permutations(range(len(sites))):
            fee, _ = kernel(compiled['programs'][color], p)
            law[fee] += 1
            wit.setdefault(fee, p)
        laws[color] = law
        witnesses[color] = wit
    return laws, witnesses


def joint_spectrum(compiled, laws):
    out = Counter({compiled['base'][:2]: 1})
    for law in laws.values():
        new = Counter()
        for (w, c), mult in out.items():
            for (dw, dc), local_mult in law.items():
                new[w+dw, c+dc] += mult*local_mult
        out = new
    return out


def attainer(compiled, witnesses, alpha=1, beta=1):
    source = [None] * len(compiled['final_wires'])
    offset = 0
    score = alpha*compiled['base'][0] + beta*compiled['base'][1]
    for color, sites in compiled['sites'].items():
        fee = max(witnesses[color], key=lambda z: alpha*z[0]+beta*z[1])
        p = witnesses[color][fee]
        for i, value in zip(sites, p):
            source[i] = offset+value
        offset += len(sites)
        score += alpha*fee[0]+beta*fee[1]
    return source, score


def run():
    stats = Counter()
    # Each original permutation occurs once per partition and word.
    for n in range(2, 8):
        for width in (3, 4):
            fibers = {}
            for x in permutations(range(n)):
                z = tuple(v//width for v in x)
                fibers.setdefault(z, []).append(x)
            for word in ((2, 3, 2, 1), (3, 2, 3, 1), (2, 3)):
                for z, inputs in fibers.items():
                    comp = compile_packets(z, word)
                    laws, witnesses = local_spectra(comp)
                    observed = Counter()
                    for x in inputs:
                        actual, endpoint = literal(x, word)
                        predicted, predicted_endpoint = evaluate(comp, x)
                        assert actual == predicted and endpoint == predicted_endpoint
                        observed[actual[:2]] += 1
                        stats['literal_fine_histories'] += 1
                    assert observed == joint_spectrum(comp, laws)
                    if max(w for w, c in observed) + max(c for w, c in observed) > max(w+c for w, c in observed):
                        stats['fibers_with_incompatible_separate_W_C_maxima'] += 1
                    for alpha, beta in ((1, 0), (0, 1), (1, 1), (2, 3)):
                        x, score = attainer(comp, witnesses, alpha, beta)
                        actual, _ = literal(x, word)
                        assert alpha*actual[0]+beta*actual[1] == score
                        assert score == max(alpha*w+beta*c for w, c in observed)
                        stats['joint_attainers'] += 1
                    stats['fibers'] += 1
    rng = Random(271055)
    example = None
    from scratch_root_oct27_gray_residue_record_compiler import word as gray_word
    for n in (17, 33, 65, 129):
        for bits in (2, 3, 5):
            source = list(range(n)); rng.shuffle(source)
            word = gray_word(n, bits)[0]
            for width in (3, 4):
                comp = compile_packets([v//width for v in source], word)
                assert evaluate(comp, source) == literal(source, word)
                laws, witnesses = local_spectra(comp)
                x, score = attainer(comp, witnesses)
                actual, _ = literal(x, word)
                assert actual[0]+actual[1] == score
                stats['larger_original_and_attainer_histories'] += 2
                if n == 129 and bits == 5 and width == 4:
                    example = dict(n=n, bits=bits, width=width,
                                   coarse=comp['base'],
                                   source_fee=literal(source, word)[0],
                                   exact_conditional_max_W_plus_C=score,
                                   attained_fee=actual,
                                   packets=len(comp['sites']),
                                   local_states=sum(sum(l.values()) for l in laws.values()))
    result = dict(counts=dict(stats), example=example,
                  scope='Exact conditional packet factorization including all mixed exterior routing. No asymptotic kernel bound; no assertion that separate W/C maxima coincide for packets larger than two.')
    Path(__file__).with_name('scratch-root-oct27-mixed-packet-router-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    run()
