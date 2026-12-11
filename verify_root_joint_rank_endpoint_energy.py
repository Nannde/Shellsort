"""Independent rank-Haar / physical-q-grid complete-pass endpoint certificate.

Physical actual insertion, endpoint positions, low threshold fields, and
arbitrary unequal binary rank Haar trees are separately computed.
"""
from itertools import permutations,product
from fractions import Fraction
from pathlib import Path
import random
import json


def ordinary(x,q):
    y=list(x);W=C=0;swaps=[]
    for i in range(q,len(y)):
        key=y[i];j=i
        while j>=q:
            C+=1
            if y[j-q]<key:break
            upper=y[j-q];swaps.append((upper,key))
            y[j]=upper;j-=q;W+=1
        y[j]=key
    return y,W,C,swaps


def basis(n,rng):
    nodes=[]
    def split(a,b):
        if b-a<=1:return
        m=rng.randrange(a+1,b)
        nodes.append((a,m,b))
        split(a,m);split(m,b)
    split(0,n)
    assert len(nodes)==max(0,n-1)
    return nodes


def projection_squared(d,node):
    a,m,b=node;u=m-a;v=b-m
    left=sum(d[a:m]);right=sum(d[m:b])
    # Haar normalized has ratio coefficients v:-u; avoid square roots.
    return Fraction((v*left-u*right)**2,u*v*(u+v))


def scalar_linked_squared(f,node):
    a,m,b=node;u=m-a;v=b-m
    return Fraction((v*(f[m]-f[a])-u*(f[b]-f[m]))**2,u*v*(u+v))


def phase_energy(x,y,q,rho,nodes):
    n=len(x);E=Fraction(0);threshold_checks=0
    for h in range(1,n):
        if h%q!=rho:continue
        d=[int(t in y[:h])-int(t in x[:h]) for t in range(n)]
        f=[sum(v<t for v in y[:h])-sum(v<t for v in x[:h]) for t in range(n+1)]
        assert all(c>=0 for c in f)
        assert d==[f[t+1]-f[t] for t in range(n)]
        for node in nodes:
            assert projection_squared(d,node)==scalar_linked_squared(f,node)
            threshold_checks+=1
        squares=sum(projection_squared(d,node) for node in nodes)
        assert squares==sum(abs(c) for c in d)==sum(c*c for c in d)
        E+=squares
    return E,threshold_checks


def main():
    rng=random.Random(325)
    actualpasses=gridphases=linkedcomponents=orthogonalpassactions=0
    for n in range(2,8):
        xs=list(permutations(range(n))) if n<=6 else [rng.sample(range(n),n) for _ in range(100)]
        for x in xs:
            nodes=basis(n,rng)
            for q in range(1,n+3):
                y,W,C,swaps=ordinary(x,q)
                positionsx={v:i for i,v in enumerate(x)}
                positionsy={v:i for i,v in enumerate(y)}
                transport=sum(abs(positionsy[t]-positionsx[t]) for t in range(n))
                homebefore=sum(abs(positionsx[t]-t) for t in range(n))
                homeafter=sum(abs(positionsy[t]-t) for t in range(n))
                birth=Fraction(homeafter+transport-homebefore,2)
                assert birth>=0 and homeafter<=homebefore
                assert transport%q==0
                footrule=transport//q
                assert footrule==Fraction(homebefore-homeafter+2*birth,q)
                for rho in range(q):
                    E,checks=phase_energy(x,y,q,rho,nodes)
                    assert E==footrule
                    assert W<=E<=2*W
                    assert C<=E+max(0,n-q)
                    linkedcomponents+=checks;gridphases+=1
                gross=Fraction(0)
                for A,B in swaps:
                    d=[int(t==B)-int(t==A) for t in range(n)]
                    gross+=sum(projection_squared(d,node) for node in nodes)
                assert gross==2*W
                orthogonalpassactions+=1;actualpasses+=1
        print(f'N={n}: joint endpoint squares, arbitrary rank tree and every physical q-grid phase passed',flush=True)
    wholehistories=wholepasses=0
    for _ in range(300):
        n=rng.randrange(8,81);x=rng.sample(range(n),n)
        word=tuple(rng.randrange(1,n+12) for _ in range(rng.randrange(1,15)))+(1,)
        nodes=basis(n,rng);E=Fraction(0);W=C=B=0
        for q in word:
            y,w,c,_=ordinary(x,q)
            phase=rng.randrange(q)
            energy,checks=phase_energy(x,y,q,phase,nodes)
            E+=energy;W+=w;C+=c;B+=max(0,n-q)
            x=y;wholepasses+=1
        assert x==list(range(n))
        assert W<=E<=2*W and C<=E+B<=3*C
        wholehistories+=1
    # A proper balanced rank-Haar coordinate cancels at the complete pass,
    # despite positive gross action in that SAME coordinate.
    x=[4,5,1,3,0,2,6,7];q=4
    y,W,C,swaps=ordinary(x,q)
    node=(0,2,4)
    d=[int(t in y[:4])-int(t in x[:4]) for t in range(8)]
    assert projection_squared(d,node)==0
    gross=sum(projection_squared([int(t==B)-int(t==A) for t in range(8)],node)
              for A,B in swaps)
    assert gross==Fraction(1,2) and W==2
    # Whole-history endpoints omit time: same original/final, costs factor N.
    endpoint_rows=[]
    for n in (4,8,16,32,64,128):
        x=list(range(n//2,n))+list(range(n//2))
        sparse,ws,_,_=ordinary(x,n//2)
        assert sparse==list(range(n)) and ws==n//2
        dense,wd,_,_=ordinary(x,1)
        assert dense==sparse and wd==n*n//4
        E,_=phase_energy(x,dense,1,0,basis(n,rng))
        assert E==n*n//2
        endpoint_rows.append(dict(N=n,word_large_then_one_moves=ws,
                                  word_one_moves=wd,identical_final_prefix_rank_endpoints=True,
                                  all_history_endpoint_energy=int(E)))
    result=dict(actual_complete_passes=actualpasses,
                all_physical_q_grid_phase_checks=gridphases,
                unequal_rank_tree_linked_threshold_components=linkedcomponents,
                gross_Parseval_complete_pass_checks=orthogonalpassactions,
                joint_endpoint_home_birth_ledger_checks=actualpasses,
                same_input_whole_histories=wholehistories,
                same_input_whole_history_passes=wholepasses,
                proper_coordinate_counterexample=dict(input=[4,5,1,3,0,2,6,7],gap=4,
                                                       rank_node=[0,2,4],endpoint_energy=0,
                                                       actual_gross_coordinate_action='1/2'),
                final_endpoint_time_loss_examples=endpoint_rows,passed=True,
                scope='Joint rank-Haar complete-pass endpoint q-grid energy equals normalized footrule, hence W<=E<=2W; comparisons proxy E+scans within factor3. Classical footrule inequalities reused. Coordinatewise inference and replacing per-pass endpoints by whole-word endpoints fail; no uniform small temporal energy budget.')
    Path('scratch-root-joint-rank-endpoint-energy-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='final_endpoint_time_loss_examples'},ensure_ascii=False))


if __name__=='__main__':main()
