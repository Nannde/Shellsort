"""Independent arbitrary-mask/sumset audit on actual distinct-rank trajectories."""
import random,json
from collections import Counter
rng=random.Random(20261011203)
st=Counter()

def inventory(tags,colors):
    ans=ones=0
    for t in tags:
        if colors[t]: ones+=1
        else: ans+=ones
    return ans

def make_source(n,d,A):
    colors=[int(p%d in A) for p in range(n)]
    threshold=n-sum(colors); ranks=[0]*n; low=0; high=threshold
    for p in range(n):
        if colors[p]: ranks[p]=high; high+=1
        else: ranks[p]=low; low+=1
    return ranks,colors,threshold

def run(n,d,A,P,G,tail):
    ranks,colors,threshold=make_source(n,d,A); tags=list(range(n))
    k=(n-1)//G; residuals={g%d for g in P if g>=G}
    C={0}; frontier={0}
    for _ in range(k):
        frontier={(a+b)%d for a in frontier for b in residuals}
        C.update(frontier)
    def center(g):
        r=g%d
        return r if r<=d//2 else r-d
    D=sum((n-1)//g*abs(center(g)) for g in P if g<G)
    E={e%d for e in range(-D,D+1)} if 2*D+1<d else set(range(d))
    CE={(c+e)%d for c in C for e in E}
    U={r for r in range(d) if all((r+c)%d in A for c in CE)}
    V={r for r in range(d) if all((r-c)%d not in A for c in CE)}
    big_steps=[0]*n; big_phase=[0]*n; background=[0]*n
    for g in P:
        old=[0]*n
        for p,t in enumerate(tags): old[t]=p
        inv0=inventory(tags,colors); crosses=moves=0
        for i in range(g,n):
            j=i
            while j>=g and ranks[j-g]>ranks[j]:
                a,b=tags[j-g],tags[j]
                if colors[a]!=colors[b]:
                    assert colors[a]==1 and colors[b]==0
                    tags[j-g],tags[j]=b,a; crosses+=1
                    if g>=G:
                        for t in [a,b]: big_steps[t]+=1; big_phase[t]=(big_phase[t]+g)%d
                ranks[j-g],ranks[j]=ranks[j],ranks[j-g]
                moves+=1; j-=g
        assert [int(v>=threshold) for v in ranks]==[colors[t] for t in tags]
        assert inv0-inventory(tags,colors)==g*crosses
        for p,t in enumerate(tags):
            delta=p-old[t]
            assert delta%g==0 and abs(delta//g)<=(n-1)//g
            assert delta>=0 if colors[t] else delta<=0
            if g<G: background[t]+=(delta//g)*center(g)
            assert abs(background[t])<=D and big_steps[t]<=k
            assert big_phase[t] in C
            signed=big_phase[t] if colors[t] else -big_phase[t]
            assert (t+signed+background[t]-p)%d==0
        st['actual_prefix_passes']+=1; st['actual_rank_moves']+=moves
        st['projected_crossing_moves']+=crosses
        st['tag_boundary_checks']+=n
    for p,t in enumerate(tags):
        if p%d in U: assert colors[t]==1
        if p%d in V: assert colors[t]==0
    left=sum(colors[t] for t in tags[:n//2]); right=sum(not colors[t] for t in tags[n//2:])
    assert left>=n//(2*d)*len(U) and right>=n//(2*d)*len(V)
    stock=inventory(tags,colors)
    certified=(n//(2*d))**2*len(U)*len(V)
    assert stock>=certified
    # Projection tail is exact for numerical threshold crossings.
    tailmoves=0
    for g in tail:
        old=inventory(tags,colors); cross=0
        for i in range(g,n):
            j=i
            while j>=g and colors[tags[j-g]]>colors[tags[j]]:
                tags[j-g],tags[j]=tags[j],tags[j-g]
                cross+=1; j-=g
        assert old-inventory(tags,colors)==g*cross
        tailmoves+=cross; st['actual_binary_tail_passes']+=1
    assert inventory(tags,colors)==0
    assert max(tail)*tailmoves>=stock>=certified
    st['source_runs']+=1; st['nonzero_certificates']+=int(certified>0)
    st['nonaligned_runs']+=int(n%(2*d)!=0); st['odd_modulus_runs']+=d%2
    st['k_greater_than_one_runs']+=int(k>1)
    st['scalar_drift_failure_but_certified']+=int(certified>0 and D+sum((n-1)//g*abs(center(g)) for g in P if g>=G)>=d/4)


# Adapt the high mask to each fixed connector schedule; retain arbitrary
# phases even where the original half-period's safe masks are empty.
for n,d,h in [(512,128,3),(513,128,3),(1024,256,4),(2048,512,7),(2049,511,6),(2048,512,4)]:
    for trial in range(8):
        G=(n+1)//2
        P=[rng.randrange(G,n) for _ in range(h)]
        C={0}|{g%d for g in P}
        T={(a+b)%d for a in C for b in C}; t=len(T)
        assert d>=8*t
        background=[g for g in range(d,G,d)]
        for _ in range(3):
            if background: P.insert(rng.randrange(len(P)+1),rng.choice(background))
        if d==512 and h==4:
            P.insert(0,2*d-1)
        def center204(g):
            r=g%d
            return r if r<=d//2 else r-d
        D=sum((n-1)//g*abs(center204(g)) for g in P if g<G)
        assert 16*t*D<=d
        u=d//(2*t)-4*D; U=set(range(u)); E=set(range(-D,D+1))
        assert 8*t*u>=d
        A={(x+c+e)%d for x in U for c in C for e in E}
        forbidden={(x+c+e)%d for x in U for c in T for e in range(-2*D,2*D+1)}
        V=set(range(d))-forbidden
        assert len(V)*2>=d and 16*t*len(U)*len(V)>=d*d
        assert all((x+c+e)%d in A for x in U for c in C for e in E)
        assert all((x-c+e)%d not in A for x in V for c in C for e in E)
        # The actual input is initially d-sorted, though generally it has
        # unequal low/high populations and a disconnected high phase mask.
        ranks,colors,threshold=make_source(n,d,A)
        assert all(ranks[p]<ranks[p+d] for p in range(n-d))
        st['adaptive_constructed_masks']+=1
        st['nonzero_background_drift_masks']+=int(D>0)
        # All numerical prefix passes and all projected tail passes run.
        run(n,d,A,P,G,[d,max(1,d//3),1])
print(json.dumps(dict(st),sort_keys=True))
