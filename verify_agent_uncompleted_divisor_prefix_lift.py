"""Independent actual-history audit of uncompleted divisor prefix lifting."""
from itertools import permutations, product
from pathlib import Path
from fractions import Fraction
import json
import random
import heapq
from math import gcd
from bisect import bisect_left,insort


def execute(x, word):
    a=list(x);w=c=b=r=0
    for g in word:
        for i in range(g,len(a)):
            b+=1;v=a[i];j=i;moved=False
            while j>=g:
                c+=1
                if a[j-g]<v:break
                a[j]=a[j-g];j-=g;w+=1;moved=True
            a[j]=v;r+=int(moved and j<g)
    assert c==b+w-r
    return tuple(a),dict(W=w,C=c,B=b,R=r)


def defects(x,s):
    return sum(x[i]>x[i+s] for i in range(len(x)-s))


def inventory(x,weights):
    return sum((w*defects(x,s) for s,w in weights.items()),Fraction())


def swap_trace(x,word):
    a=list(x)
    for q in word:
        for i in range(q,len(a)):
            j=i
            while j>=q and a[j-q]>a[j]:
                old=tuple(a);left=j-q;right=j
                a[left],a[right]=a[right],a[left]
                yield old,tuple(a),left,right
                j-=q


def pratt(n):
    out=set();u=1
    while u<n:
        v=u
        while v<n:out.add(v);v*=3
        u*=2
    return sorted(out,reverse=True)


def rank_inventory(x,f):
    return sum((f[x[i]-x[j]] for i in range(len(x)) for j in range(i+1,len(x))
                if x[i]>x[j]),Fraction())


def rank_net_audit():
    rng=random.Random(111219);families=[];signed_events=0
    for K in (1,2,3,4,8,16,32):
        g=4*K
        for n in (g+1,2*g+3):
            x=list(range(n));x[0],x[K],x[g-K],x[g]=g-K,0,g,K
            assert all(defects(x,h)==0 for h in range(3*K,4*K))
            entry,prefix=execute(x,[3*K])
            assert entry==tuple(x) and prefix['W']==0
            y,step=execute(entry,[g]);assert step['W']==1
            kernels=[{r:Fraction(r.bit_length(),r) for r in range(1,n)},
                     {r:Fraction(rng.randrange(-5,6),rng.randrange(1,6)) for r in range(1,n)}]
            fees=[]
            for f in kernels:
                direct=rank_inventory(x,f)-rank_inventory(y,f)
                formula=2*sum((f[r] for r in range(K+1,3*K+1)),Fraction())-f[2*K]
                assert direct==formula
                fees.append(str(direct))
            f=kernels[0];net=Fraction(fees[0])
            shell=sum((f[r] for r in range(K+1,2*K+1)),Fraction())
            assert net>=shell>=Fraction(K.bit_length(),2)
            assert net<=4*(3*K).bit_length()
            end,tail=execute(y,pratt(n))
            if K&(K-1)==0:
                assert end==tuple(range(n)) and tail['W']==2
            families.append(dict(n=n,K=K,g=g,explicit_prefix=[3*K],
                                 actual_held_orders=list(range(3*K,4*K)),
                                 prefix_cost=prefix,g_cost=step,
                                 logarithmic_kernel_net_drop=fees[0],
                                 signed_kernel_net_drop=fees[1],shell_mass=str(shell)))
    for n in range(3,15):
        for trial in range(10):
            x=list(range(n));rng.shuffle(x)
            word=[rng.randrange(1,n) for _ in range(3)]+[1]
            f={r:Fraction(rng.randrange(-5,6),rng.randrange(1,6)) for r in range(1,n)}
            for before,after,u,v in swap_trace(x,word):
                A,B=before[u],before[v];formula=f[A-B]
                for C in before[u+1:v]:
                    if C<B:formula+=f[A-C]-f[B-C]
                    elif C>A:formula+=f[C-B]-f[C-A]
                    else:formula+=f[A-C]+f[C-B]
                assert rank_inventory(before,f)-rank_inventory(after,f)==formula
                signed_events+=1
    for n in (6,16,64,129):
        x=[1,4,0,3,5,2]+list(range(6,n))
        entry,prefix=execute(x,[3]);y,step=execute(entry,[4])
        assert entry==tuple(x) and prefix['W']==0 and step['W']==1
        f={r:Fraction(rng.randrange(-10,11),rng.randrange(1,8)) for r in range(1,n)}
        assert rank_inventory(x,f)-rank_inventory(y,f)==f[1]+f[3]+f[4]
    return dict(families=families,signed_net_exchange_checks=signed_events,unit_span_tests=4)


def closure(n,word):
    held={0}
    for q in word:
        for i in range(q,n):
            if i-q in held:held.add(i)
    return held


def acquired_closure_audit():
    rows=[];dense_cases=[];coprime=[]
    for K in (1,2,3,4,8,16):
        n=4*K+1;x=list(range(n))
        x[0],x[K],x[3*K],x[4*K]=3*K,0,4*K,K
        true_orders={h for h in range(1,n) if defects(x,h)==0}
        assert true_orders==set(range(3*K,4*K))
        held=closure(n,sorted(true_orders))
        assert held==true_orders|{0}
        end,cost=execute(x,sorted(true_orders))
        assert end==tuple(x) and cost==dict(W=0,C=K*(K+3)//2,B=K*(K+3)//2,R=0)
        dense_cases.append(dict(K=K,n=n,minimum_full_interval_prefix_passes=K,
                                mandatory_prefix_scans=cost['B']))
    for m in (1,2,3,4,8,16,32,64):
        local_n=3*m+2;g=local_n-1
        z=[None]*local_n;rank=0
        for residue in (1,2,0):
            for i in range(residue,local_n,3):z[i]=rank;rank+=1
        assert z[0]==2*m+1 and z[g]==m and sorted(z)==list(range(local_n))
        for n in (local_n,2*local_n+1):
            x=z+list(range(local_n,n))
            prefix=[3*h for h in pratt(n) if 3*h<n]
            held=closure(n,prefix)
            assert held==set(range(0,n,3)) and g not in held
            before=tuple(x);paid=dict(W=0,C=0,B=0,R=0)
            for q in prefix:
                for parent in (2*q,3*q):
                    assert all(before[i-parent]<before[i] for i in range(parent,n))
                before,cost=execute(before,[q])
                for name in paid:paid[name]+=cost[name]
            assert before==tuple(x) and paid['W']==paid['R']==0 and paid['C']==paid['B']
            y,gcost=execute(before,[g])
            assert gcost['W']==1 and gcost['R']==1 and gcost['C']==gcost['B']==n-g
            near=[h for h in held if 4*h>=3*g and h<g]
            assert all(defects(before,h)==0 for h in near)
            f={r:Fraction(r.bit_length(),r) for r in range(1,n)}
            net=rank_inventory(before,f)-rank_inventory(y,f)
            exact=2*sum((f[r] for r in range(m+1,2*m+2)),Fraction())-f[m+1]
            assert net==exact
            shell=sum((f[r] for r in range(m+1,2*m+1)),Fraction())
            assert net>=shell>=Fraction(m.bit_length(),2)
            tail=pratt(n);out,full=execute(x,prefix+[g]+tail)
            assert out==tuple(range(n))
            assert full['B']==sum(n-q for q in prefix+[g]+tail)
            assert full['W']<=1+(n//2)*len(tail)
            rows.append(dict(n=n,local_n=local_n,m=m,g=g,prefix=prefix,
                             acquired_closure=sorted(held),acquired_near_g=near,
                             prefix_cost=paid,g_cost=gcost,net_rank_potential_drop=str(net),
                             shell_mass=str(shell),whole_cost=full))
            if m>=2:
                q=3*m-1
                changed,qcost=execute(before,[q])
                assert qcost==dict(W=2,C=n-q,B=n-q,R=2)
                assert changed[0]==2*m and changed[g]==m+1
                coprime_held=closure(n,prefix+[q])
                expected={i for i in range(n) if any((i-b*q)%3==0 for b in range(i//q+1))}
                assert coprime_held==expected and g not in coprime_held
                after,target=execute(changed,[g])
                assert target==dict(W=1,C=n-g,B=n-g,R=1)
                net=rank_inventory(changed,f)-rank_inventory(after,f)
                exact=2*sum((f[r] for r in range(m+2,2*m+1)),Fraction())-f[m-1]
                assert net==exact
                original_potential=rank_inventory(before,f)
                connector_potential=rank_inventory(changed,f)
                final_potential=rank_inventory(after,f)
                q_net=original_potential-connector_potential
                combined_net=original_potential-final_potential
                assert combined_net==q_net+net
                if m>=4:assert net>=Fraction(m.bit_length(),4)
                conductor=2*(q-1)
                expanded=closure(2*conductor+3,[3,q])
                assert conductor-1 not in expanded
                assert all(i in expanded for i in range(conductor,2*conductor+3))
                done,total=execute(x,prefix+[q,g]+tail)
                assert done==tuple(range(n))
                coprime.append(dict(n=n,m=m,q=q,g=g,prefix=prefix+[q],
                                    acquired_closure=sorted(coprime_held),conductor=conductor,
                                    prefix_moves=2,connector_cost=qcost,target_cost=target,
                                    original_potential=str(original_potential),
                                    after_connector_potential=str(connector_potential),
                                    after_target_potential=str(final_potential),
                                    q_net_drop=str(q_net),target_net_drop=str(net),
                                    combined_net_drop=str(combined_net),whole_cost=total))
    return dict(families=rows,four_key_minimum_acquisition=dense_cases,coprime_families=coprime)


def divisor_compilation_audit():
    rows=[]
    for n,word in ((4,(2,1)),(5,(4,2,1)),(6,(3,1)),(6,(4,2,1)),
                   (7,(6,3,1)),(8,(4,2,1)),(8,(6,2,1)),(8,(5,1))):
        inputs=list(permutations(range(n)));ident=tuple(range(n))
        maxima=[];held={0};compiled=[];macro_bounds=[]
        for j,g in enumerate(word):
            prev=word[j-1] if j else n
            legal=[x for x in inputs if j==0 or all(x[i]<x[i+prev] for i in range(n-prev))]
            maximum=max(execute(x,[g])[1]['W'] for x in legal)
            maxima.append(maximum)
            holes=[k for k in range(1,(n-1)//g+1) if k*g not in held]
            c=1+max(holes,default=0)
            macro=[]
            for k in pratt(c):
                q=k*g
                if q>=n or q in held:continue
                assert 2*q>=n or 2*q in held
                assert 3*q>=n or 3*q in held
                macro.append(q)
                held=closure(n,list(held-{0})+[q])
            assert g in held
            scans=sum(n-q for q in macro)
            assert scans<=64*maximum
            macro_bounds.append(dict(target=g,macro=macro,scans=scans,stage_max=maximum))
            compiled+=macro
        best=-1;attainer=None
        for x in inputs:
            y,cost=execute(x,word)
            assert y==ident
            if cost['W']>best:best=cost['W'];attainer=x
        assert best==sum(maxima)
        state=attainer
        for g,maximum in zip(word,maxima):
            state,cost=execute(state,[g])
            assert cost['W']==maximum
        y,original=execute(attainer,word);z,refined=execute(attainer,compiled)
        assert y==z==ident and refined['W']<=original['W']
        assert refined['B']<=64*original['W']
        rows.append(dict(n=n,word=word,macros=macro_bounds,compiled=compiled,
                         common_attainer=attainer,original_cost=original,compiled_cost=refined))
    atom=[]
    for k in range(2,11):
        n=1<<k;x=list(range(1,n,2))+list(range(0,n,2))
        word=[1<<j for j in range(k-1,-1,-1)]
        y,cost=execute(x,word)
        assert y==tuple(range(n)) and cost['W']<=n*k//2
        assert cost['B']==n*k-n+1
        z,refined=execute(x,pratt(n))
        assert z==y
        atom.append(dict(n=n,original=cost,pratt=refined))
    return dict(divisor_chain_cases=rows,dyadic_atom_cases=atom)


def single_order_macro_audit():
    cases=0;nondivisor=0;maxima_checks=0
    examples=[]
    for n in range(2,25):
        for h in range(1,n):
            for g in range(1,n):
                held=closure(n,[h]);holes=[k for k in range(1,(n-1)//g+1) if k*g not in held]
                E=sum(n-k*g for k in holes)
                witnesses=[]
                for order in (range(h),reversed(range(h))):
                    x=[None]*n;rank=0
                    for r in order:
                        for i in range(r,n,h):x[i]=rank;rank+=1
                    z,pcost=execute(x,[h]);assert z==tuple(x) and pcost['W']==0
                    y,cost=execute(x,[g])
                    witnesses.append((x,y,cost,pcost))
                assert witnesses[0][2]['W']+witnesses[1][2]['W']==E
                macro=[];c=1+max(holes,default=0)
                for k in pratt(c):
                    q=k*g
                    if q>=n or q in held:continue
                    assert 2*q>=n or 2*q in held
                    assert 3*q>=n or 3*q in held
                    macro.append(q);held=closure(n,list(held-{0})+[q])
                bill=sum(n-q for q in macro)
                best=max(witnesses,key=lambda item:item[2]['W'])
                assert bill<=E<=2*best[2]['W']
                original=list(best[0])
                for r in range(h):original[r::h]=reversed(original[r::h])
                entry,first=execute(original,[h])
                firstmax=sum(n-k*h for k in range(1,(n-1)//h+1))
                assert entry==tuple(best[0]) and first['W']==firstmax
                end,two_pass=execute(original,[h,g])
                assert end==best[1] and two_pass['W']==firstmax+best[2]['W']
                assert firstmax+bill<=2*two_pass['W']
                for x,y,cost,pcost in witnesses:
                    z,compiled=execute(x,macro)
                    assert z==y and compiled['W']<=cost['W'] and compiled['B']==bill
                cases+=1;nondivisor+=int(h%g!=0 and g%h!=0)
                if (n,h,g) in ((8,3,2),(12,5,3),(24,7,4)):
                    examples.append(dict(n=n,h=h,g=g,hole_pair_inventory=E,
                                         witness_moves=[w[2]['W'] for w in witnesses],macro=macro,
                                         macro_scans=bill,paid_prefix_cost=best[3]))
    for n in range(2,8):
        for h in range(1,n):
            maxima={g:0 for g in range(1,n)}
            for x in permutations(range(n)):
                if not all(x[i]<x[i+h] for i in range(n-h)):continue
                for g in range(1,n):maxima[g]=max(maxima[g],execute(x,[g])[1]['W'])
            for g,M in maxima.items():
                E=sum(n-k*g for k in range(1,(n-1)//g+1) if (k*g)%h)
                assert E<=2*M and M<=E
                maxima_checks+=1
    two=[]
    for r in range(3,65):
        g=r*r-r-1;n=g+r;S=closure(n,[r,r+1])
        assert g not in S and all(g-d in S and g+d in S for d in range(1,r))
        holes=[i for i in range(g+1) if i not in S]
        held=[i for i in range(g+1) if i in S]
        order=holes+held+list(range(g+1,n))
        x=[None]*n
        for rank,i in enumerate(order):x[i]=rank
        assert all(x[i]<x[i+h] for h in (r,r+1) for i in range(n-h))
        before,pcost=execute(x,[r,r+1]);after,gcost=execute(before,[g])
        assert before==tuple(x) and pcost==dict(W=0,C=2*n-2*r-1,B=2*n-2*r-1,R=0)
        assert gcost==dict(W=1,C=r,B=r,R=1)
        assert x[0]==x[g]+1 and 2*g>=n
        # Every two candidate target inversions contradict these two
        # genuinely held cross-edge orders.
        for i in range(r):
            for j in range(i+1,r):
                assert g+i-j in S and g+j-i in S
        two.append(dict(r=r,n=n,target=g,prefix=[r,r+1],prefix_cost=pcost,
                        target_cost=gcost,exact_macro_scans=r,exact_max_target_moves=1,
                        incomparable_target_pairs=r))
    # Smallest member: independently exhaust the true two-order image.
    maximum=0;image_count=0
    for x in permutations(range(8)):
        if not all(x[i]<x[i+h] for h in (3,4) for i in range(8-h)):continue
        maximum=max(maximum,execute(x,[5])[1]['W']);image_count+=1
    assert maximum==1
    return dict(single_order_cases=cases,nondivisor_cases=nondivisor,
                exact_static_maxima=maxima_checks,examples=examples,
                two_order_families=two,two_order_n8_image_size=image_count)


def retirement_audit():
    rows=[];counter_swaps=0
    for K in (1,2,3,4,8,16,32,64):
        for g in sorted({3*K,7*K+1,max(3*K,K*K)}):
            n=g+1;x=list(range(n))
            x[0],x[K],x[g-K],x[g]=g-K,0,g,K
            held=list(range(g-K,g))
            assert all(defects(x,h)==0 for h in held)
            entry,prefix_cost=execute(x,held)
            assert entry==tuple(x) and prefix_cost['W']==0
            y,step=execute(entry,[g])
            assert step['W']==1
            expected=list(range(n))
            expected[0],expected[K]=K,0
            expected[g-K],expected[g]=g,g-K
            assert y==tuple(expected)
            for s in range(1,K+1):
                assert defects(y,s)==(4 if s<K else 2)
                assert defects(x,s)==defects(y,s)
            end,cleanup=execute(y,[K])
            assert end==tuple(range(n)) and cleanup['W']==2
            trace=list(swap_trace(y,[K]))
            assert len(trace)==2
            for weights in ({s:Fraction(1) for s in range(1,K+1)},
                            {s:Fraction(1,s) for s in range(1,K+1)}):
                price=4*sum((weights[s] for s in range(1,K)),Fraction())+2*weights[K]
                assert inventory(y,weights)==price
                for before,after,a,b in trace:
                    assert inventory(before,weights)-inventory(after,weights)==price/2
                    counter_swaps+=1
            if K&(K-1)==0:
                end,tail=execute(y,pratt(n))
                assert end==tuple(range(n)) and tail['W']==2
            rows.append(dict(n=n,K=K,held_gaps=held,prefix_moves=0,
                             g_pass_moves=1,output_inventory=4*K-2,
                             cleanup_moves=2,harmonic_inventory=str(inventory(y,{s:Fraction(1,s) for s in range(1,K+1)}))))
    rng=random.Random(111215);events=capacity_checks=repricing_checks=0
    for n in range(3,17):
        for trial in range(20):
            x=list(range(n));rng.shuffle(x)
            support=rng.sample(range(1,n),rng.randrange(1,n))
            weights={s:Fraction(rng.randrange(1,6),rng.randrange(1,6)) for s in support}
            mass=sum(weights.values(),Fraction())
            word=[rng.randrange(1,n) for _ in range(4)]+[1]
            trace=list(swap_trace(x,word))
            out,cost=execute(x,word)
            assert len(trace)==cost['W'] and out==tuple(range(n))
            edges={(i,j):Fraction(1+(i+3*j+trial)%5,1+(i+j)%4)
                   for i in range(n) for j in range(i+1,n)
                   if (i+j+trial)%3==0 or j==i+1}
            outgoing=[sum((w for (a,b),w in edges.items() if a==i),Fraction()) for i in range(n)]
            incoming=[sum((w for (a,b),w in edges.items() if b==i),Fraction()) for i in range(n)]
            load=max(outgoing[i]+incoming[i+q]-edges.get((i,i+q),Fraction())
                     for q in set(word) for i in range(n-q))
            total=sum(edges.values(),Fraction())/load
            adjacent=sum((edges.get((i,i+1),Fraction()) for i in range(n-1)),Fraction())/load
            assert 2*total-adjacent<=n-1 and total<=n-1
            capacity_checks+=1
            if trial<3 and trace:
                potentials=[]
                for t in range(len(trace)+1):
                    raw={s:Fraction(1+(s*7+t*3)%5) for s in range(1,n)}
                    normalizer=2*sum(raw.values(),Fraction())
                    potentials.append({s:w/normalizer for s,w in raw.items()})
                drops=repricing=Fraction()
                for t,(before,after,a,b) in enumerate(trace):
                    drop=inventory(before,potentials[t])-inventory(after,potentials[t])
                    assert drop<=1
                    drops+=drop
                    repricing+=inventory(after,potentials[t+1])-inventory(after,potentials[t])
                assert drops==inventory(x,potentials[0])-inventory(out,potentials[-1])+repricing
                assert drops<=cost['W']
                repricing_checks+=1
            for before,after,a,b in trace:
                retired=sum((w for s,w in weights.items() for i in range(n-s)
                             if before[i]>before[i+s] and after[i]<after[i+s]),Fraction())
                A,B=before[a],before[b]
                oriented=weights.get(b-a,Fraction())
                oriented+=sum((w for s,w in weights.items() if a+s<n and a+s!=b
                               and B<before[a+s]<A),Fraction())
                oriented+=sum((w for s,w in weights.items() if b-s>=0 and b-s!=a
                               and B<before[b-s]<A),Fraction())
                assert retired==oriented
                assert inventory(before,weights)-inventory(after,weights)<=retired<=2*mass
                events+=1
    return dict(counterexample_families=rows,counterexample_weighted_swaps=counter_swaps,
                weighted_retirement_events=events,endpoint_capacity_checks=capacity_checks,
                signed_repricing_histories=repricing_checks)


def consecutive_comparison_bridge_audit():
    analytic=[];literal=[];early_checks=0
    parameters=set()
    for h in (3,5,8,12,16,24,32,48,64):
        for n in sorted({2*h+1,8*h+1,16*h,32*h+3,h*h+1}):
            for g in sorted({1,2,3,max(1,h//5),max(1,h//2),h-1,h+2,max(1,n//4)}):
                if 1<=g<n:parameters.add((n,h,g))
    for n,h,g in sorted(parameters):
        S=closure(n,[h,h+1]);holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
        if not holes:continue
        c=1+max(holes);L=c//4
        quotient={k for k in range(c+1) if k*g>=n or k*g in S}
        minimum=min(quotient-{0});J=sum(k not in quotient for k in range(1,L+1))
        if c>=128:
            assert 64*J*J>=c
            assert J>=min(minimum-1,L)
            if minimum<=L:assert J>=L//minimum
            early_checks+=1
        macro=[];held=set(S)
        for k in pratt(c):
            q=k*g
            if q>=n or q in held:continue
            assert 2*q>=n or 2*q in held
            assert 3*q>=n or 3*q in held
            macro.append(q);held=closure(n,list(held-{0})+[q])
        bill=sum(n-q for q in macro);B=n-g
        source_raw=[[i-h*(i%h) for i in range(n)],
                    [i+(h-1)*(i%(h+1)) for i in range(n)]]
        sources=[]
        for raw in source_raw:
            assert len(set(raw))==n
            ranks={v:i for i,v in enumerate(sorted(raw))}
            x=[ranks[v] for v in raw]
            assert all(x[i]<x[i+q] for q in (h,h+1) for i in range(n-q))
            sources.append(x)
        block=[]
        for start in range(0,n,h):block+=list(reversed(range(start,min(n,start+h))))
        assert all(block[i]<block[i+q] for q in (h,h+1) for i in range(n-q))
        sources.append(block)
        moves=[]
        for x in sources:
            moves.append(sum(x[i]>x[j] for i in range(n) for j in range(i+g,n,g)))
        witness=max(moves)
        assert bill<=2048*(B+witness)
        branch='bounded_conductor' if c<128 else ('long' if n>=16*h else 'short')
        if c>=128 and 2*g<n:
            assert (c-1)*g<=h*(h-1)-1
            if n>=16*h:
                assert 16*witness>=n*J
                for k in range(1,L+1):
                    if k in quotient:continue
                    t=k*g;a,b=divmod(t,h)
                    assert a<b and 3*t<h*h
                    count1=sum(sources[0][i]>sources[0][i+t] for i in range(n-t))
                    count2=sum(sources[1][i]>sources[1][i+t] for i in range(n-t))
                    assert 8*(count1+count2)>=n
                    assert Fraction(h-b,h)+Fraction(b-a,h+1)>=Fraction(1,2)
            else:
                assert 4*g<h and 512*moves[2]>=n*c
        analytic.append(dict(n=n,h=h,g=g,conductor=c,early_holes=J,
                             branch=branch,macro_scans=bill,B=B,witness_moves=moves))
        if n<=401 and len(literal)<48 and (c>=128 or (n+h+g)%13==0):
            which=moves.index(witness);x=sources[which]
            entry,prefix=execute(x,[h,h+1])
            direct,dcost=execute(entry,[g]);refined,rcost=execute(entry,macro)
            assert entry==tuple(x) and prefix['W']==0 and prefix['C']==prefix['B']==2*n-2*h-1
            assert dcost['W']==witness and direct==refined and rcost['W']<=dcost['W']
            assert rcost['B']==bill
            literal.append(dict(n=n,h=h,g=g,source=which,macro=macro,
                                prefix_cost=prefix,direct_cost=dcost,macro_cost=rcost))
    return dict(parameter_cases=len(analytic),early_hole_checks=early_checks,
                analytic_cases=analytic,literal_cases=literal)


def general_two_generator_audit():
    phase_checks=0;density_checks=0;rows=[];branch_counts={}
    def move_count(x,g):
        total=0
        for r in range(min(g,len(x))):
            seen=[]
            for key in x[r::g]:
                at=bisect_left(seen,key);total+=len(seen)-at;insort(seen,key)
        return total
    def macro_for(n,a,b,g):
        S=closure(n,[a,b]);holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
        if not holes:return [],1,S
        c=1+max(holes);macro=[];held=set(S)
        for k in pratt(c):
            q=k*g
            if q>=n or q in held:continue
            assert 2*q>=n or 2*q in held
            assert 3*q>=n or 3*q in held
            macro.append(q);held=closure(n,list(held-{0})+[q])
        return macro,c,S
    def coprime_source(n,a,b,g):
        nonlocal phase_checks,density_checks
        if min(a,b)==1:return list(range(n)),0
        macro,c,S=macro_for(n,a,b,g);best=-1;winner=None
        all_distance_totals=[]
        early=[k*g for k in range(1,c//4+1) if k*g<n and k*g not in S]
        for p,q in ((a,b),(b,a)):
            inv=pow(q,-1,p);sums={t:0 for t in early}
            for phase in range(p):
                raw=[p*(i+phase)-(p*q-1)*((inv*(i+phase))%p) for i in range(n)]
                assert len(set(raw))==n
                ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
                assert all(x[i]<x[i+h] for h in (a,b) for i in range(n-h))
                fee=move_count(x,g)
                if fee>best:best=fee;winner=x
                for t in early:sums[t]+=sum(x[i]>x[i+t] for i in range(n-t))
                phase_checks+=1
            all_distance_totals.append({t:Fraction(sums[t],p) for t in early})
        for t in early:
            assert all_distance_totals[0][t]+all_distance_totals[1][t]==Fraction((n-t)*(a*b-t),a*b)
            density_checks+=1
        if c>=128 and 2*g<n:
            assert 4096*best*best>=n*n*c
        return winner,best
    params=set()
    for a,b in ((2,7),(3,8),(4,9),(5,13),(7,20),(11,29),(17,37)):
        for n in (a+b+3,2*b+7,4*b+3,a*b+1):
            for g in (1,2,max(1,a-1),a+1,max(1,n//3)):
                if g<n:params.add((n,a,b,g))
    for a,b in ((6,15),(10,25),(12,21),(18,33),(6,6),(4,12)):
        for n in (2*b+3,4*b+5,4*a*b//gcd(a,b)+3):
            for g in (1,2,gcd(a,b),2*gcd(a,b),max(1,n//3)):
                if g<n:params.add((n,a,b,g))
    for n in (3,5,8,11):
        for a,b in ((1,9),(2,17),(13,17),(12,18),(4,12)):
            for g in range(1,n):params.add((n,a,b,g))
    params.update({(1264,34,74,2),(1265,34,74,4)})
    for n,a,b,g in sorted(params):
        macro,c,S=macro_for(n,a,b,g);d=gcd(a,b);B=n-g
        if g in S:
            x=list(range(n));branch='held'
        elif d==1:
            x,_=coprime_source(n,a,b,g);branch='coprime'
        elif g%d==0:
            x=[None]*n;offset=0
            for r in range(min(d,n)):
                l=len(range(r,n,d));local,_=coprime_source(l,a//d,b//d,g//d)
                localmacro,_,_=macro_for(l,a//d,b//d,g//d)
                assert [q//d for q in macro if q//d<l]==localmacro
                for j,v in enumerate(local):x[r+j*d]=offset+v
                offset+=l
            branch='gcd_divides_target'
        else:
            choices=[]
            for order in (range(d),reversed(range(d))):
                candidate=[None]*n;rank=0
                for r in order:
                    for i in range(r,n,d):candidate[i]=rank;rank+=1
                choices.append(candidate)
            x=max(choices,key=lambda z:move_count(z,g));branch='gcd_crossing_target'
            if c>=128 and 2*g<n:assert 64*move_count(x,g)>=n*c
        entry,pcost=execute(x,[a,b]);out,original=execute(entry,[g]);end,refined=execute(entry,macro)
        assert entry==tuple(x) and pcost['W']==0 and pcost['B']==max(0,n-a)+max(0,n-b)
        assert out==end and refined['W']<=original['W']
        assert refined['B']<=1024*(B+original['W'])
        if c>=128 and 2*g<n:assert refined['B']<=1024*original['W']
        branch_counts[branch]=branch_counts.get(branch,0)+1
        rows.append(dict(n=n,a=a,b=b,g=g,branch=branch,conductor=c,
                         prefix_cost=pcost,target_cost=original,macro_cost=refined,macro=macro,
                         original_source=x))
    return dict(status='PASS',cases=len(rows),branches=branch_counts,
                actual_phase_sources=phase_checks,exact_phase_density_checks=density_checks,rows=rows)


def interval_generator_audit():
    phases=density_checks=hole_checks=0;rows=[]
    params=set()
    for h in (2,3,4,5,8,12,17,24,33):
        for width in sorted({1,2,max(1,h//3),h-1}):
            if width>=h:continue
            conductor=h*((h-2+width)//width)
            for n in (h+width+3,2*h+7,conductor+1):
                for g in sorted({1,2,max(1,h-1),h+1,max(1,n//3)}):
                    if g<n:params.add((n,h,width,g))
    for h in (3,8,17):
        for width in (1,2,h-1):
            for n in (h-1,h+1):
                for g in (1,max(1,n//2),n-1):
                    if 1<=g<n:params.add((n,h,width,g))
    for n,h,width,g in sorted(params):
        prefix=list(range(h,h+width+1));S=closure(n,prefix)
        expected_conductor=h*((h-2+width)//width)
        extended=closure(expected_conductor+h+1,prefix)
        assert expected_conductor-1 not in extended
        assert all(t in extended for t in range(expected_conductor,expected_conductor+h+1))
        for t in range(1,expected_conductor+h+1):
            a,b=divmod(t,h)
            assert (t not in extended)==(b>width*a)
            hole_checks+=1
        holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
        if not holes:continue
        c=1+max(holes);macro=[];held=set(S)
        for k in pratt(c):
            q=k*g
            if q>=n or q in held:continue
            assert 2*q>=n or 2*q in held
            assert 3*q>=n or 3*q in held
            macro.append(q);held=closure(n,list(held-{0})+[q])
        early=[k*g for k in range(1,c//4+1) if k*g not in S]
        averages=[];best=-1;chosen=None;chosen_kind=None
        for kind,period in ((0,h),(1,h+width)):
            count={t:0 for t in early}
            for shift in range(period):
                if kind==0:raw=[width*(i+shift)-(h+width-1)*((i+shift)%h) for i in range(n)]
                else:raw=[width*(i+shift)+(h-1)*((i+shift)%(h+width)) for i in range(n)]
                assert len(set(raw))==n
                ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
                assert all(x[i]<x[i+q] for q in prefix for i in range(n-q))
                fee=sum(x[i]>x[j] for i in range(n) for j in range(i+g,n,g))
                if fee>best:best=fee;chosen=x;chosen_kind=(kind,shift)
                for t in early:count[t]+=sum(x[i]>x[i+t] for i in range(n-t))
                phases+=1
            averages.append({t:Fraction(count[t],period) for t in early})
        for t in early:
            assert averages[0][t]+averages[1][t]==Fraction((n-t)*(h*(h+width)-width*t),h*(h+width))
            density_checks+=1
        entry,pcost=execute(chosen,prefix);direct,original=execute(entry,[g]);end,refined=execute(entry,macro)
        assert entry==tuple(chosen) and pcost['W']==0
        assert pcost['C']==pcost['B']==sum(max(0,n-q) for q in prefix)
        assert direct==end and refined['W']<=original['W']==best
        assert refined['B']<=1024*((n-g)+best)
        if c>=128 and 2*g<n:
            assert 4096*best*best>=n*n*c
            assert refined['B']<=1024*best
        rows.append(dict(n=n,h=h,width=width,target=g,quotient_conductor=c,
                         physical_conductor=expected_conductor,source_kind_shift=chosen_kind,
                         source=chosen,prefix=prefix,prefix_cost=pcost,
                         target_cost=original,macro=macro,macro_cost=refined))
    return dict(status='PASS',cases=len(rows),phase_sources=phases,
                exact_density_checks=density_checks,semigroup_membership_checks=hole_checks,rows=rows)


def three_generator_gluing_audit():
    rows=[];phase_sources=0;density_checks=0;membership_checks=0
    parameters=set()
    for u,k in ((2,2),(3,2),(4,3),(5,4),(7,5),(11,3),(17,2)):
        p=u;q=u*(k+1)+1;r=2*u*k+1;conductor=2*(p-1)*(q-1)+r-1
        for n in (2*q+5,conductor+1):
            for g in (1,2,3,max(1,p-1),r-2,max(1,n//3)):
                if g<n:parameters.add((n,p,q,r,g))
    parameters.update({(200,5,7,101,1),(201,5,7,101,2),(260,7,11,141,1),
                       (8,3,7,13,1),(9,3,7,13,2)})
    def fee(x,g):
        value=0
        for start in range(min(g,len(x))):
            seen=[]
            for key in x[start::g]:
                j=bisect_left(seen,key);value+=len(seen)-j;insort(seen,key)
        return value
    for n,p,q,r,g in sorted(parameters):
        assert gcd(p,q)==1 and r%2
        T=closure(max(r+1,p*q+1),[p,q]);assert r in T
        prefix=[2*p,r,2*q];cs=2*(p-1)*(q-1)+r-1
        unbounded=closure(cs+max(prefix)+1,prefix)
        assert cs-1 not in unbounded and all(t in unbounded for t in range(cs,cs+max(prefix)+1))
        for t in range(cs+max(prefix)+1):
            expected=(t//2 in T) if t%2==0 else (t>=r and (t-r)//2 in T)
            # T may need a larger truncation than its first constructed range.
            if t//2>=max(T)+1:T=closure(t+1,[p,q])
            expected=(t//2 in T) if t%2==0 else (t>=r and (t-r)//2 in T)
            assert (t in unbounded)==expected;membership_checks+=1
        S=closure(n,prefix);holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
        if not holes:continue
        c=1+max(holes);early=[k*g for k in range(1,c//4+1) if k*g not in S]
        macro=[];held=set(S)
        for k in pratt(c):
            h=k*g
            if h>=n or h in held:continue
            assert 2*h>=n or 2*h in held
            assert 3*h>=n or 3*h in held
            macro.append(h);held=closure(n,list(held-{0})+[h])
        ell=(r-1)//2;all_avgs=[];best=-1;chosen=None;which=None
        for typ,period in ((0,2*p),(1,2*q),(2,2)):
            a,b=(p,q) if typ==0 else (q,p)
            inverse=pow(b,-1,a) if typ<2 else None
            def base(j):
                return a*j-(a*b-1)*((inverse*j)%a) if typ<2 else j
            counts={t:0 for t in early}
            for phase in range(period):
                raw=[]
                for i in range(n):
                    j,parity=divmod(i+phase,2)
                    raw.append(2*base(j if parity==0 else j-ell)+parity)
                assert len(set(raw))==n
                ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
                assert all(x[i]<x[i+h] for h in prefix for i in range(n-h))
                f=fee(x,g)
                if f>best:best=f;chosen=x;which=(typ,phase)
                for t in early:counts[t]+=sum(x[i]>x[i+t] for i in range(n-t))
                phase_sources+=1
            all_avgs.append({t:Fraction(counts[t],period) for t in early})
        for t in early:
            if c>=128 and 2*g<n and (g%2==0 or 8*r<c*g):
                assert sum(avg[t] for avg in all_avgs)>=Fraction(n-t,4)
                density_checks+=1
        entry,pcost=execute(chosen,prefix);direct,dcost=execute(entry,[g]);end,mcost=execute(entry,macro)
        assert entry==tuple(chosen) and pcost['W']==0
        assert pcost['C']==pcost['B']==sum(max(0,n-h) for h in prefix)
        assert direct==end and mcost['W']<=dcost['W']==best
        assert mcost['B']<=4096*((n-g)+best)
        branch='small'
        if c>=128 and 2*g<n:
            if g%2==1 and 8*r>=c*g:
                branch='large_odd';assert 256*best>=n*c
            else:
                branch='even' if g%2==0 else 'small_odd'
                assert 192**2*best*best>=n*n*c
        rows.append(dict(n=n,p=p,q=q,r=r,target=g,quotient_conductor=c,branch=branch,
                         selected_source_type_phase=which,source=chosen,prefix=prefix,
                         prefix_cost=pcost,target_cost=dcost,macro=macro,macro_cost=mcost))
    return dict(status='PASS',cases=len(rows),phase_sources=phase_sources,
                density_checks=density_checks,membership_checks=membership_checks,rows=rows)


def iterated_gluing_audit():
    towers=[[(2,3)],[(3,4)],[(2,3),(2,5)],[(2,3),(2,5),(2,17)],
            [(3,4),(2,7)],[(2,5),(3,7)],[(3,5),(2,11)],
            [(2,3),(3,5),(2,11)],[(5,6),(3,11)],
            [(4,5),(3,13)],[(2,3),(2,5),(2,17),(2,65)]]
    rows=[];density_checks=phase_sources=membership_checks=0
    def build(tower):
        gens=[1];F=-1;types=[];A=0;D=1
        for d,r in tower:
            assert d>=2 and gcd(d,r)==1 and r in closure(r+1,gens)
            inv=pow(r,-1,d)
            def lift(z,mod=d,connector=r,inverse=inv):
                def source(i):
                    s=(inverse*i)%mod;j=(i-s*connector)//mod
                    return mod*z(j)+s
                return source
            types=[(lift(z),d*period,d*weight) for z,period,weight in types]
            types.append((lift(lambda j:j),d,d))
            gens=[d*g for g in gens]+[r];F=d*F+(d-1)*r
            A=d*(A+1);D*=d
            assert sum(w for z,P,w in types)==A and A<2*D
        return gens,F,types,A,D
    for tower in towers:
        gens,F,types,A,D=build(tower)
        S=closure(max(F+2,1),gens)
        assert F not in S if F>=0 else True
        for t in range(F+1):
            assert ((t in S)+(F-t in S))==1
            membership_checks+=1
        density={}
        for t in range(1,F+1):
            if t in S:continue
            total=Fraction()
            for z,period,weight in types:
                count=sum(z(i)>z(i+t) for i in range(period))
                total+=Fraction(weight*count,period)
            assert total>=1
            density[t]=total;density_checks+=1
        for n in sorted({max(3,min(gens)+2),max(3,F+2),max(4,F+min(gens)+1)}):
            held_entry=closure(n,gens)
            for g in sorted({1,2,max(1,min(gens)-1),max(1,n//3),max(1,n//2)}):
                if g>=n or g in held_entry:continue
                holes=[k for k in range(1,(n-1)//g+1) if k*g not in held_entry]
                E=sum(n-k*g for k in holes);c=1+max(holes)
                macro=[];held=set(held_entry)
                for k in pratt(c):
                    q=k*g
                    if q>=n or q in held:continue
                    assert 2*q>=n or 2*q in held
                    assert 3*q>=n or 3*q in held
                    macro.append(q);held=closure(n,list(held-{0})+[q])
                weighted=Fraction();best=-1;chosen=None;source_tag=None
                for typ,(z,period,weight) in enumerate(types):
                    total=0
                    for phase in range(period):
                        raw=[z(i+phase) for i in range(n)]
                        assert len(set(raw))==n
                        ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
                        assert all(x[i]<x[i+h] for h in gens for i in range(n-h))
                        fee=sum(x[i]>x[j] for i in range(n) for j in range(i+g,n,g))
                        if fee>best:best=fee;chosen=x;source_tag=(typ,phase)
                        total+=fee;phase_sources+=1
                    weighted+=Fraction(weight*total,period)
                assert E<=weighted<=A*best
                entry,p=execute(chosen,gens);direct,target=execute(entry,[g]);end,compiled=execute(entry,macro)
                assert entry==tuple(chosen) and p['W']==0
                assert p['C']==p['B']==sum(max(0,n-h) for h in gens)
                assert direct==end and compiled['W']<=target['W']==best
                assert compiled['B']<=E<=A*target['W']
                rows.append(dict(tower=tower,generators=gens,n=n,target=g,F=F,
                                 radix_product=D,certificate_constant=A,source_tag=source_tag,
                                 source=chosen,E=E,weighted_mean=str(weighted),
                                 prefix_cost=p,target_cost=target,macro=macro,macro_cost=compiled))
    sharp=[]
    for level in range(2,7):
        tower=[(2,3)]+[(2,2**(2*j-2)+1) for j in range(2,level+1)]
        gens,F,types,A,D=build(tower);n=F+D;S=closure(n,gens)
        assert min(gens)==D and F==D*D//2-1
        assert all(F-d in S and F+d in S for d in range(1,D))
        holes=[i for i in range(F+1) if i not in S];members=[i for i in range(F+1) if i in S]
        order=holes+members+list(range(F+1,n));x=[None]*n
        for rank,i in enumerate(order):x[i]=rank
        entry,p=execute(x,gens);end,target=execute(entry,[F])
        assert entry==tuple(x) and p['W']==0 and target['W']==1 and target['B']==target['C']==D
        assert 2*F>=n
        sharp.append(dict(level=level,n=n,generators=gens,F=F,D=D,
                          certificate_constant=A,exact_target_max_moves=1,
                          exact_macro_scans=D,prefix_cost=p,target_cost=target))
    return dict(status='PASS',cases=len(rows),density_checks=density_checks,
                phase_sources=phase_sources,symmetry_checks=membership_checks,
                rows=rows,depth_separation=sharp)


def target_gluing_audit():
    towers=[[(2,3),(2,5),(2,17),(2,65)],[(3,4),(2,7)],
            [(4,5),(3,13)],[(6,7),(4,13)],[(2,5),(3,7)],
            [(3,5),(2,11),(5,17)]]
    rows=[];density_checks=phase_sources=pair_checks=0
    for tower in towers:
        gens=[1];F=-1;oldA=0
        for d,r in tower:
            assert gcd(d,r)==1 and r in closure(r+1,gens)
            gens=[d*h for h in gens]+[r];F=d*F+(d-1)*r;oldA=d*(oldA+1)
        n=F+2;S=closure(n,gens)
        for g in sorted({1,2,3,4,6,8,max(1,min(gens)-1),max(1,F//4)}):
            if g>=n or g in S:continue
            lattice=g;decisions=[None]*len(tower)
            for j in range(len(tower)-1,-1,-1):
                d,r=tower[j];e=gcd(d,lattice)
                before=lattice
                if e==d:beta=1;reset=False;lattice//=d
                else:beta=d//e;reset=True;lattice=gcd(lattice,r)
                decisions[j]=dict(incoming=before,outgoing=lattice,beta=beta,reset=reset)
            types=[];A=0
            for j,(d,r) in enumerate(tower):
                inv=pow(r,-1,d)
                def lift(z,d=d,r=r,inv=inv):
                    def raw(i):
                        u=(inv*i)%d;return d*z((i-u*r)//d)+u
                    return raw
                beta=decisions[j]['beta']
                types=[(lift(z),d*period,beta*w) for z,period,w in types]
                if decisions[j]['reset']:types.append((lift(lambda i:i),d,beta))
                A=beta*(A+int(decisions[j]['reset']))
            assert 0<A<=oldA and A==sum(w for z,P,w in types)
            holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
            E=sum(n-k*g for k in holes);c=1+max(holes)
            for k in holes:
                t=k*g;density=sum((Fraction(w*sum(z(i)>z(i+t) for i in range(P)),P) for z,P,w in types),Fraction())
                assert density>=1;density_checks+=1
            best=-1;chosen=None;weighted=Fraction()
            for z,P,w in types:
                total=0
                for shift in range(P):
                    raw=[z(i+shift) for i in range(n)];assert len(set(raw))==n
                    ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
                    assert all(x[i]<x[i+h] for h in gens for i in range(n-h))
                    fee=sum(x[i]>x[j] for i in range(n) for j in range(i+g,n,g))
                    if fee>best:best=fee;chosen=x
                    total+=fee;phase_sources+=1
                weighted+=Fraction(w*total,P)
            assert E<=weighted<=A*best
            macro=[];held=set(S)
            for k in pratt(c):
                q=k*g
                if q>=n or q in held:continue
                assert 2*q>=n or 2*q in held
                assert 3*q>=n or 3*q in held
                macro.append(q);held=closure(n,list(held-{0})+[q])
            entry,p=execute(chosen,gens);direct,fee=execute(entry,[g]);end,comp=execute(entry,macro)
            B=n-g;Pcount=len(pratt(c))
            assert entry==tuple(chosen) and p['W']==0 and direct==end and fee['W']==best
            assert comp['W']<=best and comp['B']<=A*best and comp['B']<=Pcount*B
            assert comp['B']*(A+Pcount)<=A*Pcount*(B+best)
            rows.append(dict(tower=tower,generators=gens,n=n,g=g,c=c,
                             old_constant=oldA,target_constant=A,decisions=decisions,
                             source=chosen,E=E,weighted_fee=str(weighted),P=Pcount,
                             prefix_cost=p,target_cost=fee,macro=macro,macro_cost=comp))
    for m in range(5,80):
        C=3*m
        pairs=[(x,C-x) for x in range(m+1,2*m) if x<C-x]
        for first in range(len(pairs)):
            for second in range(first+1,len(pairs)):
                generators=sorted(set(pairs[first]+pairs[second]))
                common=0
                for x in generators:common=gcd(common,x)
                for removed in generators:
                    rest=0
                    for x in generators:
                        if x!=removed:rest=gcd(rest,x)
                    assert rest==common
                    primitive=[x//common for x in generators if x!=removed]
                    value=0
                    for x in primitive:value=gcd(value,x)
                    assert value==1
                    pair_checks+=1
    return dict(status='PASS',cases=len(rows),weighted_hole_checks=density_checks,
                ordinary_phase_sources=phase_sources,complementary_generator_checks=pair_checks,rows=rows)


def binary_depth_comparison_audit():
    rows=[];density_checks=phase_sources=0
    towers=[[(2,3)],[(2,3),(2,5)],[(2,5),(2,7),(2,17)],
            [(2,3),(2,5),(2,17),(2,65)],
            [(2,3),(2,5),(2,17),(2,65),(2,257)],
            [(2,7),(2,15),(2,29),(2,59)]]
    for tower in towers:
        L=len(tower);gens=[1];F=-1;inner=[];types=[]
        for d,r in tower:
            assert d==2 and r%2 and r in closure(r+1,gens)
            def lift(z,r=r):return lambda i:2*z((i-(i%2)*r)//2)+i%2
            types=[(lift(z),2*P) for z,P in types]+[(lift(lambda j:j),2)]
            gens=[2*h for h in gens]+[r];F=2*F+r;inner.append(F)
        for n in sorted({max(3,min(gens)+2),F+2,F+2**L+1}):
            S=closure(n,gens)
            for g in sorted({1,2,3,4,5,6,8,12,max(1,F//4),max(1,n//2)}):
                if g>=n or g in S:continue
                v=(g&-g).bit_length()-1;ell=L-v;assert ell>=1
                g0=g>>v;holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
                c=1+max(holes);U=Fraction(c-1,2**ell)
                j=max(range(ell),key=lambda idx:Fraction(tower[idx][1],g0))
                assert Fraction(tower[j][1],g0)>U
                z,P=types[j];selected=[]
                if U>=4:
                    k=1
                    while 2*k<U:
                        t=(1<<(ell-j-1))*k*g
                        assert 4*t<n and t not in S
                        assert 2*sum(z(i)>z(i+t) for i in range(P))==P
                        selected.append(t);density_checks+=1;k+=2
                    assert 8*len(selected)>=U
                best=-1;chosen=None;phase_tag=None
                for phase in range(P):
                    raw=[z(i+phase) for i in range(n)];assert len(set(raw))==n
                    ranks={key:i for i,key in enumerate(sorted(raw))};x=[ranks[key] for key in raw]
                    assert all(x[i]<x[i+h] for h in gens for i in range(n-h))
                    W=sum(x[i]>x[t] for i in range(n) for t in range(i+g,n,g))
                    if W>best:best=W;chosen=x;phase_tag=phase
                    phase_sources+=1
                if U>=4:assert 32*best>=n*U
                macro=[];held=set(S)
                for k in pratt(c):
                    q=k*g
                    if q>=n or q in held:continue
                    assert 2*q>=n or 2*q in held
                    assert 3*q>=n or 3*q in held
                    macro.append(q);held=closure(n,list(held-{0})+[q])
                entry,p=execute(chosen,gens);direct,target=execute(entry,[g]);end,compiled=execute(entry,macro)
                assert entry==tuple(chosen) and p['W']==0 and direct==end
                assert compiled['W']<=target['W']==best
                assert compiled['B']<=128*(ell+1)**2*((n-g)+best)
                rows.append(dict(tower=tower,n=n,g=g,ell=ell,c=c,U=str(U),
                                 chosen_layer=j+1,phase=phase_tag,selected_distances=selected,
                                 source=chosen,prefix=gens,prefix_cost=p,target_cost=target,
                                 macro=macro,macro_cost=compiled))
    return dict(status='PASS',cases=len(rows),exact_half_density_checks=density_checks,
                ordinary_phase_sources=phase_sources,rows=rows)


def prime_base_comparison_audit():
    def apery(gens):
        m=min(gens);dist=[None]*m;parent=[None]*m;dist[0]=0;queue=[(0,0)]
        while queue:
            value,u=heapq.heappop(queue)
            if dist[u]!=value:continue
            for q in gens:
                v=(u+q)%m;new=value+q
                if dist[v] is None or new<dist[v]:
                    dist[v]=new;parent[v]=(u,q);heapq.heappush(queue,(new,v))
        assert all(x is not None for x in dist)
        for u,value in enumerate(dist):
            assert value%m==u
            for q in gens:assert dist[(u+q)%m]<=value+q
            if u:
                previous,q=parent[u]
                assert dist[previous]+q==value and dist[previous]<value
        return dist,max(dist)-m,parent
    def fee(x,g):
        W=0
        for r in range(min(g,len(x))):
            seen=[]
            for key in x[r::g]:
                j=bisect_left(seen,key);W+=len(seen)-j;insort(seen,key)
        return W
    rows=[];phases=density_checks=0
    for base in ([1],[3,4],[4,6,9]):
        base_apery,F0,_=apery(base);Fplus=max(0,F0)
        for prime in (2,3,5):
            gens=list(base);F=F0;tower=[];types=[]
            for level in range(1,4):
                r=max(F+1,prime+1)
                while gcd(r,prime)!=1 or (r<base_apery[r%min(base)] if level==1 else r not in closure(r+1,gens)):
                    r+=1
                assert gcd(r,prime)==1 and r in closure(r+1,gens)
                inverse=pow(r,-1,prime)
                def lift(z,p=prime,r=r,inverse=inverse):
                    def raw(i):
                        u=(inverse*i)%p;return p*z((i-u*r)//p)+u
                    return raw
                types=[(lift(z),prime*P) for z,P in types]+[(lift(lambda j:j),prime)]
                tower.append(r);gens=[prime*q for q in gens]+[r];F=prime*F+(prime-1)*r
                # Keep literal sizes bounded without weakening the all-size proof.
                for n in sorted({min(F+2,401),min(max(5,4*prime**level+3),F+2)}):
                    if n<2:continue
                    S=closure(n,gens)
                    for g in sorted({1,2,3,prime,prime**level,prime**level*2,max(1,n//3)}):
                        if g>=n or g in S:continue
                        v=0;g0=g
                        while v<level and g0%prime==0:v+=1;g0//=prime
                        ell=level-v;holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
                        c=1+max(holes);U=Fraction(c-1,prime**ell)
                        H=ell*(prime-1).bit_length()+(Fplus+1).bit_length()+5
                        active=ell>0 and U>=max(8,2*Fplus) and 2*g<n
                        selected=[];best=-1;chosen=None;phase_tag=None;chosen_layer=None
                        if active:
                            j=max(range(ell),key=lambda i:Fraction(tower[i],g0))
                            assert Fraction(tower[j],g0)>U/2;chosen_layer=j+1
                            z,P=types[j];k=1
                            while 4*k<U:
                                if k%prime:
                                    t=prime**(ell-j-1)*k*g
                                    assert 8*t<n and t not in S
                                    assert prime*sum(z(i)>z(i+t) for i in range(P))>=P
                                    selected.append(t);density_checks+=1
                                k+=1
                            assert 16*len(selected)>=U
                            candidates=[(z,P)]
                        else:candidates=[(lambda i:i,1)]
                        for z,P in candidates:
                            for phase in range(P):
                                raw=[z(i+phase) for i in range(n)]
                                assert len(set(raw))==n
                                ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
                                assert all(x[i]<x[i+q] for q in gens for i in range(n-q))
                                W=fee(x,g)
                                if W>best:best=W;chosen=x;phase_tag=phase
                                phases+=1
                        if active:assert 32*prime*best>=n*U
                        if ell==0:assert c<=Fplus+1
                        macro=[];held=set(S)
                        for k in pratt(c):
                            q=k*g
                            if q>=n or q in held:continue
                            assert 2*q>=n or 2*q in held
                            assert 3*q>=n or 3*q in held
                            macro.append(q);held=closure(n,list(held-{0})+[q])
                        entry,pcost=execute(chosen,gens);direct,dcost=execute(entry,[g]);end,mcost=execute(entry,macro)
                        assert entry==tuple(chosen) and pcost['W']==0 and direct==end
                        assert pcost['C']==pcost['B']==sum(max(0,n-q) for q in gens)
                        assert mcost['W']<=dcost['W']==best
                        assert mcost['B']<=512*prime*H*H*((n-g)+best)
                        rows.append(dict(base=base,base_F=F0,prime=prime,tower=list(tower),
                                         n=n,g=g,ell=ell,c=c,U=str(U),H=H,active_source=active,
                                         chosen_layer=chosen_layer,phase=phase_tag,source=chosen,
                                         selected_distances=selected,prefix=list(gens),prefix_cost=pcost,
                                         target_cost=dcost,macro=macro,macro_cost=mcost))
    C8=[4**j*3**(8-j)-3**8 for j in range(2,9)]
    vals,F8,parents=apery(C8)
    assert F8==410402 and max(vals)==415505
    # Independent gap7-period identity from MD6 is an input, not rerun here.
    companion=[]
    for k in (8,9,10,12,16,32):
        L=k-8;g=3**k;H=24
        # All late ternary layers divide target; the residual request is3^8.
        assert g//3**L==3**8
        companion.append(dict(k=k,depth=L,target=g,residual_target=3**8,
                              ell=0,H=H,static_factor=1536*H*H,
                              scope='Arithmetic specialization only; no large array executed.'))
    return dict(status='PASS',cases=len(rows),ordinary_phase_sources=phases,
                density_checks=density_checks,rows=rows,
                C8=dict(generators=C8,modulus=min(C8),apery=vals,predecessors=parents,
                        F=F8,conductor=F8+1),companion_specializations=companion)


def tower_checkpoint_compatibility_audit():
    n=8;word=(4,6,5,1);identity=tuple(range(n))
    stageW=[0]*4;stageC=[0]*4;bestW=-1;bestC=-1;attW=None;attC=None;fibers={}
    histograms={}
    for x in permutations(range(n)):
        a=x;costs=[]
        for j,g in enumerate(word):
            a,cost=execute(a,[g]);costs.append(cost)
            stageW[j]=max(stageW[j],cost['W']);stageC[j]=max(stageC[j],cost['C'])
            if j==2:y=a
        assert a==identity
        W=sum(c['W'] for c in costs);C=sum(c['C'] for c in costs)
        histograms[W]=histograms.get(W,0)+1
        if W>bestW:bestW=W;attW=x
        if C>bestC:bestC=C;attC=x
        prefixW=sum(c['W'] for c in costs[:3]);prefixC=sum(c['C'] for c in costs[:3])
        row=fibers.setdefault(y,dict(maxW=-1,maxC=-1,Wattainer=None,Cattainer=None,
                                    tailW=costs[3]['W'],tailC=costs[3]['C'],size=0))
        row['size']+=1
        if prefixW>row['maxW']:row['maxW']=prefixW;row['Wattainer']=x
        if prefixC>row['maxC']:row['maxC']=prefixC;row['Cattainer']=x
    assert stageW==[4,2,2,13] and bestW==19
    assert stageC==[4,2,3,17] and bestC==26
    assert len(fibers)==1181 and sum(histograms.values())==40320
    assert all(row['maxW']==6 for row in fibers.values() if row['tailW']==13)
    assert max(row['tailW'] for row in fibers.values() if row['maxW']==8)==11
    assert max(row['maxW']+row['tailW'] for row in fibers.values())==19
    assert min(row['maxW'] for row in fibers.values())==4
    lifted=[]
    rng=random.Random(111245)
    for d in (1,2,3,5,8,13):
        N=8*d;prefix=[d*g for g in word]
        target=list(range(N));rng.shuffle(target)
        for r in range(d):target[r::d]=sorted(target[r::d])
        original=[None]*N
        for r in range(d):
            keys=target[r::d]
            for j,v in enumerate(attW):original[r+j*d]=keys[v]
        output,paid=execute(original,prefix)
        assert output==tuple(target) and paid['W']==19*d
        suffix=[max(1,N//3),2,1]
        end,tail=execute(target,suffix);full,whole=execute(original,prefix+suffix)
        assert end==full==tuple(range(N))
        assert whole['W']==19*d+tail['W']
        lifted.append(dict(d=d,n=N,prefix=prefix,prefix_cost=paid,
                           scaled_stage_maxima=[d*m for m in stageW],
                           prescribed_output=target,original=original,
                           suffix=suffix,suffix_cost=tail,whole_cost=whole))
    word2=(4,6,5,3,1);mw=[0]*5;mc=[0]*5;bw=bc=-1;aw=ac=None
    pair_histogram={}
    for x in permutations(range(8)):
        a=x;W=C=0
        for j,g in enumerate(word2):
            a,cost=execute(a,[g]);W+=cost['W'];C+=cost['C']
            mw[j]=max(mw[j],cost['W']);mc[j]=max(mc[j],cost['C'])
        assert a==identity
        pair_histogram[(W,C)]=pair_histogram.get((W,C),0)+1
        if W>bw:bw=W;aw=x
        if C>bc:bc=C;ac=x
    assert mw==[4,2,2,3,7] and bw==15
    assert mc==[4,2,3,7,13] and bc==28
    comparison_lifts=[]
    for d in (1,2,3,5,8,13):
        N=8*d;target=list(range(N));rng.shuffle(target)
        for r in range(d):target[r::d]=sorted(target[r::d])
        original=[None]*N
        for r in range(d):
            keys=target[r::d]
            for j,v in enumerate(ac):original[r+j*d]=keys[v]
        prefix=[d*g for g in word2];output,cost=execute(original,prefix)
        assert output==tuple(target) and cost['C']==28*d
        suffix=[max(1,N//3),2,1]
        final,tail=execute(target,suffix);final2,full=execute(original,prefix+suffix)
        assert final==final2==tuple(range(N)) and full['C']==28*d+tail['C']
        comparison_lifts.append(dict(d=d,n=N,word=prefix,source=original,
                                     prescribed_output=target,prefix_cost=cost,
                                     suffix=suffix,suffix_cost=tail,whole_cost=full))
    comparison_counter=dict(word=word2,ordinary_inputs=40320,stage_maxW=mw,
                            sum_stage_maxW=sum(mw),whole_maxW=bw,Wattainer=aw,
                            stage_maxC=mc,sum_stage_maxC=sum(mc),whole_maxC=bc,Cattainer=ac,
                            joint_histogram=[dict(W=w,C=c,count=count) for (w,c),count in sorted(pair_histogram.items())],
                            scaled_lifts=comparison_lifts)
    return dict(status='PASS',ordinary_inputs=40320,actual_prefix_images=len(fibers),
                word=word,stage_maxW=stageW,sum_stage_maxW=sum(stageW),whole_maxW=bestW,
                whole_W_attainer=attW,stage_maxC=stageC,sum_stage_maxC=sum(stageC),
                whole_maxC=bestC,whole_C_attainer=attC,whole_move_histogram=histograms,
                fibers=[dict(output=y,**row) for y,row in sorted(fibers.items())],
                scaled_common_output_lifts=lifted,comparison_counter=comparison_counter)


def reset_epoch_common_payer_audit():
    specs=[(6,[(4,2),(3,1)]),(7,[(6,3),(2,1)]),
           (8,[(4,4),(6,2),(3,1)]),(8,[(6,2),(5,1)]),
           (8,[(4,4),(6,2),(5,1)]),(9,[(6,6),(4,2),(3,1)])]
    rows=[];total_histories=0;macro_checks=0
    for n,epochs in specs:
        h0=((n+epochs[0][1]-1)//epochs[0][1])*epochs[0][1]
        old=h0
        for a,h in epochs:assert old%h==0 and a%h==0;old=h
        assert old==1
        word=[g for epoch in epochs for g in epoch]
        stage_max=[0]*len(word);epochW=[0]*len(epochs);epochC=[0]*len(epochs)
        bestW=bestC=-1;attW=attC=None
        for x in permutations(range(n)):
            state=x;W=C=0
            for j,(a,h) in enumerate(epochs):
                blockW=blockC=0
                for local,g in enumerate((a,h)):
                    state,cost=execute(state,[g]);blockW+=cost['W'];blockC+=cost['C']
                    stage_max[2*j+local]=max(stage_max[2*j+local],cost['W'])
                epochW[j]=max(epochW[j],blockW);epochC[j]=max(epochC[j],blockC)
                W+=blockW;C+=blockC
            assert state==tuple(range(n))
            if W>bestW:bestW=W;attW=x
            if C>bestC:bestC=C;attC=x
            total_histories+=1
        assert bestW==sum(epochW) and bestC==sum(epochC)
        macros=[];S={0};compiled=[]
        for j,g in enumerate(word):
            holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
            c=1+max(holes,default=0);macro=[]
            for k in pratt(c):
                q=k*g
                if q>=n or q in S:continue
                assert 2*q>=n or 2*q in S
                assert 3*q>=n or 3*q in S
                macro.append(q);S=closure(n,list(S-{0})+[q])
            bill=sum(n-q for q in macro)
            factor=2 if j%2==0 else 64
            assert bill<=factor*stage_max[j]
            macros.append(macro);compiled+=macro;macro_checks+=1
        state=attW;refined=attW;paidW=paidC=0
        actual_epoch=[]
        for j,epoch in enumerate(epochs):
            W=C=0
            for local,g in enumerate(epoch):
                state,cost=execute(state,[g]);refined,ccost=execute(refined,macros[2*j+local])
                assert state==refined and ccost['W']<=cost['W']
                W+=cost['W'];C+=cost['C']
            assert W==epochW[j]
            scans=sum(n-q for block in macros[2*j:2*j+2] for q in block)
            assert scans<=66*W
            actual_epoch.append(dict(original_gaps=epoch,actualW=W,actualC=C,
                                     compiled_scans=scans))
        final,original=execute(attW,word);final2,compiled_cost=execute(attW,compiled)
        assert final==final2==tuple(range(n))
        assert compiled_cost['B']<=66*original['W']==66*bestW
        rows.append(dict(n=n,h0=h0,epochs=epochs,word=word,stage_maxW=stage_max,
                         epoch_maxW=epochW,epoch_maxC=epochC,whole_maxW=bestW,whole_maxC=bestC,
                         W_attainer=attW,C_attainer=attC,macros=macros,
                         original_cost=original,compiled_cost=compiled_cost,actual_epochs=actual_epoch))
    return dict(status='PASS',cases=len(rows),ordinary_histories=total_histories,
                actual_macros=macro_checks,rows=rows)


def quotient_width_bridge_audit():
    rng=random.Random(111261);params=[];rows=[];sources_count=pair_checks=0
    for n in range(3,35):
        for trial in range(5):
            size=min(n-1,1+trial)
            prefix=rng.sample(range(1,n),size)
            g=rng.randrange(1,n)
            params.append((n,prefix,g))
    params += [(17,[6,10,14],4),(25,[8,12,20],6),(37,[12,18,30],9),
               (23,[9,10,11,13],5),(29,[12,13,14,17,19],7),
               (11,[],3),(12,[30,40],5),(19,[6,12,6,24,10],4)]
    for n,prefix,g in params:
        active=[h for h in prefix if h<n];S=closure(n,prefix)
        if g in S:continue
        holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
        K=len(holes);E=sum(n-k*g for k in holes);B=n-g
        assert 2*E>=K*B
        d=g
        for h in active:d=gcd(d,h)
        if not active:
            mu=1;source_list=[list(reversed(range(n)))]
        else:
            h=min(active);mu=h//d;source_list=[]
            for color in range(mu):
                original=[None]*n;rank_offset=0
                for residue in range(min(d,n)):
                    length=len(range(residue,n,d));edges=[set() for _ in range(length)]
                    for i in range(length):
                        for j in range(i+1,length):
                            if d*(j-i) in S:edges[i].add(j)
                    for anchor in range(color,length,mu):
                        for other in range(length):
                            if other!=anchor and d*abs(other-anchor) not in S:
                                edges[other].add(anchor)
                    degree=[0]*length
                    for i in range(length):
                        for j in edges[i]:degree[j]+=1
                    queue=[i for i in range(length) if degree[i]==0];heapq.heapify(queue);order=[]
                    while queue:
                        i=heapq.heappop(queue);order.append(i)
                        for j in edges[i]:
                            degree[j]-=1
                            if degree[j]==0:heapq.heappush(queue,j)
                    assert len(order)==length
                    for rank,i in enumerate(order):original[residue+i*d]=rank_offset+rank
                    rank_offset+=length
                assert sorted(original)==list(range(n))
                assert all(original[i]<original[i+h] for h in active for i in range(n-h))
                source_list.append(original)
        fees=[];total=0
        for color,x in enumerate(source_list):
            entry,pcost=execute(x,prefix);y,cost=execute(entry,[g])
            assert entry==tuple(x) and pcost['W']==0
            assert pcost['C']==pcost['B']==sum(max(0,n-h) for h in prefix)
            fees.append(cost['W']);total+=cost['W'];sources_count+=1
        for k in holes:
            t=k*g
            for i in range(n-t):
                assert any(x[i]>x[i+t] for x in source_list)
                pair_checks+=1
        assert total>=E and mu*max(fees)>=E
        chosen=source_list[fees.index(max(fees))];c=1+max(holes);macro=[];held=set(S)
        for k in pratt(c):
            q=k*g
            if q>=n or q in held:continue
            assert 2*q>=n or 2*q in held
            assert 3*q>=n or 3*q in held
            macro.append(q);held=closure(n,list(held-{0})+[q])
        direct,target=execute(chosen,[g]);end,compiled=execute(chosen,macro)
        assert direct==end and compiled['W']<=target['W']
        assert compiled['B']<=E and compiled['B']<=len(pratt(2*K))*B
        # Integer, slightly looser logarithmic coefficient for the audit.
        H=mu.bit_length()+3;kappa=2*H*H
        assert compiled['B']<=kappa*(B+target['W'])
        rows.append(dict(n=n,prefix=prefix,g=g,d=d,mu=mu,K=K,E=E,
                         source_moves=fees,chosen_source=chosen,target_cost=target,
                         macro=macro,macro_cost=compiled,integer_kappa=kappa))
    return dict(status='PASS',cases=len(rows),ordinary_extension_sources=sources_count,
                covered_target_pairs=pair_checks,rows=rows)


def long_reset_epoch_audit():
    specs=[(6,[(6,4,2),(3,2,1)]),(7,[(6,4,2),(5,3,1)]),
           (8,[(6,4,2),(5,3,1)]),(8,[(4,4,4),(6,4,2),(5,3,1)]),
           (8,[(6,4,5,3,2,1)])]
    rows=[];histories=macro_checks=0
    for n,epochs in specs:
        h0=((n+epochs[0][-1]-1)//epochs[0][-1])*epochs[0][-1]
        old=h0
        for epoch in epochs:
            h=epoch[-1];assert old%h==0 and all(g%h==0 for g in epoch);old=h
        assert old==1
        maximaW=[0]*len(epochs);maximaC=[0]*len(epochs);bestC=-1;att=None
        for x in permutations(range(n)):
            state=x;totalC=0
            for j,epoch in enumerate(epochs):
                state,cost=execute(state,epoch)
                maximaW[j]=max(maximaW[j],cost['W']);maximaC[j]=max(maximaC[j],cost['C'])
                totalC+=cost['C']
            if totalC>bestC:bestC=totalC;att=x
            histories+=1
        assert bestC==sum(maximaC)
        S={0};compiled=[];blocks=[];original=att;refined=att;old=h0
        for j,epoch in enumerate(epochs):
            h=epoch[-1];ratio=old//h;macros=[]
            for g in epoch:
                holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
                c=1+max(holes,default=0);macro=[]
                for k in pratt(c):
                    q=k*g
                    if q>=n or q in S:continue
                    assert 2*q>=n or 2*q in S
                    assert 3*q>=n or 3*q in S
                    macro.append(q);S=closure(n,list(S-{0})+[q])
                original,ocost=execute(original,[g]);refined,rcost=execute(refined,macro)
                assert original==refined and rcost['W']<=ocost['W']
                macros.append(macro);compiled+=macro;macro_checks+=1
            bill=sum(n-q for macro in macros for q in macro)
            rounded=2*(len(epoch)+1)*(ratio.bit_length()+3)**2
            assert bill<=rounded*maximaC[j]
            if len(epoch)==3:assert bill<=2114*maximaC[j]
            blocks.append(dict(epoch=epoch,q=ratio,maxW=maximaW[j],maxC=maximaC[j],
                               macros=macros,compiled_scans=bill,rounded_coefficient=rounded))
            old=h
        word=[g for epoch in epochs for g in epoch]
        end,ocost=execute(att,word);end2,rcost=execute(att,compiled)
        assert end==end2==tuple(range(n)) and ocost['C']==bestC
        assert rcost['B']<=max(b['rounded_coefficient'] for b in blocks)*bestC
        rows.append(dict(n=n,epochs=epochs,source=att,wholeCmax=bestC,
                         original_cost=ocost,compiled_cost=rcost,blocks=blocks))
    return dict(status='PASS',cases=len(rows),ordinary_histories=histories,
                actual_macros=macro_checks,rows=rows)


def geometric_apery_compiler_audit():
    rng=random.Random(111291);rows=[];histories=macro_count=large_count=0
    def build(n,q,word):
        assert q>=1
        S=closure(n,[q]);compiled=[];macros=[];large=[];small_scans=0
        def apery(s):
            if s==0:return 0
            value=s
            while value<n and value not in S:value+=q
            return value
        for g in word:
            macro=[];small=0
            while g<n and g not in S:
                holes=[k for k in range(1,(n-1)//g+1) if k*g not in S]
                F=max(holes);step=q//gcd(q,g)
                big=F>=4*step
                if big:k=F-step*((F-1)//(2*step))
                else:k=F;small+=1
                helper=k*g
                assert helper<n and helper not in S
                assert 2*helper>=n or 2*helper in S
                assert 3*helper>=n or 3*helper in S
                residue=helper%q;old=apery(residue)
                if big:
                    assert k>F/2 and 4*k<=3*F and (F-k)%step==0
                    assert old>F*g and 4*helper<3*old
                macro.append(helper);compiled.append(helper)
                S=closure(n,list(S-{0})+[helper])
                if big:
                    new=apery(residue);assert 4*new<3*old
                    large.append(dict(target=g,F=F,s=step,helper=helper,residue=residue,old=old,new=new))
                else:small_scans+=n-helper
            assert small<4*(q//gcd(q,g))
            macros.append(macro)
        B=sum(max(0,n-g) for g in word)
        assert small_scans<=4*q*B
        counts={s:0 for s in range(q)}
        for event in large:counts[event['residue']]+=1
        for s,count in counts.items():
            assert 4**count<=3**count*(n+q)
        assert sum(n-h for h in compiled)<=4*q*B+n*len(large)
        return macros,compiled,large,small_scans
    for n in (5,8,11,16,23,32,48,65,96,128):
        for q in (2,3,5,7):
            if q>=n:continue
            for typ in range(3):
                if typ==0:word=list(range(n-1,0,-1))
                elif typ==1:word=rng.sample(range(1,n),min(n-1,12))+[1]
                else:word=[max(1,n//3),max(1,n//5),2,1,2,1]
                macros,compiled,large,small=build(n,q,word)
                B=sum(max(0,n-g) for g in word)
                for trial in range(4):
                    x=list(range(n));rng.shuffle(x)
                    for r in range(q):x[r::q]=sorted(x[r::q])
                    direct=tuple(x);refined=tuple(x);W=C=BC=0;WW=CC=BB=0
                    for g,macro in zip(word,macros):
                        direct,cost=execute(direct,[g]);refined,paid=execute(refined,macro)
                        assert direct==refined and paid['W']<=cost['W']
                        W+=cost['W'];C+=cost['C'];BC+=cost['B']
                        WW+=paid['W'];CC+=paid['C'];BB+=paid['B'];macro_count+=1
                    assert direct==tuple(range(n)) and refined==direct
                    assert WW<=W and BC==B and BB<=4*q*B+n*len(large)
                    histories+=1
                large_count+=len(large)
                rows.append(dict(n=n,q=q,word=word,macros=macros,compiled=compiled,
                                 original_scans=B,compiled_scans=sum(n-h for h in compiled),
                                 large_helpers=large,small_helper_scans=small))
    return dict(status='PASS',word_cases=len(rows),ordinary_histories=histories,
                exact_boundary_macros=macro_count,geometric_helper_events=large_count,rows=rows)


def binary_long_epoch_compiler_audit():
    rng=random.Random(111301);rows=[];histories=boundaries=0
    def compile_word(n,word):
        old=n if n%2 else n+1;initial=old;S=closure(n,[2]);macros=[];compiled=[];extras=0
        for g in word:
            macro=[]
            if g<n and g%2 and g<old:
                power=g
                while power<old:power*=3
                candidate=[];power//=3
                while power>=g:
                    if power<n and power not in S:
                        assert 2*power>=n or 2*power in S
                        assert 3*power>=n or 3*power in S
                        candidate.append(power);S=closure(n,list(S-{0})+[power])
                    power//=3
                macro=candidate;extras+=max(0,len(macro)-1);old=g
            macros.append(macro);compiled+=macro
        assert 3**extras<=initial
        B=sum(max(0,n-g) for g in word);bill=sum(n-g for g in compiled)
        assert bill<=B+n*extras
        for g,macro in zip(word,macros):
            for q in macro:
                ratio=q//g;assert q%g==0
                while ratio%3==0:ratio//=3
                assert ratio==1
        return macros,compiled,extras
    for n in (3,4,5,6,7,8,11,16,23,32,65,128,257):
        words=[list(range(n-1,0,-1)),[max(1,n//2),3,1,2,1],
               rng.sample(range(1,n),min(n-1,20))+[1]]
        for word in words:
            macros,compiled,extras=compile_word(n,word)
            if n<=8:
                inputs=[x for x in permutations(range(n)) if all(x[i]<x[i+2] for i in range(n-2))]
            else:
                inputs=[]
                for _ in range(8):
                    x=list(range(n));rng.shuffle(x);x[::2]=sorted(x[::2]);x[1::2]=sorted(x[1::2]);inputs.append(x)
            bestC=-1;att=None
            for x in inputs:
                a=tuple(x);b=tuple(x);C=W=0;CW=CB=0
                for g,macro in zip(word,macros):
                    a,cost=execute(a,[g]);b,paid=execute(b,macro)
                    assert a==b and paid['W']<=cost['W']
                    C+=cost['C'];W+=cost['W'];CW+=paid['W'];CB+=paid['B'];boundaries+=1
                assert a==tuple(range(n)) and CW<=W
                if C>bestC:bestC=C;att=x
                histories+=1
            bill=sum(n-g for g in compiled)
            if n<=8:assert bill<=32*bestC
            rows.append(dict(n=n,word=word,macros=macros,compiled=compiled,
                             extra_helper_count=extras,original_scans=sum(max(0,n-g) for g in word),
                             compiled_scans=bill,maxC_checked=bestC,C_attainer_checked=att,
                             exhaustive_input_class=n<=8))
    return dict(status='PASS',cases=len(rows),ordinary_histories=histories,
                original_boundaries=boundaries,rows=rows)


def ternary_long_epoch_compiler_audit():
    rng=random.Random(111311);rows=[];histories=boundaries=charges=0
    for n in (3,4,5,6,7,8,11,17,26,33,65,128,257):
        words=[list(range(n-1,0,-1)),[max(1,n//2),max(1,n//3),2,1,3,1],
               rng.sample(range(1,n),min(n-1,20))+[1]]
        for word in words:
            S=closure(n,[3]);macros=[];compiled=[];events=[];charge=Fraction(1)
            initial=[min(k for k in range(s,n+3,3) if k>=n or k in S) for s in (1,2)]
            for g in word:
                macro=[]
                if g<n and g not in S:
                    s=g%3;assert s in (1,2)
                    oldrows={r:min(k for k in range(r,n+3,3) if k>=n or k in S) for r in (1,2)}
                    old=oldrows[s];T=max(oldrows.values());assert T<=2*old and old>g
                    value=g;D=0
                    while value<T:value*=2;D+=1
                    value//=2
                    for _ in range(D):
                        if value<n and value not in S:
                            assert 2*value>=n or 2*value in S
                            assert 3*value>=n or 3*value in S
                            macro.append(value);S=closure(n,list(S-{0})+[value])
                        value//=2
                    assert g in S and 2**D*g<4*old
                    new=min(k for k in range(s,n+3,3) if k>=n or k in S)
                    assert new<=g
                    charge*=Fraction(old,g);charges+=1
                    events.append(dict(target=g,residue=s,oldrows=oldrows,threshold=T,
                                       D=D,new=new,macro=macro))
                macros.append(macro);compiled+=macro
            final=[min(k for k in range(s,n+3,3) if k>=n or k in S) for s in (1,2)]
            assert charge<=Fraction(initial[0]*initial[1],final[0]*final[1])
            B=sum(max(0,n-g) for g in word);compiledB=sum(n-g for g in compiled)
            integer_log=(n+2).bit_length()
            assert compiledB<=2*B+2*n*integer_log
            for g,macro in zip(word,macros):
                for value in macro:
                    factor=value//g;assert value%g==0 and factor&(factor-1)==0
            if n<=8:
                inputs=[x for x in permutations(range(n)) if all(x[i]<x[i+3] for i in range(n-3))]
            else:
                inputs=[]
                for _ in range(8):
                    x=list(range(n));rng.shuffle(x)
                    for r in range(3):x[r::3]=sorted(x[r::3])
                    inputs.append(x)
            bestC=0
            for x in inputs:
                a=tuple(x);b=tuple(x);C=W=0
                for g,macro in zip(word,macros):
                    a,cost=execute(a,[g]);b,paid=execute(b,macro)
                    assert a==b and paid['W']<=cost['W']
                    C+=cost['C'];W+=cost['W'];boundaries+=1
                assert a==tuple(range(n));bestC=max(bestC,C);histories+=1
            rows.append(dict(n=n,word=word,macros=macros,compiled=compiled,
                             original_scans=B,compiled_scans=compiledB,
                             apery_events=events,charge_product=str(charge),
                             initial_rows=initial,final_rows=final,
                             maxC_checked=bestC,exhaustive_input_class=n<=8))
    return dict(status='PASS',cases=len(rows),ordinary_histories=histories,
                original_boundaries=boundaries,apery_charge_events=charges,rows=rows)


def smooth_order_bank_audit():
    rng=random.Random(111321);rows=[];histories=boundaries=charge_events=0
    for n in (5,8,11,17,26,41,65,128,257):
        for q in (4,6,8,9,12,16,18,27):
            if q>=n:continue
            reduced=q;depth=0
            for prime in (2,3):
                while reduced%prime==0:reduced//=prime;depth+=1
            assert reduced==1
            words=[list(range(n-1,0,-1)),rng.sample(range(1,n),min(n-1,16))+[1],
                   [max(1,n//2),max(1,n//3),5,2,1,2,1]]
            for word in words:
                S=closure(n,[q]);macros=[];compiled=[];events=[];product=Fraction(1)
                def apery():
                    return [0]+[min(k for k in range(s,n+q,q) if k>=n or k in S) for s in range(1,q)]
                initial=apery()
                def acquire(G,macro,stackdepth=0):
                    nonlocal S,product,charge_events
                    if G>=n or G in S:return
                    assert stackdepth<depth
                    quotient=q//gcd(q,G);p=2 if quotient%2==0 else 3;other=5-p
                    acquire(p*G,macro,stackdepth+1)
                    assert p*G>=n or p*G in S
                    if G in S:return
                    before=apery();residue=G%q;old=before[residue]
                    divisor=gcd(q,G);T=max(before[s] for s in range(0,q,divisor))
                    assert old>G and T<=(q//divisor-1)*old
                    D=0;power=G
                    while power<T:power*=other;D+=1
                    assert other**D*G<other*(q//divisor-1)*old
                    power//=other;helpers=[]
                    for _ in range(D):
                        if power<n and power not in S:
                            assert 2*power>=n or 2*power in S
                            assert 3*power>=n or 3*power in S
                            macro.append(power);helpers.append(power)
                            S=closure(n,list(S-{0})+[power])
                        power//=other
                    after=apery();assert G in S and after[residue]<=G
                    assert all(after[s]<=before[s] for s in range(q))
                    product*=Fraction(old,G);charge_events+=1
                    events.append(dict(target=G,parent_prime=p,chain_prime=other,depth=stackdepth,
                                       old=old,new=after[residue],T=T,D=D,helpers=helpers))
                for g in word:
                    macro=[];start=len(events);acquire(g,macro)
                    assert len(events)-start<=depth
                    assert all(h>=g for h in macro)
                    for h in macro:
                        multiplier=h//g;assert h%g==0
                        for prime in (2,3):
                            while multiplier%prime==0:multiplier//=prime
                        assert multiplier==1
                    macros.append(macro);compiled+=macro
                final=apery();bank=Fraction(1)
                for a,b in zip(initial[1:],final[1:]):bank*=Fraction(a,b)
                assert product<=bank
                B=sum(max(0,n-g) for g in word);bill=sum(n-h for h in compiled)
                logq=q.bit_length();logN=(n+q-1).bit_length()
                assert bill<=depth*(1+logq)*B+(q-1)*n*logN
                for _ in range(4):
                    x=list(range(n));rng.shuffle(x)
                    for r in range(q):x[r::q]=sorted(x[r::q])
                    a=tuple(x);b=tuple(x)
                    for g,macro in zip(word,macros):
                        a,cost=execute(a,[g]);b,paid=execute(b,macro)
                        assert a==b and paid['W']<=cost['W'];boundaries+=1
                    assert a==tuple(range(n));histories+=1
                rows.append(dict(n=n,q=q,depth=depth,word=word,macros=macros,compiled=compiled,
                                 original_scans=B,compiled_scans=bill,initial_apery=initial,
                                 final_apery=final,charge_product=str(product),bank_ratio=str(bank),events=events))
    return dict(status='PASS',cases=len(rows),ordinary_histories=histories,
                original_boundaries=boundaries,log_bank_events=charge_events,rows=rows)


def general_core_bank_audit():
    rng=random.Random(111331);rows=[];histories=boundaries=bank_events=parent_checks=0
    for n in (5,8,11,17,26,41,65,128,257):
        for q in (2,3,4,5,6,7,8,9,10,11,12,15):
            if q>=n:continue
            words=[list(range(n-1,0,-1)),rng.sample(range(1,n),min(n-1,18))+[1],
                   [max(1,n//2),max(1,n//3),5,2,1,q,1]]
            for word in words:
                S=closure(n,[q]);macros=[];compiled=[];events=[];charge=Fraction(1)
                def apery():
                    return [0]+[min(k for k in range(s,n+q,q) if k>=n or k in S) for s in range(1,q)]
                initial=apery()
                for g in word:
                    macro=[]
                    if g<n and g not in S:
                        before=apery();residue=g%q;divisor=gcd(g,q);s=q//divisor
                        old=before[residue];T=max(before[r] for r in range(0,q,divisor))
                        assert 0<g<old and T<=(s-1)*old
                        limit=(T+g-1)//g
                        multipliers=sorted(pratt(limit),key=lambda k:(-k.bit_length(),k))
                        perband={}
                        for k in multipliers:
                            gap=k*g
                            assert gap<T
                            if gap>=n or gap in S:continue
                            assert 2*gap>=n or 2*gap in S
                            assert 3*gap>=n or 3*gap in S
                            band=k.bit_length()-1;r=gap%q
                            used=perband.setdefault(band,set());assert r not in used;used.add(r)
                            macro.append(gap);S=closure(n,list(S-{0})+[gap]);parent_checks+=2
                        assert g in S
                        after=apery();assert after[residue]<=g
                        assert all(len(used)<=s for used in perband.values())
                        J=((T-1)//g).bit_length()
                        assert len(macro)<=s*J and 2**max(0,J-1)*g<T
                        charge*=Fraction(old,g);bank_events+=1
                        events.append(dict(target=g,q=q,subgroup_size=s,old=old,T=T,J=J,
                                           new=after[residue],band_residue_counts={str(k):len(v) for k,v in perband.items()},
                                           macro=macro))
                    macros.append(macro);compiled+=macro
                final=apery();bank=Fraction(1)
                for a,b in zip(initial[1:],final[1:]):bank*=Fraction(a,b)
                assert charge<=bank
                B=sum(max(0,n-g) for g in word);bill=sum(n-h for h in compiled)
                integer_bound=q*(1+q.bit_length())*B+q*(q-1)*n*(n+q-1).bit_length()
                assert bill<=integer_bound
                for g,macro in zip(word,macros):
                    for h in macro:
                        assert h%g==0;multiplier=h//g
                        for prime in (2,3):
                            while multiplier%prime==0:multiplier//=prime
                        assert multiplier==1
                for _ in range(3):
                    x=list(range(n));rng.shuffle(x)
                    for r in range(q):x[r::q]=sorted(x[r::q])
                    a=tuple(x);b=tuple(x)
                    for g,macro in zip(word,macros):
                        a,cost=execute(a,[g]);b,paid=execute(b,macro)
                        assert a==b and paid['W']<=cost['W'];boundaries+=1
                    assert a==tuple(range(n));histories+=1
                rows.append(dict(n=n,q=q,word=word,macros=macros,compiled=compiled,
                                 original_scans=B,compiled_scans=bill,initial_apery=initial,
                                 final_apery=final,charge_product=str(charge),bank_ratio=str(bank),events=events))
    return dict(status='PASS',cases=len(rows),ordinary_histories=histories,
                original_boundaries=boundaries,apery_charge_events=bank_events,
                actual_parent_checks=parent_checks,rows=rows)


def dynamic_modulus_bank_audit():
    rng=random.Random(111341);identities=transitions=histories=boundaries=0;rows=[]
    def encode_fraction(value):
        return dict(numerator_hex=hex(value.numerator),denominator_hex=hex(value.denominator))
    def bank_product(n,S,q):
        A=Fraction(1)
        for s in range(1,q):
            w=next(v for v in range(s,n+q,q) if v>=n or v in S)
            A*=Fraction(w,s)
        H=Fraction(1)
        for hole in range(1,n):
            if hole not in S:H*=Fraction(hole+q,hole)
        assert A==H
        return A
    for n in range(3,36):
        for trial in range(8):
            prefix=rng.sample(range(2,n),min(n-2,trial%5))
            S=closure(n,prefix);q=min(prefix,default=n)
            old=bank_product(n,S,q);identities+=1
            for r in range(1,q):
                T=closure(n,prefix+[r]);same=bank_product(n,T,q);new=bank_product(n,T,r)
                assert new<=same<=old and new**r<=old**q
                identities+=2;transitions+=1
    for n in (5,8,11,17,26,41,65,128,257):
        for typ in range(3):
            if typ==0:prefix=[];word=list(range(n-1,0,-1))
            elif typ==1:
                prefix=[max(2,n//3),max(3,n//2)]
                word=rng.sample(range(1,n),min(n-1,20))+[1]
            else:
                prefix=[max(2,n//2)]
                word=[max(1,n//3),max(1,n//5),7,5,3,2,1,2]
            S=closure(n,prefix);q=min([h for h in prefix if h<n],default=n)
            startq=q;startbank=bank_product(n,S,q)
            macros=[];compiled=[];events=[];weighted_charge=Fraction(1);coarse_cost=0
            for g in word:
                macro=[];oldq=q;bank_before=bank_product(n,S,q)
                if g<n and g not in S:
                    def least(s):return next(v for v in range(s,n+q,q) if v>=n or v in S)
                    residue=g%q;old=least(residue);d=gcd(q,g);sub=q//d
                    T=max([0]+[least(s) for s in range(d,q,d)])
                    assert g<old and T<=(sub-1)*old
                    multipliers=sorted(pratt((T+g-1)//g),key=lambda k:(-k.bit_length(),k))
                    bands={}
                    for k in multipliers:
                        helper=k*g
                        if helper>=n or helper in S:continue
                        assert 2*helper>=n or 2*helper in S
                        assert 3*helper>=n or 3*helper in S
                        band=k.bit_length()-1;r=helper%q
                        active=bands.setdefault(band,set());assert r not in active;active.add(r)
                        macro.append(helper);S=closure(n,list(S-{0})+[helper])
                    assert g in S
                    samebank=bank_product(n,S,q)
                    assert Fraction(old,g)<=bank_before/samebank
                    charge=Fraction(old,g)**q;weighted_charge*=charge
                    newq=min(q,g);bank_after=bank_product(n,S,newq)
                    assert charge<=bank_before**q/bank_after**newq
                    q=newq;coarse_cost+=oldq*(1+oldq.bit_length())*(n-g)
                    events.append(dict(target=g,oldq=oldq,newq=q,old_apery=old,T=T,macro=macro,
                                       bank_before=str(bank_before),bank_after=str(bank_after),charged_ratio=encode_fraction(charge)))
                macros.append(macro);compiled+=macro
            endbank=bank_product(n,S,q)
            assert weighted_charge<=startbank**startq/endbank**q
            ratio=startbank**startq/endbank**q
            log_upper=max(0,ratio.numerator.bit_length()-ratio.denominator.bit_length()+1)
            bill=sum(n-h for h in compiled)
            assert bill<=coarse_cost+n*log_upper
            for _ in range(4):
                original=list(range(n));rng.shuffle(original)
                entry,prefix_cost=execute(original,prefix);a=b=entry
                for g,macro in zip(word,macros):
                    a,cost=execute(a,[g]);b,paid=execute(b,macro)
                    assert a==b and paid['W']<=cost['W'];boundaries+=1
                assert a==tuple(range(n));histories+=1
            rows.append(dict(n=n,prefix=prefix,word=word,initialq=startq,finalq=q,
                             initialbank=str(startbank),finalbank=str(endbank),weighted_charge=encode_fraction(weighted_charge),
                             coarse_cost=coarse_cost,log_upper=log_upper,compiled_scans=bill,macros=macros,events=events))
    return dict(status='PASS',exact_bank_identities=identities,acquisition_switch_checks=transitions,
                word_cases=len(rows),ordinary_histories=histories,original_boundaries=boundaries,rows=rows)


def main():
    rigidity=truncations=histories=backward_defects=0
    rng=random.Random(111203)
    for n in range(2,8):
        ident=tuple(range(n));inputs=list(permutations(range(n)))
        # Examine every preimage of identity for every nontrivial gap,
        # then all retained smaller orders.
        for x in inputs:
            for g in range(1,n):
                y,_=execute(x,[g])
                if y!=ident:continue
                for h in range(1,g+1):
                    if all(x[i]<x[i+h] for i in range(n-h)):
                        assert x==ident
                    rigidity+=1
        words=[w for length in range(1,4)
               for w in product(range(1,n),repeat=length)]
        if n==7:words=rng.sample(words,50)
        for word in words:
            first=word.index(min(word))+1
            for x in inputs:
                y,cost=execute(x,word)
                z,early=execute(x,word[:first])
                assert (y==ident)==(z==ident)
                if y==ident:
                    assert cost['W']==early['W']
                    assert cost['C']-early['C']==sum(n-g for g in word[first:])
                    truncations+=1
                histories+=1
    for n in range(3,9):
        for x in permutations(range(n)):
            for h in range(1,n):
                if not all(x[i]<x[i+h] for i in range(n-h)):continue
                for g in range(h+1,n):
                    y,cost=execute(x,[g])
                    D=sum(y[i]>y[i+g-h] for i in range(n-g+h))
                    assert cost['W']<=((n+h-1)//h)*((n+g-1)//g-1)*D
                    if 2*g>=n:assert 2*cost['W']<=((n+h-1)//h)*D
                    if D==0:assert y==x
                    where={v:i for i,v in enumerate(y)}
                    pi=[where[v] for v in x]
                    bad=[i for i in range(n-h) if pi[i+h]<pi[i]]
                    assert len(bad)<=D
                    for i in bad:
                        assert y[pi[i]+h-g]>y[pi[i]]
                    assert sum(i!=pi[i] for i in range(n))<=((n+h-1)//h)*D
                    backward_defects+=1
    small_order=[]
    for g in (3,5,7,11,21,51,101):
        x=[v for a in range(g) for v in (g+a,a)]
        assert all(x[i]<x[i+2] for i in range(len(x)-2))
        y,cost=execute(x,[g])
        defects=[i for i in range(len(y)-g+2) if y[i]>y[i+g-2]]
        assert cost['W']==(g+1)//2 and defects==[0,g+1]
        small_order.append(dict(n=2*g,h=2,g=g,W=cost['W'],defects=defects))
    top=[]
    for h in (2,3,4,8,16,64,256):
        for p in sorted({1,max(1,h//4),h}):
            x=list(range(2*h-1,0,-2))+list(range(2*h-2,-1,-2))
            word=list(range(h,h+p));y,cost=execute(x,word)
            expected=p*h-p*(p-1)//2
            assert cost==dict(W=expected,C=expected,B=expected,R=expected)
            # A maximizer of the identity fiber: reverse each H-runner.
            fiber=list(range(h,2*h))+list(range(h))
            z,fcost=execute(fiber,word)
            assert z==tuple(range(2*h)) and fcost['W']==h
            top.append(dict(n=2*h,p=p,unrestricted_moves=expected,sorted_fiber_moves=h))
    # A genuine uncompleted prefix (4,6) on two runners of length four.
    local=(2,3);local_inputs=list(permutations(range(4)))
    fiber=[(execute(x,local)[1]['W'],x) for x in local_inputs
           if execute(x,local)[0]==tuple(range(4))]
    price,attainer=max(fiber)
    assert price==2
    assert max(execute(x,local)[1]['W'] for x in local_inputs)==3
    lifted=0;best_suffix=0;whole_attained=0
    for y in permutations(range(8)):
        if not all(y[i]<y[i+2] for i in range(6)):continue
        x=[None]*8
        for r in range(2):
            keys=y[r::2]
            for j,rank in enumerate(attainer):x[r+2*j]=keys[rank]
        out,cost=execute(x,(4,6))
        assert out==y and cost['W']==2*price
        final,suffix=execute(y,(5,3,1))
        final2,whole=execute(x,(4,6,5,3,1))
        assert final==final2==tuple(range(8))
        assert whole['W']==2*price+suffix['W']
        best_suffix=max(best_suffix,suffix['W'])
        whole_attained=max(whole_attained,whole['W']);lifted+=1
    assert whole_attained==2*price+best_suffix
    retirement=retirement_audit()
    rank_net=rank_net_audit()
    acquired=acquired_closure_audit()
    divisor=divisor_compilation_audit()
    single_order=single_order_macro_audit()
    consecutive=consecutive_comparison_bridge_audit()
    general_two=general_two_generator_audit()
    interval=interval_generator_audit()
    gluing=three_generator_gluing_audit()
    iterated=iterated_gluing_audit()
    target_gluing=target_gluing_audit()
    binary_depth=binary_depth_comparison_audit()
    prime_base=prime_base_comparison_audit()
    checkpoint=tower_checkpoint_compatibility_audit()
    resets=reset_epoch_common_payer_audit()
    width_bridge=quotient_width_bridge_audit()
    long_reset=long_reset_epoch_audit()
    apery_compiler=geometric_apery_compiler_audit()
    binary_long=binary_long_epoch_compiler_audit()
    ternary_long=ternary_long_epoch_compiler_audit()
    smooth_order=smooth_order_bank_audit()
    general_core=general_core_bank_audit()
    dynamic_bank=dynamic_modulus_bank_audit()
    out=dict(status='PASS',rigidity_checks=rigidity,word_input_histories=histories,
             sorted_fiber_truncations=truncations,divisor_lifts=lifted,
             backward_defect_passes=backward_defects,
             divisor_prefix_price=2*price,suffix_max=best_suffix,
             attained_whole_moves=whole_attained,topband_cases=top,
             small_retained_order=small_order,retirement=retirement,rank_net=rank_net,
             acquired_closure=acquired,divisor_compilation=divisor,
             single_order_macros=single_order,consecutive_comparison_bridge=consecutive,
             general_two_generator_bridge=general_two,interval_generator_bridge=interval,
             three_generator_gluing_bridge=gluing,iterated_gluing_bridge=iterated,
             target_gluing_bridge=target_gluing,binary_depth_comparison_bridge=binary_depth,
             prime_base_comparison_bridge=prime_base,tower_checkpoint_compatibility=checkpoint,
             reset_epoch_common_payer=resets,quotient_width_bridge=width_bridge,
             long_reset_epoch_bridge=long_reset,geometric_apery_compiler=apery_compiler,
             binary_long_epoch_compiler=binary_long,ternary_long_epoch_compiler=ternary_long,
             smooth_order_bank_compiler=smooth_order,general_core_bank_compiler=general_core,
             dynamic_modulus_bank=dynamic_bank)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    brief={k:v for k,v in out.items() if k not in ('topband_cases','small_retained_order','retirement','rank_net','acquired_closure','divisor_compilation','single_order_macros','consecutive_comparison_bridge','general_two_generator_bridge','interval_generator_bridge','three_generator_gluing_bridge','iterated_gluing_bridge','target_gluing_bridge','binary_depth_comparison_bridge','prime_base_comparison_bridge','tower_checkpoint_compatibility','reset_epoch_common_payer','quotient_width_bridge','long_reset_epoch_bridge','geometric_apery_compiler','binary_long_epoch_compiler','ternary_long_epoch_compiler','smooth_order_bank_compiler','general_core_bank_compiler','dynamic_modulus_bank')}
    brief['retirement_counterexample_families']=len(retirement['counterexample_families'])
    brief['weighted_retirement_events']=retirement['weighted_retirement_events']
    brief['counterexample_weighted_swaps']=retirement['counterexample_weighted_swaps']
    brief['endpoint_capacity_checks']=retirement['endpoint_capacity_checks']
    brief['signed_repricing_histories']=retirement['signed_repricing_histories']
    brief['rank_net_families']=len(rank_net['families'])
    brief['signed_net_exchange_checks']=rank_net['signed_net_exchange_checks']
    brief['unit_span_tests']=rank_net['unit_span_tests']
    brief['acquired_closure_families']=len(acquired['families'])
    brief['four_key_acquisition_checks']=len(acquired['four_key_minimum_acquisition'])
    brief['paid_coprime_families']=len(acquired['coprime_families'])
    brief['divisor_chain_cases']=len(divisor['divisor_chain_cases'])
    brief['dyadic_atom_cases']=len(divisor['dyadic_atom_cases'])
    brief['single_order_cases']=single_order['single_order_cases']
    brief['nondivisor_cases']=single_order['nondivisor_cases']
    brief['exact_static_maxima']=single_order['exact_static_maxima']
    brief['two_order_families']=len(single_order['two_order_families'])
    brief['two_order_n8_image_size']=single_order['two_order_n8_image_size']
    brief['consecutive_comparison_cases']=consecutive['parameter_cases']
    brief['early_hole_checks']=consecutive['early_hole_checks']
    brief['consecutive_literal_histories']=len(consecutive['literal_cases'])
    brief['general_two_generator_cases']=general_two['cases']
    brief['interval_generator_cases']=interval['cases']
    brief['three_generator_gluing_cases']=gluing['cases']
    brief['iterated_gluing_cases']=iterated['cases']
    brief['target_gluing_cases']=target_gluing['cases']
    brief['binary_depth_comparison_cases']=binary_depth['cases']
    brief['prime_base_comparison_cases']=prime_base['cases']
    brief['tower_checkpoint_inputs']=checkpoint['ordinary_inputs']
    brief['reset_epoch_cases']=resets['cases']
    brief['quotient_width_cases']=width_bridge['cases']
    brief['long_reset_epoch_cases']=long_reset['cases']
    brief['geometric_apery_word_cases']=apery_compiler['word_cases']
    brief['binary_long_epoch_cases']=binary_long['cases']
    brief['ternary_long_epoch_cases']=ternary_long['cases']
    brief['smooth_order_bank_cases']=smooth_order['cases']
    brief['general_core_bank_cases']=general_core['cases']
    brief['dynamic_modulus_bank_cases']=dynamic_bank['word_cases']
    print(json.dumps(brief))


if __name__=='__main__':main()
