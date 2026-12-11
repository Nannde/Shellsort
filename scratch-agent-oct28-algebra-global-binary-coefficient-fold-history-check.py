"""New literal periodic and finite check of the proved BF coefficient folds."""
from itertools import product
from pathlib import Path
import json


def field(gamma):
    H = 1 << len(gamma)
    center = sum(gamma)//2
    return [center-sum(g*(r >> j & 1) for j,g in enumerate(gamma))
            for r in range(H)]


def full_period(v,g):
    H = len(v)
    D = max(abs(x) for x in v)
    out = [0]*H
    inside = [0]*H
    for r in range(H):
        for a in range(1,2*D//g+1):
            s = (r+a*g) % H
            if v[r] > a*g+v[s]:
                out[r] += 1
                inside[s] += 1
    result = [None]*H
    for r in range(H):
        motion = g*(out[r]-inside[r])
        s = (r+motion) % H
        assert result[s] is None
        result[s] = v[r]-motion
    assert all(g+result[(r+g) % H]>result[r] for r in range(H))
    return result,sum(out),max(out[i]+inside[i] for i in range(H))


def trajectory(xs,counts):
    m = len(xs)
    P = 1 << m
    gamma = [2*(1 << j)*x for j,x in enumerate(xs)]
    v = field(gamma)
    assert len({(r+v[r]) % P for r in range(P)}) == P and sum(v)==0
    events = []
    active_count = 0
    for s in reversed(range(1,m+1)):
        H = 1 << s
        if s == m:
            events.append(dict(gap=H,v=v[:],active=False,anchor=False))
        assert all(2*(1 << j) <= g <= 2*H and g % (2*(1 << j)) == 0
                   for j,g in enumerate(gamma))
        for j in reversed(range(s)):
            g = H+(1 << j)
            assert all(a <= H for a in gamma[j+1:])
            active = gamma[j] > H
            expected_gamma = gamma[:]
            if active:
                expected_gamma[j] = 2*g-gamma[j]
            actual,w,degree = full_period(v,g)
            assert actual == field(expected_gamma)
            assert w == (H//2 if active else 0) and degree <= 1
            gamma,v = expected_gamma,actual
            active_count += active
            counts['periodic_passes'] += 1
            counts['periodic_moves'] += w*(P//H)
            events.append(dict(gap=g,v=v[:],active=active,anchor=False))
        assert gamma[-1] == H
        actual,w,degree = full_period(v,H//2)
        gamma = gamma[:-1]
        expected = field(gamma)
        assert actual == expected*2 and w == H//2 and degree == 1
        v = expected
        counts['periodic_passes'] += 1
        counts['periodic_moves'] += w*(P//H)
        events.append(dict(gap=H//2,v=v[:],active=True,anchor=True))
    assert v == [0]
    counts['coefficient_lists'] += 1
    return events,active_count


def insertion(a,g):
    w = c = 0
    for i in range(g,len(a)):
        key = a[i]
        j = i
        while j >= g:
            c += 1
            if a[j-g] < key:
                break
            a[j] = a[j-g]
            j -= g
            w += 1
        a[j] = key
    return w,c,max(0,len(a)-g)


def main():
    counts = dict(coefficient_lists=0,periodic_passes=0,periodic_moves=0,
                  finite_histories=0,literal_passes=0,literal_moves=0,
                  literal_comparisons=0,literal_scans=0,central_fields=0,
                  actual_prefix_total=0,active_macro_lower_checks=0)
    for m in range(1,5):
        for xs in product(*(range(1,(1 << (m-j))+1) for j in range(m))):
            events,active = trajectory(xs,counts)
            assert active <= m*(m+1)//2
    records = []
    for m in range(2,9):
        xs = [((1 << (m-j+2))+3-(-1)**(m-j))//6 for j in range(m)]
        events,active = trajectory(xs,counts)
        assert active == m*(m+1)//2
        P = 1 << m
        exact = P*(m+active)//2
        assert exact == P*m*(m+3)//4
        records.append(dict(m=m,period=P,xs=xs,activations=active,moves_per_period=exact))
        if m not in (3,4):
            continue
        gamma = [2*(1 << j)*x for j,x in enumerate(xs)]
        initial = field(gamma)
        D = max(abs(v) for v in initial)
        L = m*(m+1)//2+m+1
        N = ((32*D*(L+1)+8*P+P-1)//P)*P
        raw = [i+initial[i % P] for i in range(N)]
        values = sorted(raw)
        rank = {x:i for i,x in enumerate(values)}
        assert len(rank) == N
        a = [rank[x] for x in raw]
        for oldgap in [P]+[2*P+(1 << j) for j in range(m)]:
            fees = insertion(a,oldgap)
            assert fees[0] == 0
            counts['actual_prefix_total'] += sum(fees)
        actual = 0
        for elapsed,event in enumerate(events,1):
            fees = insertion(a,event['gap'])
            actual += fees[0]
            counts['literal_passes'] += 1
            for key,value in zip(('literal_moves','literal_comparisons','literal_scans'),fees):
                counts[key] += value
            if event['active']:
                assert fees[0] >= N//4
                counts['active_macro_lower_checks'] += 1
            margin = 4*D*elapsed+2*D
            expected = event['v']
            for i in range(margin,N-margin):
                assert a[i] == rank[i+expected[i % len(expected)]]
                counts['central_fields'] += 1
        assert a == list(range(N))
        assert actual >= N*m*(m+3)//8
        counts['finite_histories'] += 1
        records[-1].update(finite_n=N,finite_moves=actual)
    result = dict(scope='BF arbitrary integer binary coefficients: exact same-history folds',
                  counts=counts,all_active_records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
