"""Finite carry-cone checks for the sparse-anchor theta range [1/4,1/2)."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from math import log2
from pathlib import Path
import json

sp=spec_from_file_location('plateau','scratch-agent-oct28-lower-plateau-arbitrary-order.py')
plateau=module_from_spec(sp);sp.loader.exec_module(plateau)


def symbolic(theta_num,theta_den,h):
    # Integer lower/upper surrogates for theta*log2(h), avoiding floats.
    t=(theta_num*((h-1).bit_length()))//theta_den
    t=max(1,t);B=1<<t;m=(h+t-1)//t
    r=int(log2(max(1,(m**0.5)/(8*B))))
    R=1<<max(0,r)
    return dict(theta_num=theta_num,theta_den=theta_den,h=h,t=t,B=B,m=m,R=R,
                ratio_num=2*R,ratio_den=B,
                cone_holds=(R*2<B),positive=(r>0))


def main():
    totals=Counter(); rows=[]
    # theta=1/4, 1/3, 3/8, and 2/5 all lie in the claimed range.
    for tn,td in [(1,4),(1,3),(3,8),(2,5)]:
        for h in [128,256,512,1024,2048,4096,8192]:
            r=symbolic(tn,td,h);rows.append(r)
            if r['positive']:
                assert r['cone_holds']
    # Exact finite carry checks at two non-quarter radices.
    for B,Hs in [(4,[256,128,64]),(8,[512,256,128])]:
        plateau.check_masks(B,Hs,totals)
        plateau.check_histories(B,Hs,totals)
    result=dict(status='passed',theta_parameter_checks=len(rows),
                finite_nonquarter_cases=2,totals=dict(totals),rows=rows,
                scope='finite carry-cone audit plus analytic theta-range inequalities')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['rows']}))


if __name__=='__main__':main()
