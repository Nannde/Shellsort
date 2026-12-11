"""Fresh original/compiled endpoint replay and CT1 whole-history accounts."""
import json
from fractions import Fraction as F
from verify_root_oct27_gray_wholeword_witnesses import gray


def direct(a,g):
    events=[]
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:
            events.append((j-g,j,a[j-g],a[j]))
            a[j-g],a[j]=a[j],a[j-g]
            j-=g
    return events


def check(row):
    n,B=row['n'],row['B']
    original=row['input'][:]
    a=original[:]
    p=list(range(n));size=[1]*n
    def root(i):
        while p[i]!=i:p[i]=p[p[i]];i=p[i]
        return i
    def join(i,j):
        i,j=root(i),root(j)
        if i==j:return
        if size[i]<size[j]:i,j=j,i
        p[j]=i;size[i]+=size[j]
    c=1
    while c<n:c*=B
    total=R=coalescing=thick=exceptional=passes=0
    stages=0
    while c>1:
        H=c//B
        stages+=1
        q0=sum((v-i)**2 for i,v in enumerate(a))
        stage_thick=stage_exceptional=0
        for g in gray(c):
            if not H<=g<min(c,n):continue
            bad=g==3*(g&-g) and 3*g<c
            targets=[g]
            if bad:
                targets=[];h=g
                while h<c:targets.append(h);h*=3
                targets.reverse()
            oldevents=direct(original,g)
            blockmoves=0
            for h in targets:
                if h>=n:continue
                assert all(a[i]<a[i+k] for k in (2*h,3*h) for i in range(max(0,n-k)))
                roots=[root(i) for i in range(n)]
                before=sum((v-i)**2 for i,v in enumerate(a))
                events=direct(a,h);used=set()
                passes+=1;total+=len(events);blockmoves+=len(events)
                for i,j,A,b in events:
                    assert i not in used and j not in used
                    used.update((i,j))
                    coal=roots[A]!=roots[b]
                    coalescing+=coal
                    if A-b>=H:stage_thick+=1
                    if bad:stage_exceptional+=1
                    elif A-b<H and not coal:R+=1
                assert before-sum((v-i)**2 for i,v in enumerate(a))==sum(2*h*(A-b) for i,j,A,b in events)
                for i,j,A,b in events:join(A,b)
            assert a==original
            assert blockmoves<=len(oldevents)
        assert 2*H*H*stage_thick<=q0
        t=0;power=1
        while power<B:t+=1;power*=3
        assert 2*stage_exceptional<=n*(B.bit_length()-1)*t
        thick+=stage_thick;exceptional+=stage_exceptional
        c=H
    assert a==list(range(n))
    assert coalescing<=n*(n.bit_length()-1)
    assert total<=R+coalescing+thick+exceptional
    paid=n*(n.bit_length()-1)+F(n,2)*(B*B+(B.bit_length()-1)*t)*stages
    assert total<=R+paid
    return dict(n=n,B=B,passes=passes,moves=total,cyclic_thin=R,
                coalescing=coalescing,thick=thick,exceptional=exceptional,
                uniform_paid_bound=str(paid),original_moves=row['moves'])


if __name__=='__main__':
    rows=[json.loads(s) for s in open('scratch-root-oct27-gray-wholeword-witnesses.jsonl',encoding='utf-8-sig')]
    results=[check(row) for row in rows]
    with open('scratch-root-oct27-gray-compiled-cyclic-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(histories=len(results),results=results,
                       scope='CT1 identity/bounds on finite whole histories, unpaid R has no proved bound'),f,indent=2)
    print(json.dumps(dict(histories=len(results),largest=[r for r in results if r['n']==256])))
