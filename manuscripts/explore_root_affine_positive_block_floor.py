"""Exploratory all-block positive slope discrepancy, NOT a theorem verifier."""
import json,random
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed
from verify_agent_affine_coset_band_energy_61 import registered_r

def main():
    rng=random.Random(61);rows=[]
    for k,d in [(128,16),(256,32),(512,64)]:
        v=reflection_source(1<<k,d);worst=0;where=None;bands=0
        for exponent in range(k,7,-1):
            M=1<<exponent;r=registered_r(M)
            if 8*d>r or M<4*r*d:break
            q=M-1;v=fold(v,q)
            start=next(a for a in range(d) if v[a]==min(v) and v[(a+1)%d]>v[a])
            vals=[v[start]]
            for t in range(1,d+1):
                vals.append(v[(start+t)%d])
                if vals[-1]==max(v):break
            D=max(q*(j-i)-2*(vals[j]-vals[i])
                  for i in range(len(vals)) for j in range(i,len(vals)))/(2*q)
            if D>worst:worst=D;where=[exponent,len(vals)-1]
            for j in range(r-1,-1,-1):
                first,count=allowed(M,r,d,j);q=first+d*rng.randrange(count);v=fold(v,q)
            bands+=1
        rows.append(dict(k=k,d=d,bands=bands,max_positive_block_deficit_over_anchorq=worst,where=where))
    result=dict(scope='finite actual periodic diagnostics only; no block-cone theorem',
                seed=61,baseline='anchor q/2 physical positive slope',rows=rows)
    Path('scratch-root-positive-block-floor-exploratory.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))

if __name__=='__main__':main()
