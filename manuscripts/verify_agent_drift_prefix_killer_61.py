"""Exact prefix drift obstruction and a nonbinary one-connector repair."""
import json
import math
from pathlib import Path
from verify_agent_budget_guarded_extraction_61 import sortpass, packed, budget


def distance(g, d):
    r = g % d
    return min(r, d-r)


def drift(N, gaps, d):
    return sum(((N-1)//g)*distance(g, d) for g in gaps)


def killers(N):
    M = N//2
    candidates = list(range(N-M, N))
    remaining = set(range(2, M+1))
    chosen = []
    while remaining:
        hits = {g:{d for d in remaining if 4*distance(g,d)>d} for g in candidates}
        g = max(candidates, key=lambda q:(len(hits[q]), q))
        assert len(hits[g])*8 >= len(remaining)
        assert g not in chosen
        chosen.append(g)
        remaining -= hits[g]
    assert len(chosen) <= math.ceil(math.log(M)/math.log(8/7))+1
    return chosen


def augmented_word(N, chosen):
    assert N & (N-1) == 0
    A = N.bit_length()-1
    return sorted(set(chosen)|{1 << a for a in range(A)}|
                  {(1 << a)-1 for a in range(2, A)}, reverse=True)


def main():
    moduli = counts = wordpasses = repairs = local = 0
    maxgaps = 0
    for N in range(4, 129):
        M = N//2
        candidates = range(N-M, N)
        for d in range(2, M+1):
            bad = sum(4*distance(g,d)>d for g in candidates)
            assert bad*8 >= M
            counts += 1
        chosen = killers(N)
        maxgaps = max(maxgaps, len(chosen))
        for d in range(2, M+1):
            assert 4*drift(N, chosen, d)>d
            moduli += 1
        assert budget(N, chosen) <= M*len(chosen)
        if N & (N-1) == 0:
            Q = augmented_word(N, chosen)
            for q in Q:
                x = list(range(1, q+1))+[0]+list(range(q+1,N))
                for h in Q:
                    y, _, w, _ = sortpass(x,h)
                    if h > q:
                        assert y == x and w == 0
                    elif h == q:
                        assert w == 1
                        break
                wordpasses += 1
            # Small rank blocks ignore every top-half killer on the same input.
            m = N//4
            p = list(reversed(range(m)))
            x = packed(p, m-1, 3, 1)
            assert len(x) == N
            for q in chosen:
                y, _, w, _ = sortpass(x, q)
                assert y == x and w == 0
                local += 1
    for m in range(1, 13):
        N = 1 << (2*m)
        g = (N-1)//3
        for t in range(1, 2*m):
            d = 1 << t
            assert 4*3*distance(g,d)>d
    for m in range(2, 9):
        A = 8*m
        t = 6*m
        N = 1 << A
        h = 1 << t
        d = 2*(h-1)//3
        beta = 2*h
        g = (N-1)//3
        assert d % 2 == 0 and 2 <= d <= N//2 and g >= beta
        prefix = [1 << a for a in range(t+1,A)]+[g]
        D = drift(N,prefix,d)
        assert D <= (A-t+1)*(N//h)
        assert 4*D < d
        assert beta**4 == 16*N**3
        repairs += 1
    result = dict(exact_residue_arc_counts=counts,
                  all_modulus_killer_certificates=moduli,
                  largest_greedy_set_in_audit=maxgaps,
                  actual_nonredundant_pass_witnesses=wordpasses,
                  actual_local_block_killer_noops=local,
                  exact_nonbinary_connector_repairs=repairs,
                  all_checks_passed=True)
    Path('scratch-agent-drift-prefix-killer-audit-61.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
