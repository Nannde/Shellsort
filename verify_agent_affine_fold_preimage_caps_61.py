"""Complete small exact affine fold-preimage enumeration under retained caps."""
import itertools,json
from pathlib import Path
from verify_agent_affine_coset_band_energy_61 import step

def ceildiv(a,b):return -((-a)//b)

def run(d):
    q=100*d+1;p=q+d;h=q+2;P=d*q
    A=d*((h-1)//(3*d));heights=[min(a,d-1-a) for a in range(d)]
    target=[A*x-(A//2)*(d//2-1) for x in heights]
    assert sum(target)==0 and step(target,q)[0]==target
    assert all(target[a]-target[(a+1)%d]<p and target[a]-target[(a+3)%d]<h for a in range(d))
    Y=[target[j]+q*j for j in range(d)]
    V=((d-1)*(p-1))//2
    assert 2*V<P
    total=liftvalid=meanvalid=pfeasible=feasible=0;maxL=-1;maxE=0;witness=None
    costs={}
    for sigma in itertools.permutations(range(d)):
        total+=1;k=[];v=[]
        for j in range(d):
            base=Y[sigma[j]]-q*j
            lo=ceildiv(-V-base,P);hi=(V-base)//P
            if lo>hi:break
            assert lo==hi
            k.append(lo);v.append(base+P*lo)
        if len(v)!=d:continue
        liftvalid+=1
        if sum(k)!=0:continue
        meanvalid+=1
        if not all(v[a]-v[(a+1)%d]<p for a in range(d)):continue
        pfeasible+=1
        if not all(v[a]-v[(a+3)%d]<h for a in range(d)):continue
        feasible+=1
        assert sum(v)==0 and len(set((a+v[a])%d for a in range(d)))==d
        out,L,S,K=step(v,q);assert out==target and K<=2 and L<=2*d
        costs[L]=costs.get(L,0)+1;E=sum(x*x for x in v);maxE=max(maxE,E)
        if L>maxL:maxL=L;witness=dict(v=v,sigma=list(sigma),lifts=k,L=L,S=S,E=E)
    return dict(d=d,q=q,p=p,h=h,target=target,target_energy=sum(x*x for x in target),
                global_p_sorted_norm_bound=V,all_phase_permutations=total,
                permutations_with_unique_norm_feasible_lifts=liftvalid,zero_sum_lift_permutations=meanvalid,
                p_sorted_preimages=pfeasible,all_retained_cap_feasible_preimages=feasible,maximum_periodic_inversions=maxL,
                maximum_preimage_energy=maxE,cost_histogram=costs,max_cost_witness=witness,
                complete_preimage_enumeration=True)

def main():
    rows=[run(d) for d in (4,8)]
    Path('scratch-agent-affine-fold-preimage-caps-audit-61.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps(rows,indent=2))

if __name__=='__main__':main()
