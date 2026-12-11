"""Fresh rational and integer checks of DO1--6, never writes frozen audits."""
from fractions import Fraction as F
import json
from scratch_root_oct26_code_composition import acquire
from scratch_root_oct26_rational_staircase import Profile
from scratch_root_oct26_staircase_compiler import Staircase
from scratch_root_oct26_circular_code_certificate import build,check
from verify_root_oct26_staircase_compiler import dijkstra
from scratch_root_oct26_joint_binary_history import source,insertion


def main():
    rational=[]
    integer_cases=0
    literal_passes=moves=comparisons=0
    for a in range(2,7):
        m=2**a-1
        points=[F(2**j,m) for j in range(a)]
        profile=Profile()
        rows=[]
        for T in range(1,7):
            old=max(x-profile.value(x) for x in points)
            for x in points:
                profile=acquire(profile,x,rows)
            new=max(x-profile.value(x) for x in points)
            assert new<=2*old/3 and new<=(F(2,3))**T
            assert profile.stats()[0]<=a*F(2,3)**T+F(1,m)
        check(build(rows))
        rational.append(dict(a=a,m=m,sweeps=6,actions=len(rows),
                             anchor=str(F(1,m)-profile.value(F(1,m))),
                             C=str(profile.stats()[0])))
        for multiple in (1,2,5):
            q=m*multiple
            state=Staircase(q)
            generators=[q,q+1]
            word=[]
            n=4*q*q
            array=source(n,q)
            for T in range(1,7):
                for j in range(a):
                    r=multiple*2**j
                    h=min(state.value(2*r)//2,state.value(3*r)//3)
                    g=r+q*(r-h)
                    if g>=state.apery(r):
                        continue
                    state=state.acquire(g)
                    word.append(g)
                    generators.append(g)
                    if q<=70:
                        for k in (2*g,3*g):
                            assert all(array[i]<array[i+k] for i in range(max(0,n-k)))
                        w,c=insertion(array,g)
                        assert w<=n//2 and 0<=c-w<=max(0,n-g)
                        literal_passes+=1
                        moves+=w
                        comparisons+=c
                M=max(F(state.apery(multiple*2**j),q*(q+1)) for j in range(a))
                assert M<=F(2,3)**T+F(3,q+1)
                cap=q*(q+1)*(a*(F(2,3)**T+F(3,q+1))+F(1,m))-q+1
                assert state.stats()[0]<=cap
                assert [state.apery(r) for r in range(q)]==dijkstra(q,generators)
                integer_cases+=1
            assert len(word)<=6*a
    print(json.dumps(dict(rational=rational,integer_prefix_cases=integer_cases,
                         literal_passes=literal_passes,moves=moves,comparisons=comparisons,
                         scope='finite checks of uniform proved bounds; no global asymptotic improvement')))


if __name__=='__main__':
    main()
