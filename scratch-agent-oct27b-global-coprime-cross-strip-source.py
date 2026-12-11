"""Fresh one-poset/one-ordinary-input q=1 strip source, no scaled atoms."""
import heapq,json


def construct(L,g):
    n=g*L;core=[]
    for row in range(L):
        for r in range(2*L,g-2*L):
            s=r+row
            core.append((s//(2*L),s%2,row,r,row*g+r))
    core.sort();order=[z[-1] for z in core]
    adjacency=[[] for _ in range(n)];indeg=[0]*n
    for i in range(n):
        for gap in (g-1,g+1):
            if i+gap<n:adjacency[i].append(i+gap);indeg[i+gap]+=1
    for a,b in zip(order,order[1:]):adjacency[a].append(b);indeg[b]+=1
    ready=[i for i,d in enumerate(indeg) if d==0];heapq.heapify(ready)
    x=[None]*n;rank=0
    while ready:
        i=heapq.heappop(ready);x[i]=rank;rank+=1
        for j in adjacency[i]:
            indeg[j]-=1
            if indeg[j]==0:heapq.heappush(ready,j)
    assert rank==n
    assert all(x[a]<x[b] for a,b in zip(order,order[1:]))
    return x


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))
def reserve(x):return sum(max(0,x[i]-x[i+1]) for i in range(len(x)-1))


def rawpass(x,g):
    w=c=0
    for i in range(g,len(x)):
        val=x[i];z=i
        while z>=g:
            c+=1
            if x[z-g]<val:break
            x[z]=x[z-g];z-=g;w+=1
        x[z]=val
    return w,c,max(0,len(x)-g)


def main():
    stats=dict(histories=0,paid_entry_total=0,moves=0,comparisons=0,scans=0,
               core_pairs_checked=0);rows=[]
    for L in (4,6,8,10,12,16,20):
        g=2*L**3+1;n=g*L;x=construct(L,g)
        assert sorted(x)==list(range(n)) and held(x,g-1) and held(x,g+1)
        assert reserve(x)<=16*n*L*L
        for gap in (g-1,g+1):
            fee=rawpass(x,gap);assert fee[0]==0;stats['paid_entry_total']+=sum(fee)
        predicted=0;good=0
        for r in range(2*L,g-2*L):
            if r//(2*L)==(r+L-1)//(2*L):
                good+=1
                inversions=sum(x[a*g+r]>x[b*g+r] for a in range(L) for b in range(a+1,L))
                predicted+=inversions;stats['core_pairs_checked']+=L*(L-1)//2
                assert inversions>=((L-1)**2)//8
        if g>=16*L:assert good>=g//4
        before=reserve(x);fee=rawpass(x,g);drop=before-reserve(x)
        assert fee[0]>=predicted and fee[0]<=drop and drop>=0
        ratio=fee[0]/(n+drop/(g-1))
        stats['histories']+=1
        for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
        rows.append(dict(L=L,g=g,n=n,goodrunners=good,moves=fee[0],
                         entry_M1=before,drop_M1=drop,moves_per_key=fee[0]/n,
                         normalized_gate_ratio=ratio,
                         drop_over_ng=(drop/(n*(g-1)))))
    out=dict(stats=stats,rows=rows,status='all checks passed')
    with open('scratch-agent-oct27b-global-coprime-cross-strip-source-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
