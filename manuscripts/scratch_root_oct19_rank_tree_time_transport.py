"""Independent exact stage/rank-cut checks; no frozen imports or writes."""
from random import Random


def cuts(n,k):
    return range(k,n,2*k)


def area(x,t):
    return sum(i for i,a in enumerate(x) if a<t)-t*(t-1)//2


def energy(x,k):
    return sum(area(x,t) for t in cuts(len(x),k))


def run(source):
    n=len(source)
    x=list(source)
    q=1<<((n-1).bit_length()-1)
    levels=[1<<j for j in range((n-1).bit_length())]
    late={k:0 for k in levels}
    successes=0
    while q:
        # Dense finite toy residues exercise the identity, not sparse selection.
        gaps=[q]+([q+a for a in range(1,q)] if q>=4 else [])
        before={k:energy(x,k) for k in levels}
        assert all(area(x,t)<=128*q*q for t in range(1,n))
        drop={k:0 for k in levels}
        crossing={k:0 for k in levels}
        for g in gaps:
            if g>=n:
                continue
            for i in range(g,n):
                j=i
                while j>=g and x[j-g]>x[j]:
                    a,b=x[j-g],x[j]
                    assert a>b
                    k0=1<<((a^b).bit_length()-1)
                    if q<=k0:
                        late[k0]+=1
                    for k in levels:
                        count=sum(b<t<=a for t in cuts(n,k))
                        drop[k]+=g*count
                        crossing[k]+=(count>0)
                    x[j-g],x[j]=x[j],x[j-g]
                    successes+=1
                    j-=g
        for k in levels:
            assert before[k]-energy(x,k)==drop[k]
            assert crossing[k]*q<=before[k]
        if q>=4:
            assert all(area(x,t)<=32*q*q for t in range(1,n))
        q//=2
    assert x==sorted(x)
    assert all(v<=256*n for v in late.values())
    return successes,sum(late.values())


if __name__=='__main__':
    rng=Random(1910192314)
    histories=total=late=0
    for n in range(2,70):
        for repeat in range(5):
            x=list(range(n))
            if repeat==0:
                x.reverse()
            elif repeat==1:
                x=x[n//2:]+x[:n//2]
            else:
                rng.shuffle(x)
            w,l=run(x)
            histories+=1
            total+=w
            late+=l
    print({'histories':histories,'actual_successes':total,
           'late_successes':late,
           'status':'exact cut-area drops and stage crossing charges PASS',
           'scope':'finite dense toy words, not sparse-family existence check'})
