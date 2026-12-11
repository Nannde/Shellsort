"""Explore and verify one all-arity block-reversal template."""


def value(x,i):
    K=len(x)
    return x[i%K]+K*(i//K)


def maps(r,q,i):
    K=r*r;t=(pow(q,-1,K)*i)%K;s=t%r;a=t//r
    alpha=r-1-2*s
    beta=r-1-2*((a-s)%r)
    return i+q*alpha,i+r*q*beta


def step(x,r,q):
    K=r*r
    u=tuple(value(x,maps(r,q,i)[0]) for i in range(K))
    v=tuple(value(u,maps(r,q,i)[1]) for i in range(K))
    return u,v


def stable(x,h):
    return all(value(x,i+h)>x[i] for i in range(len(x)))


if __name__=='__main__':
    for r in range(2,21):
        K=r*r;b=r+1;x=tuple(range(K))
        for j in range(12):
            q=b**j
            assert stable(x,q)
            u,v=step(x,r,q)
            assert stable(u,r*q) and stable(u,b*q) and stable(v,b*q)
            assert len({w%K for w in u})==K and len({w%K for w in v})==K
            assert sum(v)==sum(range(K))
            assert tuple(value(v,maps(r,q,i)[1]) for i in range(K))==u
            assert tuple(value(u,maps(r,q,i)[0]) for i in range(K))==x
            for i in range(K):
                _,B=maps(r,q,i)
                H=maps(r,q,B)[0]
                _,Bp=maps(r,q,i+b*q)
                Hp=maps(r,q,Bp)[0]
                assert Hp-H in (q*(r-1),q*(2*K+r-1))
            x=v
        print(r,'passed',flush=True)
