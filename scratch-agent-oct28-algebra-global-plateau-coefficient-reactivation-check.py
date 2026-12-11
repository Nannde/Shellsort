"""Fresh PB backward coefficients, split anchors, and ordinary finite history."""
from pathlib import Path
import json


def radices(h,t):
    return [1 << min(t,h-j) for j in range(0,h,t)]


def coefficients(hs,t):
    tables = [None]*(len(hs)-1)
    posttables = [None]*(len(hs)-1)
    future = None
    for s in reversed(range(len(hs)-1)):
        H = 1 << hs[s]
        posts = []
        gamma = []
        for j in range(len(radices(hs[s],t))):
            d = 1 << (j*t)
            post = future[j] if future is not None and j < len(future) else 2*d
            g = 2*(H+d)-post
            assert g % (2*d)==0 and H+2*d <= g <= 2*H
            assert 2*d <= post <= H
            posts.append(post)
            gamma.append(g)
        posttables[s],tables[s] = posts,gamma
        future = gamma
    return tables,posttables


def field(h,t,gamma):
    H = 1 << h
    bs = radices(h,t)
    assert len(bs)==len(gamma)
    center = sum(g*(b-1) for g,b in zip(gamma,bs))//2
    values = []
    for r in range(H):
        q = r
        v = center
        for g,b in zip(gamma,bs):
            v -= g*(q % b)
            q //= b
        values.append(v)
    assert sum(values)==0 and len({(r+v) % H for r,v in enumerate(values)})==H
    return values


def fullpass(v,g):
    H = len(v)
    D = max(abs(x) for x in v)
    out = [0]*H
    incoming = [0]*H
    for r in range(H):
        for a in range(1,2*D//g+1):
            s = (r+a*g) % H
            if v[r]>a*g+v[s]:
                out[r] += 1
                incoming[s] += 1
    result = [None]*H
    for r in range(H):
        motion = g*(out[r]-incoming[r])
        s = (r+motion) % H
        assert result[s] is None
        result[s] = v[r]-motion
    assert all(g+result[(r+g) % H]>result[r] for r in range(H))
    return result,sum(out)


def trajectory(hs,t,counts):
    tables,posts = coefficients(hs,t)
    P = 1 << hs[0]
    v = field(hs[0],t,tables[0])
    events = [dict(kind='initial',gap=P,v=v[:],row_price=0,original_period_price=0)]
    rowprice = 0
    for s,h in enumerate(hs[:-1]):
        H = 1 << h
        gamma = tables[s][:]
        assert v == field(h,t,gamma)
        bs = radices(h,t)
        for j in reversed(range(len(gamma))):
            d = 1 << (j*t)
            assert all(a<=H for a in gamma[j+1:])
            expected_gamma = gamma[:]
            expected_gamma[j] = posts[s][j]
            actual,w = fullpass(v,H+d)
            assert actual==field(h,t,expected_gamma)
            assert w==H*(bs[j]-1)//2
            counts['exact_row_passes'] += 1
            counts['partial_top_rows'] += j==len(gamma)-1 and bs[j] < (1 << t)
            counts['periodic_moves_original_period'] += w*(P//H)
            rowprice += w*(P//H)
            events.append(dict(kind='row',gap=H+d,v=actual,
                               row_price=bs[j]-1,original_period_price=w*(P//H)))
            gamma,v = expected_gamma,actual
        nh = hs[s+1]
        newH = 1 << nh
        desired = tables[s+1] if s+1 < len(tables) else [2*(1 << (j*t)) for j in range(len(radices(nh,t)))]
        actual,w = fullpass(v,newH)
        expected = field(nh,t,desired)
        assert actual == expected*(H//newH)
        assert gamma[:len(desired)]==desired
        counts['exact_anchor_reductions'] += 1
        counts['split_partial_anchor_reductions'] += nh % t != 0
        counts['periodic_moves_original_period'] += w*(P//H)
        v = expected
        events.append(dict(kind='anchor',gap=newH,v=v[:],row_price=0,
                           original_period_price=w*(P//H)))
    target = P*sum(sum(b-1 for b in radices(h,t)) for h in hs[:-1])//2
    assert rowprice==target
    counts['plateaus'] += 1
    return events


def insertion(a,g):
    w = c = 0
    for i in range(g,len(a)):
        key = a[i]
        j = i
        while j>=g:
            c += 1
            if a[j-g]<key:
                break
            a[j]=a[j-g]
            j-=g
            w+=1
        a[j]=key
    return w,c,max(0,len(a)-g)


def main():
    counts = dict(plateaus=0,exact_row_passes=0,partial_top_rows=0,
                  exact_anchor_reductions=0,split_partial_anchor_reductions=0,
                  periodic_moves_original_period=0,finite_histories=0,
                  literal_passes=0,literal_row_moves=0,literal_anchor_moves=0,
                  literal_comparisons=0,literal_scans=0,central_fields=0,
                  actually_paid_prefix_total=0,finite_row_lower_checks=0)
    cases = [([5,4,2],3),([6,5,3,2],2),([7,6,4,3],3),
             ([8,6,5,3],3),([8,7,5,4,2],3),([7,4,1],4),([3,2,1],5)]
    records = []
    for hs,t in cases:
        events = trajectory(hs,t,counts)
        P = 1 << hs[0]
        records.append(dict(hs=hs,t=t,period=P,passes=len(events),
                            row_moves_per_period=sum(e['original_period_price'] for e in events if e['kind']=='row')))
        if hs not in ([5,4,2],[6,5,3,2]):
            continue
        initial = events[0]['v']
        D = max(abs(v) for v in initial)
        T = len(events)
        N = ((32*D*(T+1)+16*P+P-1)//P)*P
        raw = [i+initial[i % P] for i in range(N)]
        rank = {value:i for i,value in enumerate(sorted(raw))}
        assert len(rank)==N
        a = [rank[x] for x in raw]
        # A real earlier table: every one of these passes is inert on this input.
        older = [2*P]
        d=1
        while d<2*P:
            older.append(2*P+d)
            d*=1 << t
        for g in older:
            fee=insertion(a,g)
            assert fee[0]==0
            counts['actually_paid_prefix_total'] += sum(fee)
        rowmoves = 0
        for elapsed,e in enumerate(events,1):
            fee = insertion(a,e['gap'])
            counts['literal_passes'] += 1
            counts['literal_comparisons'] += fee[1]
            counts['literal_scans'] += fee[2]
            if e['kind']=='row':
                assert fee[0] >= N*e['row_price']//4
                counts['finite_row_lower_checks'] += 1
                counts['literal_row_moves'] += fee[0]
                rowmoves += fee[0]
            else:
                counts['literal_anchor_moves'] += fee[0]
            margin=4*D*elapsed+2*D
            for i in range(margin,N-margin):
                assert a[i] == rank[i+e['v'][i % len(e['v'])]]
                counts['central_fields'] += 1
        lower=N*sum(sum(b-1 for b in radices(h,t)) for h in hs[:-1])//4
        assert rowmoves>=lower
        # Real complete tail, after this same plateau output.
        fee=insertion(a,1)
        assert a==list(range(N))
        counts['literal_passes'] += 1
        counts['literal_anchor_moves'] += fee[0]
        counts['literal_comparisons'] += fee[1]
        counts['literal_scans'] += fee[2]
        counts['finite_histories'] += 1
        records[-1].update(finite_n=N,finite_row_moves=rowmoves,finite_row_lower=lower)
    result=dict(scope='PB full same-input constant-radix plateaus with arbitrary dyadic scale reductions',
                counts=counts,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':
    main()
