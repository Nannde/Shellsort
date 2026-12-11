"""Fresh actual-orbit audit; no old resonance constructor/checker imported."""
from math import gcd
from pathlib import Path
import json


def inv(a):
    tree=[0]*(len(a)+1);out=0
    for seen,v in enumerate(a):
        j=v+1;s=0
        while j:s+=tree[j];j-=j&-j
        out+=seen-s;j=v+1
        while j<len(tree):tree[j]+=1;j+=j&-j
    return out


def execute(a,g):
    a=list(a);w=c=b=0
    for i in range(g,len(a)):
        key=a[i];j=i;b+=1
        while j>=g:
            c+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;w+=1
        a[j]=key
    return a,(w,c,b)


def check(n,d,A,prefix,suffix):
    assert 2*d*A<=n and min(suffix)<d and suffix[0]<d
    assert all(d<=g<n for g in prefix)
    active=sorted({g for g in prefix if 1<=(g-1)//d<A//2})
    bins=[(A+(g-1)//d-1)//((g-1)//d) for g in active]
    L=1
    for b in bins:L*=b
    assert 16*L<=d
    seen={};t=None
    for u in range(L+1):
        key=tuple(b*((u*g)%d)//d for g,b in zip(active,bins))
        if key in seen:t=u-seen[key];break
        seen[key]=u
    assert t is not None and 1<=t<=L and d//gcd(t,d)>=16
    for g,b in zip(active,bins):assert b*min(t*g%d,d-t*g%d)<d
    heights=[A*min(t*r%d,d-t*r%d)//d for r in range(d)]
    total=sum(heights)
    raw=[i+d*heights[i%d]-total for i in range(n)]
    ranks={v:i for i,v in enumerate(sorted(raw))}
    assert len(ranks)==n
    x=[ranks[v] for v in raw];initial=inv(x)
    assert 8192*initial>=n*d*A
    G=max(suffix);a=x[:];oldinv=initial;costs=[0,0,0];pre=[0,0,0]
    for index,g in enumerate(prefix+suffix):
        before=a;a,cost=execute(a,g);newinv=inv(a)
        w,c,b=cost
        assert w<=oldinv-newinv<=(2*g-1)*w
        assert max(w,b)<=c<=w+b
        if index<len(prefix):
            assert a==x and w==0 and c==b
            pre=[u+v for u,v in zip(pre,cost)]
        costs=[u+v for u,v in zip(costs,cost)];oldinv=newinv
    assert a==list(range(n))
    assert (2*G-1)*costs[0]>=initial
    assert 8192*(2*G-1)*(costs[1]-pre[2])>=n*d*A
    return dict(n=n,d=d,A=A,prefix=prefix,suffix=suffix,active=active,L=L,t=t,
                orbit=d//gcd(t,d),initial_inversions=initial,W_C_B=costs,
                prefix_W_C_B=pre)


def main():
    rows=[]
    for d,A in [(16,32),(32,33),(64,32),(256,32)]:
        n=2*d*A+3
        prefixes=[[],[d,d,20*d,18*d]]
        if d>=64:prefixes.append([9*d-1,d,20*d,9*d-1])
        if d>=256:prefixes.append([13*d-1,9*d-1,d,20*d,13*d-1])
        for index,prefix in enumerate(prefixes):
            suffix=[d-1,3,2,1] if index%2==0 else [d//2,d+7,3,1]
            rows.append(check(n,d,A,prefix,suffix))
    # Exact arithmetic classification, including gaps exactly equal to d.
    arithmetic=0
    for d in (2,8,16,64,256):
        for A in (32,33,64):
            n=2*d*A
            for prefix in ([],[d],[d,d],[d+1],[d+1,2*d+1,9*d-1]):
                H={g for g in prefix if 1<=(g-1)//d<A//2}
                L=1
                for g in H:L*=(A+(g-1)//d-1)//((g-1)//d)
                zero={g for g in prefix if (g-1)//d==0}
                assert zero<=set([d])
                assert L<=A**len(H)
                if d<16*L:
                    assert 16*A**len(H)>d
                    assert all(4*g<=n for g in H)
                    assert 4*sum(n-g for g in prefix)>=3*n*len(H)
                arithmetic+=1
    output=dict(status='PASS',whole_histories=len(rows),arithmetic_cases=arithmetic,
                actual_passes=sum(len(r['prefix'])+len(r['suffix']) for r in rows),
                total_moves=sum(r['W_C_B'][0] for r in rows),rows=rows,
                scope='Actual finite witnesses and cost transfers; not a new asymptotic complexity bound')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'}))


if __name__=='__main__':main()
