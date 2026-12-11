"""Small checks for independently rederived v2 inequalities; no growth scan."""
import cmath
import itertools
import json
import math
from pathlib import Path


def potential(x,z):
    return sum(value*z**(i+1) for i,value in enumerate(x))


def swapsort(values,word):
    x=list(values);count=0
    for h in word:
        for j0 in range(h,len(x)):
            j=j0
            while j>=h and x[j-h]>x[j]:
                x[j-h],x[j]=x[j],x[j-h];count+=1;j-=h
    assert x==list(range(1,len(x)+1))
    return count


def allowed_path(values):
    x=list(values); count=0
    for i in range(len(x)):
        if x[i]==i+1:continue
        j=x.index(i+1)
        if (i-j)%2==0 or abs(i-j)==1:
            x[i],x[j]=x[j],x[i];count+=1
        else:
            k=j-1 if j else j+1
            assert k!=i and (i-k)%2==0 and abs(j-k)==1
            for a,b in ((i,k),(k,j),(i,k)):
                assert abs(a-b)==1 or (a-b)%2==0
                x[a],x[b]=x[b],x[a];count+=1
    assert x==list(range(1,len(x)+1)) and count<=3*(len(x)-1)
    return count


def main():
    spectral_checks=bound_checks=paths=lemma_checks=0
    for n in range(2,33):
        identity=list(range(1,n+1))
        for q in range(1,n):
            z=cmath.exp(2j*math.pi*q/n)
            phases=[z**(i+1) for i in range(n)]
            witnesses=[]
            for projection in (lambda v:v.real,lambda v:v.imag):
                order=sorted(range(n),key=lambda i:projection(phases[i]))
                for rev in (False,True):
                    x=[0]*n
                    for rank,i in enumerate(order,1):x[i]=n+1-rank if rev else rank
                    witnesses.append(x)
            best=max(abs(potential(x,z)-potential(identity,z)) for x in witnesses)
            assert best+1e-8>=3*n*n/32
            spectral_checks+=1
    for n in range(2,7):
        identity=list(range(1,n+1))
        words={tuple(range(n-1,0,-1)),(n-1,1),
               tuple(range(n-1,1,-2))+(1,)}
        for x in itertools.permutations(identity):
            allowed_path(x);paths+=1
            for word in words:
                moves=swapsort(x,word)
                for r in (1/n,0.5,0.25):
                    z=cmath.exp(2j*math.pi*r)
                    difference=abs(potential(x,z)-potential(identity,z))
                    for cutoff in (0.5,1.5,n/2+0.25,n+0.25):
                        alpha=max((abs(h*r-round(h*r)) for h in word if h>cutoff),default=0)
                        assert difference<=2*moves*(cutoff+math.pi*alpha*n)+1e-8
                        bound_checks+=1
    for n in range(2,11):
        for m in (1,2):
            for a in itertools.product(range(1,n+1),repeat=m):
                for q0 in range(1,4):
                    for threshold in range(1,n//2+1):
                        if 2*threshold*q0**m>n:continue
                        assert any(all(abs(v*q/n-round(v*q/n))<=1/q0+1e-10 for v in a)
                                   for q in range(threshold,n//2+1))
                        lemma_checks+=1
    result=dict(spectral_separation_checks=spectral_checks,
                descending_cutoff_checks=bound_checks,
                allowed_distance_paths=paths,pigeonhole_parameter_checks=lemma_checks,
                all_checks_passed=True)
    Path('scratch-agent-zang-v2-move-scope-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
