"""Independent ideal-height / footrule / sparse-band spectral interface audit."""
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path
import random

from verify_agent_budget_guarded_extraction_61 import sortpass
from verify_agent_all_local_drift_obstruction_61 import phase_size
from verify_agent_all_local_deterministic_net_actual_61 import valid_drift_subset


def conductance(m,residues):
    best = Fraction(1)
    for mask in range(1,1 << m):
        size = mask.bit_count()
        if size > m//2:
            continue
        boundary = sum(1 for a in residues for r in range(m)
                       if mask>>r&1 and not (mask>>((r+a)%m)&1))
        best = min(best,Fraction(boundary,len(residues)*size))
    return best


def minimum_sine_energy(m,residues):
    return min(sum(math.sin(math.pi*t*a/m)**2 for a in residues)/len(residues)
               for t in range(1,m))


def main():
    counts = dict(exact_conductance_graphs=0,exact_prefix_ideals=0,
                  actual_global_footrule_passes=0,asymptotic_parameter_checks=0,
                  finite_valid_spectral_phase_sets=0)
    for m in range(2,8):
        patterns = {(1,),(m-1,),tuple(sorted({1,m-1})),
                    tuple(sorted({1,m//2}))}
        for residues in sorted(patterns):
            h = conductance(m,residues)
            assert h>0
            # Normalized Laplacian gap is twice the minimum sine energy;
            # lambda <= 2h is the easy Cheeger direction used in the proof.
            energy = minimum_sine_energy(m,residues)
            assert energy <= float(h)+1e-12
            counts['exact_conductance_graphs'] += 1
            n = min(2*m+3,15)
            prefix = [m]+[m+a for a in residues]
            chain_masks = [sum(1<<i for i in range(r,n,m)) for r in range(m)]
            for mask in range(1 << n):
                if any((mask>>g)&~mask for g in prefix):
                    continue
                heights = [(mask&chain).bit_count() for chain in chain_masks]
                assert all(heights[(r+a)%m]-heights[r]<=2
                           for a in residues for r in range(m))
                edge_l1 = Fraction(sum(abs(heights[(r+a)%m]-heights[r])
                                       for a in residues for r in range(m)),
                                   len(residues))
                assert edge_l1<=4*m
                median = sorted(heights)[m//2]
                median_l1 = sum(abs(v-median) for v in heights)
                assert 2*h*median_l1<=edge_l1
                mean = Fraction(sum(heights),m)
                centered_l1 = sum(abs(v-mean) for v in heights)
                assert centered_l1<=4*m/h
                count = mask.bit_count()
                natural = [(sum(1 for i in range(r,count,m))) for r in range(m)]
                dirtiness = (mask&~((1<<count)-1)).bit_count()
                assert 2*dirtiness==sum(abs(v-u) for v,u in zip(heights,natural))
                assert dirtiness<=2*m/h+Fraction(m,2)
                counts['exact_prefix_ideals'] += 1

    # Entire q-pass displacement, not accumulated swap-path length.
    for n in range(2,8):
        for x in itertools.permutations(range(n)):
            F = sum(abs(i-v) for i,v in enumerate(x))
            before_positions = [0]*n
            for i,v in enumerate(x):
                before_positions[v] = i
            for q in range(1,n):
                y,_,moves,_ = sortpass(x,q)
                after_positions = [0]*n
                for i,v in enumerate(y):
                    after_positions[v] = i
                displacement = sum(abs(a-b) for a,b in
                                   zip(before_positions,after_positions))
                after_F = sum(abs(i-v) for i,v in enumerate(y))
                assert after_F<=F
                assert q*moves<=displacement<=F+after_F<=2*F
                counts['actual_global_footrule_passes'] += 1

    # L=log(m), d=log(L). The proof's high-order log union bound / L.
    # This uses no huge physical arrays and no ordered-walk count.
    for d in range(1024,2049):
        coefficient = 1+(16*math.log(2)+15*math.log(4.5))/d-Fraction(15,14)
        assert coefficient < -Fraction(1,28)
        # exp(d)>=d^2 supplies all eventual window/low-order conditions.
        assert d*d>(15*d/14)+math.log(102)-math.log(d)
        assert math.log(64)+d/7>math.log(8)
        counts['asymptotic_parameter_checks'] += 1

    rng = random.Random(202610112)
    rows = []
    for exponent in range(8,15):
        M = 1 << exponent
        m = M//2
        r = phase_size(M)
        epsilon = math.log(m)**(-1/7)/64
        for kind in ['uniform_distinct','central_jitter']:
            for attempt in range(200):
                if r==m:
                    selected = list(range(m,M))
                elif kind=='uniform_distinct':
                    selected = sorted(rng.sample(range(m,M),r))
                else:
                    selected = []
                    for j in range(r):
                        left = m+j*m//r
                        width = (j+1)*m//r-j*m//r
                        lo,hi = (width+3)//4,3*width//4
                        assert lo<=hi
                        selected.append(left+rng.randint(lo,hi))
                energy = minimum_sine_energy(m,[g-m for g in selected])
                if valid_drift_subset(M,selected) and energy>=epsilon:
                    break
            else:
                raise AssertionError('bounded finite spectral+AL3 sampling failed')
            assert len(selected)==r and len(set(selected))==r
            rows.append(dict(M=M,m=m,r=r,kind=kind,epsilon=epsilon,
                             minimum_sine_energy=energy,
                             all_moduli_drift_valid=True,selected=selected))
            counts['finite_valid_spectral_phase_sets'] += 1
    result = dict(all_checks_passed=True,counts=counts,
                  finite_phase_seed=202610112,finite_phase_rows=rows,
                  finite_spectral_trig_checks_only=True,
                  scope='universal stage upper interfaces; no common-input lower')
    Path('scratch-agent-spectral-stage-upper-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in result.items()
                      if key!='finite_phase_rows'}))


if __name__=='__main__':
    main()
