"""QF exact formula vs actual inversion-destination periodic full sorting."""
from pathlib import Path
from random import Random
from collections import Counter
from math import gcd
import json
import verify_root_oct28_monotone_defect_transfer as md


def formula(f,g,z=None):
    M=len(f); L=M*g
    if z is None: z=[0]*M
    q=[(g*u+f[u])//L for u in range(M)]
    residue=sorted((g*u+f[u]-L*q[u],u+z[u]-M*q[u]) for u in range(M))
    K=sum(q)
    out=[]; ids=[]
    for k in range(M):
        cycle,j=divmod(k+K,M)
        raw,original=residue[j]
        out.append(L*cycle+raw-g*k)
        ids.append(M*cycle+original-k)
    return out,ids,K


def exact_fee(f,z,g):
    M=len(f); L=M*g
    q=[(g*u+f[u])//L for u in range(M)]
    entries=sorted((g*u+f[u]-L*q[u],u+z[u]-M*q[u],u) for u in range(M))
    pi=[0]*M
    for rank,(_,_,u) in enumerate(entries): pi[u]=rank
    W=sum(abs(q[v]-q[u]-(pi[v]<pi[u])) for u in range(M) for v in range(u+1,M))
    dest=[M*q[u]+pi[u]-sum(q) for u in range(M)]
    assert sum(dest)==M*(M-1)//2
    return W,dest


def main():
    rng=Random(28102829); totals=Counter(); examples=[]
    for M in [1,2,3,4,8,16]:
        for g in [1,2,3,7,16,31]:
            profiles=[]
            for a in [1,g,2*g,8*g+1]:
                for sign in [-1,1]:
                    for phase in sorted(set([0,M//2,M-1])):
                        profiles.append([sign*a*((u+phase)%M) for u in range(M)])
            profiles.extend([[rng.randrange(-20*g*M,20*g*M+1) for _ in range(M)] for _ in range(10)])
            profiles.append([-g*u for u in range(M)])
            for f in profiles:
                predicted,ids,shift=formula(f,g)
                actual,actual_ids,W,_,_=md.pass_graph(f,[0]*M,g,1)
                assert actual==predicted and actual_ids==ids
                assert sum(predicted)==sum(f) and sum(ids)==0
                assert max(predicted)-min(predicted)<=g*(M-1)
                exactW,dest=exact_fee(f,[0]*M,g)
                assert exactW==W
                for u,k in enumerate(dest):
                    assert g*k+actual[k%M]==g*u+f[u]
                    assert k+actual_ids[k%M]==u
                totals['exact_quotient_fees']+=1
                totals.update(profiles=1,actual_moves=W,endpoint_value_checks=M,original_id_checks=M,
                              tied_residue_cases=len(set((g*u+f[u])%(g*M) for u in range(M)))<M)
            examples.append(dict(M=M,g=g,profiles=len(profiles)))
    for M in [2,4,8,16,32]:
        for g in [1,7,64,1024]:
            for K in range(9):
                f=[K*g*u for u in range(M)]
                actual,ids,_,_,_=md.pass_graph(f,[0]*M,g,1)
                assert max(actual)-min(actual)==g*(gcd(K+1,M)-1)
                totals['exact_resonances']+=1
                if K%2 or K==0: continue
                for epsilon in range(min(6,(g-1)//(M-1))+1):
                    f=[(K*g-epsilon)*u for u in range(M)]
                    actual,ids,_,_,_=md.pass_graph(f,[0]*M,g,1)
                    K0=K*(M-1)//2
                    inverse=pow(K+1,-1,M)
                    expected=[g*K0-epsilon*(inverse*((i+K0)%M)%M) for i in range(M)]
                    assert actual==expected
                    assert max(actual)-min(actual)==epsilon*(M-1)
                    totals['exact_detuned_outputs']+=1
    for M in [3,4,8,16]:
        for g in [1,3,7]:
            for trial in range(12):
                f=[rng.randrange(-100,101) for _ in range(M)]
                z=[0]*M
                for prior in [2,3]:
                    f,z,_,_,_=md.pass_graph(f,z,g,prior)
                actual,actual_ids,W,_,_=md.pass_graph(f,z,g,1)
                predicted,predicted_ids,_=formula(f,g,z)
                fee,dest=exact_fee(f,z,g)
                assert actual==predicted and actual_ids==predicted_ids and fee==W
                for u,k in enumerate(dest):
                    assert g*k+actual[k%M]==g*u+f[u]
                    assert k+actual_ids[k%M]==u+z[u]
                totals['carried_id_fee_histories']+=1
    result=dict(scope='QF exact scalar periodic actual fold including zero-flux alignment and original tie identities',totals=dict(totals),parameters=examples)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(totals))


if __name__=='__main__': main()
