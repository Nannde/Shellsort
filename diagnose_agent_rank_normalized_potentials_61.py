"""Exact searches for rank-gap and dyadic-LCA normalized inversion potentials."""
import itertools
import json
import math
from pathlib import Path
from verify_agent_keyspan_monotonicity_61 import gap_sort


def scores(a,weights):
    n=len(a)
    lag=[0]*n
    for i,x in enumerate(a):
        for j in range(i+1,n):
            if x>a[j]: lag[j-i]+=weights(x,a[j])
    return lag,[sum(lag[::d]) for d in range(1,n)]


def main():
    records={}
    checked=0
    for n in range(2,9):
        scale=math.lcm(*range(1,n))
        lca_scale=1<<(n-1).bit_length()
        kernels=dict(inverse_rank_distance=(scale,lambda x,y:scale//(x-y)),
                     inverse_dyadic_LCA=(lca_scale,lambda x,y:lca_scale//(1<<(x^y).bit_length())))
        for a in itertools.permutations(range(n)):
            old={name:scores(a,weight) for name,(_,weight) in kernels.items()}
            for q in range(2,n):
                b=gap_sort(a,q)
                checked+=1
                for name,(den,weight) in kernels.items():
                    new=scores(b,weight)
                    for kind,part in (('fixed_lag',0),('d_chain_sum',1)):
                        key=name+'_'+kind
                        if key in records: continue
                        indices=range(1,n) if part==0 else range(n-1)
                        for idx in indices:
                            if new[part][idx]>old[name][part][idx]:
                                records[key]=dict(n=n,q=q,lag_or_d=idx if part==0 else idx+1,
                                    input=a,output=b,scale=den,old=old[name][part][idx],new=new[part][idx])
                                break
                if len(records)==4: break
            if len(records)==4: break
        if len(records)==4: break
    out=dict(all_input_minimal_length_counterexamples=records,complete_passes_checked=checked,
             scope='Exact permutation rank kernels; minimal N search until every listed kernel/aggregation has a birth.')
    Path('scratch-agent-rank-normalized-potential-counterexamples-61.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
