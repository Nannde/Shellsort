"""Exact ordinary thin candidate function for RS; fresh small verification."""
from random import Random
from collections import defaultdict
from scratch_root_oct19_digital_origin_entropy_check import execute


def thin_candidates(a,q,s):
    n=len(a)
    pos=[0]*n
    for p,v in enumerate(a):pos[v]=p
    by_gap={g:[] for g in range(q,2*q)}
    by_h=defaultdict(list)
    for lo in range(n):
        for hi in range(lo+1,min(n,lo+s+1)):
            distance=pos[lo]-pos[hi]
            if distance<=0:continue
            for h in range(1,distance//q+1):
                if distance%h:continue
                g=distance//h
                if q<=g<2*q:
                    witness=(lo,hi,pos[hi],pos[lo],h)
                    by_gap[g].append(witness)
                    by_h[h].append(witness+(g,))
                    assert max(abs(pos[lo]-lo),abs(pos[hi]-hi))>=h*q/4
    return by_gap,by_h


if __name__=='__main__':
    rng=Random(619133)
    states=passes=0
    worst=0
    for q in range(2,18):
        n=8*q
        for trial in range(12):
            a=list(range(n));rng.shuffle(a)
            execute(a,q)
            s=max(1,q//3)
            bg,bh=thin_candidates(a,q,s)
            quad=sum((p-v)**2 for p,v in enumerate(a))
            count=sum(map(len,bg.values()))
            if quad:worst=max(worst,count*q*q/(s*quad))
            for g, witnesses in bg.items():
                b=a[:]
                pairs,_=execute(b,g)
                actual={(lo,hi) for lo,hi in pairs if hi-lo<=s}
                assert actual=={(w[0],w[1]) for w in witnesses}
                passes+=1
            states+=1
    print(dict(states=states,complete_actual_passes=passes,
               exact_candidate_formula=True,
               max_candidate_mass_over_SQ_q2=worst),flush=True)
