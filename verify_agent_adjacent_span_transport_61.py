"""Exact actual adjacent-lineage span transport and pass compression audit."""
import itertools,json
from pathlib import Path


def spans(x):
    p=[0]*len(x)
    for i,v in enumerate(x):p[v]=i
    return p,{t:p[t]-p[t+1] for t in range(len(x)-1) if p[t+1]<p[t]}


def event(x,i,j):
    a,b=x[i],x[j];n=len(x);g=j-i;assert a>b
    p,old=spans(x)
    outward=set();inward=set()
    if a+1<n and p[a+1]<i:outward.add(a)
    if b>0 and p[b-1]>j:outward.add(b-1)
    if a-b>1:
        if p[a-1]>j:inward.add(a-1)
        if p[b+1]<i:inward.add(b)
    x[i],x[j]=b,a;_,new=spans(x)
    born=set(new)-set(old);dead=set(old)-set(new)
    for t in set(new)&set(old):
        delta=new[t]-old[t]
        assert delta==(g if t in outward else -g if t in inward else 0)
    assert outward<=set(new)&set(old) and inward<=set(new)&set(old)
    assert all(new[t]<g for t in born)
    assert all(old[t]<=g for t in dead)
    bs=sum(new[t] for t in born);ds=sum(old[t] for t in dead)
    og=g*len(outward);ig=g*len(inward)
    assert sum(new.values())-sum(old.values())==bs-ds+og-ig
    return len(born),len(dead),bs,ds,og,ig


def main():
    cases=0
    for n in range(2,7):
        for x in itertools.permutations(range(n)):
            for i in range(n):
                for j in range(i+1,n):
                    if x[i]>x[j]:event(list(x),i,j);cases+=1
    moves=0
    for k in range(2,65):
        n=2*k;x=list(range(k,n))+list(range(k));B=D=BS=DS=O=I=0
        word=(k,)+tuple(h for h in range(n-1,1,-1) if h!=k)+(1,)
        prefixcost=total=0
        for h in word:
            for end in range(h,n):
                j=end
                while j>=h and x[j-h]>x[j]:
                    if h==k:
                        t=prefixcost
                        expected=[i if i<t else k+i if i<k else i if i<k+t else i-k for i in range(n)]
                        assert x==expected
                    b,d,bs,ds,o,ii=event(x,j-h,j)
                    B+=b;D+=d;BS+=bs;DS+=ds;O+=o;I+=ii
                    total+=1
                    if h==k:prefixcost+=1
                    j-=h
        assert x==list(range(n)) and prefixcost==total==k
        assert (B,D,BS,DS,O,I)==(k-1,k,(k-1)**2,k*(k-1),0,k)
        moves+=total
    result=dict(exact_inverted_swap_vectors=cases,compression_family_sizes=63,
                actual_fullword_compression_moves=moves,all_checks_passed=True)
    Path('scratch-agent-adjacent-span-transport-compression-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
