"""Fresh macro-prefix sampling, diagnostic only."""
import random,math,cmath
import scratch_joint_history_oct19b_positive_parent_rank as pm
def sample(D,B,t,Q,rng,p=11):
    # Same physical Q, promotion of valuations, conditional high digits exact.
    a=[rng.randrange(1,Q,2) for _ in range(D)]
    gens=[];v=1
    for j in range(t):
        gens.append([v*x for x in a])
        rows=pm.covered_matrix(a,B)
        if rows is None:return None
        Q//=B;v*=B;inv=pow(p,-1,Q)
        a=[(sum(n*a[i] for i,n in row.items())//B*inv)%Q for row in rows]
        assert all(x%2 for x in a)
    return gens
if __name__=='__main__':
    rng=random.Random(191913);D=96;B=8;t=4;Q=B**(t+4)
    for z in range(5):
        a=sample(D,B,t,Q,rng)
        if a is None:print('coverage failure');continue
        for r in range(1,t+1):
            vals=[x for row in a[:r] for x in row]
            freqs=[rng.randrange(1,Q) for _ in range(400)]
            best=max(abs(sum(cmath.exp(2j*math.pi*((k*x)%Q)/Q) for x in vals))/len(vals) for k in freqs)
            print(z,r,len(vals),best,flush=True)
