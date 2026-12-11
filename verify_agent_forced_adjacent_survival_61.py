"""Exact small positive forced-survival audit."""
import itertools,json
from pathlib import Path
from verify_agent_adjacent_rank_regeneration_61 import edges


def fullpass(values,h):
    x=list(values);n=len(x)
    pairs=[(x[i],x[j]) for i in range(n) for j in range(i+h,n,h) if x[i]>x[j]]
    rho=max((a-b for a,b in pairs),default=0)
    initial=edges(x);death={t:0 for t in initial};w=0
    for end in range(h,n):
        j=end
        while j>=h and x[j-h]>x[j]:
            old=edges(x);a,b=x[j-h],x[j]
            assert a-b<=rho
            x[j-h],x[j]=b,a;new=edges(x)
            if rho<=1:
                assert old-new=={b}
                for t in old-new:
                    if t in death:death[t]+=1
            w+=1;j-=h
    assert w==len(pairs)
    if rho<=1:
        p=[values.index(t) for t in range(n)]
        for t in initial:
            same=(p[t]-p[t+1])%h==0
            assert death[t]==int(same)
            assert (t in edges(x))==(not same)
    inv=lambda a:sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
    if rho:
        assert inv(values)-inv(x)<=(2*rho-1)*w
    return x,w,rho


def matchings(pair_edges):
    """All disjoint edge sets; finite graph audit, no permutation search."""
    def visit(k,used,picked):
        if k==len(pair_edges):
            yield tuple(picked);return
        yield from visit(k+1,used,picked)
        u,v=pair_edges[k]
        if u not in used and v not in used:
            yield from visit(k+1,used|{u,v},picked+[(u,v)])
    yield from visit(0,set(),[])


def contracted_ranks(vertices,q,chosen):
    blocks=[tuple(e) for e in chosen]
    paired={u for e in chosen for u in e}
    blocks.extend((u,) for u in vertices if u not in paired)
    owner={u:b for b,block in enumerate(blocks) for u in block}
    arcs={(owner[u],owner[v]) for u in vertices for v in vertices if v-u>q}
    assert all(a!=b for a,b in arcs)
    order=[];remaining=set(range(len(blocks)))
    while remaining:
        ready=sorted(b for b in remaining if not any(a in remaining and c==b for a,c in arcs))
        assert ready,"Contracted forward-order graph has a cycle"
        b=ready[0];order.append(b);remaining.remove(b)
    ranks={};next_rank=0
    for b in order:
        block=blocks[b]
        if len(block)==2:
            u,v=block;ranks[u]=next_rank+1;ranks[v]=next_rank
        else:ranks[block[0]]=next_rank
        next_rank+=len(block)
    assert sorted(ranks.values())==list(range(len(vertices)))
    assert all(ranks[u]<ranks[v] for u in vertices for v in vertices if v-u>q)
    assert all(ranks[u]==ranks[v]+1 for u,v in chosen)
    return ranks


def audit_contraction():
    graphs=maximum_graphs=actual_targets=0
    for mask in range(1,1<<8):
        vertices=tuple(i for i in range(8) if mask>>i&1)
        for q in range(1,8):
            pair_edges=tuple((u,u+q) for u in vertices if u+q in vertices)
            options=list(matchings(pair_edges))
            capacity=max(map(len,options))
            for chosen in options:
                ranks=contracted_ranks(vertices,q,chosen);graphs+=1
                if len(chosen)!=capacity:continue
                inverted={(u,v) for u in vertices for v in vertices
                          if v>u and (v-u)%q==0 and ranks[u]>ranks[v]}
                assert inverted==set(chosen)
                maximum_graphs+=1
                # Only a full interval uses this routine as an actual pass audit.
                if vertices!=tuple(range(len(vertices))) or q>=len(vertices):continue
                x=[ranks[u] for u in vertices]
                for h in range(len(vertices)-1,q,-1):
                    x,w,rho=fullpass(x,h);assert w==0
                x,w,rho=fullpass(x,q)
                assert w==capacity and rho<=1
                actual_targets+=1
    return dict(contracted_matching_graphs=graphs,maximum_matching_graphs=maximum_graphs,
                full_interval_actual_target_entries=actual_targets)


def main():
    stages=protected=0
    for n in range(2,8):
        for x in itertools.permutations(range(n)):
            for h in range(1,n):
                y,w,rho=fullpass(x,h);stages+=1
                if rho<=1:protected+=1
    for m in range(1,33):
        n=6*m;x=[v+6*r for r in range(m) for v in (1,0,3,4,2,5)]
        initial=edges(x)
        protected_edges={6*r for r in range(m)}
        word=tuple(range(n-2,3,-2))+(2,1)
        cost=[]
        for h in word:
            x,w,rho=fullpass(x,h);cost.append(w)
            if h>2:assert w==0
            if h==2:
                assert w==m and rho==1
                assert protected_edges<=edges(x)
                assert edges(x)==protected_edges|{6*r+3 for r in range(m)}
                assert x==[v+6*r for r in range(m) for v in (1,0,2,4,3,5)]
            if h==1:assert w==2*m and rho==1
        assert sum(cost)==3*m and x==list(range(n))
    result=dict(fullpass_entries=stages,rankcap_one_survival_entries=protected,
                analytic_active_window_sizes=32,all_checks_passed=True)
    result.update(audit_contraction())
    Path('scratch-agent-forced-adjacent-survival-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
