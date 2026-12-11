"""Exact recursive-input lineage interface; finite audits, no rate inference.

This is independent of the registered recursive-input verifier.  `orbit(h)`
returns nodes, input ranks, actual swaps, and exact per-pass snapshots for
moving-LCA / whole-pass old-pool analysis.
"""

from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def orbit(h):
    physical=sorted(affine_band(h))
    M=max(physical)
    _,_,H=birth(M+1)
    nodes=[]
    paths={}
    leaforder=[]
    def recurse(T,cut,off,path,parent):
        nid=len(nodes)
        node={'id':nid,'cut':cut,'off':off,'T':sorted(T),
              'positions':sorted(M-off-t for t in T),'parent':parent,
              'rank_lo':len(leaforder),'children':{}}
        nodes.append(node)
        paths[len(leaforder)]=path+[(nid,0)]
        leaforder.append(off)
        groups={}
        for t in T:
            if t:
                groups.setdefault(H[t],set()).add(t)
        for g,group in sorted(groups.items(),reverse=True):
            child=recurse({t-g for t in group},g,off+g,
                          path+[(nid,g)],nid)
            node['children'][g]=child
        node['rank_hi']=len(leaforder)
        return nid
    recurse({M-u for u in physical},h,0,[],None)
    x={M-t:r for r,t in enumerate(leaforder)}
    initial=dict(x)
    events=[]
    snapshots=[]
    translations=0
    for q in pratt_word(M+1):
        if q<=h:
            continue
        before={r:u for u,r in x.items()}
        pass_events=[]
        for u in physical:
            v=u+q
            if v not in x or x[u]<x[v]:
                continue
            a,b=x[u],x[v]
            for (nid,ca),(same,cb) in zip(paths[a],paths[b]):
                assert nid==same
                if ca!=cb:
                    break
            nonzero=[c for c in (ca,cb) if c]
            assert q<=min(nonzero)
            green=q==min(nonzero)
            event={'q':q,'u':u,'v':v,'a':a,'b':b,'lca':nid,
                   'child_a':ca,'child_b':cb,'green':green}
            pass_events.append(event)
            events.append(event)
            x[u],x[v]=x[v],x[u]
        after={r:u for u,r in x.items()}
        # Whole current-child translation is exact even in a pass that also
        # contains old-old or descendant swaps elsewhere in the root band.
        for node in nodes[1:]:
            if node['cut']==q:
                for r in range(node['rank_lo'],node['rank_hi']):
                    assert after[r]==before[r]+q
                    translations+=1
        snapshots.append({'q':q,'before':before,'after':after,
                          'events':pass_events})
    certificate=sum(len(n['T'])-1 for n in nodes)
    weighted=sum(M-u for u in physical)
    assert sum(e['green'] for e in events)==certificate
    assert sum(e['q'] for e in events if e['green'])==weighted
    assert weighted==h*(M-h)//2
    return {'h':h,'nodes':nodes,'paths':paths,'input':initial,
            'swaps':events,'snapshots':snapshots,'certificate':certificate,
            'weighted_certificate':weighted,'translation_checks':translations}


def main():
    cases=events=translations=0
    for h in pratt_word(82):
        if h==1:
            continue
        data=orbit(h)
        cases+=1
        events+=len(data['swaps'])
        translations+=data['translation_checks']
    data=orbit(64)
    pair=[e for e in data['swaps'] if {e['a'],e['b']}=={0,1}]
    assert [(e['q'],e['green']) for e in pair]==[(486,True),(81,False)]
    # At this input, three root-old-pool swaps happen while the root is alive;
    # they cannot be charged solely to retired common subtrees.
    extra=[e for e in data['swaps'] if not e['green']]
    assert len(extra)==6
    live=[e for e in extra if e['q']>data['nodes'][e['lca']]['cut']]
    assert len(live)==3
    print(f'PASS: {cases} exact lineage orbits, {events} swaps, '
          f'{translations} current-child token translation checks; '
          'LCA thresholds and weighted Green identities')
    print('h=64 has both live-old-pool and retired-subtree extra swaps; no rate claim.')


if __name__=='__main__':
    main()
