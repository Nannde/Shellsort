"""Fresh discovery check: sparse dense-context staircases versus held entropy."""
from math import log


def build(s):
    q = s*s
    w = s-1
    packets = [(2+(w-i-1)*s, 1+(w-i)*s) for i in range(w)]
    packets.append((0, 1))
    used = {v for pair in packets for v in pair}
    rest = [v for v in range(2*q) if v not in used]
    packets += list(zip(rest[::2], rest[1::2]))
    assert len(packets) == q
    a = [x for x,y in packets]+[y for x,y in packets]
    assert sorted(a) == list(range(2*q))
    assert all(a[i] < a[q+i] for i in range(q))
    return q,w,a


def entropy_drop_two_rows(a,b,q):
    n = len(a)
    h1 = [0.0]*(n+1)
    h2 = [0.0]*(n+1)
    f = [0.0]*(n+1)
    for j in range(1,n+1):
        h1[j] = h1[j-1]+1/j
        h2[j] = h2[j-1]+1/(j*j)
        f[j] = (j+1)*h2[j]-h1[j]
    def pair_weight(x,y):
        assert x<y
        return f[n]-f[n-x-1]-f[y]+f[y-x-1]
    difference = 0.0
    changed = 0
    for r in range(q):
        old = (a[r],a[q+r])
        new = (b[r],b[q+r])
        if old != new:
            changed += 1
            difference += pair_weight(*old)-pair_weight(*new)
    return 2*log(2)*difference,changed


for s in (4,8,16,32,64,128,256):
    q,w,a = build(s)
    b = a[:]
    swaps = []
    g=q+1
    for i in range(g,len(b)):
        j=i
        while j>=g and b[j]<b[j-g]:
            assert b[j-g]-b[j] == 1
            swaps.append((b[j],b[j-g]))
            b[j],b[j-g]=b[j-g],b[j]
            j-=g
    assert len(swaps)==w
    assert all(b[i]<b[q+i] for i in range(q))
    drop,changed=entropy_drop_two_rows(a,b,q)
    assert -1e-7<=drop<=8*(1+w/(s-1))
    print(dict(s=s,q=q,n=2*q,g=g,W=w,drop=drop,
               changed_packets=changed,
               W_over_startup_plus_drop=w/(2+drop),
               quadratic_fee=w*w/(2*q)),flush=True)


# Many disjoint adjacent successes with overlapping wide packet contexts.
# This also rejects the tempting quadratic W^2/N entropy admission.
for m in (4,16,64,256,1024,4096):
    q=2*m
    lower=[]
    upper=[]
    for j in range(m):
        lower.extend((m+2*j+1,j))
        upper.extend((3*m+j,m+2*j))
    a=lower+upper
    assert sorted(a)==list(range(4*m))
    assert all(a[r]<a[q+r] for r in range(q))
    b=a[:]
    moves=0
    for i in range(q+1,len(b)):
        if b[i]<b[i-q-1]:
            assert b[i-q-1]-b[i]==1
            b[i],b[i-q-1]=b[i-q-1],b[i]
            moves+=1
    assert moves==m
    assert max(abs(v-p) for p,v in enumerate(a))==m+1
    drop,changed=entropy_drop_two_rows(a,b,q)
    assert 0<=drop<=4*log(2)+1e-7
    print(dict(dense_m=m,q=q,n=4*m,g=q+1,W=m,drop=drop,
               hardR=m+1,changed_packets=changed,
               quadratic_fee=m/4),flush=True)
