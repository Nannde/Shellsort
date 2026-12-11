from itertools import permutations, product
import random
from verify_root_unequal_rank_block_stitching import pass_run


def run(a, word):
    a=list(a); out=[tuple(a)]
    for q in word:
        a,_,_=pass_run(a,q); out.append(tuple(a))
    return out


def inv_kernel(a, d, f):
    s=0
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if (j-i)%d==0 and a[i]>a[j]: s += f(a[j],a[i])
    return s


def J(a, lag, f):
    return sum(f(a[i+lag],a[i]) for i in range(len(a)-lag) if a[i]>a[i+lag])


def T(a,q,g,f):
    d=__import__('math').gcd(q,g); Q=q//d; G=g//d
    max_a=(len(a)-1)//g
    return sum(min(G-1,(a0*G+Q-1)//Q-1)*J(a,a0*g,f)
               for a0 in range(1,max_a+1))


def fee(a,q,f):
    b=list(a); total=0; diss=0
    # conceptual insertion swaps, with the same endpoint fee as each move.
    for i in range(q,len(b)):
        j=i; key=b[i]
        while j>=q and b[j-q]>key:
            A=b[j-q]; B=key
            total += f(B,A)
            # rank-interval endpoint dissipation for d|q is checked by caller.
            b[j]=A; j-=q
        b[j]=key
    return tuple(b),total


def rect(u,v):
    return lambda lo,hi: int(lo<=u and v<=hi)


def check(lengths, local, word):
    offs=[]; o=0
    for z in local: offs.append(o); o+=len(z)
    x=tuple(offs[b]+v for b,z in enumerate(local) for v in z)
    states=run(x,word)
    local_states=[run(tuple(offs[b]+v for v in z),word) for b,z in enumerate(local)]
    ds=[1,2,3,4,5]
    fs=[lambda lo,hi:1, lambda lo,hi:hi-lo,
        rect(0,1), rect(max(0,len(x)//2-1),max(0,len(x)//2))]
    for t,state in enumerate(states):
        blocks=[state[offs[b]:offs[b]+lengths[b]] for b in range(len(lengths))]
        for d in ds:
            for f in fs:
                assert inv_kernel(state,d,f)==sum(inv_kernel(b,d,f) for b in blocks)
            for lag in range(1,len(state)):
                assert J(state,lag,fs[0])==sum(J(b,lag,fs[0]) for b in blocks)
        for q in ([word[t-1]] if t else []):
            for g in [1,2,3,4,5,6]:
                for f in fs:
                    assert T(state,q,g,f)==sum(T(b,q,g,f) for b in blocks)
    # Check weighted move fee separately at every pass.
    for t,q in enumerate(word):
        before=states[t]
        blocks=[before[offs[b]:offs[b]+lengths[b]] for b in range(len(lengths))]
        for f in fs:
            after,global_fee=fee(before,q,f)
            local_fee=sum(fee(b,q,f)[1] for b in blocks)
            assert after==states[t+1] and global_fee==local_fee


def main():
    rng=random.Random(487); cases=0
    layouts=[(1,2),(2,3),(1,3,2),(2,1,4),(3,2,1),(1,1,3,2),(4,1,2)]
    for lengths in layouts:
        ps=[list(permutations(range(l))) for l in lengths]
        words=[(),(1,),(2,1),(3,1,2,1),(5,2,2,1)]
        for _ in range(70): words.append(tuple(rng.randint(1,sum(lengths)+3) for _ in range(rng.randint(1,7))))
        for word in words:
            for local in product(*ps): check(lengths,local,word); cases+=1
    print({'cases':cases,'status':'ok'})


if __name__=='__main__': main()
