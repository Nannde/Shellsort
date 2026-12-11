"""Finite exact audits for clipping additivity and local-charge/Haar boundaries."""
import json,random
from pathlib import Path
from verify_agent_fixed_lag_weighted_contraction_61 import sort_gap,defect

def clip(x,l,u):return [min(max(v-l,0),u-l) for v in x]
def span(x,g):return defect(x,g)
def moved(x,y):return sum(max(a-b,0) for a,b in zip(x,y))
def retained(x,p,h):return all(x[i]<x[i+g] for g in (p,h) for i in range(len(x)-g))

def haar_allocation(x,d):
    n=len(x);assert n&(n-1)==0
    total=0
    def visit(l,u):
        nonlocal total
        if u-l==1:return
        m=(l+u)//2
        a=[sum(l<=x[i]<m for i in range(r,n,d)) for r in range(d)]
        b=[sum(m<=x[i]<u for i in range(r,n,d)) for r in range(d)]
        total+=sum((v-w)**2 for v,w in zip(a,b))/(u-l)
        visit(l,m);visit(m,u)
    visit(0,n);return total

def main():
    rng=random.Random(61002);checks=0
    for n in (8,16,24):
        for trial in range(100):
            x=list(range(n));rng.shuffle(x);q=rng.randrange(1,n);d=rng.randrange(1,n)
            y=sort_gap(x,q);l,m,u=sorted(rng.sample(range(n+1),3))
            xp=clip(x,l,u);yp=clip(y,l,u);xl=clip(x,l,m);yl=clip(y,l,m);xr=clip(x,m,u);yr=clip(y,m,u)
            assert xp==[a+b for a,b in zip(xl,xr)]
            assert sort_gap(xp,q)==yp
            for g in (q,d):assert span(xp,g)==span(xl,g)+span(xr,g)
            assert moved(xp,yp)==moved(xl,yl)+moved(xr,yr)
            assert span(xp,d)-span(yp,d)==span(xl,d)-span(yl,d)+span(xr,d)-span(yr,d)
            checks+=1
    x=[5,0,1,4,2,8,7,10,6,11,12,3,18,21,13,9,16,15,14,20,29,27,23,24,17,19,22,31,37,34,28,25,26,30,33,39,35,38,36,32]
    d,p,h,q=4,9,7,5;l,u=6,24
    assert retained(x,p,h) and 3*q-h>=2*(p-q)
    c=[-sum(l<=x[i]<u for i in range(r,len(x),d)) for r in range(d)]
    assert c==[-4,-5,-6,-3] and c[3]-c[2]>(3+h-2)//d
    local=dict(d=d,p=p,h=h,q=q,x=x,J=[l,u],charges=c,source_residue=3,target_residue=2,kappa=2,actual_difference=3)
    d,M=4,16;p,h,q=M+1,M-d+3,M-d+1;n=q+2*d+1
    raw=[0]*n;raw[0]=raw[h]=raw[p]=3;raw[q]=1;raw[q+2*d]=2
    keys=[(n+1)*v+i for i,v in enumerate(raw)];x=[0]*n
    for rank,i in enumerate(sorted(range(n),key=keys.__getitem__)):x[i]=rank
    assert retained(x,p,h) and 3*q-h>=2*(p-q)
    y=sort_gap(x,q);middle=n//2
    dl=span(clip(x,0,middle),d)-span(clip(y,0,middle),d)
    dr=span(clip(x,middle,n),d)-span(clip(y,middle,n),d)
    assert (dl,dr)==(0,9)
    signed=dict(d=d,p=p,h=h,q=q,x=x,y=y,lower_child_drop=dl,upper_child_drop=dr,signed_haar_drop=dl-dr)
    pair=[[i for i in range(8)],[6,1,2,3,4,0,5,7]];energies=[];costs=[]
    for x in pair:
        assert retained(x,9,7)
        energies.append(haar_allocation(x,4));costs.append(span(x,5))
    assert energies==[6,6] and costs==[0,6]
    # Numerical span is 6 for the one swap; ordinary inversion count is 1.
    shifts=[sum(x[i]>x[j] for i in range(8) for j in range(i+5,8,5)) for x in pair]
    assert shifts==[0,1]
    audit=dict(clipping_additivity_passes=checks,all_checks_passed=True,
        local_charge_inequality_counterexample=local,signed_haar_birth=signed,
        haar_allocation_degeneracy=dict(inputs=pair,energies=energies,q_shifts=shifts),
        scope='Exact local identities and step obstructions only; no Carleson theorem or general ranklift no-go.')
    Path('scratch-agent-rank-clip-haar-charge-boundaries-audit-61.json').write_text(json.dumps(audit,indent=2))
    print({k:v for k,v in audit.items() if k not in ('local_charge_inequality_counterexample','signed_haar_birth')})

if __name__=='__main__':main()
