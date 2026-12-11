"""Independent set-closure shortest path and literal insertion calibration."""
from heapq import heappop, heappush
from itertools import permutations
from pathlib import Path
import json
from scratch_root_oct28_fundamental_scan_dp import solve


def shortest(n):
    start=frozenset({0})
    dist={start:0}; heap=[(0,0,start)]; serial=0
    while heap:
        cost,_,S=heappop(heap)
        if cost!=dist[S]:continue
        if 1 in S:return cost
        for g in range(1,n):
            if g in S or any(k<n and k not in S for k in (2*g,3*g)):
                continue
            # Independent fixed-point closure of the full generating set.
            T=set(S)|{g}
            while True:
                new=T|{a+b for a in T for b in T if a+b<n}
                if new==T:break
                T=new
            T=frozenset(T);newcost=cost+n-g
            if newcost<dist.get(T,10**30):
                dist[T]=newcost;serial+=1
                heappush(heap,(newcost,serial,T))
    raise AssertionError("no sorting word")


def insertion(x,g):
    W=C=R=0
    for i in range(g,len(x)):
        key,j=x[i],i
        while j>=g:
            C+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;W+=1
        if j<g:R+=1
        x[j]=key
    S=max(0,len(x)-g)
    assert C==W+S-R
    return W,C,S,R


def main():
    independent=[]
    for n in range(2,17):
        row=solve(n)
        assert row["scan"]==shortest(n)
        independent.append((n,row["scan"]))
    histories=passes=0
    for n in range(2,8):
        word=solve(n)["word"]
        for perm in permutations(range(n)):
            x=list(perm)
            for g in word:
                for h in (2*g,3*g):
                    assert all(x[i]<x[i+h] for i in range(n-h))
                W,C,S,R=insertion(x,g)
                assert 2*W-R<=S and W+C+S<=3*S
                passes+=1
            assert x==list(range(n));histories+=1
    results=json.loads(Path("scratch_root_oct28_fundamental_scan_dp.json").read_text())
    comparisons=[]
    for row in results["rows"]:
        if row["status"]=="UNKNOWN":continue
        n=row["n"];G=set();a=1
        while a<n:
            b=a
            while b<n:G.add(b);b*=3
            a*=2
        pratt=sum(n-g for g in G)
        comparisons.append((n,row["scan"],pratt))
        assert row["scan"]==pratt
    audit=dict(status="PASS",independent_shortest_paths=independent,
               literal_histories=histories,literal_passes=passes,
               finite_pratt_comparisons=comparisons,
               scope="optimal only in the finite fundamental certificate model")
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(audit,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in audit.items()
                     if k not in ("independent_shortest_paths","finite_pratt_comparisons")}))


if __name__=="__main__":main()
