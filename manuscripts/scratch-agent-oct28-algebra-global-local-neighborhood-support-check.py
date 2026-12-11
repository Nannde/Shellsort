"""New exact local-support witness audit on actual complete-insertion rows."""
from itertools import permutations
from math import gcd
from pathlib import Path
from random import Random
import json


def insertion(a,g):
    w=c=0
    edges=[]
    for i in range(g,len(a)):
        j=i
        while j>=g:
            c+=1
            if a[j-g]<a[j]:
                break
            edges.append(tuple(sorted((a[j-g],a[j]))))
            a[j-g],a[j]=a[j],a[j-g]
            j-=g
            w+=1
    return w,c,max(0,len(a)-g),edges


def entry_graph(a,g):
    n=len(a)
    neighbors=[set() for _ in range(n)]
    edges=[]
    for i in range(n):
        for j in range(i+g,n,g):
            if a[i]>a[j]:
                x,y=sorted((a[i],a[j]))
                edges.append((x,y))
                neighbors[x].add(y)
                neighbors[y].add(x)
    return neighbors,edges


def row(source,H,t,R,counts,rng):
    B=1<<t
    a=list(source)
    oldH=R*H
    gaps=[oldH]
    d=1
    while d<oldH:
        gaps.append(oldH+d)
        d*=B
    for g in gaps+[H]:
        fees=insertion(a,g)
        counts['paid_prefix_total']+=sum(fees[:3])
    n=len(a)
    origins=[0]*n
    for i,key in enumerate(a):origins[key]=i
    if n<=5:
        packets=[{i for i in range(n) if mask>>i&1} for mask in range(1,1<<n)]
    else:
        packets=[set(range(n))]
        for width in (2,5,9):
            packets.extend(set(range(i,min(n,i+width))) for i in range(0,n,width))
        packets.extend(set(rng.sample(range(n),k)) for k in (3,7) if k<=n)
    ledgers=[dict(I=I,support=[1<<key if key in I else 0 for key in range(n)],fee=0)
             for I in packets]
    rowg=[]
    d=1
    while d<H:
        rowg.append((H+d,d))
        d*=B
    U=B*R-1-gcd(R-1,B-1)
    for g,d in reversed(rowg):
        pos=[0]*n
        for i,key in enumerate(a):pos[key]=i
        neighbors,edges=entry_graph(a,g)
        counts['non_2g_sorted_entries']+=any(a[i]>a[i+2*g] for i in range(max(0,n-2*g)))
        assert max(map(len,neighbors),default=0)<=U
        for ledger in ledgers:
            I,old=ledger['I'],ledger['support']
            updated=old[:]
            oldproduct=newproduct=1
            ii=0
            for key in I:
                assert old[key]>>key&1
                bits=old[key]
                while bits:
                    bit=bits&-bits
                    origin=bit.bit_length()-1
                    assert (origins[origin]-pos[key])%(B*d)==0
                    counts['origin_residue_checks']+=1
                    bits^=bit
                for peer in neighbors[key]&I:
                    assert old[key]&old[peer]==0
                    updated[key]|=old[peer]
                oldproduct*=old[key].bit_count()
                newproduct*=updated[key].bit_count()
                counts['local_updates']+=1
            for x,y in edges:
                if x in I and y in I:
                    ii+=1
                    av,bv=old[x].bit_count(),old[y].bit_count()
                    assert updated[x].bit_count()*updated[y].bit_count()>=4*av*bv
                    counts['edge_product_checks']+=1
            assert newproduct**U >= oldproduct**U*(1<<(2*ii))
            assert all(updated[key]==0 for key in range(n) if key not in I)
            ledger['support']=updated
            ledger['fee']+=ii
            k=len(I)
            assert 1<<(2*ledger['fee'])<=k**(U*k)
            counts['packet_passes']+=1
        w,c,s,actual_edges=insertion(a,g)
        assert sorted(actual_edges)==sorted(edges) and w==len(edges)
        counts['actual_passes']+=1
        counts['actual_moves']+=w
        counts['actual_comparisons']+=c
        counts['actual_scans']+=s
    counts['histories']+=1


def path_case(k,counts):
    p=[2]
    for v in range(4,k+1,2):p.extend((v,v-3))
    p.append(k-1)
    x=p+[k+v for v in p]
    x[k-1],x[k]=x[k],x[k-1]
    x=[v-1 for v in x]
    n=2*k
    assert sorted(x)==list(range(n))
    assert all(x[i]<x[i+4] for i in range(n-4))
    prefix=insertion(x,4)
    assert prefix[0]==0
    counts['path_paid_prefix_total']+=sum(prefix[:3])
    neighbors,edges=entry_graph(x,1)
    assert len(edges)==n-1 and max(map(len,neighbors))==2
    supports=[(1<<v)|sum(1<<w for w in neighbors[v]) for v in range(n)]
    parentproduct=childproduct=1
    for v,bits in enumerate(supports):
        parentproduct*=bits.bit_count()
        childmask=(1<<k)-1 if v<k else ((1<<n)-1)^((1<<k)-1)
        childproduct*=(bits&childmask).bit_count()
        assert bits.bit_count()<=3
    assert parentproduct*4==childproduct*9
    fee=insertion(x,1)
    assert fee[0]==n-1 and x==list(range(n))
    counts['path_cases']+=1
    counts['path_actual_moves']+=fee[0]


def main():
    rng=Random(281006)
    counts=dict(histories=0,packet_passes=0,local_updates=0,origin_residue_checks=0,
                edge_product_checks=0,non_2g_sorted_entries=0,actual_passes=0,
                actual_moves=0,actual_comparisons=0,actual_scans=0,paid_prefix_total=0,
                path_cases=0,path_actual_moves=0,path_paid_prefix_total=0)
    for n in range(2,6):
        for source in permutations(range(n)):
            row(source,2,1,2,counts,rng)
    for H,t,R in ((8,2,2),(8,2,8),(16,2,4),(16,3,2),(8,3,8)):
        n=2*R*H+11
        for _ in range(4):
            a=list(range(n));rng.shuffle(a)
            row(a,H,t,R,counts,rng)
    for k in (2,4,8,16,32,64,128):path_case(k,counts)
    result=dict(scope='LS synchronous local supports, actual ordinary row histories and path refunds',counts=counts)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
