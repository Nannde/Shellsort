"""Exploratory SAME-history square density on a finite full-rank critical cycle.

The critical price is exact for moves only.  Squared per-pass densities are
computed along that ONE closed input path, not independently optimized.
"""
import importlib.util
from fractions import Fraction as F
from scratch_root_anchored_rank_transfer import _edge_fee,certify_cycle_price
from scratch_root_symbolic_prefix_marker import smooth_prefix


def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def run(q,kind):
    direct=load('scratch-route-word-selection-direct-quotient.py','D')
    if kind=='gray':
        word=load('scratch-route-global-word-continuation-gray-word.py','G').build(q)['word']
    elif kind=='median':
        from scratch_root_median_compression_marker import prefix
        word=prefix(q)[0]
    else:word=smooth_prefix(q)
    graph=direct.direct_quotient((q,q+1),word,q=q,max_states=2000,
                                max_edges=20000,max_work=20000000)
    cert=certify_cycle_price(graph,max_cycle_work=15000000,max_cells=3000000)
    if cert['status']!='exact':
        return dict(q=q,kind=kind,status='UNKNOWN',reason=cert.get('reason'))
    pass_fees=[]
    for prefix_length in range(1,len(word)+1):
        fee=0
        for edgeid in cert['cycleEdges']:
            u,_,r,_=graph['edges'][edgeid]
            fee+=_edge_fee(graph['states'][u],r,word[:prefix_length])[0]
        pass_fees.append(fee-sum(pass_fees))
    size=cert['cycleLength']
    assert F(sum(pass_fees),size)==F(cert['mean'])
    square=sum((F(v,size)**2 for v in pass_fees),F())
    return dict(q=q,kind=kind,status='exact finite move-maxcycle',
                states=len(graph['states']),passes=len(word),rho=cert['mean'],
                cycle_length=size,same_cycle_per_pass_fees=pass_fees,
                same_cycle_square=str(square),
                scope='finite diagnostic, not a maximum square bound or asymptotic result')


if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser();p.add_argument('q',nargs='+',type=int)
    p.add_argument('--kind',choices=('smooth','median','gray'),default='smooth')
    args=p.parse_args()
    for q in args.q:print(json.dumps(run(q,args.kind)),flush=True)
