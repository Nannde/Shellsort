"""UNREGISTERED diagnostic of the remaining 494 periodic-ensemble gate.

Not a mean certificate or a full-input upper.  Each word is fixed BEFORE
the sampled inputs.  Exact integer affine trajectories; stochastic inputs
drawn from NumPy's multivariate hypergeometric sampler within its size cap.
"""
from pathlib import Path
from math import gcd,log
from random import Random
import json,time
import numpy as np
from scratch_root_fast_affine_pass import step
from scratch_root_periodic_first_active_branching import to_inverse
from scratch_root_stochastic_cycle_edge_transport import good
from scratch_root_full_rank_cycle_transport import full_rank_parameters


def words(N,k,seed):
    rng=Random(seed)
    base=[];q=1
    while q<N:base.append(q);q*=k+1
    deterministic=[];random_coprime=[];random_plain=[]
    scale=1
    while scale<N:
        lo=scale;hi=min(2*scale-1,N-1)
        q=hi
        while q>1 and gcd(q,k)!=1:q-=1
        deterministic.append(q)
        while True:
            q=rng.randrange(lo,hi+1)
            if gcd(q,k)==1:break
        random_coprime.append(q)
        random_plain.append(rng.randrange(lo,hi+1))
        scale*=2
    return {name:tuple(sorted(set(gaps+[1]),reverse=True))
            for name,gaps in [('base_k_plus_1',base),('dyadic_coprime',deterministic),
                              ('random_dyadic_coprime',random_coprime),('random_dyadic',random_plain)]}


def trajectory(v,word):
    initial=tuple(v);total=energy=0;hist=[]
    for g in word:
        old=to_inverse(v)
        nxt,w,rank_fee=step(list(v),g)
        new=to_inverse(nxt)
        E=sum(abs(a-b) for a,b in zip(old,new))//g
        assert w<=E<=2*w
        Q=sum(a*a for a in v);Qnext=sum(a*a for a in nxt)
        assert Q-Qnext==2*g*rank_fee
        total+=w;energy+=E
        hist.append(dict(g=g,W=w,E=E,Q=Q,Qnext=Qnext))
        v=nxt
    assert all(a==0 for a in v)
    return total,energy,hist


def main():
    begin=time.time();rng=np.random.default_rng(495)
    samples=16;rows=[]
    for exponent in [12,16,20,24,28]:
        N=2**exponent
        for k in [2,4,8,16,32,64,128]:
            caps=[(N+k-1-r)//k for r in range(k)]
            candidates=words(N,k,495000+exponent*1000+k)
            sums={name:[] for name in candidates};energies={name:[] for name in candidates}
            examples={};good_samples=0
            for sample in range(samples):
                tau=int(rng.integers((N+2)//3,N//2+1))
                a=tuple(int(x) for x in rng.multivariate_hypergeometric(caps,tau,method='marginals'))
                sigma=[int(x) for x in rng.permutation(k)]
                where={r:i for i,r in enumerate(sigma)}
                v=tuple(tau+where[r]-r-k*a[r] for r in range(k))
                assert sum(v)==0
                if good(N,k,a):good_samples+=1
                for name,word in candidates.items():
                    W,E,hist=trajectory(v,word)
                    sums[name].append(W);energies[name].append(E)
                    if sample==0:examples[name]=dict(counts=a,order=sigma,tau=tau,trajectory=hist)
            for name,word in candidates.items():
                values=sums[name]
                rows.append(dict(N=N,k=k,word_kind=name,word=word,samples=samples,
                                 observed_mean_K=sum(values)/samples,max_K=max(values),
                                 observed_K_over_k_lnN=sum(values)/(samples*k*log(N)),
                                 good_samples=good_samples,
                                 full_494_parameter_condition=(full_rank_parameters(N,k)['status']=='CERTIFIED_PARAMETERS'),
                                 all_values=values,example=examples[name]))
            print(json.dumps(dict(N=N,k=k,observed_K_over_k_lnN={name:round(sum(sums[name])/(samples*k*log(N)),5)
                                                                      for name in candidates})),flush=True)
    result=dict(status='DIAGNOSTIC_ONLY',seed=495,numpy=np.__version__,samples_per_word=samples,
                scope='bulk INPUT sampling on one fixed word; no all-tau ensemble upper and no asymptotic proof',
                rows=rows,elapsed_seconds=time.time()-begin)
    Path('scratch-root-cycle-ensemble-candidate-probe-lab.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(status=result['status'],rows=len(rows),elapsed_seconds=result['elapsed_seconds'])),flush=True)


if __name__=='__main__':main()
