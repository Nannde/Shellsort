"""One paid compiled row, then actual direct targets on the same arrays."""
from pathlib import Path
from random import Random
from collections import Counter
import json
from scratch_root_oct27_op_direct_key_trajectory import load,source


def main():
    op=load();rng=Random(271039);totals=Counter();rows=[]
    for h in range(3,8):
        for t in sorted({3,min(h,5),h}):
            pg=op.construct(h,t);H=1<<h;n=4*H*H+3
            for kind in ('rightmost','extension','random'):
                x,entry=source(n,H,rng,kind);hybrid=x[:];direct=x[:]
                first=[0,0,0];later=[0,0,0];direct_fee=[0,0,0]
                for i,(g,_,_,_,kernel) in enumerate(pg['modules']):
                    f=op.rawpass(direct,g);direct_fee=[a+b for a,b in zip(direct_fee,f)]
                    if i<h:
                        for z in kernel:
                            assert op.held(hybrid,2*z) and op.held(hybrid,3*z)
                            ff=op.rawpass(hybrid,z);assert ff[0]<=n//2
                            first=[a+b for a,b in zip(first,ff)]
                    else:
                        assert op.held(hybrid,2*g) and op.held(hybrid,pg['ell']*g)
                        ff=op.rawpass(hybrid,g);later=[a+b for a,b in zip(later,ff)]
                    assert hybrid==direct
                    totals['macro_endpoint_checks']+=1
                assert sum(first)<=3*n*h*pg['a']
                rows.append({'h':h,'t':t,'n':n,'kind':kind,'entry_total_separate':entry,
                             'compiled_first_row':first,'direct_later_rows':later,'all_direct':direct_fee,
                             'hybrid_total':sum(first)+sum(later),'bound_first_row':3*n*h*pg['a']})
                totals['histories']+=1
    out={'counts':dict(totals),'rows':rows,'scope':'Actual mixed implementation with exact macro endpoints and separately paid first row; remaining all-input direct fee open.'}
    Path(__file__).with_name('scratch-root-oct27-op-firstrow-hybrid-lab.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps({'counts':dict(totals),'last_rows':rows[-3:]}),flush=True)


if __name__=='__main__':main()
