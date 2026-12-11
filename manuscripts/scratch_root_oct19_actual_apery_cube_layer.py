"""Fresh exact research companion; no registered artifact is written."""
import json


def coordinates(i,k):
    q=1<<k
    w=b=0
    for j in range(k):
        if ((i-w)>>j)&1:
            w+=(2**j)*(3**(k-j))
            b+=1<<j
    assert (i-w)%q==0
    return (i-w)//q,b,w


def held(x,g):
    return all(x[i]<x[i+g] for i in range(len(x)-g))


def insertion(x,g):
    moves=0
    used=set()
    for i in range(g,len(x)):
        key=x[i]
        j=i
        while j>=g and x[j-g]>key:
            assert j not in used and j-g not in used
            used.update((j,j-g))
            x[j]=x[j-g]
            j-=g
            moves+=1
        x[j]=key
    assert held(x,g)
    return moves


def run(k):
    q=1<<k
    n=6*3**k
    a=3**(k+1)-3*q
    coords=[coordinates(i,k) for i in range(n)]
    raw=[t*q+q-1-b for t,b,_ in coords]
    assert len(set(raw))==n
    parents=[2**j*3**(k+1-j) for j in range(k+2)]
    assert all(held(raw,h) for h in parents)
    full_t=set(range((n-1-a)//q+1))
    full_population=len(full_t)*q
    assert full_population>=n-a-q
    x=raw.copy()
    cost=0
    full_cost=0
    for j in range(k+1):
        g=2**j*3**(k-j)
        assert held(x,2*g) and held(x,3*g)
        old=x.copy()
        current=insertion(x,g)
        cost+=current
        assert all(v//q==coords[i][0] for i,v in enumerate(x))
        changed_full=sum(old[i]!=x[i] for i,(t,_,_) in enumerate(coords)
                         if t in full_t)
        assert changed_full==(full_population if j<k else 0)
        full_cost+=changed_full//2
    for i,(t,b,_) in enumerate(coords):
        if t in full_t:
            assert x[i]==t*q+b
    assert full_cost==k*full_population//2
    assert cost>=k*n/4
    assert cost<=(k+1)*n/2
    return {'k':k,'n':n,'full_population':full_population,
            'moves':cost,'full_cube_moves':full_cost,
            'moves_over_nk':cost/(n*k)}


if __name__=='__main__':
    print(json.dumps({'scope':'one actual degree layer, not global complexity',
                      'cases':[run(k) for k in range(1,8)]},indent=2))
