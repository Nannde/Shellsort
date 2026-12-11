"""Independent finite checks for per-lag contraction and exact cancellation."""
import itertools,json,random
from pathlib import Path

def sort_gap(x,q):
    y=x[:]
    for a in range(min(q,len(x))):y[a::q]=sorted(y[a::q])
    return y

def lag(x,L):return sum(max(x[i]-x[i+L],0) for i in range(len(x)-L))

def loss_binary(x,q,L):
    n=len(x);P=[0]*q;M=[0]*q
    def b(i):return 0 if i<0 else 1 if i>=n else x[i]
    for i in range(-L,n):
        v=b(i)-b(i+L)
        if v==1:P[i%q]+=1
        if v==-1:M[i%q]+=1
    return sum(min(p,m) for p,m in zip(P,M))

def defect(x,d):return sum(lag(x,L) for L in range(d,len(x),d))

def check_binary(x,q):
    y=sort_gap(x,q)
    for L in range(1,len(x)):
        drop=lag(x,L)-lag(y,L)
        assert drop>=0 and drop==loss_binary(x,q,L),(x,q,L,y,drop)

def verify_birth(x,d,p,h,q):
    assert all(x[i]<x[i+g] for g in (p,h) for i in range(len(x)-g))
    y=sort_gap(x,q)
    count=lambda z:sum(z[i]>z[j] for i in range(len(z)) for j in range(i+d,len(z),d))
    return dict(d=d,p=p,h=h,q=q,x=x,y=y,count_before=count(x),count_after=count(y),
                span_before=defect(x,d),span_after=defect(y,d))

def main():
    binary_arrays=binary_passes=0
    for n in range(1,11):
        for tup in itertools.product((0,1),repeat=n):
            x=list(tup);binary_arrays+=1
            for q in range(1,n+2):check_binary(x,q);binary_passes+=1
    rng=random.Random(2026101167);numeric_passes=0
    for n in (12,24,40):
        for trial in range(200):
            x=list(range(n));rng.shuffle(x)
            if trial%2:x=[v//3 for v in x]
            q=rng.randrange(1,n+2);y=sort_gap(x,q)
            for L in range(1,n):
                drop=lag(x,L)-lag(y,L)
                integrated=sum(loss_binary([int(v>t) for v in x],q,L) for t in range(max(x)))
                assert drop>=0 and drop==integrated
            numeric_passes+=1
    x=[7,4,0,5,1,9,3,11,8,13,12,2,20,6,16,14,15,19,17,23,10,21,18,22]
    birth=verify_birth(x,4,9,7,5)
    assert birth['count_before']==9 and birth['count_after']==10
    assert birth['span_before']==49 and birth['span_after']==30
    root_births=[]
    for d,M in ((4,16),(8,64),(16,512)):
        p=M+1;h=M-d+3;q=M-d+1;n=q+2*d+1;m=(q-1)//d
        raw=[0]*n;raw[0]=raw[h]=raw[p]=3;raw[q]=1;raw[q+2*d]=2
        keys=[(n+1)*v+i for i,v in enumerate(raw)]
        x=[0]*n
        for rank,i in enumerate(sorted(range(n),key=keys.__getitem__)):x[i]=rank
        item=verify_birth(x,d,p,h,q)
        assert item['count_before']==m+4 and item['count_after']==m+5
        assert item['span_before']==d*(m+1)*(m+2)//2+d+9
        assert item['span_before']-item['span_after']==2*m+3
        root_births.append({k:v for k,v in item.items() if k not in ('x','y')})
    audit=dict(binary_arrays=binary_arrays,binary_passes=binary_passes,
               binary_all_lags_exact_loss=True,numeric_passes=numeric_passes,
               numeric_all_lags_integrated_exact_loss=True,distinct_unweighted_birth=birth,
               root_birth_family=root_births)
    Path('scratch-agent-fixed-lag-weighted-contraction-audit-61.json').write_text(json.dumps(audit,indent=2))
    print({k:v for k,v in audit.items() if k!='distinct_unweighted_birth'})

if __name__=='__main__':main()
