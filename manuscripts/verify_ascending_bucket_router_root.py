"""Independent exact actual router for a macroscopic ascending gap bucket.
All exchange counts come from full insertion, not a custom matching routine.
"""
from math import log2

def state(H,j):
    return [2*H-2*i-1-min(j,H-i) for i in range(H)]+[2*H-2*k-2+min(j,k+1) for k in range(H)]

def gap_pass(x,q):
    y=x[:];events=[]
    for i in range(q,len(y)):
        j=i
        while j>=q and y[j-q]>y[j]:
            events.append((j-q,j,y[j-q],y[j]));y[j-q],y[j]=y[j],y[j-q];j-=q
    return y,events

def main():
    stages=events=whole=0
    for H in range(1,101):
        x=state(H,0);assert sorted(x)==list(range(2*H))
        cost=0
        for j in range(H):
            assert x==state(H,j)
            y,e=gap_pass(x,H+j)
            expected=[(i,H+j+i,2*H-2*i-j-1,2*H-2*i-j-2) for i in range(H-j)]
            assert e==expected and y==state(H,j+1)
            x=y;cost+=len(e);stages+=1;events+=len(e)
        assert x==list(range(H-1,-1,-1))+list(range(2*H-1,H-1,-1))
        assert cost==H*(H+1)//2
    for k in range(1,11):
        H=2**(k-1);x=state(H,0);cost=0;profile=[];q=H
        while q:
            bucket=0
            for g in range(q,2*q):
                x,e=gap_pass(x,g);bucket+=len(e)
            profile.append(bucket);cost+=bucket;q//=2
        assert x==list(range(2*H))
        assert profile==[H*(H+1)//2]+[H]*(k-1)
        assert cost==H*(H+1)//2+H*(k-1)
        whole+=1
    print(dict(ascending_bucket_states=stages,actual_successful_events=events,exact_dyadic_full_words=whole,all_checks_passed=True))
if __name__=='__main__':main()
