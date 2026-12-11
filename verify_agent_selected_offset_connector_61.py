"""Actual selected-offset words and first odd connector charge audit."""
from math import comb
from random import Random
from verify_agent_graph_haar_tree_61 import witness


def shell(values,gap):
    values=values[:]
    moves=comparisons=0
    for i in range(gap,len(values)):
        v=values[i]
        j=i
        while j>=gap:
            comparisons+=1
            if values[j-gap]<=v:
                break
            values[j]=values[j-gap]
            j-=gap
            moves+=1
        values[j]=v
    return values,moves,comparisons


def extreme_positions(state,h):
    size=len(state)
    half=h//2
    low=[i for i,v in enumerate(state) if v<half]
    high=[i for i,v in enumerate(state) if v>=size-half]
    assert low==list(range(1,h,2))
    assert high==list(range(size-h,size,2))


def binary_inversions(state,q,h):
    size=len(state)
    half=h//2
    low=high=0
    for i in range(size):
        if state[i]<half:
            low+=sum(state[j]>=half for j in range(i-q,-1,-q))
        if state[i]>=size-half:
            high+=sum(state[j]<size-half for j in range(i+q,size,q))
    return low,high


def main():
    rng=Random(61161)
    words=even_endings=first_odd=0
    for h in (2,4,8,16,32,64,128):
        levels=h.bit_length()-1
        for k in (2,3,5,8):
            size=2*k*h
            x=witness(h,k)
            y,reward,_=shell(x,h)
            assert reward==3*h*comb(k,2)
            extreme_positions(y,h)
            for _ in range(10):
                offsets=rng.sample(range(h),rng.randrange(h+1))
                rng.shuffle(offsets)
                prefix=x[:]
                for offset in offsets:
                    prefix,cost,comparisons=shell(prefix,k*h+offset)
                    assert prefix==x and cost==0
                    assert comparisons==size-k*h-offset
                total=0
                for ell in range(levels+1):
                    prefix,cost,_=shell(prefix,h//2**ell)
                    total+=cost
                assert prefix==list(range(size))
                assert total==3*h*comb(k,2)+h*h//4+h*((3*k-1)*levels-1)//2
                words+=1
            for _ in range(10):
                state=y[:]
                even=[rng.randrange(1,h//2+1)*2 for _ in range(rng.randrange(8))]
                for gap in even:
                    state,_,_=shell(state,gap)
                    extreme_positions(state,h)
                before_odd=state[:]
                state,_,_=shell(state,2)
                state,root,_=shell(state,1)
                assert root==h*h//4+(3*k-2)*h//2
                assert state==list(range(size))
                even_endings+=1
                qs=list(range(1,min(h,25),2))
                qs+=list({max(1,rng.randrange(1,h)|1) for _ in range(4)})
                for q in qs:
                    if q>=h:
                        continue
                    _,cost,_=shell(before_odd,q)
                    exact=sum(((2*a+1)//q+1)//2 for a in range(h//2))
                    low,high=binary_inversions(before_odd,q,h)
                    assert low==high==exact
                    assert cost>=2*exact
                    assert 2*exact>=h*h/(4*q)-h/2-1e-9
                    if h>=4*q:
                        assert cost>=h*h/(8*q)-1e-9
                    first_odd+=1
    print(f'passed {words} arbitrary selected-offset words, '
          f'{even_endings} actual even-routing endings, '
          f'{first_odd} first-odd connector audits')


if __name__=='__main__':
    main()
