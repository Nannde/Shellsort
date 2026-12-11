"""New exact plane-tree interpretation probes, no registration or fee claim."""
from itertools import product
from math import prod,log
from fractions import Fraction


def compositions(n,m):
    if m==1:
        yield (n,);return
    for x in range(n+1):
        for tail in compositions(n-x,m-1):yield (x,)+tail


def counts(z):
    a=[0]
    for x in z[:-1]:a.append(a[-1]+x-1)
    v=min(a)
    return tuple(x-v for x in a)


def chips(a):
    return tuple(1+a[r+1]-a[r] for r in range(len(a)-1))+(a[0]-a[-1],)


def held(a,g):
    m=len(a);t,s=divmod(g,m)
    return all(a[r]<=a[(r-s)%m]+t+(r<s) for r in range(m))


def pass_marked(a,r,g):
    m=len(a);raw=tuple(x+(j==r) for j,x in enumerate(a))
    assert all(held(v,h) for v in (a,raw) for h in (m,m-1,2*g,3*g))
    t,s=divmod(g,m)
    e=tuple(a[j]-a[(j-s)%m]-t-(j<s) for j in range(m))
    u=tuple(max(0,x) for x in e)
    b=tuple(a[j]-u[j]+u[(j+s)%m] for j in range(m))
    left=e[r]>=0;right=e[(r+s)%m]>0
    assert not(left and right)
    rr=(r-s*left+s*right)%m
    assert chips(b)[rr]>0
    return b,rr,('L' if left else 'R' if right else 'S')


def first_child_sizes(z):
    m=len(z);a=counts(z);root=a.index(min(a))
    order=[(root+j)%m for j in range(m)]
    depth=[];parent=[None]*m;size=[1]*m
    for r in order:
        while depth and depth[-1][1]==0:depth.pop()
        if depth:
            parent[r]=depth[-1][0];depth[-1][1]-=1
        depth.append([r,z[r]])
    for r in reversed(order):
        if parent[r] is not None:size[parent[r]]+=size[r]
    assert size[root]==m
    return tuple(size[(r+1)%m] if z[r] else 0 for r in range(m))


def hook_product(a):
    z=chips(a);m=len(z);root=a.index(min(a));order=[(root+j)%m for j in range(m)]
    stack=[];parent=[None]*m;size=[1]*m
    for r in order:
        while stack and stack[-1][1]==0:stack.pop()
        if stack:parent[r]=stack[-1][0];stack[-1][1]-=1
        stack.append([r,z[r]])
    for r in reversed(order):
        if parent[r] is not None:size[parent[r]]+=size[r]
    assert size[root]==m
    return prod(size)


def parents(a):
    z=chips(a);m=len(z);root=a.index(min(a));stack=[];parent=[None]*m
    for j in range(m):
        r=(root+j)%m
        while stack and stack[-1][1]==0:stack.pop()
        if stack:parent[r]=stack[-1][0];stack[-1][1]-=1
        stack.append([r,z[r]])
    return parent


def ancestor_probe(top=8):
    for m in range(4,top+1):
        counts_by_kind={};bad=None
        for z in compositions(m-1,m):
            a=counts(z);pa=parents(a)
            for g in range(m,(m-1)*(m-2)):
                if not(held(a,2*g) and held(a,3*g)):continue
                for r,x in enumerate(z):
                    if not x:continue
                    raw=tuple(v+(j==r) for j,v in enumerate(a))
                    if not(held(raw,2*g) and held(raw,3*g)):continue
                    b,k,action=pass_marked(a,r,g)
                    if action!='L':continue
                    anc=[];u=r
                    while u is not None:anc.append(u);u=pa[u]
                    good=k in anc
                    pb=parents(b);u=r;after_anc=[]
                    while u is not None:after_anc.append(u);u=pb[u]
                    after_good=k in after_anc
                    key=('both' if good and after_good else 'before_only' if good else 'after_only' if after_good else 'neither')
                    counts_by_kind[key]=counts_by_kind.get(key,0)+1
                    if not good and not after_good and bad is None:bad=(z,g,r,k,tuple(pa),chips(b))
        print(dict(ancestor_m=m,counts=counts_by_kind,first_cross=bad),flush=True)


def hook_edge_sum_probe(top=10):
    for m in range(3,top+1):
        best=(-1,None);maximum_range=(-1,None)
        for z in compositions(m-1,m):
            a=counts(z);H=hook_product(a);total=Fraction(0);lo=Fraction(10**20);hi=Fraction(0)
            for r,x in enumerate(z):
                if not x:continue
                b=tuple(v+(j==r) for j,v in enumerate(a))
                ratio=Fraction(H,hook_product(b));total+=ratio;lo=min(lo,ratio);hi=max(hi,ratio)
            if total>best[0]:best=(total,z)
            if hi/lo>maximum_range[0]:maximum_range=(hi/lo,z)
        print(dict(hook_edge_sum_m=m,max_sum_inverse_hook_ratios=str(best[0]),witness=best[1],max_ratio_range=str(maximum_range[0])),flush=True)


def hook_drift(top=7):
    for m in range(4,top+1):
        stats={a+s:0 for a in 'LRS' for s in ('down','equal','up')};example={}
        for z in compositions(m-1,m):
            a=counts(z);base=hook_product(a)
            for g in range(m,(m-1)*(m-2)):
                if not(held(a,2*g) and held(a,3*g)):continue
                for r,x in enumerate(z):
                    if not x:continue
                    raw=tuple(v+(j==r) for j,v in enumerate(a))
                    if not(held(raw,2*g) and held(raw,3*g)):continue
                    b,k,action=pass_marked(a,r,g)
                    rawb=tuple(v+(j==k) for j,v in enumerate(b))
                    before=Fraction(hook_product(raw),base)
                    after=Fraction(hook_product(rawb),hook_product(b))
                    sign='down' if after<before else 'up' if after>before else 'equal'
                    key=action+sign;stats[key]+=1
                    if key not in example:example[key]=(z,g,r,k,str(before),str(after))
        print(dict(hook_drift_m=m,counts=stats,examples=example),flush=True)


def run(top=8,reverse=False):
    tests=0;bad=[]
    for m in range(3,top+1):
        first_bad=None
        for z in compositions(m-1,m):
            a=counts(z);sizes=first_child_sizes(z)
            for g in range(m,(m-1)*(m-2)):
                if not(held(a,2*g) and held(a,3*g)):continue
                for r,x in enumerate(z):
                    if not x:continue
                    raw=tuple(v+(j==r) for j,v in enumerate(a))
                    if not(held(raw,2*g) and held(raw,3*g)):continue
                    b,k,action=pass_marked(a,r,g)
                    new=first_child_sizes(chips(b))[k];old=sizes[r]
                    tests+=1
                    violates=(action=='L' and new<old or action=='R' and new>old)
                    if reverse:violates=(action=='L' and new>old or action=='R' and new<old)
                    if violates:
                        first_bad=dict(m=m,z=z,a=a,g=g,r=r,k=k,action=action,
                                       old_child_size=old,new_child_size=new,output_chips=chips(b))
                        break
                if first_bad:break
            if first_bad:break
        print(dict(m=m,reverse=reverse,tests=tests,first_monotonicity_failure=first_bad),flush=True)
        if first_bad:bad.append(first_bad)
    return bad


if __name__=='__main__':
    import sys
    if '--hook-sum' in sys.argv:hook_edge_sum_probe(int(sys.argv[1]) if len(sys.argv)>1 else 8)
    elif '--ancestor' in sys.argv:ancestor_probe(int(sys.argv[1]) if len(sys.argv)>1 else 8)
    elif '--hook' in sys.argv:hook_drift(int(sys.argv[1]) if len(sys.argv)>1 else 7)
    else:run(int(sys.argv[1]) if len(sys.argv)>1 else 8,'--reverse' in sys.argv)
