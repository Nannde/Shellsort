"""Fresh exact local OD inequality and non-reset whole-history checks."""
import itertools,json,math
from random import Random


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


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


def graph(before,g):
    n=len(before);adj={k:[] for k in before};positions={k:i for i,k in enumerate(before)}
    edges=[]
    for i in range(n):
        for j in range(i+g,n,g):
            if before[i]>before[j]:
                a,b=before[i],before[j];edges.append((a,b));adj[a].append(b);adj[b].append(a)
    U=max((len(a) for a in adj.values()),default=0)
    B=next((b for b in range(2,n+1) if held(before,b*g)),max(2,n))
    colours={k:(positions[k]//g)%B for k in before}
    assert all(colours[a]!=colours[b] for a,b in edges)
    components=[];seen=set()
    for key in before:
        if key in seen or not adj[key]:continue
        todo=[key];seen.add(key);component=[]
        while todo:
            a=todo.pop();component.append(a)
            for b in adj[a]:
                if b not in seen:seen.add(b);todo.append(b)
        components.append(component)
    return edges,colours,components,U,B


def packet(history,I,stats):
    k=len(I)
    if not k:return
    support={key:(1<<key if key in I else 0) for key in history[0][0]}
    initial={key:val for key,val in support.items()}
    weighted=debt=potential=0.0
    for before,g,edges,colours,components,U,B,selected in history:
        edgecounts={}
        for C in components:
            Cset=set(C);ei=sum(a in I and b in I and a in Cset for a,b in edges)
            sizes=[support[key].bit_count() for key in C if key in I]
            nc={};unions={};allunion=0
            for key in C:
                colour=colours[key]
                unions[colour]=unions.get(colour,0)|support[key]
                allunion|=support[key]
                if key in I:nc[colour]=nc.get(colour,0)+1
            n=sum(nc.values());A=allunion.bit_count();Z=sum(bits.bit_count() for bits in unions.values())
            if n:
                assert A>=n and Z>=A and all(size>=1 for size in sizes)
                product=math.prod(sizes)
                countsproduct=math.prod(v**v for v in nc.values())
                # Exact integer version of cross-entropy/log-sum in OD2.
                assert Z**n*countsproduct>=n**n*product
                if U:
                    # Exact integer version 2E<=U*(DeltaPsi+debt).
                    assert (1<<(2*ei))*product**U<=Z**(n*U)
                dC=n*math.log2(Z/A)
                increment=n*math.log2(A)-sum(math.log2(s) for s in sizes)
                assert increment>=-1e-10 and ei<=U*(increment+dC)/2+1e-9
                potential+=increment
                if selected and U:
                    weighted+=ei/U;debt+=dC
                stats['component_packet_checks']+=1
                stats['overlap_components']+=Z>A
                stats['charged_packet_swaps']+=ei if selected else 0
            for key in C:support[key]=allunion
        if selected and U:
            assert weighted<=potential/2+debt/2+1e-8
    final=sum(math.log2(support[key].bit_count()) for key in I)
    assert abs(final-potential)<1e-8
    assert weighted<=k*math.log2(k)/2+debt/2+1e-8
    assert all(support[key]&initial[key] for key in I)
    stats['packet_histories']+=1


def run(source,word,rng,stats,allsubsets=False):
    x=list(source);history=[]
    for t,g in enumerate(word):
        before=x[:];edges,colours,C,U,B=graph(before,g)
        fee=rawpass(x,g);assert fee[0]==len(edges)
        history.append((before,g,edges,colours,C,U,B,t%3!=1))
        for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
        stats['actual_passes']+=1
    n=len(x)
    if allsubsets:
        packets=[{k for k in range(n) if mask>>k&1} for mask in range(1,1<<n)]
    else:
        packets=[set(range(n)),set(range(n//2))]
        for _ in range(12):packets.append({k for k in range(n) if rng.randrange(3)==0})
    for I in packets:packet(history,I,stats)
    stats['ordinary_histories']+=1


def main():
    rng=Random(281028)
    stats=dict(ordinary_histories=0,actual_passes=0,moves=0,comparisons=0,scans=0,
               packet_histories=0,component_packet_checks=0,overlap_components=0,
               charged_packet_swaps=0)
    for n in range(2,7):
        for source in itertools.permutations(range(n)):
            word=[max(1,n//2),1,max(1,n//3),n-1,1]
            if rng.randrange(2):word.reverse()
            run(source,word,rng,stats,True)
    for n in (8,12,24,48):
        for rep in range(24):
            x=list(range(n));rng.shuffle(x)
            word=[rng.randrange(1,n) for _ in range(12)]+[1]
            run(x,word,rng,stats)
    out=dict(stats=stats,status='all exact local and whole-history checks passed')
    with open('scratch-agent-oct27b-global-whole-history-overlap-debt-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
