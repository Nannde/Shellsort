from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth,pratt_word

def inversions(values):
    bit=[0]*(len(values)+1);out=0
    for seen,value in enumerate(values):
        k=value+1;smaller=0
        while k:smaller+=bit[k];k-=k&-k
        out+=seen-smaller
        k=value+1
        while k<len(bit):bit[k]+=1;k+=k&-k
    return out

def audit(h,target=None):
    band=sorted(affine_band(h));M=max(band);_,_,H=birth(M+1)
    cuts=[];order=[];G={};depth=[]
    def rec(T,c,off,level):
        cuts.append(c);order.append(off);depth.append(level);groups={}
        for t in T:
            if t:groups.setdefault(H[t],[]).append(t)
        for q,L in sorted(groups.items(),reverse=True):
            G.setdefault(q,set()).update(M-off-t for t in L)
            rec([t-q for t in L],q,off+q,level+1)
    rec([M-u for u in band],h,0,0)
    actual={M-t:r for r,t in enumerate(order)};wire=dict(actual)
    N_gates=0;A=N=E=0;diff=[0]*(h+1);event=None;y=list(range(h))
    for q in pratt_word(M+1):
        if q<=h:continue
        green=G.get(q,set())
        for u in green:
            v=u+q;assert actual[u]>actual[v]
            actual[u],actual[v]=actual[v],actual[u]
            wire[u],wire[v]=wire[v],wire[u]
        for u in band:
            v=u+q
            if u in green or v not in actual:continue
            i,j=wire[u],wire[v];a,b=actual[u],actual[v]
            N_gates+=i>j
            if a>b:
                E+=1
                if i>j:
                    N+=1;A+=a-b;diff[b]+=1;diff[a]-=1
                if target==(q,u,v,a,b):
                    event=dict(q=q,u=u,v=v,a=a,b=b,cut_a=cuts[a],cut_b=cuts[b],wire_i=i,wire_j=j,negative=i>j)
                actual[u],actual[v]=actual[v],actual[u]
                y[i],y[j]=y[j],y[i]
    final=inversions(y);assert E<=2*A-final
    boundary=[];s=0
    for d in diff[:-1]:s+=d;boundary.append(s)
    assert sum(boundary)==A
    violations=[(r,boundary[r],depth[r],depth[r+1]) for r in range(h-1) if boundary[r]>depth[r]+depth[r+1]]
    return dict(h=h,C=sum(depth),E=E,A=A,N=N,N_gates=N_gates,final=final,event=event,max_boundary=max(boundary),depth_violation=violations[:3])

if __name__=='__main__':
    for h,t in ((243,None),(1024,(2187,2968,5155,259,252)),(19683,(65536,128259,193795,290,286))):
        print(audit(h,t),flush=True)
