"""Exact floor/product/scan checks for the universal resonance dichotomy."""
from pathlib import Path
import json,math,random


def check(n,prefix,d,A,G):
    assert d>=2 and A>=32 and d*A<=n//2
    assert prefix and all(g>=d for g in prefix)
    H=[g for g in set(prefix) if 1<=((g-1)//d)<A//2]
    L=1
    for g in H:L*=math.ceil(A/((g-1)//d))
    if d>=16*L:
        branch='moves'
    else:
        assert len(H)>math.log(d/16)/math.log(A)
        assert all(g<=d*A//2+1 for g in H)
        assert sum(n-g for g in prefix)>=len(H)*n//2
        branch='scans'
    return branch,L,len(H)


def main():
    rng=random.Random(281040);rows=[];counts=dict(cases=0,moves=0,scans=0,repeated=0)
    for n in range(8,513):
        for _ in range(24):
            d=rng.randrange(2,max(3,n//16))
            A=rng.randrange(32,max(33,(n//d)//2+1))
            if d*A>n//2:continue
            p=[rng.randrange(d,n//2+1) for _ in range(rng.randrange(1,18))]
            G=max(rng.randrange(1,n) for _ in range(rng.randrange(1,8)))
            branch,L,s=check(n,p,d,A,G)
            counts['cases']+=1;counts[branch]+=1;counts['repeated']+=len(p)-len(set(p))
            if len(rows)<12:rows.append(dict(n=n,d=d,A=A,G=G,prefix=p,branch=branch,L=L,active=s))
    examples=[]
    for n,d,A in [(128,8,32),(256,16,32),(512,32,32),(512,4,64)]:
        if d*A<=n//2:
            p=list(range(d,n//3,3))
            if p:examples.append(dict(n=n,d=d,A=A,G=n-1,prefix=p,check=check(n,p,d,A,n-1)))
    for n,d,A in [(8192,64,32),(16384,128,64),(32768,256,64)]:
        p=[d];examples.append(dict(n=n,d=d,A=A,G=n-1,prefix=p,check=check(n,p,d,A,n-1)))
        counts['cases']+=1;counts['moves']+=1
    output=dict(status='PASS',counts=counts,examples=examples,scope='Finite floor/product/scan audit only')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts)))


if __name__=='__main__':main()
