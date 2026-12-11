"""Literal all-checkpoint audit of bounded-capacity nonmatching cleanup deletion."""
from itertools import permutations
from pathlib import Path
import random,json


def run(a,g):
    a=list(a);W=C=B=0;longest=0
    for i in range(g,len(a)):
        j=i;w=0;B+=1
        while j>=g:
            C+=1
            if a[j-g]<=a[j]:break
            a[j-g],a[j]=a[j],a[j-g];j-=g;W+=1;w+=1
        longest=max(longest,w)
    return a,(W,C,B),longest


def distance(x,y,d):
    return sum((x[i]<x[j])!=(y[i]<y[j]) for i in range(len(x))
               for j in range(i+d,len(x),d))


def occupancy(x,a):
    answer={}
    for r in range(min(a,len(x))):
        chain=x[r::a];ranks={v:i for i,v in enumerate(sorted(chain))}
        p=[ranks[v] for v in chain]
        answer[r]=max((sum(v>=q for v in p[:q]) for q in range(len(chain)+1)),default=0)
    return answer


def audit(original,a,d,K,suffix):
    n=len(original);x=list(original)
    # Paid retained semigroup <2,2K+1> on each a-runner has exactly K holes.
    prefix_cost=[0,0,0]
    for h in (2*a,(2*K+1)*a):
        x,c,_=run(x,h);prefix_cost=[u+v for u,v in zip(prefix_cost,c)]
    y,(w,c,s),longest=run(x,a)
    assert longest<=K
    cap=occupancy(x,a);assert max(cap.values(),default=0)<=K
    price=0
    for r in range(min(d,n)):
        m=len(x[r::d]);children=[j for j in range(r,min(a,n),d)]
        price+=sum(2*cap[j]*(m-len(x[j::a])) for j in children)
    D=distance(x,y,d);X=D-w;R=w+s-c
    assert 0<=X<=price<=2*K*(a//d-1)*n
    # Independent internal and cross physical-comparison decomposition.
    inside=sum((x[i]<x[j])!=(y[i]<y[j]) for i in range(n) for j in range(i+a,n,a))
    assert inside==w
    W0=C0=B0=W1=C1=B1=0
    left=x;right=y;checkpoints=0
    for h in suffix:
        assert h%d==0
        left,cc,_=run(left,h);W0+=cc[0];C0+=cc[1];B0+=cc[2]
        right,cc,_=run(right,h);W1+=cc[0];C1+=cc[1];B1+=cc[2]
        after=distance(left,right,d)
        assert abs(W0-W1)<=D-after and abs(C0-C1)<=D-after
        assert W0-(w+W1)<=X-after
        assert C0-(c+C1)<=X-s+R-after
        assert (W0+C0+B0)-(w+c+s+W1+C1+B1)<=2*X-2*s+R-2*after
        checkpoints+=1
    assert left==right and distance(left,right,d)==0
    return dict(checkpoints=checkpoints,nonmatching=longest>1,
                w=w,X=X,price=price,prefix=prefix_cost)


def main():
    counts=dict(histories=0,checkpoints=0,nonmatching_cleanups=0)
    examples=[]
    for n in range(3,8):
        for K in (1,2,3):
            for original in permutations(range(n)):
                row=audit(original,2,1,K,[3,2,5,3,1])
                counts['histories']+=1;counts['checkpoints']+=row['checkpoints']
                counts['nonmatching_cleanups']+=row['nonmatching']
    rng=random.Random(281036)
    for n in (19,37,64,129):
        for a,d,K in [(2,1,2),(3,1,3),(4,2,2),(6,2,3),(9,3,4)]:
            for _ in range(12):
                original=rng.sample(range(n),n)
                row=audit(original,a,d,K,[7*d,2*d,5*d,3*d,2*d,d])
                counts['histories']+=1;counts['checkpoints']+=row['checkpoints']
                counts['nonmatching_cleanups']+=row['nonmatching']
                if row['nonmatching'] and len(examples)<5:examples.append(dict(n=n,a=a,d=d,K=K,**row))
    assert counts['nonmatching_cleanups']>0
    result=dict(status='PASS',counts=counts,examples=examples,
                scope='Actual paid prefixes and all suffix checkpoints; no asymptotic improvement inferred')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts)))


if __name__=='__main__':main()
