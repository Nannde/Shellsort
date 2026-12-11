"""Fresh algebra check of RS3; exploratory literal random-gap service."""
from random import Random
from math import sqrt
from scratch_root_oct19_digital_origin_entropy_check import execute


def check_front_identity(a,q):
    n=len(a)
    counts=[0]*q
    positions=[0]*n
    for p,v in enumerate(a):positions[v]=p
    total=0
    for v in range(1,n+1):
        counts[positions[v-1]%q]+=1
        value=sum(r*k+q*k*(k-1)//2 for r,k in enumerate(counts))
        assert value==sum(positions[:v])
        total+=value-v*(v-1)//2
    direct=sum((p-v)**2 for p,v in enumerate(a))
    assert 2*total==direct
    return direct


rng=Random(6192026)
checks=0
for q in range(2,18):
    n=8*q
    for trial in range(20):
        a=list(range(n));rng.shuffle(a);execute(a,q)
        check_front_identity(a,q)
        checks+=1
print(dict(exact_front_quadratic_identities=checks),flush=True)

for q in (16,32,64):
    n=8*q
    original=list(range(n))
    for start in range(0,n,4*q):
        block=original[start:start+4*q]
        rng.shuffle(block)
        original[start:start+4*q]=block
    execute(original,q)
    # This genuine q-held entry has displacement at most 4q-1.
    q0=sum((p-v)**2 for p,v in enumerate(original))
    for d in (4,16,64):
        samples=[]
        for trial in range(100):
            a=original[:]
            moves=0
            for step in range(d):
                pairs,_=execute(a,rng.randrange(q,2*q))
                moves+=len(pairs)
            assert sum((p-v)**2 for p,v in enumerate(a))<=q0
            samples.append(moves)
        print(dict(q=q,n=n,D=d,quadratic_A=q0/(n*q*q),
                   mean_moves=sum(samples)/len(samples),
                   N_sqrtD=n*sqrt(d)),flush=True)
