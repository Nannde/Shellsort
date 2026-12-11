"""Exact original-token/site DSU research check; no frozen imports/writes."""
from collections import Counter, deque
from random import Random
from scratch_root_oct19_color_once_repeat_pair import word


class DSU:
    def __init__(self,n):
        self.p=list(range(n))
        self.s=[1]*n
    def find(self,a):
        while self.p[a]!=a:
            self.p[a]=self.p[self.p[a]]
            a=self.p[a]
        return a
    def join(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:
            if self.s[a]<self.s[b]:
                a,b=b,a
            self.p[b]=a
            self.s[a]+=self.s[b]


def check(source):
    n=len(source)
    x=list(source)
    origin=[0]*n
    for i,a in enumerate(x):
        origin[a]=i
    keys,sites=DSU(n),DSU(n)
    graph=[set() for _ in x]
    charged=Counter()
    coalescing=cyclic=0
    for g in word(n):
        oldkey=[keys.find(a) for a in range(n)]
        oldsite=[sites.find(i) for i in range(n)]
        oldsize={a:keys.s[a] for a in set(oldkey)}
        used=set()
        edges=[]
        for i in range(n-g):
            j=i+g
            if x[i]>x[j]:
                assert not ({i,j}&used)
                used.update((i,j))
                a,b=x[i],x[j]
                ra,rb=oldkey[a],oldkey[b]
                assert (ra==rb)==(oldsite[i]==oldsite[j])
                if ra!=rb:
                    c=a if (oldsize[ra],ra)<=(oldsize[rb],rb) else b
                    charged[c]+=1
                    coalescing+=1
                else:
                    cyclic+=1
                    # A simple OLD physical path exhibits the latest-color relation.
                    parent={i:None}
                    queue=deque([i])
                    while j not in parent:
                        v=queue.popleft()
                        for w in graph[v]:
                            if w not in parent:
                                parent[w]=v
                                queue.append(w)
                    cursor=j
                    length=total=0
                    while parent[cursor] is not None:
                        prev=parent[cursor]
                        assert abs(cursor-prev)!=g
                        total+=cursor-prev
                        length+=1
                        cursor=prev
                    assert total==g and length<=oldsize[ra]-1
                x[i],x[j]=b,a
                edges.append((i,j,a,b))
        for i,j,a,b in edges:
            keys.join(a,b)
            sites.join(i,j)
            graph[i].add(j)
            graph[j].add(i)
        for a in range(n):
            assert sites.find(origin[a])==sites.find(x.index(a))
            if charged[a]:
                assert charged[a]<=(keys.s[keys.find(a)].bit_length()-1)
    assert x==sorted(x)
    assert coalescing<=n*(n.bit_length()-1)
    return coalescing,cyclic


if __name__=='__main__':
    rng=Random(1910193538)
    histories=coal=cycles=0
    for n in range(2,81):
        for r in range(5):
            x=list(range(n))
            if r==0:
                x.reverse()
            else:
                rng.shuffle(x)
            a,b=check(x)
            histories+=1
            coal+=a
            cycles+=b
    assert cycles>0
    print({'histories':histories,'coalescing_moves':coal,
           'cyclic_moves':cycles,
           'status':'site invariance, doubling charges, old-path identities PASS'})
