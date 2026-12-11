"""Exact linear-extension DP audit; finite evidence, never a dimension claim."""
from functools import lru_cache
import itertools
import json
import random
from pathlib import Path

from verify_agent_stage_feedback_functional_61 import fixed, holes, brute_stage
from verify_agent_budget_guarded_extraction_61 import sortpass


def optimum(n, prefix, q, weights=None):
    """Assign smallest remaining rank to a currently available old-DAG vertex."""
    predecessors = [0] * n
    earlier = [0] * n
    for v in range(n):
        predecessors[v] = sum(1 << (v-g) for g in prefix if g <= v)
        earlier[v] = sum(1 << i for i in range(v % q, v, q))
    if weights is None:
        weights = [1] * n

    @lru_cache(None)
    def dp(mask):
        if not mask:
            return 0
        best = -1
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            remaining -= bit
            v = bit.bit_length()-1
            if not (predecessors[v] & mask):
                gain = weights[v] * (earlier[v] & mask).bit_count()
                best = max(best, gain + dp(mask ^ bit))
        assert best >= 0
        return best

    mask = (1 << n)-1
    value = dp(mask)
    states = dp.cache_info().currsize
    x = [-1] * n
    for rank in range(n):
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            remaining -= bit
            v = bit.bit_length()-1
            if predecessors[v] & mask:
                continue
            gain = weights[v] * (earlier[v] & mask).bit_count()
            if gain + dp(mask ^ bit) == dp(mask):
                x[v] = rank
                mask ^= bit
                break
        else:
            raise AssertionError('No optimal reconstruction transition')
    assert fixed(x,prefix)
    actual = sum(weights[j]*(x[i]>x[j]) for i in range(n)
                 for j in range(i+q,n,q))
    assert actual == value
    if all(w == 1 for w in weights):
        assert sortpass(x,q)[2] == value
    return value, x, states


def main():
    exhaustive = brute_checks = states = 0
    minimum = None
    counterexamples = []
    per_n = []
    for n in range(2,13):
        count = 0
        for q in range(1,n):
            candidates = list(range(q+1,n))
            for mask in range(1 << len(candidates)):
                prefix = [g for a,g in enumerate(candidates) if mask>>a&1]
                phi,x,visited = optimum(n,prefix,q)
                U = len(holes(n,prefix,q))
                states += visited
                count += 1
                exhaustive += 1
                record = dict(n=n,prefix=prefix,q=q,U=U,phi=phi,source=x)
                if U and (minimum is None or phi*minimum['U'] < minimum['phi']*U):
                    minimum = record
                if 2*phi < U:
                    counterexamples.append(record)
                if n<=5:
                    weighted,_,_ = optimum(n,prefix,q,[1+j%3 for j in range(n)])
                    assert (phi,weighted) == brute_stage(n,prefix,q)
                    brute_checks += 1
        per_n.append(dict(n=n,cases=count))
        print(json.dumps(dict(n=n,cases=count,minimum_ratio=minimum,
                              counterexamples=len(counterexamples))),flush=True)
    # Independent, literal pair-cycle certificate for the smallest disproof.
    # The 25 holes partition into an odd 9-cycle and eight conflicting pairs.
    n,prefix,q = 9,[4,6,7],1
    cycle = [(5,0),(6,1),(7,6),(6,3),(3,2),(8,3),(3,1),(5,3),(7,5)]
    pairs = [[(1,0),(4,1)],[(3,0),(4,3)],[(5,4),(8,5)],[(7,4),(8,7)],
             [(6,5),(5,2)],[(2,1),(7,2)],[(2,0),(4,2)],[(6,4),(8,6)]]
    from verify_agent_stage_feedback_functional_61 import toporanks,semigroup
    old = {(i,i+g) for g in prefix for i in range(n-g)}
    covered = cycle+[edge for pair in pairs for edge in pair]
    assert len(covered)==25 and set(covered)==set(holes(n,prefix,q))
    S0 = set(semigroup(prefix,n))|{0}
    conflicts = list(zip(cycle,cycle[1:]+cycle[:1]))+[tuple(pair) for pair in pairs]
    distances = []
    for (j,i),(ell,k) in conflicts:
        assert j-k in S0 and ell-i in S0
        assert toporanks(n,old|{(j,i),(ell,k)}) is None
        distances.append([j-k,ell-i])
    witness = [0,4,3,2,1,8,7,6,5]
    assert fixed(witness,prefix) and sortpass(witness,q)[2]==12
    assert optimum(n,prefix,q)[0]==12
    certificate = dict(n=n,prefix=prefix,q=q,U=25,phi=12,witness=witness,
                       conflict_cycle=cycle,conflicting_pairs=pairs,
                       old_path_distance_pairs=distances,
                       upper_bound='floor(9/2)+8=12')

    # Stronger 6/13 ratio with two triangles and ten disjoint conflict pairs.
    n,prefix,q = 10,[3,5],1
    triangles = [[(7,0),(5,1),(6,2)],[(8,1),(9,2),(7,3)]]
    pairs = [[(1,0),(3,1)],[(2,0),(3,2)],[(2,1),(4,2)],
             [(8,7),(7,5)],[(9,7),(7,6)],[(4,3),(6,4)],
             [(4,0),(5,4)],[(5,3),(6,5)],[(8,4),(9,5)],[(8,6),(9,8)]]
    old = {(i,i+g) for g in prefix for i in range(n-g)}
    covered = [edge for tri in triangles for edge in tri]+[e for pair in pairs for e in pair]
    assert len(covered)==26 and set(covered)==set(holes(n,prefix,q))
    S0 = set(semigroup(prefix,n))|{0}
    conflicts = [pair for tri in triangles for pair in itertools.combinations(tri,2)]
    conflicts += [tuple(pair) for pair in pairs]
    distances = []
    for (j,i),(ell,k) in conflicts:
        assert j-k in S0 and ell-i in S0
        assert toporanks(n,old|{(j,i),(ell,k)}) is None
        distances.append([j-k,ell-i])
    witness = [2,0,6,3,1,7,4,9,8,5]
    assert fixed(witness,prefix) and sortpass(witness,q)[2]==12
    assert optimum(n,prefix,q)[0]==12
    stronger_certificate = dict(n=n,prefix=prefix,q=q,U=26,phi=12,witness=witness,
                                conflict_triangles=triangles,conflicting_pairs=pairs,
                                old_path_distance_pairs=distances,upper_bound='2+10=12')
    scales = []
    for base in [certificate,stronger_certificate]:
        for scale in range(1,65):
            n = base['n']*scale
            q = scale
            prefix = [g*scale for g in base['prefix']]
            # Independent rank intervals for the scale residue chains.
            x = [0]*n
            for r in range(scale):
                for k,value in enumerate(base['witness']):
                    x[r+k*scale] = base['n']*r+value
            assert sorted(x)==list(range(n)) and fixed(x,prefix)
            actual = sortpass(x,q)[2]
            U = len(holes(n,prefix,q))
            assert actual==base['phi']*scale and U==base['U']*scale
            scales.append(dict(base_n=base['n'],scale=scale,n=n,q=q,U=U,
                               actual_moves=actual,source_fixed=True))

    # Bounded finite sparse-band audit; this does not model an asymptotic law.
    rng = random.Random(20261011)
    sparse = []
    for n in [12,16,20]:
        for trial in range(24):
            q = rng.randrange(1,min(6,n-1)+1)
            prefix = []
            left,right = q+1,2*q
            sample_size = 1+trial%2
            while left<n:
                band = list(range(left,min(n-1,right)+1))
                prefix.extend(rng.sample(band,min(sample_size,len(band))))
                left,right = right+1,2*right
            phi,x,visited = optimum(n,prefix,q)
            U = len(holes(n,prefix,q))
            sparse.append(dict(n=n,trial=trial,prefix=sorted(prefix,reverse=True),
                               q=q,U=U,phi=phi,states=visited,source=x))
    sparse_min = min((item for item in sparse if item['U']),
                     key=lambda item:item['phi']/item['U'])
    result = dict(scope='Every descending prefix subset through N=12',
                  exact_descending_cases=exhaustive,
                  exact_dp_states=states,
                  independent_permutation_checks=brute_checks,
                  per_n=per_n,minimum_ratio=minimum,
                  counterexamples=counterexamples,
                  exact_smallest_counterexample_certificate=certificate,
                  exact_stronger_counterexample_certificate=stronger_certificate,
                  scaled_attaining_sources=scales,
                  finite_sparse_band_seed=20261011,
                  finite_sparse_band_cases=sparse,
                  finite_sparse_band_minimum=sparse_min,
                  finite_audit_only=True,all_checks_passed=True)
    Path('scratch-agent-descending-stage-feedback-dp-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in result.items()
                      if key not in ['counterexamples','finite_sparse_band_cases',
                                     'scaled_attaining_sources']}))


if __name__ == '__main__':
    main()
