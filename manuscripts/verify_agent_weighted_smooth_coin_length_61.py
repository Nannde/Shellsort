"""Independent weighted smooth-coin length and short-multiset audit."""
from math import exp,log,log1p


def smooth(B):
    result=set();a=1
    while a<B:
        b=a
        while b<B:result.add(b);b*=3
        a*=2
    return sorted(result)


def exponents(h):
    A=D=0
    while h%2==0:A+=1;h//=2
    while h%3==0:D+=1;h//=3
    assert h==1
    return A,D


def birth_dp(B):
    reachable=[False]*B;reachable[0]=True;H=[0]*B
    for q in reversed(smooth(B)):
        for n in range(q,B):
            if not reachable[n] and reachable[n-q]:
                reachable[n]=True;H[n]=q
    assert all(reachable)
    return H


def coin_minima(V,coins):
    dp=[V+1]*(V+1);dp[0]=0
    for n in range(1,V+1):
        for q in coins:
            if q>n:break
            dp[n]=min(dp[n],1+dp[n-q])
    return dp


def multisets(V,coins,L):
    dp=[[0]*(V+1) for _ in range(L+1)];dp[0][0]=1
    for q in coins:
        for value in range(q,V+1):
            for k in range(1,L+1):
                dp[k][value]+=dp[k-1][value-q]
    return [sum(row) for row in dp]


def main():
    log2=log(2)
    lam=log2/40;r=exp(-lam)
    Kbar=r*(3-2*r)/(1-r)**2
    tilt=min(.5,log2/(16*Kbar))
    epsilon=log2/(8*log(1/tilt))
    bands=endpoints=greedy_steps=shells=mass_checks=gf_checks=0
    for h in smooth(513):
        if h==1:continue
        A,D=exponents(h);S=A+D;B=h*(1+4*S)+1
        H=birth_dp(B)
        P=[n for n in range(1,B) if H[n]==h]
        assert len(P)==h and min(P)==h
        M=max(P)
        assert M<=h*(1+4*S)
        T={n-h for n in P}
        assert T=={M-n for n in P}
        V=max(T);coins=[q for q in smooth(V+1) if q>h]
        minima=coin_minima(V,coins)
        length_sum=short=0
        for value in T:
            rem=value;cut=h;length=0;total=0
            while rem:
                q=H[rem]
                assert q>cut and q>h and q<=rem
                rem-=q;total+=q;length+=1;cut=q
                greedy_steps+=1
            assert total==value
            assert minima[value]<=length
            assert minima[value]<=V
            length_sum+=length
            if minima[value]<=epsilon*S:short+=1
        assert short<=exp(3*log2*S/8)
        assert length_sum>=epsilon*S*(h-exp(3*log2*S/8))-1e-8
        assert length_sum<=4*h*S
        for lam_test in (.01,.05,.2,1.0):
            extended=[q for q in smooth(h*2**13) if q>h]
            by_shell=[0]*13
            for q in extended:
                j=0
                while q>=h*2**(j+1):j+=1
                by_shell[j]+=1
            for j,count in enumerate(by_shell):
                assert count<=(j+3)*S
                shells+=1
            z=sum(exp(-lam_test*q/h) for q in extended)
            rr=exp(-lam_test)
            bound=rr*(3-2*rr)/(1-rr)**2*S
            assert z<=bound+1e-7
            mass_checks+=1
        bands+=1;endpoints+=h
    exact_multiset_cases=0
    for h in (2,3,4,6,8,9,12,16,18,24):
        A,D=exponents(h);S=A+D;V=5*h*S
        coins=[q for q in smooth(V+1) if q>h]
        exact=multisets(V,coins,4)
        cumulative=0
        for L,count in enumerate(exact):
            cumulative+=count
            for lam_test in (.02,.1,.5):
                z=sum(exp(-lam_test*q/h) for q in coins)
                for t in (.03,.2,.8):
                    logf=sum(-log1p(-t*exp(-lam_test*q/h)) for q in coins)
                    assert logf<=t/(1-t)*z+1e-8
                    bound=lam_test*V/h-L*log(t)+logf
                    assert log(cumulative)<=bound+1e-7
                    gf_checks+=1
            exact_multiset_cases+=1
    print(f'passed {bands} independently reconstructed complete birth bands, '
          f'{endpoints} endpoints, {greedy_steps} canonical coin steps, '
          f'{shells} shell density checks, {mass_checks} weighted mass checks, '
          f'{exact_multiset_cases} exact short-multiset cases and '
          f'{gf_checks} generating-function inequalities')
    print(f'explicit conservative epsilon={epsilon:.8g}, '
          f'uniform length-density constant={epsilon*(1-2**(-5/8)):.8g}')


if __name__=='__main__':main()
