"""Literal, growing Hall-own-service calibration; not a drift counterexample.

Only fresh live functions are imported. No archived verifier is run.
"""
import math
from scratch_joint_acquisition_oct19b_hall_fee_probe import capacities, fee
from scratch_root_oct19_variational_threshold_probe import color


def family(t, m):
    left = ([2*m+2*t] + [2*k for k in range(m)]
            + [2*m+2*t+2+k for k in range(t)]
            + [2*m+k for k in range(t)])
    right = ([10*m+10*t] + [2*k+1 for k in range(m)]
             + [10*m+10*t+1+k for k in range(t)]
             + [2*m+t+k for k in range(t)])
    ranks = {a:k for k,a in enumerate(sorted(left+right))}
    return [ranks[a] for a in left], [ranks[a] for a in right]


def source_own(left, right):
    q=len(left);nu=capacities(left,right);total=0.;edges=0
    for i,a in enumerate(left):
        d=sum(b<a for b in right[i:])
        own=math.log1p(d/nu[a]) if d else 0.
        for j in range(i,q):
            b=right[j]
            if a>b:
                low=sum(c<b for c in right[i:])
                other=math.log1p(low/nu[b]) if low else 0.
                total+=own-other;edges+=1
    return total,edges


def exact(t,m):
    he=math.log((m+2*t+1)/(t+1))
    oe=(m+t)*he-math.lgamma(m+1)
    oe-=sum(math.log((m+2*b+1)/(b+1)) for b in range(t))
    ol=oe+t*t*math.log(2)
    sr=sum(math.log1p((t+1)/(b+2)) for b in range(t))
    other=m*math.log(2)+(t+1)*sr-t*t*math.log(2)
    return ol,other


if __name__=='__main__':
    for t,m in [(2,20),(4,100),(8,500)]:
        left,right=family(t,m);q=len(left);n=2*q
        own,w=source_own(left,right)
        mirror,_=source_own([n-1-a for a in reversed(right)],
                            [n-1-a for a in reversed(left)])
        x,y=exact(t,m)
        assert abs(own-x)<1e-8 and abs(mirror-y)<1e-8
        assert w==m+t+t*t
        row=dict(t=t,m=m,q=q,source_own=own,sink_own=mirror,
                 both_own=own+mirror,w=w)
        if q<=32:
            before=fee(left,right);drop=0.
            for offset in range(1,q):
                a,b,_=color(left,right,offset)
                drop+=before-fee(a,b)
            row.update(fee=before,whole_color_drop=drop)
        print(row)
