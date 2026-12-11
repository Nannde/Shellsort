"""Independent explicit conditional common-word two-chain move potential.

Physical insertion per-numerical-rank credits verify smaller-endpoint action.
Closed peak branches, generic integer-walk DP and actual suffix completions
are independent. Frozen sources are neither imported nor rewritten.
"""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json
import random


def vertex(h,q):
    r=(q-1)//2
    v=(h+r)%(2*q)
    return -r+min(v,2*q-v)


def directed(h,s,word,weights):
    value=0
    for q,weight in zip(word,weights):
        if q%2==0:continue
        r=(q-1)//2
        if s==1:
            reward=max(0,(h-r+q-1)//q)
        else:
            reward=max(0,(1-h-r+q-1)//q)
        value+=weight*reward
        nxt=vertex(h,q)
        s=vertex(h+s,q)-nxt
        h=nxt
    return value


def pair(h,word,weights):
    return directed(h,1,word,weights)+directed(h+1,-1,word,weights)


def closed_value(n0,n1,a,b,word,weights):
    start=a-b
    end=n0-n1
    up=n0-a
    down=n1-b
    pairs=min(up,down)
    lo=min(start,end)
    hi=max(start,end)
    if start<=end:
        baseline=sum(directed(h,1,word,weights) for h in range(start,end))
    else:
        baseline=sum(directed(h,-1,word,weights) for h in range(end+1,start+1))
    branches=[(baseline,None,0)]
    for e in range(lo-pairs,hi+pairs):
        if lo<=e<hi:
            distance=0
            forced=0
        elif e<lo:
            distance=lo-e
            forced=sum(pair(h,word,weights) for h in range(e,lo))
        else:
            distance=e+1-hi
            forced=sum(pair(h,word,weights) for h in range(hi,e+1))
        assert distance<=pairs
        reward=baseline+forced+(pairs-distance)*pair(e,word,weights)
        branches.append((reward,e,distance))
    return max(reward for reward,_,_ in branches)


def oracle(n0,n1,word,weights):
    @lru_cache(None)
    def value(a,b):
        if (a,b)==(n0,n1):return 0
        candidates=[]
        if a<n0:candidates.append(directed(a-b,1,word,weights)+value(a+1,b))
        if b<n1:candidates.append(directed(a-b,-1,word,weights)+value(a,b+1))
        return max(candidates)
    return value


def as_array(colors):
    x=[None]*len(colors)
    counts=[0,0]
    for rank,color in enumerate(colors):
        x[color+2*counts[color]]=rank
        counts[color]+=1
    return x


def actual_credits(x,word,weights):
    y=list(x)
    credits=[0]*len(x)
    cost=0
    for q,weight in zip(word,weights):
        for i in range(q,len(y)):
            key=y[i]
            j=i
            while j>=q and y[j-q]>key:
                y[j]=y[j-q]
                j-=q
                credits[key]+=weight
                cost+=weight
            y[j]=key
    assert sum(credits)==cost
    return tuple(y),credits


def main():
    word_state_checks=bellman_edges=physical_runs=rank_credits=0
    conditional_physical_values=0
    for n in range(2,11):
        n0=(n+1)//2
        n1=n//2
        words=[(),(1,),(3,1),(5,3,1),(3,5,2,3,1),(n+2,2,1,1)]
        if n<=7:
            words+=list(product(range(1,n+2),repeat=2))
        for word in words:
            weights=tuple(1+(i%3) for i in range(len(word)))
            value=oracle(n0,n1,word,weights)
            for a in range(n0+1):
                for b in range(n1+1):
                    got=closed_value(n0,n1,a,b,word,weights)
                    assert got==value(a,b)
                    if a<n0:
                        assert got>=directed(a-b,1,word,weights)+closed_value(n0,n1,a+1,b,word,weights)
                        bellman_edges+=1
                    if b<n1:
                        assert got>=directed(a-b,-1,word,weights)+closed_value(n0,n1,a,b+1,word,weights)
                        bellman_edges+=1
                    word_state_checks+=1
            conditional={}
            for A in combinations(range(n),n0):
                aset=set(A)
                colors=[0 if r in aset else 1 for r in range(n)]
                x=as_array(colors)
                _,credits=actual_credits(x,word,weights)
                a=b=0
                for rank,color in enumerate(colors):
                    predicted=directed(a-b,1 if color==0 else -1,word,weights)
                    assert predicted==credits[rank]
                    conditional[(a,b)]=max(conditional.get((a,b),0),sum(credits[rank:]))
                    a+=color==0
                    b+=color==1
                    rank_credits+=1
                conditional[(n0,n1)]=0
                physical_runs+=1
            for (a,b),fee in conditional.items():
                assert fee==value(a,b)
                conditional_physical_values+=1
        print(f'N={n}: closed branch potential, independent rank DP and actual per-rank credits passed',flush=True)
    rng=random.Random(321)
    larger_states=0
    for _ in range(60):
        n=rng.randrange(12,101)
        n0=(n+1)//2;n1=n//2
        word=tuple(rng.randrange(1,n+12) for _ in range(rng.randrange(1,12)))+(1,)
        weights=tuple(rng.randrange(0,5) for _ in word)
        value=oracle(n0,n1,word,weights)
        for _ in range(30):
            a=rng.randrange(n0+1);b=rng.randrange(n1+1)
            assert closed_value(n0,n1,a,b,word,weights)==value(a,b)
            larger_states+=1
    # Explicit first-pass conditional masks plus move-only suffix compression.
    raw_mask_checks=0
    for n in range(2,8):
        n0=(n+1)//2;n1=n//2
        for word in ((1,),(3,1),(3,2,1),(5,3,1)):
            weights=(1,)*len(word)
            value=oracle(n0,n1,word,weights)
            @lru_cache(None)
            def mask_value(mask):
                if mask==(1<<n)-1:return 0
                low={i for i in range(n) if (mask>>i)&1}
                best=0
                for v in range(n):
                    if v in low:continue
                    # First q2 insertion smaller-endpoint credit.
                    credit=v//2-sum(i in low for i in range(v%2,v,2))
                    a=sum(i%2==0 for i in low)
                    b=len(low)-a
                    h=a-b
                    tail=directed(h,1 if v%2==0 else -1,word,weights)
                    best=max(best,credit+tail+mask_value(mask|(1<<v)))
                return best
            for mask in range(1<<n):
                a=sum((mask>>i)&1 for i in range(0,n,2))
                b=sum((mask>>i)&1 for i in range(1,n,2))
                first=(n0-a)*(n0-a-1)//2+(n1-b)*(n1-b-1)//2
                assert mask_value(mask)==first+value(a,b)
                raw_mask_checks+=1
    result=dict(closed_branch_vs_rank_DP_state_checks=word_state_checks,
                valid_conditional_rank_edge_inequalities=bellman_edges,
                actual_whole_word_runs=physical_runs,
                actual_smaller_endpoint_rank_credit_checks=rank_credits,
                complete_conditional_physical_maxima=conditional_physical_values,
                larger_weighted_arbitrary_word_states=larger_states,
                arbitrary_first_pass_mask_compression_checks=raw_mask_checks,
                passed=True,
                scope='Explicit conditional max-branch two-chain common-word weighted move potential, arbitrary finite words/repetitions/nonterminal words; smaller-endpoint credits verified independently. Does not solve growing-width or unrestricted asymptotic optimum.')
    Path('scratch-root-conditional-peak-branch-potential-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
