"""Fresh literal check of HB single-gate interval and birth bookkeeping."""
import itertools,random
from scratch_joint_acquisition_oct19b_hall_fee_probe import capacities


def check(left,right,stats):
    q=len(left);before=capacities(left,right)
    births=sum(max(0,b-a) for a,b in zip(before,before[1:]))
    gates=[(i,j) for i in range(q) for j in range(i,q) if left[i]>right[j]]
    if q>4:
        random.Random(171*q+sum(left)).shuffle(gates);gates=gates[:8]
    for i,j in gates:
        a=left.copy();b=right.copy();a[i],b[j]=b[j],a[i]
        after=capacities(a,b);inner=[]
        for v in range(2*q+1):
            r=before[v]-after[v]
            if right[j]<v<=left[i]:
                assert r in (1,2)
                if r==2:inner.append(v)
            else:assert r==0
        assert not inner or inner==list(range(inner[0],inner[-1]+1))
        post=sum(max(0,b-a) for a,b in zip(after,after[1:]))
        assert 0<=births-post<=2
        stats['gates']+=1;stats['two_intervals']+=bool(inner)
        stats['birth_drop']+=births-post
    stats['entries']+=1


if __name__=='__main__':
    stats=dict(entries=0,gates=0,two_intervals=0,birth_drop=0)
    for p in itertools.permutations(range(8)):
        if all(p[i]<p[4+i] for i in range(4)):
            check(list(p[:4]),list(p[4:]),stats)
    rng=random.Random(191019961)
    for q in (8,16,32):
        for _ in range(20):
            p=rng.sample(range(2*q),2*q)
            check([min(p[i],p[q+i]) for i in range(q)],
                  [max(p[i],p[q+i]) for i in range(q)],stats)
    print(stats)
