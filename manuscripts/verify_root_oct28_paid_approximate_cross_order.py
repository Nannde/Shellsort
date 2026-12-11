"""Exact first-collision nonlast fees and one-reference whole-word MP transfer."""
from pathlib import Path
from itertools import permutations
from random import Random
import json


def inv(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def distance(x,y):
    labels=[0]*len(x)
    for a,b in zip(x,y):labels[a]=b
    return inv(labels)


def run(x,g):
    a=list(x);W=C=I=spans=0
    for i in range(g,len(a)):
        key=a[i];j=i;did=False
        while j>=g:
            C+=1
            if a[j-g]<key:break
            spans+=a[j-g]-key;a[j]=a[j-g];j-=g;W+=1;did=True
        a[j]=key;I+=did
    return a,dict(W=W,C=C,I=I,E=W-I,S=max(0,len(a)-g),spans=spans)


def stock(p,d):
    return sum(max(0,p[i]-p[j]) for i in range(len(p)) for j in range(i+d,len(p),d))


def edge_audit():
    checks=coal=extras=0
    for N in range(2,8):
        for x in permutations(range(N)):
            for label in range(N-1):
                y=[label+1 if v==label else label if v==label+1 else v for v in x]
                assert distance(x,y)==1
                for g in range(1,N+1):
                    xx,a=run(x,g);yy,b=run(y,g)
                    coalesces=(x.index(label)-x.index(label+1))%g==0
                    assert (xx==yy)==coalesces
                    if coalesces:
                        assert abs(a['W']-b['W'])==1
                        assert abs(a['I']-b['I'])+abs(a['E']-b['E'])==1
                        assert (a['W']-b['W'])*(a['I']-b['I'])>=0
                        assert (a['W']-b['W'])*(a['E']-b['E'])>=0
                        coal+=1;extras+=a['E']!=b['E']
                    else:
                        assert distance(xx,yy)==1
                        assert all(a[k]==b[k] for k in ['W','I','E','C'])
                    for d in [0,1,4]:
                        delta=abs((a['W']+2*d*a['E'])-(b['W']+2*d*b['E']))
                        assert delta<=(2*d+1)*(1-distance(xx,yy))
                        residual_a=a['W']+2*d*a['E']-inv(x)+inv(xx)
                        residual_b=b['W']+2*d*b['E']-inv(y)+inv(yy)
                        assert abs(residual_a-residual_b)<=2*max(1,d)
                    checks+=1
    return dict(adjacent_label_passes=checks,coalesced_edges=coal,nonlast_fee_changed=extras)


def coupled_case(original,repair,word):
    x=list(original);y=x[:];N=len(x);repair_fee=[];path_bound=0
    for g in repair:
        assert stock(y,g)>=0
        old=y; y,fee=run(y,g)
        assert stock(old,g)==fee['spans']
        path_bound+=2*fee['spans']-fee['W'];repair_fee.append(fee)
    K0=distance(x,y);assert K0<=path_bound
    if len(repair)==2:assert K0<=2*sum(stock(original,g) for g in repair)
    y0=y[:];x0=x[:];held=list(repair)
    left=reference_drop=weighted_distance=weighted_d=0;previousK=K0;rows=[]
    for g in word:
        bound=2*g;sem=[False]*(bound+1);sem[0]=True
        for v in range(1,bound+1):sem[v]=any(v>=a and sem[v-a] for a in held)
        d=sum(sem[g-r] and sem[g+r] for r in range(1,g))
        for r in range(1,g):
            if sem[g-r] and sem[g+r]:
                assert all(y[i]<y[i+lag] for lag in [g-r,g+r] for i in range(max(0,N-lag)))
        xx,a=run(x,g);yy,b=run(y,g);nextK=distance(xx,yy);consumed=previousK-nextK
        assert consumed>=0
        for name in ['W','I','E','C']:assert abs(a[name]-b[name])<=consumed
        jx=a['W']+2*d*a['E'];jy=b['W']+2*d*b['E']
        assert abs(jx-jy)<=(2*d+1)*consumed
        dy=inv(y)-inv(yy);assert jy<=dy
        left+=jx;reference_drop+=dy;weighted_distance+=(2*d+1)*consumed;weighted_d+=d*consumed
        assert left<=reference_drop+weighted_distance
        assert left<=inv(x0)-inv(xx)+2*K0+2*weighted_d
        assert reference_drop==inv(y0)-inv(yy)
        rows.append(dict(g=g,d=d,reference_distance_before=previousK,
                         reference_distance_after=nextK,target_fee=a,reference_fee=b,
                         cumulative_left=left,cumulative_AC2_right=reference_drop+weighted_distance,
                         cumulative_AC3_right=inv(x0)-inv(xx)+2*K0+2*weighted_d))
        held.append(g);x,y,previousK=xx,yy,nextK
    assert x==y==list(range(N))
    return dict(N=N,original=list(original),analytical_repair=repair,word=word,
                initial_reference_distance=K0,repair_path_distance_bound=path_bound,
                analytical_repair_actual_fee=repair_fee,rows=rows,
                target_totals={k:sum(row['target_fee'][k] for row in rows) for k in ['W','C','S']})


def main():
    edge=edge_audit();rng=Random(281132);cases=[]
    examples=[([2,3,0,4,5,6,1],[2,4],[3,5,3,1]),
              ([9,1,5,0,10,2,11,3,12,8,15,4,13,7,16,14,17,6],[3,5],[4,7,2,4,1])]
    for x,r,w in examples:cases.append(coupled_case(x,r,w))
    for N in [8,16,32,64]:
        for _ in range(30):
            x=list(range(N));rng.shuffle(x)
            repair=[rng.randrange(1,N),rng.randrange(1,N)]
            word=[rng.randrange(1,N+3) for _ in range(10)]+[1]
            cases.append(coupled_case(x,repair,word))
    result=dict(scope='AC one-reference exact nonlast-fee contraction and whole-word donor transfer; analytical repair fees recorded but NOT executed on target; no claim of a small global initial-distance budget',
                edge=edge,whole_histories=len(cases),actual_common_passes=sum(len(c['rows']) for c in cases),
                examples=cases[:2],failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k!='examples'}))


if __name__=='__main__':main()
