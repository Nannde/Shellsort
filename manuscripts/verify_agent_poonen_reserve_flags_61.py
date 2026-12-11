"""Actual binary-reserve flag and Poonen block-source scope audits."""
from fractions import Fraction
from itertools import permutations
from random import Random


def trajectory(initial,word):
    state=list(initial)
    stages=[]
    for gap in word:
        entry=state[:]
        swaps=[]
        for pos in range(gap,len(state)):
            j=pos
            while j>=gap and state[j-gap]>state[j]:
                i=j-gap
                old=state[:]
                state[i],state[j]=state[j],state[i]
                swaps.append((i,j,old,state[:]))
                j=i
        stages.append((entry,state[:],swaps))
    return state,stages


def rank_tree(lo,hi):
    if hi-lo<2:
        return []
    mid=(lo+hi)//2
    return [(lo,mid,hi)]+rank_tree(lo,mid)+rank_tree(mid,hi)


def support(state,lo,hi):
    return [i for i,v in enumerate(state) if lo<=v<hi]


def binary_inv(state,lo,mid,hi):
    values=[int(v>=mid) for v in state if lo<=v<hi]
    return sum(a>b for i,a in enumerate(values) for b in values[i+1:])


def audit(initial,word):
    final,stages=trajectory(initial,word)
    moves=sum(len(s[2]) for s in stages)
    score=Fraction(0)
    windows=0
    for lo,mid,hi in rank_tree(0,len(initial)):
        best=Fraction(0)
        for start in range(len(stages)):
            pos=support(stages[start][0],lo,hi)
            inv=binary_inv(stages[start][0],lo,mid,hi)
            if not inv:
                continue
            mesh=pos[1]-pos[0]
            if any(pos[i+1]-pos[i]!=mesh for i in range(len(pos)-1)):
                mesh=1
            crossing=0
            maxgap=0
            for end in range(start,len(stages)):
                gap=word[end]
                valid=True
                for i,j,old,new in stages[end][2]:
                    a,b=old[i],old[j]
                    in_a=lo<=a<hi
                    in_b=lo<=b<hi
                    if in_a!=in_b:
                        valid=False
                        break
                    before=binary_inv(old,lo,mid,hi)
                    after=binary_inv(new,lo,mid,hi)
                    if in_a and a>=mid>b:
                        decrease=sum(i<p<=j for p in pos)
                        assert before-after==decrease
                        assert decrease<=(j-i)//mesh
                        crossing+=1
                    else:
                        assert before==after
                if not valid:
                    break
                maxgap=max(maxgap,gap)
                if binary_inv(stages[end][1],lo,mid,hi)==0:
                    claim=Fraction(mesh*inv,maxgap)
                    assert crossing>=claim
                    best=max(best,claim)
                    windows+=1
        score+=best
    assert score<=moves,(initial,word,score,moves)
    return windows


def poonen_single_generator(a,ell,size):
    # Lemma 15 gcd branch, copied as in Lemma 18; physical tie refinement.
    bits=([int(2*i<ell) for i in range(ell)] if ell<a else
          [int((i % a)*2<a) for i in range(ell)])
    order=sorted(range(size),key=lambda i:(i//ell,bits[i % ell],i))
    initial=[-1]*size
    for rank,pos in enumerate(order):
        initial[pos]=rank
    assert all(initial[i]<initial[i+a] for i in range(size-a))
    assert all(initial[i]<initial[j] for i in range(size) for j in range(i+ell,size))
    word=[size-1,a,ell,max(1,a-1),a,max(1,a-2),1,ell]
    final,stages=trajectory(initial,word)
    assert final==list(range(size))
    assert all(not stage[2] for gap,stage in zip(word,stages) if gap>=a)
    reserve=0
    for left in range(0,size-ell+1,ell):
        block_bits=bits[:]
        j0=sum(x>y for i,x in enumerate(block_bits) for y in block_bits[i+1:])
        assert j0>=Fraction(ell*ell,2**16)
        reserve+=j0
    assert reserve>=Fraction(size*ell,2**17)
    moves=sum(len(s[2]) for s in stages)
    assert moves>=Fraction(reserve,a)
    assert moves>=Fraction(size*ell,a*2**17)
    return 1


def main():
    rng=Random(61163)
    cases=windows=0
    for size in range(2,7):
        words=[(size-1,1),(size//2,1),(size-1,2,1),(2,3,1,2)]
        for initial in permutations(range(size)):
            for word in words:
                windows+=audit(initial,word)
                cases+=1
    for size in (7,8,12,16,24):
        for _ in range(70):
            initial=list(range(size))
            rng.shuffle(initial)
            word=[rng.randrange(1,size) for _ in range(rng.randrange(1,6))]+[1]
            windows+=audit(initial,word)
            cases+=1
    # Unprotected child inventory is erased by an ancestor swap.
    final,stages=trajectory([2,1,0],[2,1])
    assert final==[0,1,2]
    assert sum(len(s[2]) for s in stages)==1
    assert binary_inv([2,1,0],0,1,3)==2
    assert binary_inv([2,1,0],1,2,3)==1
    assert Fraction(2+1,2)>1
    # Source capacity for arbitrary refinements of fine ordered blocks.
    capacity_cases=0
    for size in range(2,33):
        for ell in range(2,size+1):
            values=[]
            for left in range(0,size,ell):
                block=list(range(left,min(size,left+ell)))
                rng.shuffle(block)
                values.extend(block)
            inversion=sum(x>y for i,x in enumerate(values) for y in values[i+1:])
            assert inversion<=Fraction(size*(ell-1),2)
            assert all(values[i]<values[j] for i in range(size) for j in range(i+ell,size))
            capacity_cases+=1
    poonen=0
    for a in range(2,10):
        for ell in range(2,a*a//2+1):
            for multiple in (1,2,3):
                poonen+=poonen_single_generator(a,ell,multiple*ell+ell//2)
    print(f'passed {cases} actual rank-tree trajectories, {windows} protected '
          f'reserve windows, {capacity_cases} fine block capacities, '
          f'{poonen} applicable Lemma-18 gcd-branch constructions, '
          'and the explicit unprotected multiwindow counterexample')


if __name__=='__main__':
    main()
