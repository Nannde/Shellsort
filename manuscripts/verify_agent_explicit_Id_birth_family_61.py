"""Exact unbounded ternary family with an I_d birth after q-sorting."""
import hashlib, json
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


def Id(x, d):
    # Count inversions independently in each d-chain in O(N log N).
    total = 0
    for a in range(d):
        chain = [x[i] for i in range(a, len(x), d)]
        vals = {v: j + 1 for j, v in enumerate(sorted(set(chain)))}
        bit = [0] * (len(vals) + 1); seen = 0
        for v in chain:
            z = vals[v]; le = 0; k = z
            while k:
                le += bit[k]; k -= k & -k
            total += seen - le; k = z
            while k < len(bit): bit[k] += 1; k += k & -k
            seen += 1
    return total


def rank_compress(x):
    rank = {v: i for i, v in enumerate(sorted(x))}
    return [rank[v] for v in x]


def family(d, M):
    assert d >= 4 and M % d == 0 and M > 3 * d
    q, p, h, N = M - d + 1, M + 1, M - d + 3, M - d + 1 + 2 * d + 1
    raw = [0] * N
    raw[0], raw[h], raw[p], raw[q], raw[q + 2 * d] = 3, 3, 3, 1, 2
    assert sorted_at(raw, p) and sorted_at(raw, h)
    before = Id(raw, d)
    out, moves = insertion(raw, q)
    assert moves == 1
    # The insertion result has the 0/q swap; preserve it explicitly because
    # the local `raw` name above is intentionally immutable for the count.
    swapped = raw[:]; swapped[0], swapped[q] = swapped[q], swapped[0]
    assert out == swapped and sorted_at(out, q)
    after = Id(out, d)
    assert before == (q - 1) // d + 4 and after == before + 1
    distinct = [(N + 1) * z + i for i, z in enumerate(raw)]
    compressed = rank_compress(distinct)
    compressed_out, moves2 = insertion(compressed, q)
    assert moves2 == 1 and Id(compressed, d) == before and Id(compressed_out, d) == after
    assert sorted_at(compressed, p) and sorted_at(compressed, h)
    return dict(d=d, M=M, N=N, q=q, p=p, h=h, moves=moves, Id_before=before,
        Id_after=after, formula=(q - 1) // d + 4, distinct_moves=moves2,
        distinct_Id_before=Id(compressed, d), distinct_Id_after=Id(compressed_out, d),
        raw=raw, output=out, compressed=compressed, compressed_output=compressed_out)


def main():
    rows = []
    # Small exact checks and high-scale fit checks, including the requested
    # d=64, r=128 point. M can be increased indefinitely through multiples of d.
    for d, M, r in [(4, 32, 2), (4, 512, 16), (4, 8192, 128),
                    (8, 8192, 64), (16, 16384, 64), (64, 131072, 128)]:
        row = family(d, M); row['r'] = r
        row['fit_M_ge_16rd'] = M >= 16 * r * d
        row['fit_delta_le_2M_over_r'] = d <= 2 * M / r
        rows.append(row)
    audit = dict(all_checks_passed=True,
        scope='unbounded finite p/h-sorted ternary family; exact q-pass I_d birth; no affine-source or full-word claim',
        formula='N=q+2d+1; q=M-d+1; p=M+1; h=M-d+3; Id_before=(q-1)/d+4; Id_after=Id_before+1',
        rows=rows)
    out = 'scratch-agent-explicit-Id-birth-family-audit-61.json'
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=out, rows=len(rows), sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
