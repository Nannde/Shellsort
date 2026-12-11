from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph

def check(h):
    data=orbit(h);phases,f=green_wire_graph(data)
    final_index={w:k for k,w in enumerate(sorted(f,key=f.get))}
    parent=list(range(h));lo=list(range(h));hi=list(range(h))
    def find(w):
        while parent[w]!=w:parent[w]=parent[parent[w]];w=parent[w]
        return w
    source=backward=possible=0
    for q,phase in phases.items():
        for i,j in phase['edges']:
            a,b=find(i),find(j)
            if hi[a]<=lo[b]:continue
            possible+=1
            if f[i]>f[j]:
                backward+=1
                source+=min(final_index[i]-final_index[j],hi[a]-lo[b])
            if a!=b:
                parent[b]=a;lo[a]=min(lo[a],lo[b]);hi[a]=max(hi[a],hi[b])
    comps={}
    for w in range(h):comps.setdefault(find(w),[]).append(w)
    minimum={}
    for comp in comps.values():
        for p,r in zip(sorted(f[w] for w in comp),sorted(comp)):minimum[r]=p
    K=sum(f[a]>f[b] for a in range(h) for b in range(a+1,h))
    low=sum(minimum[a]>minimum[b] for a in range(h) for b in range(a+1,h))
    terminal=data['snapshots'][-1]['after']
    V=sum(terminal[a]>terminal[b] for a in range(h) for b in range(a+1,h))
    E=sum(not e['green'] for e in data['swaps'])
    assert E<=K-low+2*source
    return dict(h=h,C=data['certificate'],E=E,K0=K,Kact=low,Rf=source,Nf=backward,possible=possible,U=K-low+2*source,V=V)

if __name__=='__main__':
    for h in (64,243,729,1024):print(check(h),flush=True)
