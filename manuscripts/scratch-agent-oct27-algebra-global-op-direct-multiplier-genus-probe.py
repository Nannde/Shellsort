"""Whole exact multiplier-hole upper along the actual OP macro word.

Firstrow compiled and all-literal versions have the same macro states.
This computes only a valid per-node static upper, not actual worst moves.
"""
import importlib.util
from pathlib import Path
import json

spec=importlib.util.spec_from_file_location('kp','scratch-agent-oct27-algebra-global-op-dynamic-kernel-skip-probe.py')
kp=importlib.util.module_from_spec(spec);spec.loader.exec_module(kp)
spec=importlib.util.spec_from_file_location('op','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
op=importlib.util.module_from_spec(spec);spec.loader.exec_module(op)


def construct(h,t):
    package=op.construct(h,t)
    H=1<<h;ell=package['ell']
    distances=[r*(H+1) for r in range(H)]
    rows=[];totalholes=0
    for index,(gap,_,_,_,_) in enumerate(package['modules']):
        assert 2*gap>=distances[2*gap%H]
        assert ell*gap>=distances[ell*gap%H]
        holes=[m for m in range(1,ell,2) if m*gap<distances[m*gap%H]]
        row=index//h
        if index%h==0:rows.append({'row':row+1,'odd_holes':0,'per_valuation':[]})
        rows[-1]['odd_holes']+=len(holes)
        rows[-1]['per_valuation'].append(len(holes))
        if row:totalholes+=len(holes)
        if gap<distances[gap%H]:distances=kp.adjoin(distances,gap,H)
    return {'h':h,'t':t,'ell':ell,'rows':package['J'],
            'firstrow_compiled_pass_upper':h*package['a'],
            'later_direct_count':h*(package['J']-1),
            'later_sum_odd_holes':totalholes,
            'later_moves_upper_per_n':totalholes/2,
            'later_TOTAL_upper_per_n':totalholes+2*h*(package['J']-1),
            'row_stats':rows}


def main():
    results=[]
    for h,t in ((10,3),(12,4),(14,4),(16,4),(16,5)):
        result=construct(h,t);results.append(result)
        print(json.dumps(result),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'exact actual-retained-semigroup per-node upper; not a joint actual-traffic theorem',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
