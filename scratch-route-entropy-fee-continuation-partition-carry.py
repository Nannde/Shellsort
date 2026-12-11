"""Weighted true rank-path partition potentials, exact integer diagnostics.
Z is a SUM over coherent internal orders of ONE physical ideal and ONE word.
No moment upper or asymptotic certificate is asserted.
"""
from importlib.util import spec_from_file_location,module_from_spec
from math import log2


def module(name,file):
    s=spec_from_file_location(name,file);m=module_from_spec(s);s.loader.exec_module(m);return m
P=module('P','scratch-route-entropy-fee-continuation-carry-power.py')
W=module('W','scratch-route-entropy-fee-continuation-window-sweep.py')


def partition(graph,f,base=2,depth_limit=None):
    q=graph['q'];states=graph['states'];height=[sum(a) for a in states]
    # Unnormalized rawideals include one full extra qrow above normalizedstate.
    # Direct recurrence Z(a)=sum_pred Z(a-er)*base^edgefee where min(a)=0.
    incoming=[[] for _ in states];carry=[]
    for j,(u,v,r,_) in enumerate(graph['edges']):
        delta=1+height[u]-height[v]
        if delta==0:incoming[v].append((u,f[j]))
        else:assert delta==q;carry.append((j,u,v,r))
    z=[0]*len(states);z[graph['start']]=1
    for v in sorted(range(len(z)),key=height.__getitem__):
        for u,w in incoming[v]:z[v]+=z[u]*base**w
        assert z[v]>0
    # A raw min-one ideal A has predecessors at min0 or min1. To compute
    # Z(A), fill all a+1 once in height order, retaining actual fee invariance
    # under common count translation. Z(a+1) includes all orders, not only
    # paths with a particular designated carry or a fixed removed key.
    zz=[0]*len(states)
    raw_incoming=[[] for _ in states]
    for j,(u,v,r,_) in enumerate(graph['edges']):
        delta=1+height[u]-height[v]
        if delta==0:raw_incoming[v].append((True,u,f[j]))
        else:raw_incoming[v].append((False,u,f[j]))
    for v in sorted(range(len(z)),key=height.__getitem__):
        for isupper,u,w in raw_incoming[v]:
            zz[v]+=(zz[u] if isupper else z[u])*base**w
    worst=max((log2(zz[v])-log2(z[v]))/q for v in range(len(z)) if zz[v])
    # Noncarry lift obeys Z(v)>=Z(u)*base^fee exactly, integer comparison.
    assert all(z[v]>=z[u]*base**f[j] for j,(u,v,r,_) in enumerate(graph['edges']) if 1+height[u]-height[v]==0)
    return worst,max(z).bit_length(),max(zz).bit_length()


def run(q):
    graph=P.graph_at_modulus((q,q+1),max_states=250000,max_work=None)
    assert graph['status']=='exact'
    words={'none':()}
    if q&(q-1)==0:words['window']=W.build(q,q+1)['word']
    H=q*(q-1)//2;basis=[g for g in range(H,H+q) if g//q<g%q]
    words['grayfirst']=tuple(basis[i] for i in W.H.gray(1<<(len(basis)-1).bit_length()) if i<len(basis))
    for name,word in words.items():
        f=P.fields(graph,word)
        worst,belowbits,abovebits=partition(graph,f)
        print(dict(q=q,word=name,passes=len(word),max_row_log2_partition_ratio_per_q=worst,
                   max_Z_bits=belowbits,max_rowlift_Z_bits=abovebits),flush=True)


if __name__=='__main__':
    import sys
    for q in map(int,sys.argv[1:] or ['4','6','8']):run(q)
