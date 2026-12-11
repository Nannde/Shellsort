"""Exact both-retired-anchor negative activations and actual-source audits."""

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
        inverted=[u for u in band if u+q in actual and actual[u]>actual[u+q]]
        ends=[v for u in inverted for v in (u,u+q)]
        assert len(ends)==len(set(ends))
        assert green<=set(inverted)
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
        assert all(actual[u]<actual[u+q] for u in band if u+q in actual)
    final=inversions(y);assert E<=2*A-final
    boundary=[];s=0
    for d in diff[:-1]:s+=d;boundary.append(s)
    assert sum(boundary)==A
    return dict(h=h,C=sum(depth),E=E,A=A,N=N,N_gates=N_gates,
                final=final,event=event,max_boundary=max(boundary))

if __name__=='__main__':
    small=audit(243)
    two=audit(1024,(2187,2968,5155,259,252))
    three=audit(19683,(65536,128259,193795,290,286))
    assert small['A']==1023>small['C']==741
    for result,multiple in ((two,2),(three,3)):
        e=result['event']
        assert e is not None and e['negative']
        assert e['q']<=e['cut_a'] and e['q']<=e['cut_b']
        assert e['q']>=multiple*result['h']
    assert three['N']==8733 and three['A']==11254434
    assert three['final']==17863350 and three['E']==9882
    print('PASS: two exact both-retired-anchor long negative activations')
    for result in (small,two,three):print(result)
    print('A_243>C_243; no asymptotic A_h or negative-activation count claim.')
