"""Exploratory comparison compression check, without altering registered files."""
from itertools import permutations
from fractions import Fraction
from pathlib import Path
import json
from scratch_root_allN_quantile_block import block_input,quantile_orders
from verify_root_allN_quantile_block import entries,insert


def main():
    out={}
    # Averaged moves theorem does not imply averaged comparisons.
    x=(0,1,3,5,2,4);h=3;g=2
    out["averaged_comparison_boundary"]={
        "x":x,"h":h,"g":g,"C":insert(x,(g,))[2],
        "rounding_EC":str(sum(p*insert(block_input(len(x),h,o),(g,))[2]
                              for p,o in quantile_orders(x,h)))}
    found=[];checks=0
    for N in (9,):
        for h in range(1,N):
            blockmax=[0]*N
            for o in permutations(range(h)):
                b=block_input(N,h,o)
                for g in range(1,N):
                    blockmax[g]=max(blockmax[g],insert(b,(g,))[2])
            for x in entries(N,h):
                for g in range(1,N):
                    C=insert(x,(g,))[2];checks+=1
                    if C>blockmax[g]:
                        found.append(dict(N=N,h=h,g=g,C=C,
                                          block_max=blockmax[g],x=x))
                        break
                if found:break
            print(json.dumps(dict(N=N,h=h,checks=checks,failure=found[:1])),flush=True)
            if found:break
        if found:break
    out["comparison_checks"]=checks
    out["block_max_failures"]=found
    Path("scratch-root-quantile-comparison-frontier.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
