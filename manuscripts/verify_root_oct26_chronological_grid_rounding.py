"""Independent finite replay and state checks for denominator-free lift."""
from fractions import Fraction as F
from math import lcm,gcd
import json
from scratch_root_oct26_chronological_grid_rounding import compile_code
from scratch_root_oct26_circular_code_certificate import build
from scratch_root_oct26_rational_staircase import Profile
from scratch_root_oct26_staircase_compiler import Staircase
from verify_root_oct26_staircase_compiler import dijkstra
from scratch_root_oct26_joint_binary_history import source,insertion


def main():
    rows=json.load(open('scratch-root-oct26-unconstrained-40-lab.json',encoding='utf-8'))['history']
    grid_checks=literal_passes=moves=comparisons=zero_points=0
    results=[]
    dag_checks=0
    for count in (3,6,12,30,40):
        code=build(rows[:count])
        D=lcm(*(F(x).denominator for x in code['points']))
        for q in (2,7,17,31,97,257):
            result=compile_code(code,q)
            rounded=result['rounded']
            state=Staircase(q)
            real=Profile()
            A=F(0)
            gens=[q,q+1]
            requested=[]
            for point,cost,zstr in zip(rounded['points'],rounded['costs'],rounded['dag_errors']):
                y,beta=F(point),F(cost)
                h=y-beta
                if h>real.value(y):
                    real=real.acquire(y,h)
                r=int(q*y)
                if not r:
                    zero_points+=1
                else:
                    hh=min(state.value(2*r)//2,state.value(3*r)//3)
                    g=r+q*(r-hh)
                    if g<state.apery(r):
                        state=state.acquire(g)
                        gens.append(g)
                A+=1/beta
                requested.append((r,beta+F(zstr)/(q+1)))
                for oldr,bound in requested:
                    assert F(state.apery(oldr),q*(q+1))<=bound
                    dag_checks+=1
                for j in range(q):
                    s=F(j,q)
                    actual=F(state.apery(j),q*(q+1))
                    assert actual<=(1+A/(q+1))*(s-real.value(s))
                    grid_checks+=1
            assert [state.apery(j) for j in range(q)]==dijkstra(q,gens)
            if q<=31:
                n=3*q*q+q+1
                a=source(n,q)
                for g in result['word']:
                    for k in (2*g,3*g):
                        assert all(a[i]<a[i+k] for i in range(max(0,n-k)))
                    w,c=insertion(a,g)
                    assert w<=n//2 and 0<=c-w<=max(0,n-g)
                    literal_passes+=1
                    moves+=w
                    comparisons+=c
                tail=max(1,result['conductor'])
                suffix=[0]*n
                suffix[-1]=a[-1]
                for i in range(n-2,-1,-1):
                    suffix[i]=min(a[i],suffix[i+1])
                assert all(a[i]<suffix[i+tail] for i in range(max(0,n-tail)))
            results.append(dict(t=count,q=q,original_D=D,D_divides_q=q%D==0,
                                coprime_to_D=gcd(q,D)==1,passes=result['passes'],
                                conductor=result['conductor']))
    output=dict(cases=results,grid_checks=grid_checks,dag_checks=dag_checks,zero_grid_points=zero_points,
                literal_passes=literal_passes,moves=moves,comparisons=comparisons,
                scope='finite validation of DR1--6, no asymptotic short-code theorem')
    print(json.dumps(output))
    with open('scratch-root-oct26-chronological-grid-rounding-audit.json','w',encoding='utf-8') as f:
        json.dump(output,f,indent=2)


if __name__=='__main__':
    main()
