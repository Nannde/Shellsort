"""Actual rank-ideal diagnostic for a possible boundary-loss refinement.

No old verifier or theorem bytes modified. Finite extrema are diagnostics,
not a general all-k theorem or the final Shellsort complexity optimum.
"""
from pathlib import Path
import json


def compute(k):
    n=4*k;full=(1<<n)-1
    even=sum(1<<i for i in range(0,n,2));odd=full^even
    first=(1<<(2*k))-1;second=full^first
    pred=[0]*n
    for i in range(2*k,n):
        r=i-2*k;pred[i]=1<<r
        if r:pred[i]|=1<<(r-1)
    layers=[even&first,even&second,odd&first,odd&second]
    dp={0:0};parent={};states=edges=0
    for rank in range(n):
        nxt={}
        for mask,value in dp.items():
            a,b,c,d=[(mask&z).bit_count() for z in layers]
            E=a+b;O=c+d
            remain=full^mask
            while remain:
                bit=remain&-remain;remain-=bit;i=bit.bit_length()-1
                if pred[i]&mask!=pred[i]:continue
                parity=i%2
                S=max(O-E,0) if parity==0 else max(E-O-1,0)
                C=b if i<2*k and parity==0 else d if i<2*k else 0
                penalty=int(parity==0 and ((0<i<2*k and mask&1) or
                                           (i>2*k and mask&(1<<(2*k)))))
                cost=S+C-penalty;new=mask|bit;v=value+cost
                if new not in nxt or v>nxt[new]:
                    nxt[new]=v;parent[new]=(mask,i)
                edges+=1
            states+=1
        dp=nxt
    seq=[];mask=full
    while mask:
        previous,i=parent[mask];seq.append(i);mask=previous
    seq=seq[::-1]
    x=[None]*n
    for rank,i in enumerate(seq):x[i]=rank
    assert all(x[i]<x[i+g] for g in [2*k,2*k+1] for i in range(n-g))
    target=(3*k*k+k)//2
    return dict(k=k,n=n,maximum=dp[full],target=target,states=states,edges=edges,
                originalInput=x,rankTokenWord=seq,
                scope='Finite exact original rank-ideal maximum of S+C minus only A0/B0 order losses; not all-k proof.')


def main():
    rows=[]
    for k in range(1,7):
        row=compute(k);rows.append(row)
        Path('scratch-root-nondivisor-tail-boundary-loss-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:row[key] for key in ['k','n','maximum','target','states','edges']}),flush=True)


if __name__=='__main__':main()
