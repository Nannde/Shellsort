"""Independent arithmetic and whole-array verification of the shared prefix.

Finite checks do not prove the asymptotic claim. The companion note gives
that argument. No previous frozen checker is imported or overwritten.
"""
from pathlib import Path
from itertools import permutations, product
import json
import random
from scratch_root_oct28_shared_companion_acquisition import generate


def closed(bits, h, n):
    mask = (1 << n)-1
    shift = h
    while shift < n:
        bits = (bits | (bits << shift)) & mask
        shift *= 2
    return bits


def smooth_scaled(n, base):
    result = set()
    x = base
    while x < n:
        y = x
        while y < n:
            result.add(y)
            y *= 3
        x *= 2
    return result


def certify(n,omit_redundant_triples=False):
    result = generate(n,omit_redundant_triples=omit_redundant_triples)
    word = result['word']
    assert len(set(word)) == len(word)
    mask = (1 << n)-1
    S = 1
    for t, h in enumerate(word, 1):
        assert 1 <= h < n
        assert all(d >= n or (S >> d)&1 for d in (2*h, 3*h))
        # All higher multiples already held; independent repeated shift
        # closure agrees with the specialized fundamental update.
        T = (S | (S << h)) & mask
        assert T == closed(S, h, n)
        S = T
        if result['k'] is not None and t == result['prefix_end']:
            g = result['g']
            expected = 1
            for target in [2*g, 3*g]+result['companions']:
                expected = closed(expected, target, n)
            assert S == expected and not (S >> g)&1
        if result['k'] is not None and t == result['target_end']:
            assert (S >> result['g'])&1
    assert S == mask
    assert result['scans'] == sum(n-h for h in word)
    assert sum(p['passes'] for p in result['phases']) == len(word)
    assert sum(p['scans'] for p in result['phases']) == result['scans']
    if result['k'] is not None:
        first = result['phases'][0]
        assert set(word[:first['end']]) == smooth_scaled(n, 2*result['g'])
        k, g = result['k'], result['g']
        assert 3*4**k+1 <= n < 3*4**(k+1)+1
        assert 9*result['companions'][0] == 7*g
        for previous, current in zip(result['companions'], result['companions'][1:]):
            assert 6*current == 8*previous+2*g
            assert 9*current == 12*previous+3*g
    return result


def run(original, result):
    n = len(original)
    a = list(original)
    W = C = B = 0
    phase_costs = []
    for phase in result['phases']:
        startW, startC, startB = W, C, B
        for h in result['word'][phase['begin']:phase['end']]:
            assert all(a[i] <= a[i+2*h] for i in range(n-2*h))
            assert all(a[i] <= a[i+3*h] for i in range(n-3*h))
            used = set()
            w = c = 0
            for i in range(h, n):
                j = i
                while j >= h:
                    c += 1
                    if a[j-h] <= a[j]:
                        break
                    assert j-h not in used and j not in used
                    used.update((j-h, j))
                    a[j-h], a[j] = a[j], a[j-h]
                    w += 1
                    j -= h
            b = n-h
            assert 2*c <= 3*b and w+c+b <= 3*b
            W += w; C += c; B += b
        phase_costs.append(dict(name=phase['name'], W=W-startW, C=C-startC, B=B-startB))
    assert a == sorted(original)
    assert B == result['scans'] and B <= C and 2*C <= 3*B
    assert 2*B <= W+C+B <= 3*B
    return dict(W=W, C=C, B=B, phases=phase_costs)


def main():
    counts = dict(arithmetic_words=0, arithmetic_passes=0, literal_histories=0,
                  literal_passes=0, large_integer_generation_cases=0)
    rows = []
    rng = random.Random(281031)
    for n in list(range(1, 10))+[3*4**k+1 for k in range(2, 11)]+[53, 257, 1024, 4097, 13001]:
        result = certify(n)
        counts['arithmetic_words'] += 1
        counts['arithmetic_passes'] += len(result['word'])
        row = dict(n=n, k=result['k'], prefix_passes=result['prefix_end'],
                   total_passes=len(result['word']), scans=result['scans'],
                   phases=result['phases'])
        if n <= 7:
            inputs = list(permutations(range(n)))+list(product((0, 1), repeat=n))
        elif n <= 4097:
            inputs = [list(range(n)), list(range(n-1, -1, -1)),
                      rng.sample(range(n), n), [rng.randrange(2) for _ in range(n)]]
        else:
            inputs = []
        for original in inputs:
            cost = run(original, result)
            counts['literal_histories'] += 1
            counts['literal_passes'] += len(result['word'])
            if len(inputs) <= 4:
                row.setdefault('actual_costs', []).append(cost)
        rows.append(row)
    # Generation only: explicitly not array or full-semigroup verification.
    large = []
    for k in (20, 80, 256):
        result = generate(3*4**k+1)
        assert len(set(result['word'])) == len(result['word'])
        assert result['scans'] == sum(result['n']-h for h in result['word'])
        assert result['word'][-1] == 1
        large.append(dict(k=k, n_bits=result['n'].bit_length(),
                          prefix_passes=result['prefix_end'], total_passes=len(result['word'])))
        counts['large_integer_generation_cases'] += 1
    refinement=[];refinement_histories=0;refinement_passes=0
    for n in [3*4**k+1 for k in range(2,11)]+[1024,4097,13001]:
        old=generate(n);new=certify(n,True)
        omitted=set(new['omitted_implied_gaps'])
        assert new['word']==[h for h in old['word'] if h not in omitted]
        saving=sum(n-h for h in omitted)
        assert old['scans']-new['scans']==saving
        row=dict(n=n,k=new['k'],optimized_prefix=new['word'][:new['prefix_end']],
                 optimized_complete_word=new['word'],omitted=sorted(omitted),
                 old_prefix_scans=sum(n-h for h in old['word'][:old['prefix_end']]),
                 new_prefix_scans=sum(n-h for h in new['word'][:new['prefix_end']]),
                 old_complete_scans=old['scans'],new_complete_scans=new['scans'],
                 exact_saved_scans=saving,
                 scope='ordinary_history' if n<=4097 else 'arithmetic_only')
        if n<=4097:
            row['actual_costs']=[]
            for original in (list(range(n-1,-1,-1)),rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)]):
                a=run(original,old);b=run(original,new)
                assert a['W']==b['W'] and a['C']-b['C']==saving and a['B']-b['B']==saving
                row['actual_costs'].append(dict(old_W_C_B=[a['W'],a['C'],a['B']],new_W_C_B=[b['W'],b['C'],b['B']]))
                refinement_histories+=2;refinement_passes+=len(old['word'])+len(new['word'])
        refinement.append(row)
    output = dict(status='PASS', counts=counts, rows=rows, generation_only=large,
                  old_identity_refinement=refinement,refinement_histories=refinement_histories,
                  refinement_matching_passes=refinement_passes,
                  scope='Paid O(Nlog^2 N) family and opt-in removal of OLD MD2 implied triples; no new seed acquisition theorem or improved global order')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(dict(status='PASS', counts=counts, generation_only=large,
                         refinement_cases=len(refinement),refinement_histories=refinement_histories,
                         refinement_matching_passes=refinement_passes)))


if __name__ == '__main__':
    main()
