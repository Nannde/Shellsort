"""Uniform constants, exact gates, actual filtering branches and schedules."""
from fractions import Fraction
from itertools import islice
from math import gcd
from pathlib import Path
from random import Random
import json
import scratch_root_oct28_growing_shift_schedule as implementation


class Draws:
    def __init__(self, sequence):
        self.sequence = iter(sequence)
        self.count = 0

    def randrange(self, n):
        i = next(self.sequence)
        assert 0 <= i < n
        self.count += 1
        return i


def main():
    audit = dict(parameter_gates=0, growing_set_gates=0, active_prefix_pairs=0,
                 complete_unfiltered_pairs=0, branch_checks=0, switch_checks=0)
    K, H0 = implementation.K, implementation.BASE_H
    alpha = Fraction(K-2,K)
    assert 1-Fraction(1,4096)+Fraction(1 << 87,1 << 100) <= alpha**2
    shift_sets = [[],[0],[-3,0,3],list(range(-8,9)),[0,10**6]]
    for shifts in shift_sets:
        S,H,r = implementation.parameters(shifts)
        for n in [1024*K*r*H*H-1,1024*K*r*H*H,4096*K*r*H*H-1]:
            result = implementation.quantitative_gate(n,S)
            assert result['eligible'] == (n >= 1024*K*r*H*H)
            D = result['D']
            if result['eligible']:
                assert 1024*K*r*D*D <= n < 4096*K*r*D*D
                assert 4*D*D >= Fraction(n,1024*K*r)
                # Exact powers certify the uniform n^(3/2)/r^(3/2) bound.
                assert (n*D)**2*(1024**2*K*r**3) >= n**3*(16*r)**2
                assert (K*D) > (1 << 248)*max(1,len(S))**8*(3*max(map(abs,S),default=0)+3)**9
            audit['parameter_gates'] += 1
        # Finite prefix of a production word, not reported as a full run.
        n = 8*H
        first32 = list(islice(implementation.word(n,S,Random(len(S))),32))
        h = (n-1)//2
        previous = None
        last = n
        for i in range(0,32,2):
            q,companion = first32[i:i+2]
            assert h >= H and last > q > companion > 1 and companion == q-2
            if previous is not None:
                assert all(gcd(previous+s,q+s)**3 <= h for s in S)
            previous,last = q,companion
            h = K*h//(K+1)-2
            audit['active_prefix_pairs'] += 1
        # Calendar switches mode below H but keeps executing paired passes.
        h = H
        next_h = K*h//(K+1)-2
        assert H0 <= next_h < H and next_h >= alpha*h
        audit['switch_checks'] += 1

    # Genuine rejection followed by genuine bypass below the cutoff.
    S,H,_ = implementation.parameters([0,3])
    for active in [True,False]:
        D = H+1 if active else H//8+1
        bad = (K+1)*D
        p = (K+3)*D
        old_h = (K+1)*bad//K
        h = K*old_h//(K+1)-2
        if not active:
            # Keep a legal adjacent block below H using a smaller modulus.
            D = H//(32*K)+1
            bad,p = (K+1)*D,(K+3)*D
            old_h = (K+1)*bad//K
            h = K*old_h//(K+1)-2
        assert old_h <= p < old_h+old_h//K and H0 <= h
        first = h if h % 2 else h+1
        assert h <= bad < h+h//K and gcd(p,bad)**3 > h
        good = bad+2
        while any(gcd(p+s,good+s)**3 > h for s in S):
            good += 2
        assert good < h+h//K
        scripted = Draws([(bad-first)//2,(good-first)//2])
        chosen = implementation.draw(h,p,S,H,scripted)
        assert chosen == (good if active else bad)
        assert scripted.count == (2 if active else 1)
        audit['branch_checks'] += 1

    # Growing S_N, all offsets through bitlength(N), at astronomical N.
    gates = []
    for exponent in [4096,8192,16384]:
        n = 1 << exponent
        shifts = range(n.bit_length()+1)
        result = implementation.quantitative_gate(n,shifts)
        assert result['eligible']
        assert result['r'] == 2*n.bit_length()+5
        gates.append(dict(N=f'2^{exponent}', shifts=n.bit_length()+1,
                          filter_cutoff_bits=result['filter_h'].bit_length(),
                          D_bits=result['D'].bit_length()))
        audit['growing_set_gates'] += 1
    # A full production word through the low (unfiltered) regime.
    n = 3*H0
    S,H,_ = implementation.parameters([0,3])
    stream = implementation.word(n,S,Random(17))
    h = (n-1)//2
    last = n
    while h >= H0:
        assert h < H
        q,companion = next(stream),next(stream)
        assert last > q > companion and companion == q-2
        assert h <= q < h+h//K
        last = companion
        h = K*h//(K+1)-2
        audit['complete_unfiltered_pairs'] += 1
    assert next(stream) == 1 and list(stream) == []
    for n in [1,2,10,100]:
        assert list(implementation.word(n,[0,3],Random(1))) == ([] if n == 1 else [1])
    result = dict(status='PASS', counts=audit, growing_gates=gates,
                  scope='uniform two-regime mean construction and quantitative source gate; not a minimax solution')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
