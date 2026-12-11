"""New independent multiclock exact-periodic and finite insertion checker."""
from itertools import product
from pathlib import Path
import json


def field(B, gamma):
    H = B**len(gamma)
    center = sum(gamma)*(B-1)//2
    result = []
    for r in range(H):
        value = center
        q = r
        for coefficient in gamma:
            value -= coefficient*(q % B)
            q //= B
        result.append(value)
    return result


def periodic_pass(v,g):
    H = len(v)
    D = max(abs(x) for x in v)
    outgoing = [0]*H
    incoming = [0]*H
    for r in range(H):
        for a in range(1,2*D//g+1):
            s = (r+a*g) % H
            if v[r] > a*g+v[s]:
                outgoing[r] += 1
                incoming[s] += 1
    result = [None]*H
    for r in range(H):
        motion = g*(outgoing[r]-incoming[r])
        s = (r+motion) % H
        assert result[s] is None
        result[s] = v[r]-motion
    assert all(g+result[(r+g) % H] > result[r] for r in range(H))
    assert len({(r+result[r]) % H for r in range(H)}) == H
    return result,sum(outgoing)


def clocks(m):
    for bits in product((0,1),repeat=m-1):
        kappa = [0]*m
        kappa[-1] = m
        for j in range(m-2,-1,-1):
            kappa[j] = kappa[j+1]-bits[j]
        assert all(j+1 <= x <= m for j,x in enumerate(kappa))
        yield kappa


def stages(B,kappa):
    m = len(kappa)
    P = B**m
    gamma = [2*B**k for k in kappa]
    v = field(B,gamma)
    assert sum(v) == 0
    assert len({(r+v[r]) % P for r in range(P)}) == P
    yield dict(kind='entry',gap=None,gamma=gamma[:],v=v,price=0)
    # Every emitted expected field has current period, regardless of P.
    for s in range(m,0,-1):
        H = B**s
        assert len(v) == H
        yield dict(kind='anchor_inert',gap=H,gamma=gamma[:],v=v,price=0)
        for j in reversed(range(s)):
            active = gamma[j] == 2*H
            price = H*(B-1)//2 if active else 0
            following = gamma[:]
            if active:
                following[j] = 2*B**j
            expected = field(B,following)
            actual,w = periodic_pass(v,H+B**j)
            assert actual == expected and w == price,(B,kappa,s,j,w,price)
            assert all(B*following[l] >= following[l+1] for l in range(s-1))
            gamma,v = following,actual
            yield dict(kind='active' if active else 'waiting_or_retired',
                       gap=H+B**j,gamma=gamma[:],v=v,price=w)
        h = H//B
        actual,w = periodic_pass(v,h)
        gamma = gamma[:-1]
        expected = field(B,gamma)
        assert actual == expected*B and w == H*(B-1)//2
        v = expected
        yield dict(kind='anchor_reduce',gap=h,gamma=gamma[:],v=v,
                   price=w)


def insertion(a,g):
    moves = comparisons = 0
    for i in range(g,len(a)):
        key = a[i]
        j = i
        while j >= g:
            comparisons += 1
            if a[j-g] < key:
                break
            a[j] = a[j-g]
            moves += 1
            j -= g
        a[j] = key
    return moves,comparisons,max(0,len(a)-g)


def main():
    counts = dict(clock_paths=0,periodic_passes=0,digit_activations=0,
                  finite_histories=0,literal_passes=0,literal_moves=0,
                  literal_comparisons=0,literal_scans=0,central_fields=0)
    summaries = []
    for B,m in ((2,2),(2,3),(2,4),(2,5),(4,2),(4,3),(8,2)):
        for kappa in clocks(m):
            events = list(stages(B,kappa))
            P = B**m
            price = 0
            for event in events:
                if event['gap'] is None:
                    continue
                # Every local period divides original P.
                local_before = event['gap']*B if event['kind']=='anchor_reduce' else len(event['v'])
                price += event['price']*(P//local_before)
                counts['periodic_passes'] += 1
                counts['digit_activations'] += event['kind']=='active'
            assert price == P*m*(B-1),(B,kappa,price)
            assert events[-1]['v'] == [0]
            counts['clock_paths'] += 1
            summaries.append(dict(B=B,m=m,kappa=kappa,period=P,moves=price))
    # Finite raw keys and their one-time ordinary rank standardization.
    for B,kappa in ((2,[1,2,3,4]),(2,[3,3,4,4]),(4,[1,2]),(4,[2,2])):
        events = list(stages(B,kappa))
        P = B**len(kappa)
        initial = events[0]['v']
        D = max(abs(v) for v in initial)
        L = len(kappa)*(len(kappa)+1)//2+len(kappa)+1
        N = ((32*D*(L+1)+P-1)//P)*P
        raw = [i+initial[i % P] for i in range(N)]
        sorted_values = sorted(raw)
        assert len(set(raw)) == N
        rank = {value:i for i,value in enumerate(sorted_values)}
        a = [rank[value] for value in raw]
        assert all(a[i]<a[i+P] for i in range(N-P))
        for j in range(len(kappa)):
            gap = 2*P+B**j
            assert all(a[i]<a[i+gap] for i in range(max(0,N-gap)))
        # Execute each duplicate anchor just once, as in the theorem word.
        elapsed = 0
        previous_anchor = None
        total_w = 0
        for event in events[1:]:
            gap = event['gap']
            if event['kind']=='anchor_inert' and gap==previous_anchor:
                continue
            fee = insertion(a,gap)
            elapsed += 1
            total_w += fee[0]
            counts['literal_passes'] += 1
            for name,value in zip(('literal_moves','literal_comparisons','literal_scans'),fee):
                counts[name] += value
            margin = 4*D*elapsed+2*D
            expected = event['v']
            for i in range(margin,N-margin):
                raw_value = i+expected[i % len(expected)]
                assert a[i] == rank[raw_value],(B,kappa,event['kind'],gap,i)
                counts['central_fields'] += 1
            previous_anchor = gap if event['kind']=='anchor_reduce' else None
        assert a == list(range(N))
        assert total_w <= N*len(kappa)*(B-1)+192*D*D*L
        counts['finite_histories'] += 1
    result = dict(scope='restricted multiclock original-input family, complete paid history',
                  counts=counts,periodic_summaries=summaries)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(counts=counts,last=summaries[-1])))


if __name__=='__main__':
    main()
