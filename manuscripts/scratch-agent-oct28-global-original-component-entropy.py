"""Fresh actual NEW/OLD historical-component entropy checks."""
import itertools,json,math
from random import Random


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


def edges(x,g):return [(x[i],x[j]) for i in range(len(x)) for j in range(i+g,len(x),g) if x[i]>x[j]]


def packet(history,I,stats):
    I=set(I);parent={k:k for k in I};size={k:1 for k in I}
    def root(k):
        while parent[k]!=k:
            parent[k]=parent[parent[k]];k=parent[k]
        return k
    def union(a,b):
        a,b=root(a),root(b)
        if a==b:return
        if size[a]<size[b]:a,b=b,a
        parent[b]=a;size[a]+=size[b]
    potential=weighted=0.0
    for t,EE in enumerate(history):
        E=[(a,b) for a,b in EE if a in I and b in I]
        deg={k:0 for k in I}
        for a,b in E:deg[a]+=1;deg[b]+=1
        U=max(deg.values(),default=0)
        before={k:root(k) for k in I};oldsize={r:size[r] for r in set(before.values())}
        newedges=[(a,b) for a,b in E if before[a]!=before[b]]
        pbefore=sum(math.log2(size[root(k)]) for k in I)
        for a,b in E:union(a,b)
        pafter=sum(math.log2(size[root(k)]) for k in I)
        inc=pafter-pbefore
        assert inc>=-1e-8
        if U:
            # Exact integer version of 2Enew<=U*DeltaPsi.
            oldprod=math.prod(oldsize[before[k]] for k in I)
            newprod=math.prod(size[root(k)] for k in I)
            assert (1<<(2*len(newedges)))*oldprod**U<=newprod**U
        selected=t%3!=1
        if selected and U:weighted+=len(newedges)/U
        potential+=inc
        assert weighted<=potential/2+1e-8
        stats['packet_passes']+=1;stats['new_internal_edges']+=len(newedges)
        stats['old_internal_edges']+=len(E)-len(newedges)
    assert weighted<=len(I)*math.log2(max(1,len(I)))/2+1e-8
    stats['packet_histories']+=1


def run(source,word,rng,stats):
    x=list(source);history=[]
    for g in word:
        EE=edges(x,g);fee=rawpass(x,g);assert fee[0]==len(EE);history.append(EE)
        for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
        stats['actual_passes']+=1
    n=len(x)
    packets=[set(range(n)),set(range(n//2)),set(range(n//3,2*n//3))]
    for _ in range(6):packets.append({k for k in range(n) if rng.randrange(3)==0})
    for I in packets:
        if I:packet(history,I,stats)
    stats['ordinary_histories']+=1


def main():
    rng=Random(2810284)
    stats=dict(ordinary_histories=0,actual_passes=0,moves=0,comparisons=0,scans=0,
               packet_histories=0,packet_passes=0,new_internal_edges=0,old_internal_edges=0)
    for n in range(2,7):
        for x in itertools.permutations(range(n)):
            word=[rng.randrange(1,n) for _ in range(9)]+[1];run(x,word,rng,stats)
    for n in (8,16,32,64):
        for _ in range(20):
            x=list(range(n));rng.shuffle(x)
            word=[rng.randrange(1,n) for _ in range(15)]+[1];run(x,word,rng,stats)
    result=dict(stats=stats,status='all exact NEW/OLD historical-component checks passed')
    with open('scratch-agent-oct28-global-original-component-entropy-audit.json','w') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
