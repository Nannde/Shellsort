"""Explore actual-band payment on explicit triangular sources; finite diagnostic only."""
import json
from pathlib import Path

def triangular(n,d,c):
    scores=sorted(range(n),key=lambda i:(i//d+c*min(i%d,d-1-i%d),i))
    x=[0]*n
    for a,i in enumerate(scores):x[i]=a
    return x

def run(n,m,d):
    x=triangular(n,d,m//d)
    assert all(x[i]<x[i+m] for i in range(n-m))
    F=sum(abs(i-a) for i,a in enumerate(x))
    rows=[]
    for q in range(m-d+1,m//2-1,-d):
        w=0
        for i in range(q,n):
            a=x[i];j=i
            while j>=q and x[j-q]>a:
                x[j]=x[j-q];j-=q;w+=1
            x[j]=a
        rows.append((q,w))
    W=sum(w for q,w in rows);r=len(rows);psi=F/(n*m)
    return dict(n=n,m=m,d=d,r=r,psi=psi,W=W,first=rows[0][1],ratio=W/(n*(r+psi*psi)),perpass=rows)

def main():
    rows=[]
    for m in [256,512,1024]:
      for d in [8,16,32]:
        if m>=8*d:
          rows.append(run(m*d//2,m,d))
    Path('scratch-root-triangular-band-payment-experiment.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps([{k:v for k,v in row.items() if k!='perpass'} for row in rows]))
if __name__=='__main__':main()
