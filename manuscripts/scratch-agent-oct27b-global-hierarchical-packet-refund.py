"""Fresh original-label hierarchy/refinement audit for HR1--HR7."""
import itertools,json,math
from random import Random


def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))


def passgraph(x,g):
    n=len(x);edges=[];adj=[[] for _ in range(n)];pos=[0]*n
    for i,k in enumerate(x):pos[k]=i
    for i in range(n):
        for j in range(i+g,n,g):
            if x[i]>x[j]:
                a,b=x[i],x[j];edges.append((a,b));adj[a].append(b);adj[b].append(a)
    U=max(map(len,adj),default=0)
    B=next((b for b in range(2,n+1) if held(x,b*g)),max(2,n))
    colors=[(pos[k]//g)%B for k in range(n)]
    assert all(colors[a]!=colors[b] for a,b in edges)
    comps=[];seen=set()
    for a in range(n):
        if a in seen or not adj[a]:continue
        todo=[a];seen.add(a);C=[]
        while todo:
            k=todo.pop();C.append(k)
            for b in adj[k]:
                if b not in seen:seen.add(b);todo.append(b)
        comps.append(C)
    return edges,colors,comps,U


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


def psi(ledgers):
    return sum(math.log2(S[k].bit_count()) for I,S in ledgers.items() for k in I)


def run(source,word,stats):
    n=len(source);x=list(source)
    ledgers={tuple(range(n)):[1<<k for k in range(n)]}
    weighted=debt=refund=growth=surplus=unselected_growth=0.0;removed=set();capacity=0.0
    for t,g in enumerate(word):
        if t%3==1:
            new={};before=psi(ledgers)
            for I,S in ledgers.items():
                if len(I)<=1:new[I]=S;continue
                mid=len(I)//2
                for child in (I[:mid],I[mid:]):
                    mask=sum(1<<k for k in child)
                    T=[s&mask for s in S]
                    for k in child:
                        b=T[k].bit_count();c=S[k].bit_count()-b
                        assert b>=1
                        value=math.log2(1+c/b)
                        assert value<=c/(b*math.log(2))+1e-12
                        capacity+=math.log2(1+len(I)-len(child))
                        foreign=S[k]&~mask
                        for origin in range(n):
                            if foreign>>origin&1:
                                assert (k,origin) not in removed
                                removed.add((k,origin))
                    new[child]=T
            ledgers=new;drop=before-psi(ledgers);assert drop>=-1e-10
            refund+=drop;stats['refinements']+=1
        before=x[:];edges,colors,comps,U=passgraph(before,g)
        pbefore=psi(ledgers);selected=t%4!=2
        localdebt=0.0;fine=0
        for I,S in ledgers.items():
            Iset=set(I)
            for C in comps:
                own=[k for k in C if k in Iset]
                nc={};unions={};union=0
                for k in C:
                    color=colors[k];unions[color]=unions.get(color,0)|S[k];union|=S[k]
                    if k in Iset:nc[color]=nc.get(color,0)+1
                if own:
                    A=union.bit_count();Z=sum(a.bit_count() for a in unions.values())
                    sizes=[S[k].bit_count() for k in own]
                    E=sum(a in Iset and b in Iset and a in C for a,b in edges)
                    product=math.prod(sizes);count=len(own)
                    assert Z**count*math.prod(c**c for c in nc.values())>=count**count*product
                    if U:assert (1<<(2*E))*product**U<=Z**(count*U)
                    localdebt+=count*math.log2(Z/A);fine+=E
                    stats['component_checks']+=1
                for k in C:S[k]=union
        inc=psi(ledgers)-pbefore;assert inc>=-1e-9;growth+=inc
        fee=rawpass(x,g);assert fee[0]==len(edges)
        if selected and U:
            weighted+=fine/U;debt+=localdebt
            gain=inc+localdebt-2*fine/U
            assert gain>=-1e-8;surplus+=gain
        elif not selected:
            unselected_growth+=inc
        assert weighted<=.5*(psi(ledgers)+refund+debt)+1e-8
        assert abs(weighted-.5*(psi(ledgers)+refund+debt-surplus-unselected_growth))<1e-8
        assert abs(growth-psi(ledgers)-refund)<1e-8
        stats['passes']+=1
        for key,value in zip(('moves','comparisons','scans'),fee):stats[key]+=value
    assert refund<=len(removed)/math.log(2)+1e-8
    assert refund<=capacity+1e-8
    assert weighted<=.5*(psi(ledgers)+refund+debt)+1e-8
    stats['histories']+=1;stats['removed_origin_incidences']+=len(removed)
    stats['positive_refund_histories']+=refund>0
    stats['positive_surplus_histories']+=surplus>1e-8


def main():
    rng=Random(2810281)
    stats=dict(histories=0,passes=0,moves=0,comparisons=0,scans=0,refinements=0,
               component_checks=0,removed_origin_incidences=0,
               positive_refund_histories=0,positive_surplus_histories=0)
    for n in range(2,7):
        for x in itertools.permutations(range(n)):
            word=[rng.randrange(1,n) for _ in range(10)]+[1]
            run(x,word,stats)
    for n in (8,12,24,48):
        for rep in range(20):
            x=list(range(n));rng.shuffle(x)
            word=[rng.randrange(1,n) for _ in range(16)]+[1]
            run(x,word,stats)
    out=dict(stats=stats,status='all exact local and hierarchical history checks passed')
    with open('scratch-agent-oct27b-global-hierarchical-packet-refund-audit.json','w') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
