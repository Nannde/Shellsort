"""Finite verification of the all-input inversion multiplicity bound.

For p,h-sorted input (not necessarily d-sorted), q=s mod d and
A=sq-h>0, offsets with alpha<0 are counted by NK; alpha>=1 injects into a
d-inversion, with at most one preimage per residue j in {0,...,s-1}.
"""
import hashlib, itertools, json, random
from pathlib import Path


def sorted_at(x, g): return all(x[i] <= x[i + g] for i in range(len(x) - g))


def insertion(x, g):
    x = x[:]; moves = 0
    for i in range(g, len(x)):
        z = x[i]; j = i
        while j >= g and x[j - g] > z:
            x[j] = x[j - g]; j -= g; moves += 1
        x[j] = z
    return x, moves


def inversions(x, g):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i + g, len(x), g))


def check_bound(x, d, p, h, q, s):
    assert sorted_at(x, p) and sorted_at(x, h) and p % d == q % d == 1 and h % d == s % d
    A = s * q - h; delta = max(p - q, 0)
    K = sum((j * delta + A - 1) // A for j in range(1, s))
    y, moves = insertion(x, q); Id = inversions(x, d)
    assert moves <= len(x) * K + s * Id
    return moves, K, Id, inversions(y, d) - Id


def fine_exhaustive():
    counts = 0; births = []
    for d, p, h, q, n in [(4, 9, 7, 5, 12), (4, 13, 11, 9, 16), (8, 17, 11, 9, 14)]:
        A = 3 * q - h; assert A >= 2 * max(p - q, 0)
        for bits in itertools.product((0, 1), repeat=n):
            x = list(bits)
            if not (sorted_at(x, p) and sorted_at(x, h)): continue
            moves, K, Id, birth = check_bound(x, d, p, h, q, 3)
            counts += 1
            if birth > 0: births.append(dict(d=d, p=p, h=h, q=q, n=n, x=x, birth=birth))
    return counts, births


def random_general(rng):
    checks = 0
    for d, p, h, q, s in [(4, 9, 7, 5, 3), (8, 17, 11, 9, 3), (8, 25, 19, 17, 3), (8, 18, 11, 9, 3)]:
        if p % d != 1 or q % d != 1 or h % d != s: continue
        for _ in range(500):
            n = max(p, h, q) + rng.randrange(1, 12)
            x = list(range(n)); rng.shuffle(x)
            x, _ = insertion(x, p); x, _ = insertion(x, h)
            if sorted_at(x, p) and sorted_at(x, h):
                check_bound(x, d, p, h, q, s); checks += 1
    return checks


def main():
    rng = random.Random(2026101181)
    exhaustive, births = fine_exhaustive(); random_checks = random_general(rng)
    # Root's exact d=2 birth witness, outside the distinct-residue fine setup.
    w = [1, 3, 2, 4, 5, 0]; out, moves = insertion(w, 3)
    assert out == [1, 3, 0, 4, 5, 2] and inversions(w, 2) == 2 and inversions(out, 2) == 3
    root_witness = dict(d=4, n=32, p=17, h=15, q=13,
        input=[1,7,4,12,6,13,15,0,3,18,8,20,5,10,14,2,24,9,25,19,31,30,16,27,23,11,22,28,21,29,17,26],
        output=[1,7,2,12,6,13,15,0,3,16,8,20,5,10,14,4,24,9,25,19,31,30,18,27,23,11,22,28,21,29,17,26])
    assert sorted_at(root_witness['input'], 17) and sorted_at(root_witness['input'], 15)
    assert 3 * 13 - 15 >= 2 * (17 - 13)
    assert inversions(root_witness['input'], 4) == 28
    assert inversions(root_witness['output'], 4) == 29
    assert insertion(root_witness['input'], 13)[0] == root_witness['output']
    audit = dict(all_checks_passed=True, seed=2026101181,
        exhaustive_fine_inputs=exhaustive, fine_Id_births=births,
        random_bound_checks=random_checks,
        d2_birth_witness=dict(d=2, gap=3, input=w, output=out, Id_before=2, Id_after=3),
        retained_fine_Id_birth_witness=root_witness,
        proof_boundary='For t=sk+j, alpha>=1 gives u=i+kh+jp<v and x_i<=x_u, so each (u,v,j) is a d-inversion; fixed (u,v,j) determines k and i, hence at most s preimages. Alpha=0 gives u=v and cannot invert. Alpha<0 has exactly ceil(j*(p-q)_+/(sq-h)) k values per j and per i.',
        scope='finite p,h-sorted input class; no claim that complete q sorting preserves I_d or that arbitrary prefixes are d-sorted')
    outpath = 'scratch-agent-finite-Id-multiplicity-audit-61.json'
    Path(outpath).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=outpath, exhaustive=exhaustive, fine_births=len(births),
        random_checks=random_checks, sha256=hashlib.sha256(Path(outpath).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
