"""Same-original inverse histories for an A-sorted, pure-B column merger."""
from pathlib import Path
from math import gcd,isqrt
from random import Random
import json


def inverse_states(A,B,K):
    assert A>=2 and B>=2 and gcd(A,B)==1
    c=(B-1)*(A-1)//2
    states=[[0]*A]
    q=1
    for _ in range(K):
        old=states[-1]; inv=pow(B*q,-1,A)
        T=[i+q*(c-(B-1)*((inv*i)%A)) for i in range(A)]
        assert sorted(v%A for v in T)==list(range(A))
        assert sum(T)==A*(A-1)//2
        new=[T[i]+old[T[i]%A]-i for i in range(A)]
        assert sum(new)==0
        assert sorted((i+new[i])%A for i in range(A))==list(range(A))
        assert all(B*q+new[(i+B*q)%A]-new[i]>0 for i in range(A))
        states.append(new);q*=B
    return states


def periodic_pass(v,q):
    A=len(v);up=[0]*A;down=[0]*A
    for a in range(A):
        for r in range(1,A):
            b=(a+r*q)%A
            span=v[a]-v[b]-r*q
            count=max(0,-((-span)//(A*q)))
            up[a]+=count;down[b]+=count
    out=[None]*A
    for a in range(A):
        shift=up[a]-down[a]
        destination=(a+q*shift)%A
        assert out[destination] is None
        out[destination]=v[a]-q*shift
    return out,sum(up)


def periodic_check(A,B,K):
    states=inverse_states(A,B,K)
    ell=None
    for j in range(K-1,-1,-1):
        out,fee=periodic_pass(states[j+1],B**j)
        assert out==states[j]
        if ell is None:ell=fee
        assert fee==ell
    delta=states[1]
    foot=sum(abs(v) for v in delta)
    assert foot==(B-1)*(A*A//4)
    assert 2*ell>=foot
    D0=(A-1)*(B**K-1)//2
    assert all(abs(v)<=D0 for row in states for v in row)
    return states,ell,D0


def word(n,A,B):
    gaps=set();u=1
    while u<n:
        v=u
        while v<n:gaps.add(v);v*=B
        u*=A
    return sorted(gaps,reverse=True)


def insertion(x,g):
    W=C=0
    for i in range(g,len(x)):
        key=x[i];j=i
        while j>=g:
            C+=1
            if x[j-g]<key:break
            x[j]=x[j-g];j-=g;W+=1
        x[j]=key
    return W,C,max(0,len(x)-g)


def finite_check(A,B,K,extra):
    n=10*A*B**K+extra
    states,ell,D0=periodic_check(A,B,K)
    raw=[i+states[-1][i%A] for i in range(n)]
    values=sorted(raw); rank={v:i for i,v in enumerate(values)}
    assert len(rank)==n
    x=[rank[v] for v in raw]
    W=C=S=processed=checks=0;active=[]
    for g in word(n,A,B):
        w,c,s=insertion(x,g)
        if g%A==0 or g>=B**K:
            assert w==0
        else:
            j=K-1-processed
            assert g==B**j
            assert 2*A*w>=n*ell
            processed+=1
            margin=2*(A-1)*(B**K-B**j)
            for i in range(margin,n-margin):
                assert values[x[i]]==i+states[j][i%A]
                checks+=1
            active.append(dict(g=g,moves=w,central_margin=margin))
        assert all(x[i]<x[i+A] for i in range(n-A))
        W+=w;C+=c;S+=s
    assert processed==K and x==list(range(n))
    assert 2*A*W>=n*K*ell
    assert 4*A*W>=n*K*(B-1)*(A*A//4)
    return dict(n=n,A=A,B=B,K=K,P=B**K,period_fee=ell,D0=D0,
                passes=len(word(n,A,B)),moves=W,comparisons=C,scans=S,
                central_value_checks=checks,active=active)


def candidate_bases(n,retuned=False):
    """All-N integer parameters; the retuned candidate has no proved target upper."""
    h0=(n-1).bit_length()
    denominator=max(1,h0.bit_length()-1) if retuned else 1
    q=max(3,isqrt(h0//denominator))
    A=2;B=3
    while 2*A<=q:A*=2
    while 3*B<=q:B*=3
    return A,B


def production(exponent,retuned=False):
    n=1<<exponent;A,B=candidate_bases(n,retuned)
    K=0;P=1
    while 10*A*P*B<=n:K+=1;P*=B
    states,ell,D0=periodic_check(A,B,K)
    assert 10*A*P<=n
    return dict(n_power_of_two=exponent,retuned=retuned,A=A,B=B,K=K,
                period_fee=ell,proved_W_lower_numerator_per_N=K*ell,
                proved_W_lower_denominator_per_N=2*A,
                scope='exact period and size inequalities; no length-N input executed')


def arbitrary_word_check(A,B,K,rng,mode):
    P=B**K;n=10*A*P+1
    gaps=word(n,A,B)
    if mode>=2:gaps=[g for g in gaps if g==1 or rng.randrange(3)==0]
    if mode==0:gaps.sort()
    else:rng.shuffle(gaps)
    gaps += [rng.choice(gaps) for _ in range(3)]
    record=P;records=[]
    for g in gaps:
        if g%A==0:continue
        z=g
        while z>1 and z%B==0:z//=B
        assert z==1
        if g<record:records.append(g);record=g
    assert record==1
    qs=list(reversed(records))+[P]
    states=[[0]*A];fees=[];jumps=[]
    for q,Q in zip(qs,qs[1:]):
        assert Q%q==0
        D=Q//q;c=(D-1)*(A-1)//2;inv=pow(Q,-1,A)
        T=[i+q*(c-(D-1)*((inv*i)%A)) for i in range(A)]
        old=states[-1]
        new=[T[i]+old[T[i]%A]-i for i in range(A)]
        assert sum(new)==0
        assert all(Q+new[(i+Q)%A]-new[i]>0 for i in range(A))
        output,fee=periodic_pass(new,q)
        assert output==old
        _,expected,_=periodic_check(A,D,1)
        assert fee==expected
        states.append(new);fees.append(fee);jumps.append(D)
    assert sum(D-1 for D in jumps)>=K*(B-1)
    raw=[i+states[-1][i%A] for i in range(n)]
    values=sorted(raw);rank={v:i for i,v in enumerate(values)}
    assert len(rank)==n
    x=[rank[v] for v in raw]
    W=C=S=done=checks=0;record=P
    for g in gaps:
        w,c,s=insertion(x,g)
        active=(g%A!=0 and g<record)
        if active:
            j=len(fees)-1-done
            assert g==qs[j]
            assert A*w>=(n-5*A*P)*fees[j]
            done+=1;record=g
            margin=2*(A-1)*(P-g)
            for i in range(margin,n-margin):
                assert values[x[i]]==i+states[j][i%A]
                checks+=1
        else:assert w==0
        assert all(x[i]<x[i+A] for i in range(n-A))
        W+=w;C+=c;S+=s
    assert x==list(range(n)) and done==len(fees)
    assert 2*A*W>=n*sum(fees)
    assert 4*A*W>=n*K*(B-1)*(A*A//4)
    return dict(n=n,A=A,B=B,K=K,mode=mode,passes=len(gaps),records=len(fees),
                jumps=jumps,period_fee_sum=sum(fees),moves=W,
                comparisons=C,scans=S,central_value_checks=checks)


def main():
    periodic=[]
    for A in [2,3,4,5,6,8,10,16]:
        for B in [2,3,4,5,7,9,11,27]:
            if gcd(A,B)!=1:continue
            for K in [1,2,3,5]:
                _,ell,D0=periodic_check(A,B,K)
                periodic.append(dict(A=A,B=B,K=K,ell=ell,D0=str(D0)))
    finite=[finite_check(A,B,K,extra)
            for A,B,K in [(2,3,3),(4,3,3),(4,9,2),(8,9,2),(8,27,1),(16,9,1),(3,4,2),(5,2,4)]
            for extra in [0,1]]
    symbolic=[production(e,r) for e in [32,64,128,256,512,1024] for r in [False,True]]
    rng=Random(281142)
    arbitrary=[arbitrary_word_check(A,B,K,rng,mode)
               for A,B,K in [(2,3,3),(4,3,3),(8,3,3),(3,4,2),(5,2,4),(4,9,2)]
               for mode in range(5)]
    result=dict(status='passed',periodic_histories=len(periodic),
                periodic_passes=sum(r['K'] for r in periodic),
                ordinary_complete_histories=len(finite),
                ordinary_passes=sum(r['passes'] for r in finite),
                central_value_checks=sum(r['central_value_checks'] for r in finite),
                arbitrary_word_histories=len(arbitrary),
                arbitrary_word_passes=sum(r['passes'] for r in arbitrary),
                arbitrary_central_value_checks=sum(r['central_value_checks'] for r in arbitrary),
                symbolic_cases=len(symbolic),periodic_results=periodic,
                finite_results=finite,symbolic_results=symbolic,arbitrary_results=arbitrary)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not k.endswith('_results')}))


if __name__=='__main__':main()
