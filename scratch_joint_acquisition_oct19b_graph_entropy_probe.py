"""Exact principal-partition graph entropy on small fresh inverse graphs.

Subset enumeration is a discovery evaluator, not part of a gapword.
"""
import itertools,math,random
from scratch_root_oct19_variational_threshold_probe import color


def entropy(left,right):
    q=len(left)
    neighbors=[sum(1<<j for j in range(i,q) if left[i]>right[j])
               for i in range(q)]
    live_left=(1<<q)-1;live_right=live_left;total=0.
    while live_left:
        chosen=0;nb=0;best_a=0;best_b=1
        subset=live_left
        while subset:
            n=0;bits=subset
            while bits:
                low=bits&-bits;i=low.bit_length()-1
                n|=neighbors[i];bits-=low
            n&=live_right;a=subset.bit_count();b=n.bit_count()
            cmp=a*best_b-best_a*b
            if cmp>0:
                chosen=subset;nb=n;best_a=a;best_b=b
            elif cmp==0:
                chosen|=subset;nb|=n
            subset=(subset-1)&live_left
        a=chosen.bit_count();b=nb.bit_count()
        if b:total+=(a+b)*math.log(a+b)-a*math.log(a)-b*math.log(b)
        live_left&=~chosen;live_right&=~nb
    return total


def evaluate(left,right):
    q=len(left);before=entropy(left,right);drop=0.;w=0
    for offset in range(1,q):
        a,b,k=color(left,right,offset);post=entropy(a,b)
        assert post<=before+1e-9
        drop+=before-post;w+=k
    return drop/w if w else None,dict(left=left,right=right,value=before,
                                      drop=drop,w=w)


if __name__=='__main__':
    worst=(math.inf,None);count=0
    for p in itertools.permutations(range(8)):
        if all(p[i]<p[4+i] for i in range(4)):
            ratio,witness=evaluate(list(p[:4]),list(p[4:]));count+=1
            if ratio is not None and ratio<worst[0]:worst=(ratio,witness)
    print(dict(q=4,count=count,worst=worst))
    rng=random.Random(191019965);worst=(math.inf,None)
    for _ in range(120):
        q=8;p=rng.sample(range(2*q),2*q)
        left=[min(p[i],p[q+i]) for i in range(q)]
        right=[max(p[i],p[q+i]) for i in range(q)]
        ratio,witness=evaluate(left,right)
        if ratio is not None and ratio<worst[0]:worst=(ratio,witness)
    print(dict(q=8,count=120,worst=worst))
