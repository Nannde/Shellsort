from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth,pratt_word

def audit(h):
    band=sorted(affine_band(h));M=max(band);_,_,H=birth(M+1)
    cuts=[];order=[];G={}
    def rec(T,c,off):
        cuts.append(c);order.append(off);groups={}
        for t in T:
            if t:groups.setdefault(H[t],[]).append(t)
        for q,L in sorted(groups.items(),reverse=True):
            G.setdefault(q,set()).update(M-off-t for t in L)
            rec([t-q for t in L],q,off+q)
    rec([M-u for u in band],h,0)
    actual={M-t:r for r,t in enumerate(order)}
    maximum=0;long=None;dead=live=0
    for q in pratt_word(M+1):
        if q<=h:continue
        for u in band:
            v=u+q
            if v in actual and actual[u]>actual[v]:
                a,b=actual[u],actual[v]
                assert q<=cuts[a]
                if u not in G.get(q,set()):
                    if q<=cuts[b]:
                        dead+=1;maximum=max(maximum,q)
                        if q>=2*h and long is None:long=(q,u,v,a,b,cuts[a],cuts[b])
                    else:live+=1
                actual[u],actual[v]=actual[v],actual[u]
    return dict(h=h,maximum_retired_gap=maximum,counter=long,retired_extra=dead,live_extra=live)

if __name__=='__main__':
    for h in (1024,19683):print(audit(h),flush=True)
