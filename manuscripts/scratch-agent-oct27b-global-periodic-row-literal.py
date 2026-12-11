"""Independent finite ordinary verification of common periodic row sources."""
import importlib.util
import json

spec=importlib.util.spec_from_file_location('fresh_sf','scratch-agent-oct27b-global-single-far.py')
sf=importlib.util.module_from_spec(spec);spec.loader.exec_module(sf)


def v_at(F,p):
    q,r=divmod(p,len(F));return q*len(F)+F[r]


def fold(F,g,ell):
    H=len(F);out=[0]*H;incoming=[0]*H
    for r in range(H):
        assert v_at(F,r+2*g)>F[r] and v_at(F,r+ell*g)>F[r]
        for k in range(1,ell,2):
            if F[r]>v_at(F,r+k*g):
                out[r]+=1;incoming[(r+k*g)%H]+=1
    nxt=[None]*H
    for r in range(H):
        assert not out[r]*incoming[r]
        dest=r+g*(out[r]-incoming[r]);q,s=divmod(dest,H)
        assert nxt[s] is None
        nxt[s]=F[r]-q*H
    assert len({x%H for x in nxt})==H
    return nxt,sum(out)


def verify(h,t,stats):
    p=sf.construct(h,[t]);H=1<<h;ell=(1<<t)+3;U=(ell-1)//2
    F=[-(H-1)*r for r in range(H)]
    radius=3*U*sum(m[2] for m in p['modules'])
    n=((4*radius)//H+8)*H
    raw=[v_at(F,i) for i in range(n)]
    assert sf.held(raw,H) and sf.held(raw,H+1)
    ranks={x:i for i,x in enumerate(sorted(raw))}
    actual=[ranks[x] for x in raw]
    inverse=sorted(raw)
    assert sorted(actual)==list(range(n))
    for gap in (H,H+1):
        stats['paid_inert_entry_total']+=sum(sf.rawpass(actual,gap))
    R=0;fees=[0,0,0];certified=0
    for j,v,g,nxt,prev,far,le,depth in p['modules']:
        assert sf.held(actual,2*g) and sf.held(actual,ell*g)
        nextF,periodcost=fold(F,g,ell)
        start=((R+H-1)//H)*H
        end=((n-R-(ell-2)*g)//H)*H
        periods=max(0,(end-start)//H)
        lower=periods*periodcost
        fee=sf.rawpass(actual,g)
        assert fee[0]>=lower
        fees=[a+b for a,b in zip(fees,fee)]
        certified+=lower
        R+=3*U*g
        for i in range(((R+H-1)//H)*H,((n-R)//H)*H):
            assert inverse[actual[i]]==v_at(nextF,i)
            stats['central_values_checked']+=1
        stats['actual_direct_macros']+=1
        F=nextF
    stats['finite_histories']+=1
    stats['actual_moves']+=fees[0]
    stats['comparisons']+=fees[1]
    stats['scans']+=fees[2]
    stats['same_history_certified_moves']+=certified
    return dict(h=h,t=t,n=n,actual_moves=fees[0],same_history_lower=certified)


def main():
    stats=dict(finite_histories=0,actual_direct_macros=0,actual_moves=0,
               comparisons=0,scans=0,same_history_certified_moves=0,
               central_values_checked=0,paid_inert_entry_total=0,
               independent_cpp_nodes=0)
    cases=[verify(h,3,stats) for h in (3,4,5,6,8)]
    for h in (8,9,10,20):
        filename=('scratch-agent-oct27b-global-periodic-row-h'+str(h)+
                  ('-t3' if h==20 else '')+'-audit.json')
        p=json.load(open(filename));F=p['F']
        assert sorted(x%(1<<h) for x in F)==list(range(1<<h))
        total=0
        for g,cost in zip(p['gaps'],p['node_costs']):
            F,actualcost=fold(F,g,p['ell'])
            assert actualcost==cost
            total+=actualcost;stats['independent_cpp_nodes']+=1
        assert total==p['best_cost_per_period']
    result=dict(stats=stats,cases=cases,status='all checks passed')
    with open('scratch-agent-oct27b-global-periodic-row-literal-audit.json','w') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
