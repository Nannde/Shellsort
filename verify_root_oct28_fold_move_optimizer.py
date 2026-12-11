"""Independent exhaustive-word and literal numeric tests for move optimizer."""
from itertools import combinations
from pathlib import Path
import json
from scratch_root_oct28_fold_move_optimizer import optimize


def action(e,w):
    total=0
    for g in w:
        quotient=(abs(e)+(g-1)//2)//g
        total+=quotient;e=abs(abs(e)-quotient*g)
    return total


def price(m,w):
    a=[action(e,w) for e in range(m+1)]
    return max(sum(a[1:j+1])+(m-j)*a[j] for j in range(1,m+1))


def literal(x,w):
    x=list(x);W=C=B=0
    for g in w:
        if g>=len(x):continue
        B+=len(x)-g
        for i in range(g,len(x)):
            key=x[i];j=i
            while j>=g:
                C+=1
                if x[j-g]<=key:break
                x[j]=x[j-g];j-=g;W+=1
            x[j]=key
    assert x==sorted(x)
    return W,C,B


def attainer(m,j,odd=False):
    colors=[1]*j+[v for _ in range(m-j) for v in [0,1]]+[0]*j
    if odd:colors.append(0)
    x=[0]*len(colors);positions=[0,1]
    for rank,c in enumerate(colors):x[positions[c]]=rank;positions[c]+=2
    return x


if __name__=='__main__':
    word_checks=0;small=[]
    for m in range(1,17):
        best=10**10
        for mask in range(1<<(m-1)):
            w=[g for g in range(2*m-1,1,-2) if mask>>((g-3)//2)&1]+[1]
            best=min(best,price(m,w));word_checks+=1
        result=optimize(m)
        assert result['status']=='EXACT_MOVE_OPTIMUM'
        assert result['move_upper']==best==price(m,result['word']);small.append(result)
    original_checks=0
    for row in small[:7]:
        m=row['m'];w=row['word'];values=[]
        for evens in combinations(range(2*m),m):
            x=[0]*(2*m);x[::2]=evens
            x[1::2]=[rank for rank in range(2*m) if rank not in evens]
            values.append(literal(x,w)[0]);original_checks+=1
        assert max(values)==row['move_upper']
    large=[];attainer_checks=0
    for m in [24,32,48,64,96,128,192]:
        result=optimize(m)
        assert result['status']=='EXACT_MOVE_OPTIMUM'
        values=[]
        for odd in [False,True]:
            for j in range(1,m+1):
                x=attainer(m,j,odd)
                cost=literal(x,result['word'])[0]
                A=[action(e,result['word']) for e in range(m+1)]
                assert cost==sum(A[1:j+1])+(m-j)*A[j]
                values.append(cost);attainer_checks+=1
        assert max(values)==result['move_upper'];large.append(result)
    record=dict(status='PASS',exhaustive_words=word_checks,
                exhaustive_two_sorted_originals=original_checks,
                literal_attainer_histories=attainer_checks,small=small,large=large,
                scope='exact finite two-sorted move optimum only')
    Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({k:v for k,v in record.items() if k not in ['small','large']}))
