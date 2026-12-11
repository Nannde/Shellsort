"""Exact moving-support LCA reserve ledger and dynamic-window bridge audit."""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from random import Random


@lru_cache(None)
def trees(lo,hi):
    if hi-lo<2:return [()]
    return [((lo,mid,hi),)+left+right
            for mid in range(lo+1,hi)
            for left in trees(lo,mid) for right in trees(mid,hi)]


def lca(nodes,a,b):
    lo,hi=sorted((a,b))
    candidates=[u for u in nodes if u[0]<=lo<u[1]<=hi<u[2]]
    return min(candidates,key=lambda u:u[2]-u[0])


def reserves(values,nodes):
    result={}
    for u in nodes:
        lo,mid,hi=u
        ones=total=0
        for v in values:
            if not lo<=v<hi:continue
            if v>=mid:ones+=1
            else:total+=ones
        result[u]=total
    return result


def exact_ledger(before,i,j,nodes):
    a,b=before[i],before[j]
    assert a>b
    after=before[:];after[i],after[j]=after[j],after[i]
    old,new=reserves(before,nodes),reserves(after,nodes)
    delta={u:old[u]-new[u] for u in nodes}
    root=lca(nodes,a,b)
    expected={u:0 for u in nodes}
    interior=[c for c in before[i+1:j] if root[0]<=c<root[2]]
    expected[root]=1+len(interior)
    between=0
    for c in interior:
        if b<c<a:
            endpoint=b if c<root[1] else a
            expected[lca(nodes,endpoint,c)]+=1
            between+=1
        elif c<b:
            expected[lca(nodes,b,c)]-=1
        else:
            assert c>a
            expected[lca(nodes,a,c)]-=1
    assert delta==expected,(before,i,j,nodes,delta,expected)
    assert sum(delta.values())==1+2*between
    assert sum(max(v,0) for v in delta.values())<=2*(j-i)-1
    assert sum(old.values())==sum(a>b for p,a in enumerate(before) for b in before[p+1:])
    return after,delta


def trajectory(values,passes,nodes,verify_complete=False):
    # Each pass is an ordered list of comparator index pairs; complete
    # gap insertion below supplies exactly its elementary exchanges.
    state=values[:]
    boundaries=[reserves(state,nodes)]
    perpass=[]
    for comparisons in passes:
        expected=state[:]
        if verify_complete:
            neighbors={i:[] for i in range(len(state))}
            for i,j,gap in comparisons:
                neighbors[i].append(j);neighbors[j].append(i)
            seen=set()
            for i in range(len(state)):
                if i in seen:continue
                component=[];todo=[i]
                while todo:
                    k=todo.pop()
                    if k in seen:continue
                    seen.add(k);component.append(k);todo.extend(neighbors[k])
                component.sort()
                for k,v in zip(component,sorted(state[k] for k in component)):
                    expected[k]=v
        records=[]
        for i,j,gap in comparisons:
            if state[i]>state[j]:
                state,delta=exact_ledger(state,i,j,nodes)
                records.append((gap,j-i,delta))
        if verify_complete:assert state==expected
        perpass.append(records)
        boundaries.append(reserves(state,nodes))
    return state,boundaries,perpass


def complete_word(values,word,nodes):
    state=values[:];boundaries=[reserves(state,nodes)];perpass=[]
    for gap in word:
        records=[]
        for end in range(gap,len(state)):
            j=end
            while j>=gap and state[j-gap]>state[j]:
                i=j-gap
                state,delta=exact_ledger(state,i,j,nodes)
                records.append((gap,gap,delta));j=i
        perpass.append(records);boundaries.append(reserves(state,nodes))
    return state,boundaries,perpass


def window_audit(boundaries,perpass,nodes,rng,logical=False):
    score=Fraction(0);window_count=positive_specific=0
    span_column=1 if logical else 0
    for u in nodes:
        start=0
        while start<len(perpass):
            if rng.randrange(4)==0:
                start+=1;continue
            end=rng.randrange(start+1,len(perpass)+1)
            drop=boundaries[start][u]-boundaries[end][u]
            positive_spans=[record[span_column]
                            for stage in perpass[start:end] for record in stage
                            if record[2][u]>0]
            q=max(positive_spans,default=1)
            all_spans=[record[span_column]
                       for stage in perpass[start:end] for record in stage]
            if all_spans and q<max(all_spans):positive_specific+=1
            if drop>0:
                assert positive_spans
                score+=Fraction(drop,q)
            window_count+=1
            start=end
    moves=sum(len(stage) for stage in perpass)
    assert score<=2*moves,(score,moves)
    return window_count,positive_specific


def balanced(lo,hi):
    if hi-lo<2:return ()
    mid=(lo+hi)//2
    return ((lo,mid,hi),)+balanced(lo,mid)+balanced(mid,hi)


def affine(h):
    if h==1:return {1}
    p=2 if h%2==0 else 3;ell=6//p;r=1
    while r<=h:r*=ell
    return {p*v+t*r for v in affine(h//p) for t in range(p)}


def pratt(B):
    result=set();a=1
    while a<B:
        b=a
        while b<B:result.add(b);b*=3
        a*=2
    return sorted(result,reverse=True)


def main():
    rng=Random(61171)
    swaps=tree_assignments=windows=specific=0
    # Exhaust all ordered rank trees, all rank assignments, all inverted pairs.
    for n in range(2,6):
        for nodes in trees(0,n):
            for perm in permutations(range(n)):
                values=list(perm);tree_assignments+=1
                for i in range(n):
                    for j in range(i+1,n):
                        if values[i]>values[j]:
                            exact_ledger(values,i,j,nodes);swaps+=1
    trajectories=0
    for n in range(2,17):
        for _ in range(40):
            values=list(range(n));rng.shuffle(values)
            nodes=balanced(0,n) if rng.randrange(2) else trees(0,min(n,5))[0]
            if n>5 and nodes!=balanced(0,n):
                # Full right comb rather than a partial small tree.
                nodes=tuple((lo,lo+1,n) for lo in range(n-1))
            word=[rng.randrange(1,n+1) for _ in range(rng.randrange(1,9))]+[1]
            final,boundaries,perpass=complete_word(values,word,nodes)
            assert final==list(range(n))
            w,s=window_audit(boundaries,perpass,nodes,rng)
            windows+=w;specific+=s;trajectories+=1
    sparse_cases=0
    for h in (2,3,4,6,8,9,12,16,18,24,27,32,48,64):
        P=sorted(affine(h));index={p:i for i,p in enumerate(P)}
        nodes=balanced(0,h)
        passes=[[(index[p],index[p+q],q) for p in P if p+q in index]
                for q in pratt(max(P)+1) if q>h]
        for mode in ('reverse','increasing','residue'):
            order=(list(reversed(range(h))) if mode=='reverse' else
                   list(range(h)) if mode=='increasing' else
                   sorted(range(h),key=lambda i:(i%3,i%2,i)))
            values=[0]*h
            for rank,i in enumerate(order):values[i]=rank
            final,boundaries,perpass=trajectory(values,passes,nodes,verify_complete=True)
            w,s=window_audit(boundaries,perpass,nodes,rng,logical=True)
            windows+=w;specific+=s;sparse_cases+=1
    sharp=0
    for n in (3,4,8,16,32,64,128):
        nodes=balanced(0,n)
        initial=[n-1]+list(range(1,n-1))+[0]
        final,boundaries,perpass=complete_word(initial,[n-1,1],nodes)
        assert final==list(range(n)) and sum(map(len,perpass))==1
        assert sum(boundaries[0].values())==2*n-3
        assert Fraction(sum(boundaries[0].values()),n-1)==2-Fraction(1,n-1)
        assert boundaries[0][nodes[0]]==n-1
        assert sum(boundaries[0][u] for u in nodes[1:])==n-2
        assert Fraction(boundaries[0][nodes[0]],n-1)+sum(boundaries[0][u] for u in nodes[1:])==n-1
        sharp+=1
    cycles=0
    for k in range(8):
        d=2**k;h=64*d;mesh=81*d;A=affine(h)
        assert all(v*d in A for v in (172,388,307,415))
        assert 243*d>216*d>108*d>mesh>h
        assert (388-172)*d==216*d
        assert (415-307)*d==108*d
        assert 172*d%mesh==415*d%mesh
        assert 388*d%mesh==307*d%mesh
        assert 172*d%mesh!=388*d%mesh
        cycles+=1
    print(f'passed {tree_assignments} exhaustive tree/rank assignments, '
          f'{swaps} exact single-swap vectors, {trajectories} complete actual trajectories, '
          f'{sparse_cases} affine restricted trajectories, {windows} nonoverlapping '
          f'node windows including {specific} sharper positive-specific bounds, '
          f'{sharp} sharpness cases and {cycles} stronger scaled quotient cycles')


if __name__=='__main__':main()
