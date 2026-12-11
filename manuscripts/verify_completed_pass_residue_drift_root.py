"""Independent complete-insertion audit of the residue-drift reserve criterion."""
import itertools, json, random
from collections import Counter

stats = Counter()
rng = random.Random(20261011)

def invbits(a,threshold):
    ones = ans = 0
    for token in a:
        if token >= threshold: ones += 1
        else: ans += ones
    return ans

def source(n,d):
    lo,hi=[],[]
    for p in range(n):
        (hi if p%d<d//2 else lo).append(p)
    x=[0]*n
    for r,p in enumerate(lo): x[p]=r
    for r,p in enumerate(hi): x[p]=len(lo)+r
    return x

def centered(g,d):
    r=g%d
    return r if r<=d//2 else r-d

def complete_pass(x,g,threshold):
    n=len(x); oldpos=[0]*n
    for p,t in enumerate(x): oldpos[t]=p
    before=invbits(x,threshold); moves=crossings=0
    for i in range(g,n):
        j=i
        while j>=g and x[j-g]>x[j]:
            if (x[j-g]>=threshold)!=(x[j]>=threshold): crossings+=1
            x[j-g],x[j]=x[j],x[j-g]
            moves+=1; j-=g
    assert before-invbits(x,threshold)==g*crossings
    newpos=[0]*n
    for p,t in enumerate(x): newpos[t]=p
    ks=[]
    for t in range(n):
        delta=newpos[t]-oldpos[t]
        assert delta%g==0
        k=delta//g
        assert abs(k)<=(n-1)//g
        ks.append(k)
    stats['passes']+=1; stats['moves']+=moves
    stats['token_net_displacements']+=n
    return moves,ks

def audit(n,d,prefix,tail):
    assert d%2==0 and d<=n//2
    threshold=sum(p%d>=d//2 for p in range(n))
    D=sum((n-1)//g*abs(centered(g,d)) for g in prefix)
    assert 4*D<d
    x=source(n,d); initial=x[:]; orig=[0]*n
    for p,t in enumerate(initial): orig[t]=p
    drift=[0]*n
    for g in prefix:
        _,ks=complete_pass(x,g,threshold)
        for t in range(n): drift[t]+=ks[t]*centered(g,d)
        for p,t in enumerate(x):
            assert (orig[t]+drift[t]-p)%d==0
            assert abs(drift[t])<=D
    for p,t in enumerate(x):
        r=p%d
        if D<=r<d//2-D: assert t>=threshold
        if d//2+D<=r<d-D: assert t<threshold
    M=n//(2*d)*(d//2-2*D)
    stock=invbits(x,threshold)
    assert stock>=M*M
    maxgap=max(tail)
    tailmoves=sum(complete_pass(x,g,threshold)[0] for g in tail)
    assert x==list(range(n))
    assert tailmoves*maxgap>=stock
    stats['source_runs']+=1
    stats['nonzero_drift_runs']+=int(D>0)
    stats['repeated_prefix_runs']+=int(len(prefix)>len(set(prefix)))
    stats['nondescending_prefix_runs']+=int(prefix!=sorted(prefix,reverse=True))

# Exact source/word runs cover empty prefixes, repetition, arbitrary order,
# centered residues of both signs, and tails containing all smaller gaps.
for n,d in [(32,8),(64,8),(64,16),(128,16),(128,32),(256,32),(256,64)]:
    candidates=[g for g in range(1,n) if ((n-1)//g)*abs(centered(g,d))<=d//8]
    for run in range(60):
        prefix=[]; D=0
        for _ in range(rng.randrange(0,12)):
            choices=[g for g in candidates if D+((n-1)//g)*abs(centered(g,d))<=d//8]
            if not choices: break
            g=rng.choice(choices); prefix.append(g)
            D+=((n-1)//g)*abs(centered(g,d))
        cutoff=rng.choice([d//2,d,min(n//2,2*d)])
        tail=list(range(2,cutoff)); rng.shuffle(tail); tail.append(1)
        audit(n,d,prefix,tail)
# Arbitrary lengths and arbitrary even moduli: no n/d alignment is needed.
for n in [31,47,63,79,95,127,159]:
    for d in [6,8,10,14,16,22,30]:
        if d>n//2: continue
        candidates=[g for g in range(1,n) if ((n-1)//g)*abs(centered(g,d))*4<d]
        for run in range(8):
            prefix=[]; D=0
            for _ in range(5):
                choices=[g for g in candidates if 4*(D+((n-1)//g)*abs(centered(g,d)))<d]
                if not choices: break
                g=rng.choice(choices); prefix.append(g)
                D+=((n-1)//g)*abs(centered(g,d))
            audit(n,d,prefix,[min(n-1,2*d),d,1])
            stats['unaligned_length_runs']+=int(n%(2*d)!=0)
# Exhaustive single-prefix words with all eligible moduli through n=64.
for n in [16,32,48,64]:
    for d in range(8,n//2+1,8):
        if n%(2*d): continue
        for g in range(1,n):
            if (n-1)//g*abs(centered(g,d))<=d//8:
                audit(n,d,[g],[min(d,n-1),1])
print(json.dumps(dict(stats),sort_keys=True))
