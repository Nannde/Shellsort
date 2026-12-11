"""Actual restricted trajectories and recursive certificate accounting."""

from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def construct(h):
    band=sorted(affine_band(h))
    M=max(band)
    _,_,H=birth(M+1)
    root={M-u for u in band}
    assert root=={u-h for u in band}
    nodes=[]
    def recurse(T,cut,off):
        assert 0 in T
        assert all(t==0 or H[t]>cut for t in T)
        # Independent exhaustive audit of the node's subtractive ideal law.
        for t in T:
            for s in range(t+1):
                if (s==0 or H[s]>cut) and (t-s==0 or H[t-s]>cut):
                    assert t-s in T
        groups={}
        for t in T:
            if t:
                groups.setdefault(H[t],set()).add(t)
        if not groups:
            return [off]
        positions={M-off-t for t in T}
        node={'cut':cut,'off':off,'T':T,'positions':positions}
        nodes.append(node)
        order=[off]
        for g,group in sorted(groups.items(),reverse=True):
            assert g in group
            child={t-g for t in group}
            assert 0 in child
            assert all(s==0 or H[s]>g for s in child)
            # Any parent Green predecessor must still be in the parent domain.
            assert all(t-g in T for t in group)
            order+=recurse(child,g,off+g)
        return order
    order=recurse(root,h,0)
    assert set(order)==root and len(order)==h
    x={M-t:i for i,t in enumerate(order)}
    initial=x.copy()
    certificate=sum(len(node['T'])-1 for node in nodes)
    coinlength=0
    for w in root:
        t=w
        previous=h
        coins=[]
        while t:
            g=H[t]
            assert g>previous
            coins.append(g)
            t-=g
            previous=g
        assert sum(coins)==w
        coinlength+=len(coins)
    assert coinlength==certificate
    # Each node's initial consecutive rank interval remains at its physical
    # positions before its birth/cutoff. Root cutoff h is never executed here.
    ranksets=[{initial[u] for u in node['positions']} for node in nodes]
    actual=stages=autonomy=0
    for q in pratt_word(M+1):
        if q<=h:
            continue
        for node,ranks in zip(nodes,ranksets):
            if q>node['cut']:
                assert {u for u in band if x[u] in ranks}==node['positions']
                autonomy+=1
        chains={}
        for u in band:
            chains.setdefault(u%q,[]).append(u)
        for chain in chains.values():
            values=[x[u] for u in chain]
            actual+=sum(values[i]>values[j] for i in range(len(values))
                        for j in range(i+1,len(values)))
            for u,v in zip(chain,sorted(values)):
                x[u]=v
        stages+=1
    assert actual>=certificate
    # This is a certificate ceiling, not an actual-cost ceiling.
    S=0
    v=h
    for p in (2,3):
        while v%p==0:
            S+=1
            v//=p
    assert certificate<=4*h*S
    return len(nodes),autonomy,certificate,actual,tuple(initial[u] for u in band)


def main():
    cases=nodes=autonomy=0
    for h in pratt_word(145):
        if h==1:
            continue
        nn,aa,C,W,inp=construct(h)
        nodes+=nn
        autonomy+=aa
        cases+=1
    for h,expected in ((4,(3,1,2,0)),(8,(4,5,1,7,2,3,6,0)),
                       (6,(3,5,1,2,4,0))):
        assert construct(h)[-1]==expected
    assert construct(64)[2:4]==(150,156)
    print(f'PASS: {cases} complete recursive inputs, {nodes} nontrivial nodes, '
          f'{autonomy} actual-stage occupation checks; increasing coins, '
          'certificate sum, rank packing, actual cost >= certificate')
    print('No trend inference, and no optimizer upper is claimed.')


if __name__=='__main__':
    main()
