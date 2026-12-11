"""Independent exact actual-insertion audit for the two-sorted integer fold."""
from pathlib import Path
from itertools import combinations, permutations
import hashlib,json

def ceildiv(a,b):return -((-a)//b)
def inputs(n):
    for ev in combinations(range(n),(n+1)//2):
        chosen=set(ev);ei=iter(ev);oi=iter(v for v in range(n) if v not in chosen)
        yield tuple(next(ei) if i%2==0 else next(oi) for i in range(n))
def pas(x,q):
    y=list(x);w=0
    for i in range(q,len(y)):
        key=y[i];j=i
        while j>=q and y[j-q]>key:
            y[j]=y[j-q];j-=q;w+=1
        y[j]=key
    return tuple(y),w

def path(x):
    labels=[0]*len(x)
    for i,a in enumerate(x):labels[a]=1 if i%2==0 else -1
    h=[0]
    for s in labels:h.append(h[-1]+s)
    return h,labels

def vf(h,q):
    r=(q-1)//2;z=(h+r)%(2*q)
    return -r+min(z,2*q-z)
def gross(h,s,q):
    r=(q-1)//2
    return max(0,ceildiv(-h-r if s==1 else h-r-1,q))
def edge(e,q):
    r=(q-1)//2;d=(e+r)//q
    return (-1 if d%2 else 1)*(e-q*d),abs(d)
def fee(e,word):
    total=0
    for q in word:e,a=edge(e,q);total+=a
    return total

def maximum(n,word):
    m=n//2;fees=[fee(e,word) for e in range(1,m+1)]
    best=0;s=0;arg=0
    for j,a in enumerate(fees,1):
        s+=a;value=s+(m-j)*a
        if value>best:best=value;arg=j
    return best,arg

def template(n,j):
    m=n//2
    labels=[-1]*j+[1,-1]*(m-j)+[1]*j+[1]*(n%2)
    aa=iter(i for i,v in enumerate(labels) if v==1)
    bb=iter(i for i,v in enumerate(labels) if v==-1)
    return tuple(next(aa) if i%2==0 else next(bb) for i in range(n))

def word_cost(x,word):
    total=0
    for q in word:x,w=pas(x,q);total+=w
    return total

def main():
    counts=dict(single_pass_cases=0,rank_edge_cases=0,chain_inversion_checks=0,
                division_cycle_checks=0,whole_word_maxima=0,whole_word_input_runs=0,
                explicit_worst_attainers=0)
    for q in range(1,52,2):
        for e in range(-100,101):
            nxt,a=edge(e,q);negative,_=edge(-e,q)
            assert nxt==min(vf(e,q),vf(e+1,q))
            assert negative==-nxt
            assert a==gross(e,1,q)+gross(e+1,-1,q)
            assert a==edge(-e,q)[1]
            counts['division_cycle_checks']+=1
    for n in range(1,15):
        for x in inputs(n):
            h,steps=path(x)
            for q in range(1,n+3,2):
                y,w=pas(x,q);new_h,_=path(y)
                assert all(y[i]<y[i+2] for i in range(n-2))
                assert new_h==[vf(v,q) for v in h]
                assert w==sum(gross(v,s,q) for v,s in zip(h,steps))
                inv=sum(x[i]>x[j] for i in range(n) for j in range(i+q,n,q))
                assert w==inv
                counts['single_pass_cases']+=1;counts['rank_edge_cases']+=n
                counts['chain_inversion_checks']+=1
    rows=[]
    for n in range(2,11):
        xs=list(inputs(n));others=list(range(3,n,2));words=[(1,)]
        for k in range(1,len(others)+1):
            words.extend(p+(1,) for p in permutations(others,k))
        movebest=10**9;bestword=None
        for word in words:
            projected,j=maximum(n,word)
            actual=max(word_cost(x,word) for x in xs)
            assert projected==actual
            assert word_cost(template(n,j),word)==actual
            counts['whole_word_maxima']+=1;counts['whole_word_input_runs']+=len(xs)
            counts['explicit_worst_attainers']+=1
            if actual<movebest:movebest=actual;bestword=word
        rows.append(dict(N=n,inputs=len(xs),words=len(words),exact_merger_move_optimum=movebest,
                         best_word=bestword,finite_only=True))
    names=['scratch-root-two-sorted-fold-action.md','verify_root_two_sorted_fold_action.py']
    out=dict(all_checks_passed=True,exact_checks=counts,finite_optimization=rows,
             optimized_asymptotic_bound_claimed=False,comparison_one_parameter_maximum_claimed=False,
             hashes={name:hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in names})
    Path('scratch-root-two-sorted-fold-action-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,exact_checks=counts)))
if __name__=='__main__':main()
