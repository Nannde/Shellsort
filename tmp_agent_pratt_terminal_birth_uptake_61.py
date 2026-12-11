from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth,pratt_word

def audit(h):
    physical=sorted(affine_band(h));M=max(physical);_,_,H=birth(M+1)
    order=[];G={}
    def rec(T,c,off):
        order.append(off);groups={}
        for t in T:
            if t:groups.setdefault(H[t],[]).append(t)
        for q,L in sorted(groups.items(),reverse=True):
            G.setdefault(q,set()).update(M-off-t for t in L)
            rec([t-q for t in L],q,off+q)
    rec([M-u for u in physical],h,0)
    initial={M-t:r for r,t in enumerate(order)};skeleton=dict(initial)
    for q,green in sorted(G.items(),reverse=True):
        for u in green:skeleton[u],skeleton[u+q]=skeleton[u+q],skeleton[u]
    final_slot={w:p for p,w in skeleton.items()};terminal_order=sorted(final_slot,key=final_slot.get)
    index={w:k for k,w in enumerate(terminal_order)}
    y=list(terminal_order);actual=dict(initial);wire=dict(initial);born={};births=deaths=transfers=backwards=extras=0
    death_events=[]
    for q in pratt_word(M+1):
        if q<=h:continue
        green=G.get(q,set())
        for u in green:
            v=u+q;assert actual[u]>actual[v]
            actual[u],actual[v]=actual[v],actual[u];wire[u],wire[v]=wire[v],wire[u]
        for u in physical:
            v=u+q
            if u in green or v not in actual or actual[u]<actual[v]:continue
            extras+=1;i,j=wire[u],wire[v];k,l=index[i],index[j];a,b=actual[u],actual[v]
            assert y[k]==a and y[l]==b
            removed=[];added=[];new=[]
            if k<l:
                killed=[(a,b)]
                for c in y[k+1:l]:
                    if b<c<a:killed.extend(((a,c),(c,b)))
                    elif c<b:removed.append((a,c));added.append((b,c))
                    else:removed.append((c,b));added.append((c,a))
                for pair in killed:
                    if pair in born:
                        source=born.pop(pair);deaths+=1
                        if len(death_events)<4:death_events.append((q,u,v,a,b,pair,source))
            else:
                backwards+=1;new=[(a,b)]
                for c in y[l+1:k]:
                    if b<c<a:new.extend(((a,c),(c,b)))
                    elif c<b:removed.append((b,c));added.append((a,c))
                    else:removed.append((c,a));added.append((c,b))
            moved=[born.pop(pair,None) for pair in removed]
            for pair,source in zip(added,moved):
                if source is not None:
                    assert pair not in born;born[pair]=source;transfers+=1
            for pair in new:
                assert pair not in born
                born[pair]=(q,u,v,a,b);births+=1
            y[k],y[l]=y[l],y[k];actual[u],actual[v]=actual[v],actual[u]
    assert births==deaths+len(born)
    positions={r:k for k,r in enumerate(y)}
    assert all(positions[a]<positions[b] for a,b in born)
    return dict(h=h,C=sum(len(L) for green in G.values() for L in [green]),extras=extras,
                backward_swaps=backwards,births=births,paid=deaths,survivors=len(born),transfers=transfers,death_events=death_events)

if __name__=='__main__':
    for h in (1024,6561,19683,59049):print(audit(h),flush=True)
