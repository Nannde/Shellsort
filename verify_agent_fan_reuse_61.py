"""Finite fan materialization for alpha>=1 q-inversions."""
import hashlib, itertools, json, random
from collections import Counter
from pathlib import Path


def sorted_at(x,g): return all(x[i]<=x[i+g] for i in range(len(x)-g))
def insertion(x,g):
    y=x[:];m=0
    for i in range(g,len(y)):
        z=y[i];j=i
        while j>=g and y[j-g]>z:y[j]=y[j-g];j-=g;m+=1
        y[j]=z
    return y,m


def fans(x,d,p,h,q,s=3):
    A=s*q-h; out=[]
    for i in range(len(x)):
        for t in range(1,(len(x)-1-i)//q+1):
            v=i+t*q
            if x[i]<=x[v]: continue
            k,j=divmod(t,s); num=k*A-j*(p-q)
            assert num%d==0; alpha=num//d
            if alpha<1: continue
            u=i+k*h+j*p
            assert u<v and x[u]>x[v]
            pairs=[]
            for ell in range(1,alpha):
                z=u+ell*d
                if x[z]<x[u]: pair=(u,z)
                else:
                    assert x[z]>=x[u]>x[v]; pair=(z,v)
                pairs.append(pair)
            pairs.append((u,v)); out.append(dict(i=i,v=v,t=t,j=j,k=k,alpha=alpha,u=u,pairs=pairs))
    return out


def trial(x,d,p,h,q):
    assert sorted_at(x,p) and sorted_at(x,h)
    fs=fans(x,d,p,h,q); C=Counter(pair for f in fs for pair in f['pairs'])
    return dict(N=len(x),d=d,p=p,h=h,q=q,targets=len(fs),total_fan_witnesses=sum(len(f['pairs']) for f in fs),
        max_reuse=max(C.values(),default=0),reuse_hist=Counter(C.values()),fans=fs)


def main():
    rng=random.Random(2026101201); rows=[]
    params=[(4,17,15,13),(4,41,39,37),(8,25,19,17)]
    for d,p,h,q in params:
        for _ in range(400):
            N=max(p,h,q)+rng.randrange(1,80);x=list(range(N));rng.shuffle(x);x,_=insertion(x,p);x,_=insertion(x,h)
            if sorted_at(x,p) and sorted_at(x,h): rows.append(trial(x,d,p,h,q))
    audit=dict(all_checks_passed=True,scope='finite retained p/h-sorted fan materialization; no asymptotic coefficient claim',
        fine_condition='A=3q-h >= 2(p-q)',params=params,rows=len(rows),
        maximum_reuse=max((r['max_reuse'] for r in rows),default=0),
        maximum_alpha=max((max((f['alpha'] for f in r['fans']),default=0) for r in rows),default=0),
        fan_statement='Each alpha>=1 target contributes alpha distinct same-d residue pairs; only cross-target fan reuse remains open.')
    out='scratch-agent-fan-reuse-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2,default=list))
    print(json.dumps(dict(output=out,rows=len(rows),max_reuse=audit['maximum_reuse'],max_alpha=audit['maximum_alpha'],sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
