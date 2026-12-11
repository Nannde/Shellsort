"""Finite augmented-count diagnostic retaining A0/B0 boundary release flags.

This is a valid relaxation of the original rank paths, not an all-k proof.
"""
from pathlib import Path
import json


def admissible(s,k):
    a,b,c,d,A,B=s
    return (0<=B<=A<=1 and all(0<=v<=k for v in [a,b,c,d])
            and A<=a and B<=b and a-A<=k-1 and b-B<=k-1
            and b<=a and d<=c and d<=a and b<=c+B)


def transitions(s,k):
    a,b,c,d,A,B=s;E=a+b;O=c+d
    for j in range(4):
        variants=[False,True] if j in [0,1] else [False]
        for anchor in variants:
            z=list(s);z[j]+=1
            penalty=0
            if j==0:
                if anchor:
                    if A:continue
                    z[4]=1
                else:penalty=A
            elif j==1:
                if anchor:
                    if B or not A:continue
                    z[5]=1
                else:penalty=B
            z=tuple(z)
            if not admissible(z,k):continue
            S=max(O-E,0) if j in [0,1] else max(E-O-1,0)
            C=b if j==0 else d if j==2 else 0
            yield z,S+C-penalty,j,anchor


def compute(k):
    dp={(0,0,0,0,0,0):0};edges=states=0
    for rank in range(4*k):
        nxt={}
        for s,value in dp.items():
            for z,fee,j,anchor in transitions(s,k):
                nxt[z]=max(nxt.get(z,-10**9),value+fee);edges+=1
            states+=1
        dp=nxt
    end=(k,k,k,k,1,1)
    return dict(k=k,maximum=dp[end],target=(3*k*k+k)//2,states=states,edges=edges,
                scope='Exact finite augmented-count relaxation value only; original label constraints relaxed.')


def main():
    rows=[]
    for k in range(1,21):
        r=compute(k);rows.append(r)
        Path('scratch-root-flagged-boundary-count-relaxation.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:r[key] for key in ['k','maximum','target','states','edges']}),flush=True)


if __name__=='__main__':main()
