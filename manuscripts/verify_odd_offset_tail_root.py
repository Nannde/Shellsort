"""Root audit of odd-offset stability of the six-region joint certificate."""
from fractions import Fraction as Q
from random import Random
from verify_six_region_tail_root import potential, shell


def witness(k,r):
    word=list(range(2*k-1,0,-2))
    for a in range(k-1,-1,-1):
        word.append(2*a)
        if a+r<k:word.append(2*k+2*(a+r)+1)
    word.extend(2*k+2*a+1 for a in range(r-1,-1,-1))
    word.extend(range(4*k-2,2*k-1,-2))
    values=[0]*(4*k)
    for rank,pos in enumerate(word):values[pos]=rank
    assert all(values[i]<values[i+gap] for gap in (2*k,2*k+2*r+1)
               for i in range(4*k-gap))
    y,reward,_=shell(values,2)
    _,terminal,_=shell(y,1)
    assert reward==2*k*(k-1)
    assert terminal==Q(3*k*k+k,2)-r*k+Q(r*(r+1),2)
    return values


def check_tail(values,k,r):
    order=sorted(range(4*k),key=values.__getitem__)
    counts=[0,0,0,0]
    cross=0
    potential_start=potential((r,0,r+1,0),k)
    for token in order:
        cat=(0 if token<2*k else 1)+2*(token%2)
        old=counts[:]
        if cat==0:cross+=old[1]
        if cat==2:cross+=old[3]
        counts[cat]+=1
        a,b,c,d=counts
        assert b<=a and d<=c and d<=a+r and b<=c+r+1
        old_shift=(old[0]+r,old[1],old[2]+r+1,old[3])
        new_shift=(a+r,b,c+r+1,d)
        delta_old=old[0]+old[1]-old[2]-old[3]-1
        delta_new=a+b-c-d-1
        gain=old[1] if cat==0 else old[3] if cat==2 else 0
        assert potential(old_shift,k)-potential(new_shift,k)>=(
            Q(abs(delta_old)+abs(delta_new),4)+gain)
    assert potential_start-potential((k+r,k,k+r+1,k),k)==Q(3*k*k,2)+3*k*r+2*k
    y,reward,_=shell(values,2)
    _,terminal,_=shell(y,1)
    assert terminal+cross<=Q(3*k*k,2)+3*k*r+3*k-1
    assert reward+terminal<=Q(7*k*k,2)+3*k*r+k-1


if __name__=='__main__':
    rng=Random(20261010155);witnesses=inputs=0
    for k in range(2,65):
        for r in sorted({0,1,k//2,k-1}):
            if r>=k:continue
            x=witness(k,r);check_tail(x,k,r);witnesses+=1
            for _ in range(5):
                x=list(range(4*k));rng.shuffle(x)
                first,m1,c1=shell(x,2*k+2*r+1)
                current,m2,c2=shell(first,2*k)
                assert m1+m2<=4*k-2*r-1
                check_tail(current,k,r)
                y,m3,c3=shell(current,2)
                z,m4,c4=shell(y,1)
                assert z==list(range(4*k))
                upper=Q(7*k*k,2)+3*k*r+5*k-2*r-2
                assert m1+m2+m3+m4<=upper
                assert c1+c2+c3+c4<=upper+12*k-2*r-4
                inputs+=1
    print({'explicit_offset_witnesses':witnesses,'arbitrary_complete_words':inputs,
           'shifted_potential_checks':True,'passed':True})
