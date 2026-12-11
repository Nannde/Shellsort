"""Exact microevent packing in one 2g>=n pass, including small positive rectangles."""
from itertools import permutations
from random import Random
from pathlib import Path
import json


def check(source,g,stats):
    a=list(source);n=len(a);events=[]
    for i in range(g,n):
        if a[i-g]>a[i]:
            hi,lo=a[i-g],a[i]
            h=sum(lo<x<hi for x in a[i-g+1:i])
            events.append((i-g,hi,lo,h))
            a[i-g],a[i]=a[i],a[i-g]
    for s in range(n):
        selected=[e for e in events if e[3]<=s]
        spans=sum(hi-lo for _,hi,lo,_ in selected)
        assert spans<=(s+1)*(n-1)
        for t in range(n-1):
            crossing=[e for e in selected if e[2]<=t<e[1]]
            if crossing:
                largest=max(crossing,key=lambda e:e[1])
                assert len(crossing)-1<=largest[3]
            assert len(crossing)<=s+1
            stats['exact_rank_cut_multiplicities']+=1
        stats['exact_small_rectangle_classes']+=1
    stats['actual_complete_matching_passes']+=1
    stats['actual_microexchanges']+=len(events)
    stats['positive_rectangle_microexchanges']+=sum(e[3]>0 for e in events)


def main():
    stats=dict(actual_complete_matching_passes=0,actual_microexchanges=0,
               positive_rectangle_microexchanges=0,exact_small_rectangle_classes=0,
               exact_rank_cut_multiplicities=0)
    for n in range(2,8):
        for a in permutations(range(n)):
            for g in range((n+1)//2,n):check(a,g,stats)
    rng=Random(281081)
    for n in (8,12,16,24,32):
        for _ in range(24):
            a=list(range(n));rng.shuffle(a)
            check(a,rng.randrange((n+1)//2,n),stats)
    long_rows=[]
    for m in (5,10,20,50,100,500):
        a=[x for r in range(m) for x in (m+r,r)];totalW=totalC=totalS=0;covers=[]
        for g in (2,3,1):
            W=C=0
            for i in range(g,len(a)):
                key=a[i];j=i
                while j>=g:
                    C+=1
                    if a[j-g]<key:break
                    hi=a[j-g]
                    if g==3 and hi==m:
                        h=sum(key<x<hi for x in a[j-g+1:j])
                        k=(key-1)//3
                        assert key==1+3*k and i==6*k+3 and j-g==3*k and j==3*k+3 and h==0
                        assert a[j-2]==3*k and a[j-1]==m+1
                        covers.append((key,hi-key))
                    a[j]=a[j-g];j-=g;W+=1
                a[j]=key
            if g==2:assert W==0
            totalW+=W;totalC+=C;totalS+=len(a)-g
        q=(m+1)//3
        assert len(covers)==q
        assert sum(span for _,span in covers)==q*(m-1)-3*q*(q-1)//2
        assert a==sorted(a)
        long_rows.append(dict(n=2*m,H=2,g=3,actual_cover_events=q,
                              actual_cover_span_sum=sum(span for _,span in covers),
                              word_moves=totalW,word_comparisons=totalC,word_scans=totalS))
    result=dict(scope='IE4 exact matching-window small-rectangle packing plus IE5 actual long-runner counter under H-order alone; complete(2,3,1) words; no full irregular-prefix upper/lower claim',counts=stats,long_runner_counter=long_rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
