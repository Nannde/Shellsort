"""Literal complete-insertion product score and record comparisons."""
from itertools import permutations,product
from math import factorial
import json


def run(x,word,blockstart=None):
    x=list(x);N=len(x);W=C=S=records=0
    for g in word:
        if blockstart is not None:
            for r in range(min(g,N)):
                if blockstart+r<g:
                    continue
                minimum=N+1
                for i in range(r,N,g):
                    if x[i]<minimum:
                        records+=1;minimum=x[i]
        for i in range(g,N):
            S+=1;key=x[i];j=i
            while j>=g:
                C+=1
                if x[j-g]<key:
                    break
                x[j]=x[j-g];j-=g;W+=1
            x[j]=key
    return tuple(x),W,C,S,records


def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def literal_products():
    checks=0;results=[]
    for b,k,word in [(2,3,[1]),(3,2,[4,2,1]),(3,3,[7,4,2,1]),
                      (4,2,[6,3,2,1]),(3,2,[5,1,4,1])]:
        local=list(permutations(range(b)))
        partitions=[0]*k
        maxscores=[0]*k
        globalpartition=0;maxglobal=0
        N=b*k;globalB=sum(max(0,N-g) for g in word)
        for states in product(local,repeat=k):
            top=tuple(q*b+x for q,state in enumerate(states) for x in state)
            output,W,C,S,_=run(top,word)
            scores=[];sumW=sumC=0
            for q,state in enumerate(states):
                _,w,c,s,rec=run(state,word,q*b)
                sumW+=w;sumC+=c+rec;scores.append(w+c+rec)
            assert W==sumW and C==sumC and S==globalB
            assert W+C+S==globalB+sum(scores)
            cost=W+C+S
            globalpartition+=2**cost
            maxglobal=max(maxglobal,cost)
            checks+=1
        for q in range(k):
            for state in local:
                _,w,c,s,rec=run(state,word,q*b)
                score=w+c+rec
                partitions[q]+=2**score
                maxscores[q]=max(maxscores[q],score)
        assert globalpartition==2**globalB*prod(partitions)
        assert maxglobal==globalB+sum(maxscores)
        results.append(dict(b=b,k=k,word=word,originals=len(local)**k,
                            actual_max_TOTAL=maxglobal,
                            integer_partition_bitlength=globalpartition.bit_length()))
    return checks,results


def prod(xs):
    out=1
    for x in xs:
        out*=x
    return out


def mahonian():
    checks=0
    for b in range(1,9):
        states=list(permutations(range(b)))
        for base in [2,4]:
            partition=sum(base**inv(x) for x in states)
            formula=prod(sum(base**r for r in range(i)) for i in range(1,b+1))
            assert partition==formula
            D=b*(b-1)//2
            assert base**D<=partition
            assert partition*(base-1)**b<=base**(D+b)
            checks+=1
        for x in states:
            _,w,c,s,rec=run(x,[1],b)
            assert w==inv(x) and c==w+b-rec
            assert w+c+rec==2*w+b
    return checks


if __name__=='__main__':
    checks,cases=literal_products()
    polynomialchecks=mahonian()
    result=dict(actual_product_originals=checks,cases=cases,
                exact_mahonian_partition_checks=polynomialchecks,failures=0)
    with open('scratch-agent-oct28-global-product-record-partition-audit.json','w') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))
