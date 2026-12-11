"""Actual complete-insertion four-color SAT, not free marker positions.

The two middle colors occur once each. LOW/HIGH repetitions can be lifted
to distinct ordinary ranks without changing either marker trajectory.
"""
import json
from pathlib import Path
import z3
from scratch_root_oct27_gray_residue_record_compiler import word


def replay(source, gaps, marked_pair):
    a = list(source)
    w = c = scans = 0
    events = []
    low, high = marked_pair
    for step, g in enumerate(gaps):
        scans += max(0, len(a)-g)
        for i in range(g, len(a)):
            j = i
            while j >= g:
                c += 1
                if a[j-g] <= a[j]:
                    break
                if (a[j-g], a[j]) == (high, low):
                    events.append(dict(step=step, gap=g, left=j-g, right=j,
                                       comparison_increment=int(j-g >= g)))
                a[j-g], a[j] = a[j], a[j-g]
                w += 1
                j -= g
    return dict(endpoint=a, moves=w, comparisons=c, scans=scans,
                marker_events=events)


def solve(n, bits, target, timeout_ms=15000):
    gaps = word(n, bits)[0]
    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    initial = [z3.BitVec(f'x_{i}', 2) for i in range(n)]
    solver.add(z3.PbEq([(x == 1, 1) for x in initial], 1))
    solver.add(z3.PbEq([(x == 2, 1) for x in initial], 1))
    state = list(initial)
    hits = []
    gates = 0
    for g in gaps:
        for i in range(g, n):
            for right in range(i, g-1, -g):
                left = right-g
                a, b = state[left], state[right]
                hits.append(z3.And(a == 2, b == 1))
                small = z3.BitVec(f'lo_{gates}', 2)
                large = z3.BitVec(f'hi_{gates}', 2)
                inv = z3.UGT(a, b)
                solver.add(small == z3.If(inv, b, a))
                solver.add(large == z3.If(inv, a, b))
                state[left], state[right] = small, large
                gates += 1
    solver.add(z3.PbGe([(h, 1) for h in hits], target))
    status = solver.check()
    out = dict(n=n, bits=bits, target_unit_services=target,
               status=str(status), timeout_ms=timeout_ms, gates=gates)
    if status == z3.sat:
        model = solver.model()
        colors = [model.eval(x).as_long() for x in initial]
        k = colors.count(0)
        source = [None]*n
        ranks = {0:iter(range(k)), 1:iter([k]), 2:iter([k+1]),
                 3:iter(range(k+2, n))}
        for i, color in enumerate(colors):
            source[i] = next(ranks[color])
        actual = replay(source, gaps, (k, k+1))
        assert len(actual['marker_events']) >= target
        assert actual['endpoint'] == list(range(n))
        out.update(colors=colors, input=source, marked_pair=[k,k+1],
                   actual=actual)
    elif status == z3.unknown:
        out['reason'] = solver.reason_unknown()
    return out


if __name__ == '__main__':
    rows = []
    for args in ((16,1,5), (32,1,7), (32,2,6)):
        result = solve(*args)
        rows.append(result)
        print(json.dumps(result), flush=True)
    Path(__file__).with_name('scratch-root-oct27-marker-exact-oracle-results.json').write_text(
        json.dumps(dict(scope='Finite complete original-input constraints; UNSAT is not an all-N proof and UNKNOWN is no result.', rows=rows), indent=2), encoding='utf-8')
