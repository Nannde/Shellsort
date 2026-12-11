"""Exact actual-input audit of prefix-compatible ascending routers."""
import itertools,json,random
from pathlib import Path
from verify_agent_multigeneration_lane_router_61 import tracepass


def labels(H,L):
    return {**{i:2*L-1-2*i for i in range(L)},
            **{H+i:2*L-2-2*i for i in range(L)}}


def semigroup(prefix,n):
    reachable={0}
    for t in range(1,n):
        if any(t-g in reachable for g in prefix if g<=t):reachable.add(t)
    return reachable-{0}


def realization(H,L,prefix):
    n=H+L;required=labels(H,L)
    arcs={(i,i+g) for g in prefix for i in range(n-g)}
    ordered=sorted(required,key=required.get)
    arcs.update(zip(ordered,ordered[1:]))
    remaining=set(range(n));order=[]
    while remaining:
        ready=sorted(v for v in remaining if not any(u in remaining and w==v for u,w in arcs))
        if not ready:return None
        v=ready[0];remaining.remove(v);order.append(v)
    x=[0]*n
    for rank,pos in enumerate(order):x[pos]=rank
    return x


def component_edges(x,ranklabel):
    pos={ranklabel[rank]:i for i,rank in enumerate(x) if rank in ranklabel}
    return {a for a in range(len(ranklabel)-1) if pos[a+1]<pos[a]}


def execute(H,L,prefix,x,padding):
    n=H+L;x=x+list(range(n,n+padding));req=labels(H,L)
    ranklabel={x[pos]:label for pos,label in req.items()}
    for g in prefix:
        y,z=tracepass(x,g);assert y==x and z['w']==0
    d=b=0
    for j in range(L):
        for i in range(L):
            assert ranklabel[x[i]]==2*L-1-2*i-min(j,L-i)
            assert ranklabel[x[H+i]]==2*L-2-2*i+min(j,i+1)
        out,z=tracepass(x,H+j)
        assert z['w']==L-j
        assert {(u,v) for u,v,a,lower in z['events']}=={(i,H+i+j) for i in range(L-j)}
        born=set()
        for u,v,upper,lower in z['events']:
            before=component_edges(x,ranklabel)
            a=ranklabel[upper];c=ranklabel[lower]
            assert a==c+1
            x[u],x[v]=x[v],x[u]
            after=component_edges(x,ranklabel)
            birth=after-before;death=before-after
            assert death=={c} and not death&born
            born|=birth;d+=len(death);b+=len(birth)
        assert x==out
    assert d==L*(L+1)//2 and b==d+L-2
    assert len(component_edges(x,ranklabel))==2*L-2
    return d


def main():
    rng=random.Random(61191);graphs=feasible=prefixes=events=small=0
    for H in range(1,9):
        for L in range(1,H+1):
            n=H+L;options={(),*( (g,) for g in range(1,n))}
            options.update(itertools.combinations(range(1,n),2))
            if n<=8:
                options.update(tuple(g for g in range(1,n) if mask>>(g-1)&1) for mask in range(1<<(n-1)))
            for prefix in sorted(options):
                forbidden=set(range(1,L))|set(range(H,H+L))
                compatible=not semigroup(prefix,n)&forbidden
                x=realization(H,L,prefix)
                assert (x is not None)==compatible;graphs+=1
                if not compatible:continue
                p=list(prefix);rng.shuffle(p)
                p.extend((n+1,n+2))
                cost=execute(H,L,p,x,3)
                feasible+=1;prefixes+=len(p);events+=cost
    for L in range(1,33):
        H=3*L;n=4*L
        x=[L+v for v in range(2*L-1,0,-2)]+list(range(L))+list(range(3*L,4*L))+[L+v for v in range(2*L-2,-1,-2)]
        assert sorted(x)==list(range(n))
        assert execute(H,L,[2*L],x,0)==L*(L+1)//2
        small+=1
    result=dict(prefix_constraint_graphs=graphs,feasible_same_input_routers=feasible,
                actual_inert_prefix_passes=prefixes,actual_selected_successful_events=events,
                explicit_smaller_prefix_family_sizes=small,all_checks_passed=True)
    Path('scratch-agent-ascending-prefix-router-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))

if __name__=='__main__':main()
