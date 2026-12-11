"""Independent first-coalescence ordered trees, physical rank-square costs,
and exact unsigned tree-regeneration variation on one actual rank path.
Frozen verifiers are not imported.
"""
from itertools import product,combinations,permutations
from functools import lru_cache
from pathlib import Path
import json
import random


def run(x,word,weights=None):
    y=list(x);W=C=0
    if weights is None:weights=[(1,0)]*len(word)
    value=0
    for q,(alpha,beta) in zip(word,weights):
        w=c=0
        for i in range(q,len(y)):
            key=y[i];j=i
            while j>=q:
                c+=1
                if y[j-q]<key:break
                y[j]=y[j-q];j-=q;w+=1
            y[j]=key
        W+=w;C+=c;value+=alpha*w+beta*c
    return tuple(y),W,C,value


def tree(low,word,n):
    B=set(low)
    clusters=[dict(pos=u,leaves=[u]) for u in range(n) if u not in B]
    pairs={}
    nodes=0
    for step,q in enumerate(word):
        groups={}
        counts={}
        for i in B:counts[i%q]=counts.get(i%q,0)+1
        for node in clusters:groups.setdefault(node['pos']%q,[]).append(node)
        new=[]
        for r,children in groups.items():
            children.sort(key=lambda node:node['pos'])
            for i,left in enumerate(children):
                for right in children[i+1:]:
                    chi=int(any(x<right['pos'] and x%q==r for x in B))
                    for u in left['leaves']:
                        for v in right['leaves']:
                            assert (u,v) not in pairs and (v,u) not in pairs
                            pairs[(u,v)]=(step,chi)
            if len(children)>1:nodes+=1
            new.append(dict(pos=r+q*counts.get(r,0),
                            leaves=[u for child in children for u in child['leaves']]))
        newB={r+q*j for r,count in counts.items() for j in range(count)}
        clusters=new;B=newB
    clusters.sort(key=lambda node:node['pos'])
    order=[u for node in clusters for u in node['leaves']]
    assert nodes<=max(0,n-len(low)-1)
    return order,pairs,clusters


def make_square(low,u,v,n):
    order=sorted(low)+[u,v]+[j for j in range(n) if j not in low and j not in (u,v)]
    x=[None]*n
    for rank,site in enumerate(order):x[site]=rank
    y=x[:]
    y[u],y[v]=y[v],y[u]
    return x,y


def single_keys(low,word,n):
    B=set(low)
    positions={u:u for u in range(n) if u not in B}
    keys={u:[u] for u in positions}
    for q in word:
        counts={}
        for i in B:counts[i%q]=counts.get(i%q,0)+1
        positions={u:p%q+q*counts.get(p%q,0) for u,p in positions.items()}
        B={r+q*j for r,c in counts.items() for j in range(c)}
        for u,p in positions.items():keys[u].append(p)
    return sorted(keys,key=lambda u:tuple(reversed(keys[u])))


def distance(left,right):
    assert set(left)==set(right)
    pos={u:i for i,u in enumerate(right)}
    return sum(pos[u]>pos[v] for i,u in enumerate(left) for v in left[i+1:])


def edge(low,u,word,n):
    B=set(low);pos=u;cost=0
    for q in word:
        cost+=pos//q-sum(i in B for i in range(pos%q,pos,q))
        counts={}
        for i in B:counts[i%q]=counts.get(i%q,0)+1
        pos=pos%q+q*counts.get(pos%q,0)
        B={r+q*j for r,c in counts.items() for j in range(c)}
    return cost


def main():
    trees=squares=transitivity=weighted_squares=ultrametric=0
    rng=random.Random(322)
    for n in range(2,8):
        words=[(),(1,),(2,1),(3,2,1),(2,3,1),(n+2,2,1,1)]
        words+=list(product(range(2,n+2),repeat=2))[:15]
        words+=[tuple(rng.randrange(1,n+4) for _ in range(5))+(1,) for _ in range(4)]
        for word in words:
            weights=[(rng.randrange(4),rng.randrange(4)) for _ in word]
            for mask in range(1<<n):
                low={i for i in range(n) if mask>>i&1}
                order,pairs,clusters=tree(low,word,n)
                assert order==single_keys(low,word,n)
                rank={u:i for i,u in enumerate(order)}
                trees+=1
                for (u,v),(step,chi) in pairs.items():
                    assert rank[u]<rank[v]
                    transitivity+=1
                for u,v in combinations(order,2):
                    x,y=make_square(low,u,v,n)
                    a=run(x,word,weights)
                    b=run(y,word,weights)
                    collision=pairs.get((u,v))
                    if collision is None:
                        assert (v,u) not in pairs
                        assert a[1:]==b[1:]
                    else:
                        step,chi=collision
                        assert b[1]-a[1]==1
                        assert b[2]-a[2]==chi
                        alpha,beta=weights[step]
                        assert b[3]-a[3]==alpha+beta*chi
                        weighted_squares+=1
                    squares+=1
                if 1 in word:
                    assert len(clusters)==int(len(low)<n)
                    for u,v,z in combinations(order,3):
                        uv=pairs[(u,v)][0];vz=pairs[(v,z)][0];uz=pairs[(u,z)][0]
                        assert max(uv,vz,uz) in (uv,vz,uz)
                        assert sorted((uv,vz,uz))[-1]==sorted((uv,vz,uz))[-2]
                        ultrametric+=1
        print(f'N={n}: ordered singleton merge forests and all physical square costs passed',flush=True)

    variation_rows=[]
    for m in (1,2,3,5,10,20,40):
        n=2*m;low=set();total=0
        for u in range(n):
            before=tree(low,(2,1),n)[0]
            low.add(u)
            after=tree(low,(2,1),n)[0]
            total+=distance([v for v in before if v!=u],after)
        assert 6*total==m*(m-1)*(4*m+1)
        result=run(tuple(range(n)),(2,1))
        assert result[1]==0 and result[2]==max(0,n-2)+n-1
        variation_rows.append(dict(N=n,total_rank_tree_Kendall_regeneration=total,
                                   actual_moves=result[1],actual_comparisons=result[2]))

    n=4;word=(3,2,1)
    @lru_cache(None)
    def dp(mask):
        low={i for i in range(n) if mask>>i&1}
        if len(low)==n:return (0,())
        choices=[]
        for u in range(n):
            if u in low:continue
            fee,tail=dp(mask|1<<u)
            choices.append((edge(low,u,word,n)+fee,(u,)+tail))
        return max(choices)
    low=set();greedy=[];greedycost=0
    while len(low)<n:
        u=tree(low,word,n)[0][-1]
        greedycost+=edge(low,u,word,n)
        greedy.append(u);low.add(u)
    maximum,optimal=dp(0)
    assert greedy==[1,2,3,0] and greedycost==3 and maximum==4
    for path,fee in ((greedy,greedycost),(optimal,maximum)):
        x=[None]*n
        for rank,u in enumerate(path):x[u]=rank
        assert run(x,word)[1]==fee
    assert max(run(x,word)[1] for x in permutations(range(n)))==maximum
    scaled_variation_cases=0
    for m in (2,3,5,8):
        for d in (1,2,3,5):
            size=2*m*d
            for tail in ((),(1,)):
                Q=(2*d,d)+tail
                low=set();variation=0
                for u in range(size):
                    before=tree(low,Q,size)[0]
                    low.add(u)
                    after=tree(low,Q,size)[0]
                    for r in range(d):
                        left=[v for v in before if v!=u and v%d==r]
                        right=[v for v in after if v%d==r]
                        variation+=distance(left,right)
                assert 6*variation==d*m*(m-1)*(4*m+1)
                assert run(tuple(range(size)),Q)[1]==0
                scaled_variation_cases+=1
            source=[None]*size
            local=[r for j in range(m) for r in (2*m-1-j,m-1-j)]
            for r in range(d):
                for j,key in enumerate(local):source[r+d*j]=r*2*m+key
            observed=run(source,(2*d,d))[1]
            assert 2*observed==d*(3*m*m-m)
            assert run(tuple(range(size)),(2*d,d))[2]==2*size-3*d
    result=dict(ordered_merge_forests=trees,actual_physical_rank_squares=squares,
                pairwise_tree_order_transitivity_checks=transitivity,
                nonzero_collision_weighted_square_checks=weighted_squares,
                first_collision_ultrametric_triples=ultrametric,
                scaled_actual_tree_variation_checks=scaled_variation_cases,
                exhaustive_greedy_counter_physical_inputs=24,
                exact_identity_tree_variation_examples=variation_rows,
                greedy_counterexample=dict(N=n,word=word,greedy_rank_sites=greedy,
                                          greedy_moves=greedycost,optimal_rank_sites=optimal,
                                          actual_max_moves=maximum),passed=True,
                scope='Every fixed low-rank set has an ordered first-coalescence merge forest encoding all whole-word rank curls; no local preference cycles, but tree priorities regenerate at Theta(N^3) unsigned volume on a zero-move identity path. No uniform packing theorem or unrestricted matching.')
    Path('scratch-root-rank-collision-merge-tree-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in ('exact_identity_tree_variation_examples',)},ensure_ascii=False))


if __name__=='__main__':main()
