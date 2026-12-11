"""Independent finite ordinary histories for the periodic DR identities.

Executes complete insertion, retains the original fixed rank map, and
checks a conservative central interval against the analytical field.
"""
from pathlib import Path
import json


def digits(r, B, m):
    out = []
    for _ in range(m):
        out.append(r % B)
        r //= B
    return out


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def insertion(x, g):
    W = C = 0
    for i in range(g, len(x)):
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]
            W += 1
            j -= g
        x[j] = key
    return W, C, max(0, len(x)-g)


def main():
    records = []
    counts = dict(histories=0, actual_block_passes=0, checked_central_positions=0,
                  block_moves=0, block_comparisons=0, block_scans=0,
                  separately_paid_inert_entry_total=0)
    for B, m in ((2, 3), (4, 2), (4, 3), (8, 2), (4, 4)):
        H = B**m
        ds = [digits(r, B, m) for r in range(H)]
        D = H*m*(B-1)
        N = -(-(16*D*(m+1)+4*B*H+4*H)//H)*H
        V = [D-2*H*sum(row) for row in ds]
        raw = [i+V[i % H] for i in range(N)]
        rank = {key: i for i, key in enumerate(sorted(raw))}
        assert len(rank) == N
        x = [rank[key] for key in raw]
        entry = [H]+[2*H+B**j for j in range(m)]
        for g in entry:
            assert held(x, g)
            W, C, scans = insertion(x, g)
            assert W == 0
            counts['separately_paid_inert_entry_total'] += C+scans
        C0 = D
        word_fees = []
        for completed, j in enumerate(reversed(range(m))):
            d, g = B**j, H+B**j
            margin = 4*D*completed+2*D
            for i in range(margin, N-margin):
                assert x[i] == i+V[i % H]
            counts['checked_central_positions'] += N-2*margin
            start = -(-margin//H)*H
            end = ((N-margin-(B-1)*g)//H)*H
            periods = max(0, (end-start)//H)
            guaranteed = periods*H*(B-1)//2
            W, C, scans = insertion(x, g)
            assert W >= guaranteed
            assert C <= W+scans
            counts['block_moves'] += W
            counts['block_comparisons'] += C
            counts['block_scans'] += scans
            counts['actual_block_passes'] += 1
            C0 -= (B-1)*(H-d)
            V = [C0-2*H*sum(row[:j])-2*sum(B**l*row[l] for l in range(j,m))
                 for row in ds]
            margin = 4*D*(completed+1)+2*D
            for i in range(margin, N-margin):
                assert x[i] == i+V[i % H]
            counts['checked_central_positions'] += N-2*margin
            word_fees.append(dict(gap=g, moves=W, explicit_lower=guaranteed))
        assert V == [H-1-2*r for r in range(H)]
        assert all(held(x, H+B**j) for j in range(m))
        counts['histories'] += 1
        records.append(dict(B=B,m=m,H=H,N=N,entry_envelope=D,
                            exact_period_moves=m*H*(B-1)//2,passes=word_fees))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(
        scope='Fresh finite ordinary central-history and move checks; full proof uses DR and physical locality.',
        counts=counts, records=records), indent=2))
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
