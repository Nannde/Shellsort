"""Independent rank-tree depletion audit from direct binary inversion counts."""
import itertools,json
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def trees(lo,hi):
    if hi-lo==1:return ((),)
    out=[]
    for cut in range(lo+1,hi):
        for L in trees(lo,cut):
            for R in trees(cut,hi):
                out.append(((lo,cut,hi),)+L+R)
    return tuple(out)


def reserve(x,node):
    lo,cut,hi=node
    labels=[int(a>=cut) for a in x if lo<=a<hi]
    return sum(a>b for i,a in enumerate(labels) for b in labels[i+1:])


def main():
    assignments=vectors=0
    for n in range(2,6):
        for tree in trees(0,n):
            for x in itertools.permutations(range(n)):
                J=[reserve(x,u) for u in tree];assignments+=1
                for i in range(n):
                    for j in range(i+1,n):
                        a,b=x[i],x[j]
                        if a<=b:continue
                        y=list(x);y[i],y[j]=y[j],y[i]
                        D=[old-reserve(y,u) for old,u in zip(J,tree)]
                        v=min((u for u in tree if u[0]<=b<a<u[2]),key=lambda u:u[2]-u[0])
                        s=sum(v[0]<=c<v[2] for c in x[i+1:j])
                        r=sum(b<c<a for c in x[i+1:j])
                        assert D[tree.index(v)]==1+s
                        assert sum(D)==1+2*r
                        assert sum(max(0,d) for d in D)<=1+s+r<=2*(j-i)-1
                        for u,d in zip(tree,D):
                            if u!=v and not (v[0]<=u[0] and u[2]<=v[2]):assert d==0
                        vectors+=1
    cycle_checks=0
    # Reconstruct birth sets by coin DP; do not import affine-band code.
    B=2000;coins=set();a=1
    while a<B:
        b=a
        while b<B:coins.add(b);b*=3
        a*=2
    dp=[False]*B;dp[0]=True;H=[0]*B
    for q in sorted(coins,reverse=True):
        for u in range(q,B):
            if dp[u-q] and not dp[u]:dp[u]=True;H[u]=q
    K=[u for u in range(B) if H[u]==64]
    assert [u for u in K if u%81==10]==[172,253,334,415]
    assert [u for u in K if u%81==64]==[64,145,226,307,388,469,550,631]
    for d in (1,2,4,8,16,32,64,128):
        assert (388-172)*d==216*d and (415-307)*d==108*d
        assert 243*d>216*d>108*d>81*d
        assert (172*d)%(81*d)==10*d and (388*d)%(81*d)==64*d
        assert (307*d)%(81*d)==64*d and (415*d)%(81*d)==10*d
        cycle_checks+=1
    result=dict(assignments=assignments,single_swap_vectors=vectors,
                root_dp_A64_shortwindow_cycles=cycle_checks,passed=True)
    Path('scratch-moving-lca-reserve-root-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
