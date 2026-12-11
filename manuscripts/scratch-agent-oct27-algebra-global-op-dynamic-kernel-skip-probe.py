"""Exact current positive closure can delete inert OP helpers, preserving macros."""
from heapq import heappush,heappop
from pathlib import Path
import json


def adjoin(distances,gap,H):
    distances=distances[:]
    queue=[]
    for residue in range(H):
        following=(residue+gap)%H
        cost=distances[residue]+gap
        if cost<distances[following]:
            distances[following]=cost
            heappush(queue,(cost,following))
    while queue:
        cost,residue=heappop(queue)
        if cost!=distances[residue]:continue
        following=(residue+gap)%H
        candidate=cost+gap
        if candidate<distances[following]:
            distances[following]=candidate
            heappush(queue,(candidate,following))
    return distances


def ceildiv(a,b):return (a+b-1)//b


def construct(h,t):
    H=1<<h;B=1<<t;p=B-3;ell=B+3
    J,power=0,1
    while power<H:J+=1;power*=p
    depth,power=0,1
    while power<ell:depth+=1;power*=3
    distances=[r*(H+1) for r in range(H)]
    previous=[1<<v for v in range(h)]
    old_c=1;inv=pow(-p,-1,H)
    word=[];rows=[];macros=0;all_macros_inert=0
    for j in range(1,J+1):
        c=old_c*inv%H;r=[c*(1<<v)%H for v in range(h)]
        current=[0]*h;start=len(word)
        for v in reversed(range(h)):
            rn=r[v+1] if v+1<h else 0
            rf=r[v+t] if v+t<h else 0
            ro=old_c*(1<<v)%H
            qn=current[v+1] if v+1<h else 0
            qf=current[v+t] if v+t<h else 0
            k2=(2*r[v]-rn)//H;kl=(ell*r[v]-ro-2*rf)//H
            q=max(1,ceildiv(qn-k2,2),ceildiv(previous[v]+2*qf-kl,ell))
            current[v]=q;g=H*q+r[v];macros+=1
            before=len(word)
            for b in reversed(range(depth)):
                gap=3**b*g
                if gap>=distances[gap%H]:continue
                assert 2*gap>=distances[2*gap%H]
                assert 3*gap>=distances[3*gap%H]
                word.append(gap)
                distances=adjoin(distances,gap,H)
            assert g>=distances[g%H]
            all_macros_inert+=len(word)==before
        previous,old_c=current,c
        rows.append({'row':j,'new_passes':len(word)-start})
    return {'h':h,'t':t,'rows':J,'depth':depth,'raw_passes':h*J*depth,
            'surviving_passes':len(word),'fully_inert_macros':all_macros_inert,
            'conductor':max(distances)-H+1,'row_stats':rows,'word':word}


def main():
    results=[]
    for h in range(6,15):
        t=max(3,h.bit_length()-1)
        result=construct(h,t);results.append(result)
        print(json.dumps({key:value for key,value in result.items()
                          if key not in ('word','row_stats')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'exact current semigroup inert deletions only; original OP macro endpoints preserved',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
