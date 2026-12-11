"""Fresh exact-grid, Dijkstra, and literal-pass validation of RL1--6."""
import json
from fractions import Fraction as F
from math import lcm
from scratch_root_oct26_rational_staircase import search,Profile,lift
from scratch_root_oct26_staircase_compiler import Staircase
from scratch_root_oct26_rounding_tangent import Tangent
from verify_root_oct26_staircase_compiler import dijkstra


def literal(a,g):
    before=a[:]
    eligible=sum(before[i-g]>before[i] for i in range(g,len(a)))
    w=c=0
    for i in range(g,len(a)):
        key=a[i]
        j=i
        while j>=g:
            c+=1
            if a[j-g]<=key:
                break
            a[j]=a[j-g]
            j-=g
            w+=1
        a[j]=key
    assert w==eligible and w<=len(a)//2
    assert 0<=c-w<=max(0,len(a)-g)
    return w,c


def main():
    rows=search(12)['history']
    grid_checks=passes=moves=comparisons=0
    results=[]
    for count in (1,2,3,6,12):
        selected=rows[:count]
        D=lcm(*(F(r['x']).denominator for r in selected))
        for multiple in (1,2,5):
            q=D*multiple
            state=Staircase(q)
            real=Profile()
            tangent=Tangent()
            A=F(0)
            generators=[q,q+1]
            for row in selected:
                x,h=F(row['x']),F(row['h'])
                r=int(q*x)
                hh=min(state.value(2*r)//2,state.value(3*r)//3)
                g=r+q*(r-hh)
                if g<state.apery(r):
                    state=state.acquire(g)
                    generators.append(g)
                real=real.acquire(x,h)
                tangent=tangent.acquire(x,x-h)
                A+=1/(x-h)
                K=1+A/(q+1)
                # Periodic seam explicitly included, both sides of zero.
                for j in range(-q,2*q+1):
                    s=F(j,q)
                    d=s-real.value(s)
                    actual=s-F(state.value(j),q+1)
                    assert d<=actual<=K*d,(q,j,row,d,actual,K)
                    td,te=tangent.lookup(s)
                    assert td==d
                    assert actual<=d+te/(q+1)
                    grid_checks+=1
                if q<=360:
                    assert [state.apery(j) for j in range(q)]==dijkstra(q,generators)
            result=lift(selected,q)
            results.append([q,count,result['passes'],result['conductor'],result['upper_conductor']])
            if q<=144:
                n=q*q//3+3*q
                raw=[(q+1)*(i//q)-q*(i%q) for i in range(n)]
                rank={v:j for j,v in enumerate(sorted(raw))}
                a=[rank[v] for v in raw]
                assert len(rank)==n
                assert all(a[i]<a[i+k] for k in (q,q+1) for i in range(n-k))
                for g in result['word']:
                    assert all(a[i]<a[i+k] for k in (2*g,3*g) for i in range(max(0,n-k)))
                    w,c=literal(a,g)
                    passes+=1
                    moves+=w
                    comparisons+=c
                conductor=max(1,state.stats()[0])
                # Full held tail implies no inversion of that or longer span.
                suffix=[0]*n
                suffix[-1]=a[-1]
                for i in range(n-2,-1,-1):
                    suffix[i]=min(a[i],suffix[i+1])
                assert all(a[i]<suffix[i+conductor] for i in range(max(0,n-conductor)))
    print(json.dumps(dict(grid_inequalities=grid_checks,literal_passes=passes,
                         moves=moves,comparisons=comparisons,integer_lifts=results,
                         scope='exact finite validation; RL7 resource construction remains open')))


if __name__=='__main__':
    main()
