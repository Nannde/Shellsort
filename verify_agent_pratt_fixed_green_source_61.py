"""Independent Green-first conjugacy and fixed-source upper audits."""

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def inversions(y):
    return sum(y[i]>y[j] for i in range(len(y)) for j in range(i+1,len(y)))


def check(h):
    data=orbit(h)
    physical=sorted(data['input'])
    M=max(physical)
    _,_,H=birth(M+1)
    actual=data['input'].copy()
    wire=data['input'].copy()
    y=list(range(h))
    R=negative_gates=extra=green_count=green_weight=0
    positive_swaps=negative_swaps=plus=minus=0
    audits=0
    for q in pratt_word(M+1):
        if q<=h:
            continue
        greens=[]
        for node in data['nodes']:
            if q>node['cut']:
                for t in node['T']:
                    if t and H[t]==q:
                        greens.append(M-node['off']-t)
        assert len(greens)==len(set(greens))
        endpoints=[u for v in greens for u in (v,v+q)]
        assert len(endpoints)==len(set(endpoints))
        greens=set(greens)
        for u in greens:
            assert actual[u]>actual[u+q]
            actual[u],actual[u+q]=actual[u+q],actual[u]
            wire[u],wire[u+q]=wire[u+q],wire[u]
            green_count+=1
            green_weight+=q
        for u in physical:
            if u+q not in actual or u in greens:
                continue
            v=u+q
            i,j=wire[u],wire[v]
            if i>j:
                negative_gates+=1
                R+=i-j
            assert actual[u]==y[i] and actual[v]==y[j]
            if actual[u]>actual[v]:
                before=inversions(y)
                y[i],y[j]=y[j],y[i]
                change=inversions(y)-before
                if i<j:
                    assert change<=-1
                    positive_swaps+=1
                    plus-=change
                else:
                    assert 1<=change<=2*(i-j)-1
                    negative_swaps+=1
                    minus+=change
                actual[u],actual[v]=actual[v],actual[u]
                extra+=1
            audits+=1
        expected=data['snapshots'][next(i for i,s in enumerate(data['snapshots'])
                                        if s['q']==q)]['after']
        assert actual=={u:r for r,u in expected.items()}
    final=inversions(y)
    assert final==minus-plus
    assert extra==positive_swaps+negative_swaps
    assert extra<=negative_gates+minus-final<=2*R-final
    assert green_count==data['certificate']
    assert green_weight==data['weighted_certificate']
    assert len(data['swaps'])==green_count+extra
    return R,negative_gates,extra,audits,data['certificate']


def main():
    cases=audits=0
    for h in pratt_word(145):
        if h==1:
            continue
        *_,aa,C=check(h)
        cases+=1
        audits+=aa
    assert check(64)[:3]==(8,6,6)
    assert check(128)[:3]==(18,10,10)
    large=check(243)
    assert large[0]==1397 and large[2]==57 and large[4]==741
    assert large[0]>large[4]
    print(f'PASS: {cases} complete recursive inputs and {audits} nongreen '
          'gate audits; Green-first conjugacy, exact moving inversions, fixed-source upper')
    print('R_243 > C_243 refutes that stronger finite bound; no asymptotic source claim.')


if __name__=='__main__':
    main()
