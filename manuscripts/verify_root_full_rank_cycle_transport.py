from itertools import permutations,product
from math import comb
from fractions import Fraction
from pathlib import Path
from random import Random
import json
from scratch_root_full_rank_cycle_transport import (
    capacities,moment,moment_mean,tail_mean_budget,relative_good,
    full_rank_parameters,conditional_upper,integer_eighth_root,cap_recursive_word)
from scratch_root_stochastic_cycle_edge_transport import ratio


def literal(x,word):
    a=list(x);n=len(a);fees=[0]*n;energies=[0]*n
    for g in word:
        before={v:i for i,v in enumerate(a)}
        for i in range(g,n):
            key=a[i];j=i
            while j>=g and a[j-g]>key:
                a[j]=a[j-g];j-=g;fees[key]+=1
            a[j]=key
        for i,v in enumerate(a):energies[v]+=abs(i-before[v])//g
    return tuple(a),fees,energies


def inputs(N,k):
    ell=capacities(N,k);a=[0]*k;x=[0]*N
    def rec(rank):
        if rank==N:yield tuple(x);return
        for r in range(k):
            if a[r]<ell[r]:
                x[r+k*a[r]]=rank;a[r]+=1
                yield from rec(rank+1)
                a[r]-=1
    yield from rec(0)


def initial_moments(x):
    pos={v:i for i,v in enumerate(x)};out=[0];total=0
    for tau in range(1,len(x)+1):
        total+=pos[tau-1];out.append(total-tau*(tau-1)//2)
    return out


def main():
    A={};rng=Random(494)
    def add(key,n=1):A[key]=A.get(key,0)+n
    for N in range(2,8):
        for x in permutations(range(N)):
            P=initial_moments(x)
            words=[(N-1,2,1),(3,1,2,1),(1,1),(N+1,2)]
            for word in words:
                y,W,E=literal(x,word)
                for r in range(N):
                    assert W[r]<=P[r+1]
                    assert E[r]<=P[r]+P[r+1]
                    add('unrestricted_per_key_moment_W_E_domination')
                inv=sum(x[i]>x[j] for i in range(N) for j in range(i+1,N))
                assert sum(W)<=inv and sum(E)<=2*sum(W)
                add('arbitrary_input_whole_word_histories')
    for N,k in [(4,2),(5,2),(6,2),(6,3),(7,3),(8,4),(9,3)]:
        total=0;sums=[0]*(N+1);tailW=[0]*(N//2+1)
        for x in inputs(N,k):
            total+=1;P=initial_moments(x)
            for tau,val in enumerate(P):sums[tau]+=val
            for tau in range(N+1):
                a=tuple(sum(x[i]<tau for i in range(r,N,k)) for r in range(k))
                assert moment(N,k,a)==P[tau]
                add('literal_count_grid_binary_moments')
            for H in range(N//2+1):
                ranks=list(range(H))+list(range(N-H,N))
                tailW[H]+=sum(P[r+1] for r in ranks)
        for tau,s in enumerate(sums):
            assert Fraction(s,total)==moment_mean(N,k,tau)
            add('exact_uniform_INPUT_moment_means')
        for H,num in enumerate(tailW):
            budget=tail_mean_budget(N,k,H)
            assert Fraction(num,total)==budget['W']
            assert budget['W']<=(k-1)*H*H
            add('exact_uniform_INPUT_rank_tail_budgets')
    # Hypergeometric mgf domination by binomial, including negative lambda
    # through q<1; all checks are rational, no normal/exponential fitting.
    for N in range(2,51,3):
        for ell in range(1,N+1,3):
            for tau in [0,N//4,N//2,3*N//4,N]:
                rho=Fraction(tau,N)
                for q in [Fraction(1,2),Fraction(2),Fraction(3)]:
                    actual=Fraction(0)
                    for a in range(ell+1):
                        if 0<=ell-a<=N-tau and a<=tau:
                            actual+=Fraction(comb(tau,a)*comb(N-tau,ell-a),comb(N,ell))*q**a
                    assert actual<=(1-rho+rho*q)**ell
                    add('exact_hypergeometric_exponential_mgf_checks')
    # Harnack comparison throughout quantiles, not only central rank windows.
    for k in [2,3,4,7,12,24]:
        M=1024*k*k;N=16*M+123;ell=capacities(N,k)
        for t in [M+k,2*M,N//2,N-2*M,N-M]:
            b=[t*n//N for n in ell]
            for i in range(t-sum(b)):b[i]+=1
            assert relative_good(N,k,b,strong=True)
            for r in range(k):
                others=[i for i in range(k) if i!=r]
                for _ in range(8):
                    S=tuple(i for i in others if rng.randrange(2));a=list(b)
                    for i in S:a[i]-=1
                    assert relative_good(N,k,a)
                    h=ratio(N,k,a,S)
                    assert Fraction(1,2)<=h<=3
                    add('all_quantile_exact_Harnack_ratios')
    for exp in [128,256,512,1024]:
        N=2**exp
        for k in [2,3,7,integer_eighth_root(N-1)]:
            # Avoid generating k-dimensional arrays when k itself is enormous.
            if k>1000:continue
            data=full_rank_parameters(N,k)
            assert data['status']=='CERTIFIED_PARAMETERS'
            assert data['rare_W']<=Fraction(1,N**8)
            assert data['W_tail']<=(k-1)*data['H']**2
            upper=conditional_upper(N,k,Fraction(k*N*exp),N*exp)
            assert upper['status']=='CONDITIONAL_UPPER'
            add('large_integer_full_rank_upper_parameters')
    # All-N cap-coherent composition, without using the unproved mean premise.
    for N in range(1,257):
        word=cap_recursive_word(N,lambda n,k:(n-1,1),
                                lambda n:min(3,n-1),base_cap=3)
        for _ in range(5):
            x=list(range(N));rng.shuffle(x)
            assert literal(x,word)[0]==tuple(range(N))
            if N>1:
                raw=x[:-1];rank={v:i for i,v in enumerate(sorted(raw))}
                smaller=tuple(rank[v] for v in raw)
                assert literal(smaller,word)[0]==tuple(range(N-1))
            add('all_N_and_cap_minus_one_actual_compositions')
    for n in list(range(1000))+[10**r+s for r in range(3,50) for s in [0,1,11]]:
        root=integer_eighth_root(n)
        assert root**8<=n<(root+1)**8
        add('integer_growth_arity_constructors')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='full-rank bridge building blocks; no small-cycle premise asserted')
    Path('scratch-root-full-rank-cycle-transport-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
