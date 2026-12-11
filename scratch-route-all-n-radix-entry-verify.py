"""Independent finite arithmetic checks of the radix compression target."""
import importlib.util
import json
from heapq import heappop,heappush
from math import gcd,isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('radix_entry',HERE/'scratch-route-all-n-radix-entry.py')
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)


def coin_apery(q,gs):
    d=[None]*q;d[0]=0;heap=[(0,0)]
    while heap:
        x,r=heappop(heap)
        if d[r]!=x:continue
        for g in gs:
            y=x+g;s=y%q
            if d[s] is None or y<d[s]:
                d[s]=y;heappush(heap,(y,s))
    assert all(x is not None for x in d)
    return tuple(d)


def coin_member(cap,a,b):
    ok=bytearray(cap+1);ok[0]=1
    for x in range(cap+1):
        if ok[x]:
            if x+a<=cap:ok[x+a]=1
            if x+b<=cap:ok[x+b]=1
    return ok


def run():
    audit=dict(radix_entries=0,apery_residues=0,digitbox_values=0,
               ordinary_hole_attainers=0,divisor_ray_cases=0,
               divisor_ray_memberships=0,odd_skip_rays=0,
               odd_skip_memberships=0)
    for Q in range(2,9):
        for m in range(1,9):
            if Q**m>12000:break
            q=Q**m
            for j in range(m):
                gs=M.generators(Q,m,j)
                w=coin_apery(q,gs)
                assert w==M.apery(Q,m,j)
                box=M.digitbox(Q,m,j)
                assert len(set(x%q for x in box))==q
                assert tuple(sorted(box))==tuple(sorted(w))
                c=max(w)-q+1
                genus=sum((x-r)//q for r,x in enumerate(w))
                assert c==M.conductor(Q,m,j)
                assert genus==M.genus(Q,m,j)==c//2
                # Actual finite binary holes source of length c.
                if c<=50000:
                    holes=[x for x in range(c) if x<w[x%q]]
                    moment=sum(holes)-genus*(genus-1)//2
                    assert len(holes)==genus
                    assert moment==M.binary_moment(Q,m,j)
                    audit['ordinary_hole_attainers']+=1
                audit['radix_entries']+=1
                audit['apery_residues']+=q
                audit['digitbox_values']+=len(box)
    for a in range(2,26):
        for b in range(a+1,32):
            if gcd(a,b)!=1:continue
            prod=a*b
            divisors=[]
            for d in range(1,isqrt(prod)+1):
                if prod%d==0:
                    divisors.append(d)
                    if prod//d!=d:divisors.append(prod//d)
            for g in divisors:
                A,B=M.divisor_ray(a,b,g)
                cap=2*max(a*b,A*B)+7
                lhs=coin_member(cap*g,a,b)
                rhs=coin_member(cap,A,B)
                for k in range(cap+1):
                    assert bool(lhs[k*g])==bool(rhs[k])
                audit['divisor_ray_cases']+=1
                audit['divisor_ray_memberships']+=cap+1
    for Q in range(2,13):
        for m in (1,3,5,7):
            q=Q**m;R=(q+1)//(Q+1)
            g=Q**(m-1)*(Q+1)
            assert M.divisor_ray(q,q+1,g)==(Q,R)
            for k in range(min(Q*R+Q+R+1,20000)):
                assert M.initial_ray_member(Q,m,m-1,k)==M.two_member(k,Q,R)
                audit['odd_skip_memberships']+=1
            audit['odd_skip_rays']+=1
    audit['status']='PASS'
    audit['scope']='Exact arithmetic and genuine ray entries; acquisition costs remain unpaid.'
    (HERE/'scratch-route-all-n-radix-entry-audit.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(audit,indent=2))


if __name__=='__main__':run()
