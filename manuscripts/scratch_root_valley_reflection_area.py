"""Unmerged positive profiles with the exact fee-one reflection identity."""
import json
NEG=-10**9

def optimize(k,limit=1000000):
    bound=(3**(k-1)+1)//2;nodes=0;best=-1;witness=None;hits=0;aborted=False
    def dfs(A,S,h,T,U,B):
        nonlocal nodes,best,witness,hits,aborted
        if aborted:return
        if nodes>=limit:aborted=True;return
        nodes+=1;L=len(A)-1
        if h==k:
            hits+=1;d=k*L-S
            if d>best:best,witness=d,A[1:].copy()
            return
        if L>=bound:return
        n=L+1
        for b in (A[-1]-1,A[-1]+1):
            if b<=0 or b>k:continue
            H=max(h,b);s=S+b;A.append(b)
            if b==1 and any(A[n-j]!=1+A[j] for j in range((n-1)//2+1)):
                A.pop();continue
            if H==k:
                dfs(A,s,H,n,n,NEG);A.pop();continue
            if b==H:t=u=n;bb=NEG
            elif b==H-1:t=T;bb=max(B,n-2*(U+1));u=n
            else:t=T;u=U;bb=B
            cap=(3**H-1)//2
            valid=(2*n-t<=cap and 2*n+3**(H-b)<=3**H)
            if u>t and 2*n+1+bb>cap:valid=False
            if n>max(t,u) and 4*n-2*max(t,u)-t>cap:valid=False
            if valid:dfs(A,s,H,t,u,bb)
            A.pop()
    dfs([0],0,0,0,0,NEG)
    return dict(k=k,max_deficit=best,witness=witness,nodes=nodes,record_paths=hits,complete=not aborted)
if __name__=='__main__':
    for k in range(1,6):print(json.dumps(optimize(k)),flush=True)
