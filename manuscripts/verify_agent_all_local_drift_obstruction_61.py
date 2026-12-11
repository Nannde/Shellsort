"""Exact local drift checks for a sub-Pratt multiscale killer word."""
import json
import math
import random
from pathlib import Path
from verify_agent_budget_guarded_extraction_61 import sortpass, budget, packed


def distance(g, d):
    r = g % d
    return min(r, d-r)


def phase_size(M):
    L = math.log(M)
    return math.ceil(max(128, 16*L/math.log(L)))


def phase_set(M, rng):
    r = phase_size(M)
    assert r <= M//2
    for _ in range(100):
        gaps = rng.sample(range(M//2, M), r)
        if all(4*sum(distance(g,d) for g in gaps)>d for d in range(2,M//2+1)):
            return sorted(gaps)
    raise AssertionError('finite phase sample failed; theorem supplies existence')


def main():
    rng = random.Random(61204)
    probability_parameters = phase_moduli = large_moduli = local_tests = witnesses = allocations = 0
    for j in range(8, 2049):
        M = 1 << j
        r = phase_size(M)
        assert r <= M//2
        L = j*math.log(2)
        exponent = r*(0.5*math.log(r)-math.log(4))
        assert exponent > 5*L
        assert r*(7/8)**r < 1/4
        probability_parameters += 1
    phases = {}
    for M in (256,512,1024,2048,4096):
        gaps = phase_set(M,rng)
        phases[M] = gaps
        for d in range(2,M//2+1):
            assert 4*sum(distance(g,d) for g in gaps)>d
            if d >= len(gaps):
                good = sum(2*len(gaps)*distance(g,d)<=d for g in range(M//2,M))
                assert good*len(gaps) <= 4*(M//2)
            phase_moduli += 1
        triple = [M//2,3*M//4,M-1]
        for d in range(M//2,M+1):
            assert any(4*distance(g,d)>d for g in triple)
            large_moduli += 1
    N = 1024
    gaps = set(range(1,256))
    for M in (256,512,1024):
        gaps.update(phases[M])
        gaps.update((M//2,3*M//4,M-1))
    word = sorted(gaps,reverse=True)
    assert len(word) <= 255+sum(phase_size(M)+3 for M in (256,512,1024))
    assert budget(N,word) <= N*len(word)
    for m in range(4,N+1):
        M = 1 << (m.bit_length()-1)
        subset = list(range((m+1)//2,m)) if m < 256 else phases[M]+[M//2,3*M//4,M-1]
        assert all(g in gaps and m/4 <= g < m for g in subset)
        for d in range(2,m//2+1,2):
            D = sum(((m-1)//g)*distance(g,d) for g in subset)
            assert 4*D > d
            local_tests += 1
    for q in rng.sample(word,24):
        x = list(range(1,q+1))+[0]+list(range(q+1,N))
        for h in word:
            y,_,w,_ = sortpass(x,h)
            if h > q:
                assert y == x and w == 0
            elif h == q:
                assert w == 1
                witnesses += 1
                break
    for m in (16,32,64,128,256):
        local = rng.sample(range(m),m)
        word_local = [g for g in word if g < m]
        globalx = packed(local,m-1,2,1)
        for g in word:
            local,_,localw,_ = sortpass(local,g)
            globalx,_,w,_ = sortpass(globalx,g)
            assert globalx == packed(local,m-1,2,1) and w == 2*localw
        assert local == list(range(m)) and word_local[-1] == 1
        allocations += 1
    summary = dict(probability_parameter_checks=probability_parameters,
                   distinct_phase_drift_moduli=phase_moduli,
                   deterministic_large_moduli=large_moduli,
                   all_local_length_even_modulus_tests=local_tests,
                   actual_nonredundant_pass_witnesses=witnesses,
                   actual_guarded_local_allocations=allocations,
                   concrete_word_length=len(word),
                   concrete_mandatory_budget=budget(N,word),
                   all_checks_passed=True)
    artifact = dict(summary,phase_sets={str(M):gaps for M,gaps in phases.items()},concrete_word=word)
    Path('scratch-agent-all-local-drift-obstruction-audit-61.json').write_text(json.dumps(artifact,indent=2),encoding='utf-8')
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
