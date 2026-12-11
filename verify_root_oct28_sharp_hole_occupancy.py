"""Sharp hole/occupancy bound and two-child cross-distance attainers."""
from itertools import product
from pathlib import Path
import json


def inversion(a):
    return sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))


def pass_sort(x,g):
    a=list(x);w=c=b=0;longest=0
    for i in range(g,len(a)):
        b+=1;j=i;local=0
        while j>=g:
            c+=1
            if a[j-g]<=a[j]:break
            a[j-g],a[j]=a[j],a[j-g];j-=g;w+=1;local+=1
        longest=max(longest,local)
    return a,(w,c,b),longest


def source(m,s):
    assert m>=2*s
    a_low=list(range(s));b_fixed=list(range(s,m-s))
    a_high=list(range(m-s,m));b_low=list(range(m,m+s))
    a_fixed=list(range(m+s,2*m-s));b_high=list(range(2*m-s,2*m))
    A=list(reversed(a_low+a_high))+a_fixed
    B=b_fixed+list(reversed(b_low+b_high))
    return [v for pair in zip(A,B) for v in pair]


def main():
    counts=dict(binary_masks=0,nonempty_wrong_sets=0,attainer_histories=0)
    for n in range(1,14):
        for y in product((0,1),repeat=n):
            q=y.count(0)
            A=[i for i in range(q) if y[i]==1]
            B=[j for j in range(q,n) if y[j]==0]
            assert len(A)==len(B)
            holes={j-i for i in range(n) for j in range(i+1,n) if y[i]>y[j]}
            if A:
                diffs={b-a for a in A for b in B}
                assert diffs<=holes and len(diffs)>=2*len(A)-1
                # Explicit strictly increasing path in the difference set.
                chain=[B[0]-a for a in reversed(A)]+[b-A[0] for b in B[1:]]
                assert len(chain)==2*len(A)-1 and all(a<b for a,b in zip(chain,chain[1:]))
                assert len(A)<=(len(holes)+1)//2
                counts['nonempty_wrong_sets']+=1
            counts['binary_masks']+=1
    rows=[]
    for K in range(1,11):
        s=(K+1)//2
        for m in (2*s,4*s,12*s,40*s):
            x=source(m,s);n=len(x)
            assert sorted(x)==list(range(n))
            # Real prefix acquires every quotient order >=2s; entry fixed.
            prefix=list(range(2*(4*s-1),4*s-1,-2))
            prefixcost=[0,0,0];z=x
            for g in prefix:
                z,c,_=pass_sort(z,g);assert z==x and c[0]==0
                prefixcost=[a+b for a,b in zip(prefixcost,c)]
            y,cost,longest=pass_sort(x,2)
            assert longest==2*s-1<=K
            w=cost[0]
            assert w==2*s*(2*s-1)
            D=sum((x[i]<x[j])!=(y[i]<y[j]) for i in range(n) for j in range(i+1,n))
            X=D-w
            assert X==2*s*(n-4*s)
            assert X<=2*s*n
            sigma=[]
            for r in (0,1):
                child=x[r::2];ranks={v:i for i,v in enumerate(sorted(child))}
                p=[ranks[v] for v in child]
                sigma.append(max(sum(v>=q for v in p[:q]) for q in range(m+1)))
            assert sigma==[s,s]
            # Show the proxy is NOT an automatically attained move penalty.
            direct,dc,_=pass_sort(x,1);after,ac,_=pass_sort(y,1)
            assert direct==after==list(range(n))
            delta=dc[0]-w-ac[0]
            if m>=4*s:assert delta==4*s*s
            refund=X-delta
            assert refund>=0 and refund%2==0
            rows.append(dict(K=K,s=s,n=n,prefix_scans=prefixcost[2],cleanup_W_C_B=cost,
                             X=X,upper=2*s*n,direct_final1_deletion_deltaW=delta,move_refund=refund))
            counts['attainer_histories']+=1
    result=dict(status='PASS',counts=counts,rows=rows,
                scope='Sharp threshold/cross-distance price, not sharp arbitrary-suffix move penalty')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,last=rows[-1])))


if __name__=='__main__':main()
