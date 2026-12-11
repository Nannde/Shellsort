"""Root finite check of COMMON-input multiband periodic coupling.
Small exact diagnostic of the transfer identity, not a persistence theorem.
"""
import bisect,json,math,hashlib
from pathlib import Path
from verify_agent_affine_closed_cost_61 import closed
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed

def finite_pass(x,q):
    n=len(x);W=0
    for start in range(min(q,n)):
        chain=x[start:n:q];seen=[]
        for value in chain:
            j=bisect.bisect_right(seen,value);W+=len(seen)-j
            seen.insert(j,value)
        x[start:n:q]=seen
    return W

def main():
    N=131072;d=4;m0=512;r=8;v=reflection_source(m0,d);V=max(map(abs,v))
    raw=[i+v[i%d] for i in range(N)]
    ordered=sorted(raw);assert len(set(ordered))==N
    rank={key:a for a,key in enumerate(ordered)}
    x=[rank[key] for key in raw]
    word=[]
    for m in (m0,m0//2):
        regular=[]
        for j in range(r):
            first,count=allowed(m,r,d,j);regular.append(first+d*(count//2))
        word.extend(sorted(regular+[m-1,3*m//4,m//2],reverse=True))
    T=len(word);margin=4*T*V+2*V
    periods=(N-2*margin)//d-2;assert periods>0
    rows=[];W=0;periodicL=0
    for index,q in enumerate(word,1):
        out,L,S=closed(v,q);paid=finite_pass(x,q);W+=paid;periodicL+=L
        assert paid>=periods*L
        live=4*index*V
        for p in range(live,N-live):
            expected=p+out[p%d]
            assert x[p]==rank[expected],(index,q,p,x[p],rank[expected])
        v=out;rows.append(dict(q=q,finite_moves=paid,periodicL=L))
    result=dict(all_checks_passed=True,N=N,d=d,m0=m0,r=r,
                r_is_diagnostic_not_registered=True,passes=T,V0=V,
                common_complete_periods=periods,total_moves=W,
                periodic_L=periodicL,common_input_lower=periods*periodicL,
                rows=rows,scope='finite transfer check; no general periodic reserve')
    Path('scratch-root-affine-common-input-transfer-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in result.items() if key!='rows'}))

if __name__=='__main__':main()
