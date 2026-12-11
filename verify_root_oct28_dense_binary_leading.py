"""Fresh literal complete all-N word: BF source and exact C/W/scan ledger."""
from itertools import permutations
from pathlib import Path
import json


def word(N):
    result = []
    for s in reversed(range((N-1).bit_length())):
        H = 1 << s
        if H < N:
            result.append(H)
        result += [H+(1 << j) for j in reversed(range(s)) if H+(1 << j) < N]
    return result


def execute(x, gs, period=None):
    W = C = scans = roots = highmoves = 0
    for g in gs:
        touched = set()
        wg = cg = rg = 0
        for i in range(g,len(x)):
            key,j = x[i],i
            while j >= g:
                cg += 1
                if x[j-g] < key:
                    break
                other = x[j-g]
                assert key not in touched and other not in touched
                touched.add(key); touched.add(other)
                rg += int(j-g < g)
                x[j] = other
                j -= g
                wg += 1
            x[j] = key
        sg = len(x)-g
        assert cg == sg+wg-rg and rg <= g and 2*wg <= len(x)
        if period is not None and g >= 2*period:
            highmoves += wg
        W += wg; C += cg; scans += sg; roots += rg
    assert x == list(range(len(x)))
    assert C == scans+W-roots
    return dict(moves=W,comparisons=C,scans=scans,root_successes=roots,high_moves=highmoves)


def main():
    stats = dict(exhaustive_histories=0,finite_source_histories=0,
                 finite_source_passes=0,source_moves=0,source_comparisons=0,
                 source_scans=0,source_root_successes=0)
    for N in range(2,8):
        gs = word(N)
        for p in permutations(range(N)):
            execute(list(p),gs)
            stats['exhaustive_histories'] += 1
    records = []
    for m,N in ((2,4099),(3,8197),(4,32773),(5,65539)):
        P = 1 << m
        gamma = [2*(1 << j)*(1+(1 << (m-j+1))//3) for j in range(m)]
        D = sum(gamma)//2
        n0 = N//P*P
        raw = [i+D-sum(gamma[j]*((i >> j)&1) for j in range(m)) for i in range(n0)]
        ranks = {key:rank for rank,key in enumerate(sorted(raw))}
        assert len(ranks) == n0
        x = [ranks[key] for key in raw]+list(range(n0,N))
        gs = word(N)
        # Every row strictly above P is inert on the same original source.
        for g in gs:
            if g >= 2*P:
                assert all(x[i] < x[i+g] for i in range(N-g))
        result = execute(x,gs,P)
        assert result['high_moves'] == 0
        T = m*(m+3)//2
        lower_twice = N*T-8*D*(T+1)**2-8*P*(T+1)
        assert 2*result['moves'] >= lower_twice
        assert result['scans'] == N*len(gs)-sum(gs)
        stats['finite_source_histories'] += 1
        stats['finite_source_passes'] += len(gs)
        for name in ('moves','comparisons','scans','root_successes'):
            stats['source_'+name] += result[name]
        records.append(dict(N=N,m=m,P=P,D=D,passes=len(gs),
                            explicit_move_lower_numerator=lower_twice,
                            explicit_move_lower_denominator=2,**result))
    output = dict(scope='Actual matching and C=W+scans-root identity; all-N leading limit follows from DL proof.',
                  stats=stats,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2))
    print(json.dumps(stats))


if __name__ == '__main__':
    main()
