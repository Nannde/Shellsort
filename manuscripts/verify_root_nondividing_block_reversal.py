"""Exact alternating amplitudes and finite insertion histories."""
from pathlib import Path
import hashlib,json,random


def val(r,a,i):return i+a*(r-1-2*(i%r))//2


def amplitudes(qs):
    a=[0]
    for q in qs[:-1]:a.append(2*q-a[-1])
    return a


def insertion(x,q):
    y=list(x);w=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q and y[j-q]>v:y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w


def main():
    checks=dict(algebra_levels=0,position_identities=0,finite_histories=0,
                active_passes=0,inert_passes=0,core_equalities=0,actual_moves=0)
    rng=random.Random(20261011300)
    for r in range(2,41):
        qs=[1]
        for j in range(25):
            low=2*qs[-1]+1
            low+=((1-low)%r)
            high=(r+1)*qs[-1]
            high-=(high-1)%r
            assert low<=high
            qs.append(rng.randrange((high-low)//r+1)*r+low)
        amps=amplitudes(qs)
        for j,q in enumerate(qs[:-1]):
            assert amps[j]%2==0 and 0<=amps[j]<q
            assert 0<amps[j+1]<qs[j+1]
            assert len({val(r,amps[j+1],i)%r for i in range(r)})==r
            for i in range(-r,2*r):
                T=i+q*(r-1-2*(i%r))
                assert val(r,amps[j+1],i)==val(r,amps[j],T)
                assert T+q*(r-1-2*(T%r))==i
                assert val(r,amps[j+1],i+qs[j+1])>val(r,amps[j+1],i)
                checks['position_identities']+=1
            checks['algebra_levels']+=1
    rows=[]
    for r in range(2,8):
        for L in (1,2,3):
            for mode in ('repunit','variable'):
                qs=[1]
                for j in range(L):
                    if mode=='repunit':Q=r*qs[-1]+1
                    else:
                        Q=2*qs[-1]+1;Q+=(1-Q)%r
                        assert Q<=(r+1)*qs[-1]
                    qs.append(Q)
                P=qs[-1];n=21*r*r*P+7;amps=amplitudes(qs)
                x=[val(r,amps[-1],i) for i in range(n)]
                for h in (P+r,P+2*r,r,3*r):
                    y,w=insertion(x,h);assert y==x and w==0
                    checks['inert_passes']+=1
                D=0;W=prefix=0;F=r*(r-1)
                for j in reversed(range(L)):
                    q=qs[j]
                    assert all(x[i]==val(r,amps[j+1],i) for i in range(D,n-D))
                    y,w=insertion(x,q)
                    assert 2*w>=(r-1)*(n-2*D-2*(r-1)*q)
                    assert 4*w>=n*(r-1)
                    D+=2*(F-1)*q
                    for i in range(D,n-D):
                        assert y[i]==val(r,amps[j],i)
                        checks['core_equalities']+=1
                    for h in (2*r,q+r,q):
                        z,u=insertion(y,h);assert z==y and u==0
                        checks['inert_passes']+=1
                    x=y;W+=w
                    if j>0:prefix+=w
                    checks['active_passes']+=1
                assert x==sorted(x)
                assert 4*W>=L*n*(r-1)
                assert 4*prefix>=(L-1)*n*(r-1)
                checks['finite_histories']+=1;checks['actual_moves']+=W
                rows.append(dict(r=r,L=L,mode=mode,n=n,gaps=qs,moves=W,prefix=prefix))
    root=Path(__file__).resolve().parent
    names=['scratch-root-nondividing-block-reversal.md','verify_root_nondividing_block_reversal.py']
    result=dict(all_checks_passed=True,checks=checks,finite_rows=rows,
                all_parameter_proof='explicit amplitude recurrence and finite inversion locality',
                unrestricted_optimality_claimed=False,lean_verified=False,
                hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-nondividing-block-reversal-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='finite_rows'}))


if __name__=='__main__':main()
