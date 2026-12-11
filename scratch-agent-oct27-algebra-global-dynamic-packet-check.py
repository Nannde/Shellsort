import itertools, math, random, json
from pathlib import Path
rng=random.Random(271027)

def word(n, requests):
    held={0,*range(n,4*n+1)}; out=[]
    def acquire(g):
        if g>=n or g in held:return
        acquire(2*g);acquire(3*g);out.append(g)
        held.add(g)
        for z in range(g,n):
            if z-g in held:held.add(z)
    for g in requests:acquire(g)
    acquire(1)
    return out

def trace(p,qs):
    a=list(p);ev=[];totalc=0
    for g in qs:
        touched=set()
        for i in range(g,len(a)):
            j=i
            while j>=g:
                totalc+=1
                if a[j-g]<a[j]:break
                assert j-g not in touched and j not in touched
                touched|={j-g,j}
                ev.append((j-g,j,a[j-g],a[j]))
                a[j-g],a[j]=a[j],a[j-g];j-=g
    assert a==sorted(a)
    return ev,totalc

counts={'histories':0,'packet_checks':0,'epoch_checks':0,'moves':0,'comparisons':0,'scans':0,'internal':0,'external':0}
for n in range(2,8):
    words={tuple(word(n,[rng.randrange(1,n) for _ in range(4)])) for z in range(10)}
    for qs in words:
        adj=[set() for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                if j-i in qs:adj[i].add(j);adj[j].add(i)
        codeg=max((len(adj[i]&adj[j]) for i in range(n) for j in range(i)),default=0)
        for p in itertools.permutations(range(n)):
            ev,c=trace(p,qs);counts['histories']+=1;counts['moves']+=len(ev);counts['comparisons']+=c;counts['scans']+=sum(n-g for g in qs)
            assert len({(i,j) for i,j,a,b in ev})==len(ev)
            for d in range(1,min(4,n)+1):
                packets=[set(range(lo,min(lo+d,n))) for lo in range(0,n,d)]
                ext=sum(a//d!=b//d for i,j,a,b in ev)
                internal=len(ev)-ext
                counts['internal']+=internal;counts['external']+=ext
                sum_m=0
                for ranks in packets:
                    s=len(ranks); slots={i for i,a in enumerate(p) if a in ranks}; union=set(slots);arrivals=0;epoch_edges=[];m=0;fee=0
                    def check_epoch():
                        assert len(union)<=2*s
                        assert len(epoch_edges)==len(set(epoch_edges))
                        assert all(i in union and j in union for i,j in epoch_edges)
                        induced=sum(j in adj[i] for i in union for j in union if i<j)
                        assert len(epoch_edges)<=induced
                        v=len(union)
                        assert induced <= v*(1+math.sqrt(1+4*codeg*(v-1)))/4+1e-9
                        counts['epoch_checks']+=1
                    for i,j,a,b in ev:
                        aa=a in ranks;bb=b in ranks
                        if aa and bb:epoch_edges.append((i,j));fee+=1
                        elif aa!=bb:
                            if arrivals==s:
                                check_epoch();union=set(slots);arrivals=0;epoch_edges=[]
                            old,new=(i,j) if aa else (j,i)
                            assert old in slots and new not in slots
                            slots.remove(old);slots.add(new);union.add(new);arrivals+=1;m+=1
                    check_epoch();sum_m+=m
                    bound=(s+m)*(1+math.sqrt(1+4*codeg*(2*s-1)))/2
                    assert fee<=bound+1e-9
                    counts['packet_checks']+=1
                assert sum_m==2*ext
                assert internal <= (n+2*ext)*(1+math.sqrt(1+4*codeg*(2*d-1)))/2+1e-9
# Direct hereditary dyadic density; spread sets avoid contiguous-only checking.
counts['dyadic_sets']=0
for n in range(2,15):
    for v in range(1,min(n,7)+1):
        for ss in itertools.combinations(range(n),v):
            e=sum((b-a)&(b-a-1)==0 for a,b in itertools.combinations(ss,2))
            assert e<=v*math.log2(v)+1e-9
            counts['dyadic_sets']+=1
# Cartesian-fiber entropy payment and a literal integer-coordinate embedding.
counts['tensor_sets']=0
for dimension in range(1,6):
    universe=list(itertools.product(range(4),repeat=dimension))
    for rep in range(200):
        v=rng.randrange(1,min(25,len(universe))+1)
        ss=rng.sample(universe,v)
        edges=0;conditional_entropy=0.;eta=0.
        for axis in range(dimension):
            fibers={}
            for x in ss:
                key=x[:axis]+x[axis+1:]
                fibers.setdefault(key,[]).append(x[axis])
            for vals in fibers.values():
                m=len(vals)
                e=sum(abs(a-b) in (1,2,3) for a,b in itertools.combinations(vals,2))
                edges+=e
                if m>1:eta=max(eta,e/m/math.log(m))
                conditional_entropy+=m/v*math.log(m)
        assert conditional_entropy<=math.log(v)+1e-9
        assert edges<=v*eta*math.log(v)+1e-9
        # This finite example has cores K^j, coefficients in [0,3].
        # Smooth support is deliberately truncated to {1,2,3}; direct check
        # establishes the promised Cartesian equality on these actual sites.
        base=256
        physical=[sum(z*base**j for j,z in enumerate(x)) for x in ss]
        support={m*base**j for j in range(dimension) for m in (1,2,3)}
        physicaledges=sum(abs(a-b) in support for a,b in itertools.combinations(physical,2))
        assert physicaledges==edges
        counts['tensor_sets']+=1
print(json.dumps(counts,indent=2))
Path('scratch-agent-oct27-algebra-global-dynamic-packet-audit.json').write_text(json.dumps(counts,indent=2)+'\n')
