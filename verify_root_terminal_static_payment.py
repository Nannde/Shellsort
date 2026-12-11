"""Construct actual prefix-fixed witnesses for terminal static payment."""
from pathlib import Path
from itertools import permutations
import json
import random


def semigroups(n):
    for mask in range(1,1<<n,2):
        s={i for i in range(n) if mask>>i&1}
        if all(i+j>=n or i+j in s for i in s for j in s):yield s


def inversions(p):
    return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def extension(n,s,chain):
    edges=[set() for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n):
            if j-i in s:edges[i].add(j)
    for x in chain:
        for y in range(n):
            if x!=y and abs(x-y) not in s:edges[y].add(x)
    order=[];left=set(range(n))
    while left:
        ready=[x for x in left if not any(x in edges[y] for y in left)]
        assert ready
        x=min(ready);left.remove(x);order.append(x)
    p=[0]*n
    for rank,site in enumerate(order):p[site]=rank
    assert all(p[i]<p[j] for i in range(n) for j in range(i+1,n) if j-i in s)
    return p


def main():
    counts=dict(semigroups=0,extensions=0,incomparable_pairs=0,actual_macro_passes=0)
    for n in range(2,13):
        for s in semigroups(n):
            if 1 in s:continue
            K=n-len(s);m=min(s-{0},default=n)
            E=sum(n-h for h in range(1,n) if h not in s)
            assert 2*E>=n*K
            sources=[extension(n,s,range(r,n,m)) for r in range(m)]
            for i in range(n):
                for j in range(i+1,n):
                    if j-i not in s:
                        assert sources[i%m][i]>sources[i%m][j]
                        counts['incomparable_pairs']+=1
            total=sum(inversions(p) for p in sources)
            assert total>=E
            block=[]
            for a in range(0,n,m):block.extend(range(min(n,a+m)-1,a-1,-1))
            assert all(block[i]<block[j] for i in range(n) for j in range(i+1,n) if j-i in s)
            lower=max([inversions(p) for p in sources]+[inversions(block)])
            assert 16*lower*lower>=n*n*K
            c=1+max(h for h in range(1,n) if h not in s)
            smooth=set();a=1
            while a<c:
                b=a
                while b<c:smooth.add(b);b*=3
                a*=2
            held=set(s);macro=[]
            for h in sorted(smooth,reverse=True):
                if h in held:continue
                assert all(t*h>=n or t*h in held for t in (2,3))
                macro.append(h)
                for d in range(h,n):
                    if d-h in held:held.add(d)
            bill=sum(n-h for h in macro)
            assert bill<=64*lower
            for original in sources+[block]:
                p=original[:];moves=0
                for h in macro:
                    for i in range(h,n):
                        x,j=p[i],i
                        while j>=h and p[j-h]>x:
                            p[j]=p[j-h];j-=h;moves+=1
                        p[j]=x
                    counts['actual_macro_passes']+=1
                assert p==list(range(n)) and moves<=inversions(original)
            counts['semigroups']+=1;counts['extensions']+=len(sources)
    def costs(source,word):
        a=list(source);w=c=b=0
        for g in word:
            for i in range(g,len(a)):
                v,j=a[i],i;b+=1
                while j>=g:
                    c+=1
                    if a[j-g]<=v:break
                    a[j]=a[j-g];j-=g;w+=1
                a[j]=v
        return a,w,c,w+c+b
    rng=random.Random(102829)
    counts['whole_word_pairs']=0
    counts['whole_word_histories']=0
    for n in range(3,8):
        for _ in range(5):
            prefix=[rng.randrange(2,n) for _ in range(4)]
            s={0}
            for g in prefix:
                for d in range(g,n):
                    if d-g in s:s.add(d)
            c=1+max(h for h in range(1,n) if h not in s)
            a=1;helpers=set()
            while a<c:
                b=a
                while b<c:helpers.add(b);b*=3
                a*=2
            q=[];held=set(s)
            for h in sorted(helpers,reverse=True):
                if h in held:continue
                q.append(h)
                assert all(t*h>=n or t*h in held for t in (2,3))
                for d in range(h,n):
                    if d-h in held:held.add(d)
            mc=mt=rc=rt=0
            for source in permutations(range(n)):
                old=costs(source,prefix+[1]);new=costs(source,prefix+q)
                assert old[0]==new[0]==list(range(n)) and new[1]<=old[1]
                mc=max(mc,old[2]);mt=max(mt,old[3]);rc=max(rc,new[2]);rt=max(rt,new[3])
                counts['whole_word_histories']+=1
            assert rc<=97*mc and rt<=97*mt
            counts['whole_word_pairs']+=1
    result=dict(status='PASS',counts=counts,
                scope='Terminal gap1 only; static maximum is not the actual fee on every input.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
