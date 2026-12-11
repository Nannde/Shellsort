"""Independent literal-swap verification of the growing-arity family."""
from pathlib import Path
import bisect
import hashlib
import json


def source(m):
    k = 2*m+1
    x = [-1]*(k*(m+1))
    count = [0]*k
    positions = []
    for j in range(k):
        row = []
        for ell in range(m+1):
            color = (j+ell) % k
            pos = color+k*count[color]
            count[color] += 1
            x[pos] = (m+1)*j+ell
            row.append(pos)
        positions.append(row)
    assert count == [m+1]*k
    return x,positions


def inv(a):
    seen = []
    out = 0
    for v in a:
        out += len(seen)-bisect.bisect_right(seen,v)
        bisect.insort(seen,v)
    return out


def swap_pass(a,q):
    x = list(a)
    w = 0
    for i in range(q,len(x)):
        j = i
        while j >= q and x[j-q] > x[j]:
            lo,hi = x[j],x[j-q]
            assert not any(lo < v < hi for v in x[j-q+1:j])
            x[j-q],x[j] = x[j],x[j-q]
            w += 1
            j -= q
    return x,w


def main():
    checks = dict(single_blocks=0,rank_positions=0,group_decompositions=0,
                  ordered_repetitions=0,literal_unit_drop_exchanges=0)
    for m in range(1,25):
        k,q,L = 2*m+1,2*m,m+1
        x,pos = source(m)
        P = len(x)
        assert sorted(x) == list(range(P))
        for h in (k,k+1):
            assert all(x[i] < x[i+h] for i in range(P-h))
        for j,row in enumerate(pos):
            u,v = max(0,m-j),min(m,k-j)
            for ell,p in enumerate(row):
                pred = ((k+1)*j+ell if ell < u else
                        k*m+j-q*ell if ell <= v else
                        (k+1)*j+ell-k*(m+1))
                assert p == pred
                checks['rank_positions'] += 1
            mid = row[u:v+1]
            assert all(mid[i+1]-mid[i] == -q for i in range(len(mid)-1))
            middle_residue = mid[0] % q
            singles = row[:u]+row[v+1:]
            assert len({p % q for p in singles}) == len(singles)
            assert all(p % q != middle_residue for p in singles)
            checks['group_decompositions'] += 1
        for root in range(q):
            labels = [z//L for z in x[root::q]]
            assert labels == sorted(labels)
        y,w = swap_pass(x,q)
        assert w == m*(m+1)*(m+2)//3
        assert inv(x)-inv(y) == w
        checks['single_blocks'] += 1
        checks['literal_unit_drop_exchanges'] += w
        for copies in (2,3):
            if m > 12 and copies == 3:
                continue
            a = [v+block*P for block in range(copies) for v in x]
            for h in (k,k+1):
                assert all(a[i] < a[i+h] for i in range(len(a)-h))
            b,W = swap_pass(a,q)
            assert W == copies*w and inv(a)-inv(b) == W
            assert 12*k*W == len(a)*(k-1)*(k+3)
            deficit = q*W-(inv(a)-inv(b))
            assert 12*k*deficit == len(a)*(k-2)*(k-1)*(k+3)
            checks['ordered_repetitions'] += 1
            checks['literal_unit_drop_exchanges'] += W
    root = Path(__file__).resolve().parent
    names = ['verify_root_bulk_inefficient_exchange.py',
             'scratch-root-bulk-inefficient-exchange.md']
    result = dict(all_checks_passed=True,checks=checks,lean_verified=False,
                  unrestricted_optimality_resolved=False,
                  hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-bulk-inefficient-exchange-audit.json').write_text(
        json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
