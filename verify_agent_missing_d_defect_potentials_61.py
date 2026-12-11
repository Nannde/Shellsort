"""Exact weighted d-defect birth search under retained p/h sortedness."""
import json,random
from pathlib import Path

def insertion(x,g):
    out=x[:];moves=span=0
    for i in range(g,len(out)):
        key=out[i];j=i
        while j>=g and out[j-g]>key:
            moves+=1;span+=out[j-g]-key;out[j]=out[j-g];j-=g
        out[j]=key
    return out,moves,span

def sorted_at(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))

def extension(rng,n,p,h):
    pred=[int(i>=p)+int(i>=h) for i in range(n)]
    ready=[i for i,v in enumerate(pred) if not v];out=[0]*n
    for rank in range(n):
        k=rng.randrange(len(ready));i=ready[k];ready[k]=ready[-1];ready.pop();out[i]=rank
        for g in (p,h):
            j=i+g
            if j<n:
                pred[j]-=1
                if not pred[j]:ready.append(j)
    return out

def metrics(x,d):
    I=S=P=T=0
    for i,a in enumerate(x):
        for j in range(i+d,len(x),d):
            z=a-x[j]
            if z>0:
                lag=(j-i)//d;I+=1;S+=z;P+=lag;T+=lag*z
    return dict(count=I,rank_span=S,position_span=P,mixed_span=T,
                total_energy=sum((a-i)**2 for i,a in enumerate(x)))

def main():
    rng=random.Random(2026101166);rows=[];witnesses={};passes=0
    for d in (4,8,16):
        M=32*d;p0=M+1;h=M-d+3;n=3*M+2*d
        births={k:0 for k in ('count','rank_span','position_span','mixed_span')};maxratios={k:1 for k in births}
        for trial in range(100):
            x=extension(rng,n,p0,h);p=p0
            for q in range(M-2*d+1,M//2,-d):
                assert sorted_at(x,p) and sorted_at(x,h) and 3*q-h>=2*(p-q)
                before=metrics(x,d);out,W,Sq=insertion(x,q);after=metrics(out,d)
                assert before['total_energy']-after['total_energy']==2*q*Sq
                assert sorted_at(out,p) and sorted_at(out,h)
                for key in births:
                    if after[key]>before[key]:
                        births[key]+=1;ratio=after[key]/max(1,before[key]);maxratios[key]=max(maxratios[key],ratio)
                        if key not in witnesses:witnesses[key]=dict(d=d,n=n,p=p,h=h,q=q,x=x,out=out,
                                      before=before,after=after,moves=W,q_rank_span=Sq)
                x=out;p=q;passes+=1
        rows.append(dict(d=d,n=n,passes=passes,birth_passes=births,maximum_birth_ratios=maxratios));print(rows[-1],flush=True)
    audit=dict(seed=2026101166,retained_p_h_sorted=True,d_sorted_not_assumed=True,
               passes=passes,rows=rows,first_birth_witnesses=witnesses)
    Path('scratch-agent-missing-d-defect-potentials-audit-61.json').write_text(json.dumps(audit,indent=2))
    print({k:v for k,v in audit.items() if k not in ('rows','first_birth_witnesses')},flush=True)

if __name__=='__main__':main()
