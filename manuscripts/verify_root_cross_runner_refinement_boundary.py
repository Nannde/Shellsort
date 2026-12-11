"""Exact small compatibility optima plus paid finite refinement histories."""
from functools import lru_cache
from pathlib import Path
from math import factorial
import json
import random
from math import comb
from decimal import Decimal,localcontext,ROUND_FLOOR,ROUND_CEILING


def max_fee(n,s,g):
    pred=[sum(1<<j for j in range(i) if i-j in s) for i in range(n)]
    right=[sum(1<<j for j in range(i+g,n,g)) for i in range(n)]
    @lru_cache(None)
    def dp(mask):
        if mask==(1<<n)-1:return 0,()
        return max(((mask&right[i]).bit_count()+dp(mask|1<<i)[0],
                    (i,)+dp(mask|1<<i)[1])
                   for i in range(n) if not mask>>i&1 and pred[i]&mask==pred[i])
    value,order=dp(0)
    p=[0]*n
    for rank,i in enumerate(order):p[i]=rank
    return value,p


def close(n,word):
    s={0}
    for h in word:
        for i in range(h,n):
            if i-h in s:s.add(i)
    return s


def execute(source,word):
    a=list(source);w=c=b=0
    for g in word:
        for i in range(g,len(a)):
            x,j=a[i],i;b+=1
            while j>=g:
                c+=1
                if a[j-g]<x:break
                a[j]=a[j-g];j-=g;w+=1
            a[j]=x
    return a,dict(W=w,C=c,B=b,TOTAL=w+c+b)


def whole_word_repeated_ray_audit():
    rng=random.Random(111351);rows=[];histories=boundaries=ray_checks=0
    def smooth(n):
        out=set();a=1
        while a<n:
            b=a
            while b<n:out.add(b);b*=3
            a*=2
        return sorted(out,reverse=True)
    for m,offsets,R in ((31,[5,26,24],5),(61,[28,12,7],5),
                         (127,[91,106,16],5),(251,[114,169,98],5)):
        n=2*m*R;prefix=sorted({m+a for a in offsets}|{2*m-a for a in offsets},reverse=True)
        S=close(n,prefix);targets=[];certificates=[]
        for _ in range(12):
            g=next((g for g in range(m,2*m) if all(k*g not in S for k in range(1,(n-1)//g+1))),None)
            if g is None:break
            missing=[k for k in range(1,(n-1)//g+1) if k*g not in S]
            assert len(missing)==(n-1)//g
            ray_checks+=len(missing)
            certificates.append(dict(g=g,entry_held=sorted(S),quotient_length=n//g))
            targets.append(g);S=close(n,prefix+targets)
        assert targets
        word=prefix+targets+smooth(n);held={0};macros=[];compiled=[]
        def acquire(g,macro):
            nonlocal held
            if g>=n or g in held:return
            acquire(2*g,macro);acquire(3*g,macro)
            if g in held:return
            assert 2*g>=n or 2*g in held
            assert 3*g>=n or 3*g in held
            macro.append(g);held=close(n,list(held-{0})+[g])
        for index,g in enumerate(word):
            assert held==close(n,word[:index])
            macro=[];acquire(g,macro);macros.append(macro);compiled+=macro
            assert held==close(n,word[:index+1])
            if len(prefix)<=index<len(prefix)+len(targets):
                q=n//g;B=sum(n-h for h in macro)
                # Exact integer lower log2(q!) >= floor(log2(q!)).
                assert 3*B>=2*g*(factorial(q).bit_length()-1)
                certificates[index-len(prefix)]['actual_macro']=macro
                certificates[index-len(prefix)]['actual_macro_scans']=B
        runs=[]
        for trial in range(3):
            original=rng.sample(range(n),n);a=list(original);b=list(original)
            direct_totals=dict(W=0,C=0,B=0,TOTAL=0);refined_totals=dict(W=0,C=0,B=0,TOTAL=0)
            target_costs=[];entry_footrule=None
            for index,(g,macro) in enumerate(zip(word,macros)):
                if index==len(prefix):entry_footrule=sum(abs(i-v) for i,v in enumerate(a))
                before=list(a);a,cost=execute(a,[g]);b,paid=execute(b,macro)
                assert a==b and paid['W']<=cost['W']
                for name in direct_totals:direct_totals[name]+=cost[name];refined_totals[name]+=paid[name]
                if len(prefix)<=index<len(prefix)+len(targets):
                    assert all(before[i]<before[i+h] for h in prefix for i in range(n-h))
                    F=sum(abs(i-v) for i,v in enumerate(before))
                    assert g*cost['W']<=2*F and F<=entry_footrule
                    target_costs.append(dict(g=g,entry_footrule=F,direct=cost,macro=paid))
                boundaries+=1
            assert a==b==list(range(n))
            assert refined_totals['B']==sum(n-h for h in compiled)
            assert refined_totals['W']<=direct_totals['W']
            runs.append(dict(original_cost=direct_totals,compiled_cost=refined_totals,target_costs=target_costs));histories+=1
        rows.append(dict(m=m,n=n,R=R,prefix=prefix,offsets=offsets,targets=targets,
                         ray_certificates=certificates,original_word=word,compiled_word=compiled,runs=runs,
                         scope='Finite repeated-ray and actual-history calibration; spectral asymptotic premise not certified by these offsets.'))
    arithmetic=[]
    with localcontext() as ctx:
        ctx.prec=100
        for exponent in (2**17,2**18,2**19,2**20):
            L=Decimal(exponent)*Decimal(2).ln()
            p=int((L*L).to_integral_value(rounding=ROUND_CEILING))
            d=int((128*L).to_integral_value(rounding=ROUND_CEILING))
            R=int((L/(128*L.ln())).to_integral_value(rounding=ROUND_FLOOR))
            A=2*d+p;t=2*R;m=1<<exponent
            count=comb(A+t,t);crude=(A+1)**t
            assert count<=crude and crude**16<m and t*crude<m and R>=4
            arithmetic.append(dict(log2_m=exponent,p=p,prefix_bound=2*d,R=R,generator_bound=A,
                                   token_bound=t,exact_count_bits=count.bit_length(),
                                   crude_count_bits=crude.bit_length(),
                                   checks='Exact count<=crude; crude^16<m; 2R*crude<m. m need not be prime for this counting-only test.'))
    return dict(status='PASS',finite_structural_cases=len(rows),ordinary_whole_histories=histories,
                actual_original_boundaries=boundaries,missing_ray_checks=ray_checks,
                rows=rows,large_parameter_count_checks=arithmetic)


def closure_batch_grade_audit():
    rng=random.Random(111361);rows=[];identities=histories=parent_checks=0;changed_endpoints=0
    def smooth(n):
        out=set();a=1
        while a<n:
            b=a
            while b<n:out.add(b);b*=3
            a*=2
        return sorted(out,reverse=True)
    def grades(n,P,G):
        states=[None]*n;states[0]=(0,)*len(G)
        for value in range(1,n):
            for index,h in enumerate(P+G):
                if value<h or states[value-h] is None:continue
                sig=list(states[value-h])
                if index>=len(P):sig[index-len(P)]+=1
                sig=tuple(sig)
                if states[value] is not None and states[value]!=sig:return None
                states[value]=sig
        return states
    for m,offsets,R in ((31,[5,24],2),(61,[12,28],2),(127,[16,91],3),
                        (251,[98,114],3),(509,[17,93],3)):
        n=2*m*R;P=sorted({m+a for a in offsets}|{2*m-a for a in offsets});G=[]
        for g in range(m,2*m):
            if grades(n,P,G+[g]) is not None:G.append(g)
            if len(G)==3:break
        assert G
        sig=grades(n,P,G);U={v for v in range(n) if sig[v] is not None}
        assert U==close(n,P+G)
        for i,g in enumerate(G):
            for k in range(1,(n-1)//g+1):
                target=[0]*len(G);target[i]=k
                assert sig[k*g]==tuple(target)
                for h in range(1,k*g):
                    if h in U and k*g-h in U:
                        assert h%g==0 and (k*g-h)%g==0
                    identities+=1
        held={0};Q=[]
        while held!=U:
            eligible=[h for h in U-held if (2*h>=n or 2*h in held) and (3*h>=n or 3*h in held)]
            assert eligible
            h=min(eligible);Q.append(h);held=close(n,Q)
            assert held<=U;parent_checks+=2
        ray_words=[]
        for g in G:
            ray=[h//g for h in Q if h%g==0];q=n//g;quotient={0}
            for k in ray:
                if k>=q:continue
                assert 2*k>=q or 2*k in quotient
                assert 3*k>=q or 3*k in quotient
                quotient=close(q,list(quotient-{0})+[k])
            assert 1 in quotient
            scan=sum(n-k*g for k in ray)
            assert 3*scan>=2*g*(factorial(q).bit_length()-1)
            ray_words.append(dict(target=g,quotient_length=q,multipliers=ray,scans=scan))
        assert sum(row['scans'] for row in ray_words)<=sum(n-h for h in Q)
        runs=[]
        suffix=smooth(n)
        for _ in range(3):
            x=rng.sample(range(n),n)
            original,pcost=execute(x,P+G);replaced,qcost=execute(x,Q)
            changed_endpoints+=int(original!=replaced)
            assert all(original[i]<original[i+h] and replaced[i]<replaced[i+h] for h in P+G for i in range(n-h))
            end,tail=execute(original,suffix);end2,tail2=execute(replaced,suffix)
            assert end==end2==list(range(n))
            runs.append(dict(original_batch=pcost,matching_batch=qcost,
                             original_tail=tail,replacement_tail=tail2,endpoint_changed=original!=replaced))
            histories+=1
        rows.append(dict(m=m,R=R,n=n,old_prefix=P,targets=G,grades=sig,
                         matching_acquisition=Q,ray_words=ray_words,runs=runs,
                         scope='Exact positive-representation and closure-only acquisition test; not the large spectral parameter regime.'))
    counting=[]
    with localcontext() as ctx:
        ctx.prec=100
        for exponent in (2**17,2**18,2**19,2**20):
            L=Decimal(exponent)*Decimal(2).ln();m=1<<exponent
            p=int((L*L).to_integral_value(rounding=ROUND_CEILING))
            d=int((128*L).to_integral_value(rounding=ROUND_CEILING))
            R=int((L/(1024*L.ln())).to_integral_value(rounding=ROUND_FLOOR))
            A=2*d+p;forbidden=16*R*(2*A+1)**(8*R)
            assert R>=4 and forbidden**16<m
            counting.append(dict(log2_m=exponent,p=p,prefix_bound=2*d,R=R,
                                 forbidden_count_bits=forbidden.bit_length(),
                                 check='Exact forbidden^16<m; counts only, m not asserted prime.'))
    return dict(status='PASS',finite_cases=len(rows),representation_split_checks=identities,
                actual_parent_checks=parent_checks,ordinary_full_histories=histories,
                changed_batch_endpoints=changed_endpoints,rows=rows,counting_checks=counting)


def extra_order_batch_audit():
    from itertools import permutations
    def smooth(t):
        z=set();a=1
        while a<t:
            b=a
            while b<t:z.add(b);b*=3
            a*=2
        return sorted(z,reverse=True)
    rng=random.Random(111116)
    rows=[];parents=histories=changed=0
    cases=[(n,[],list(range(max(3,n//2),n)),2) for n in range(5,9)]
    cases += [(n,[n//2+1],[n//2,n//2+2,n-1],q)
              for n in (19,37,71,127) for q in (2,3,4)]
    for n,A,G,q in cases:
        m=min(G);S=close(n,A);U=close(n,A+G)
        assert 1<q<m and q not in U
        H=sorted({min(g for g in G if g%q==r) for r in range(1,q)
                  if any(g%q==r for g in G)})
        Q=[];held=set(S)
        for r in [q]+H:
            for k in smooth((n-1)//r+1):
                h=r*k
                if h>=n or h in held:continue
                assert all(t*h>=n or t*h in held for t in (2,3))
                parents+=1;Q.append(h);held=close(n,A+Q)
        enlarged=close(n,A+G+[q])
        assert held==enlarged and U<enlarged and min(held-{0})==q
        V=smooth(n)
        for initial in (U,enlarged):
            state=set(initial)
            for h in V:
                assert all(t*h>=n or t*h in state for t in (2,3))
                parents+=1
                state=close(n,list(state-{0})+[h])
        BG=sum(n-g for g in G);BQ=sum(n-h for h in Q)
        exact_bound=n*(len(smooth((n-1)//q+1))+len(H)*len(smooth((n-1)//m+1)))
        assert BQ<=exact_bound
        unsorted=list(range(n));unsorted[0],unsorted[1]=1,0
        assert execute(unsorted,A+Q)[0]==unsorted
        sources=permutations(range(n)) if n<=8 else (rng.sample(range(n),n) for _ in range(6))
        local_hist=local_changed=0;worst_scaled=0;sample=None
        for source in sources:
            entry,paid=execute(source,A)
            oldend,oldbatch=execute(entry,G)
            newend,newbatch=execute(entry,Q)
            oldfinal,oldtail=execute(oldend,V)
            newfinal,newtail=execute(newend,V)
            assert oldfinal==newfinal==list(range(n))
            assert newbatch['C']<=2*BQ
            assert oldtail['C']<=2*oldtail['B'] and newtail['C']<=2*newtail['B']
            oldC=paid['C']+oldbatch['C']+oldtail['C']
            newC=paid['C']+newbatch['C']+newtail['C']
            assert newC*BG<=max(2*exact_bound,2*BG)*oldC
            histories+=1;local_hist+=1
            if oldend!=newend:changed+=1;local_changed+=1
            if sample is None:sample=dict(source=list(source),prefix=paid,old_batch=oldbatch,
                                         new_batch=newbatch,old_suffix=oldtail,new_suffix=newtail)
        rows.append(dict(n=n,prefix=A,targets=G,q=q,representatives=H,macro=Q,
                         original_closure=sorted(U),new_closure=sorted(enlarged),
                         BG=BG,BQ=BQ,scan_bound=exact_bound,histories=local_hist,
                         changed_endpoints=local_changed,sample=sample))
    return dict(status='PASS',cases=len(rows),actual_parent_checks=parents,
                same_original_histories=histories,changed_batch_endpoints=changed,rows=rows)


def finite_suffix_exposure_audit():
    def smooth(n):
        z=set();a=1
        while a<n:
            b=a
            while b<n:z.add(b);b*=3
            a*=2
        return sorted(z,reverse=True)
    rng=random.Random(111119);rows=[];histories=stages=nonmatching=0
    for q in range(5,41):
        n=8*q;m=4*q+1;h=2*q+1;G=[m]
        Q=[];S={0}
        for r in (q,m):
            for k in smooth((n-1)//r+1):
                g=r*k
                if g>=n or g in S:continue
                assert all(t*g>=n or t*g in S for t in (2,3))
                Q.append(g);S=close(n,Q)
        assert S==close(n,[q,m]) and min(S-{0})==q
        V=[h]+smooth(n);state=set(S);ledgers=[];X=0
        for g in V:
            E=sum(n-d for d in range(g,n,g) if d not in state)
            B=n-g;matching=all(t*g>=n or t*g in state for t in (2,3))
            if not matching:X+=max(E-B,0);nonmatching+=1
            ledgers.append(dict(g=g,E=E,B=B,matching=matching))
            state=close(n,list(state-{0})+[g]);stages+=1
        assert not ledgers[0]['matching'] and ledgers[0]['E']==12*q-6
        assert all(row['matching'] for row in ledgers[1:])
        BV=sum(n-g for g in V);BQ=sum(n-g for g in Q);BG=n-m
        assert X==6*q-5 and X<BV
        samples=[]
        for _ in range(5):
            source=rng.sample(range(n),n)
            oldentry,oldbatch=execute(source,G);newentry,newbatch=execute(source,Q)
            oldfinal,oldtail=execute(oldentry,V)
            current=newentry;newtailC=0
            for row in ledgers:
                current,cost=execute(current,[row['g']])
                assert cost['W']<=row['E']
                if row['matching']:assert cost['W']<=row['B']
                newtailC+=cost['C']
            assert current==oldfinal==list(range(n))
            assert newtailC<=2*BV+X
            oldC=oldbatch['C']+oldtail['C'];newC=newbatch['C']+newtailC
            assert newC*BG<=max(2*BQ,3*BG)*oldC
            samples.append(dict(original_comparisons=oldC,new_comparisons=newC,
                                new_suffix_comparisons=newtailC))
            histories+=1
        rows.append(dict(q=q,n=n,m=m,h=h,macro=Q,suffix=V,ledgers=ledgers,
                         exposure=X,BV=BV,BQ=BQ,BG=BG,samples=samples))
    return dict(status='PASS',cases=len(rows),same_original_histories=histories,
                closure_stages=stages,nonmatching_stages=nonmatching,rows=rows)


def extra_order_suffix_damage_audit():
    rows=[];paired=histories=stages=0
    for n in range(4,129):
        x=[n-2,n-1]+list(range(2,n-2))+[0,1]
        q=n-1;g=n-2
        assert sorted(x)==list(range(n))
        y,added=execute(x,[q]);oldend,oldg=execute(x,[g]);z,newg=execute(y,[g])
        oldfinal,oldtail=execute(oldend,[1]);newfinal,newtail=execute(z,[1])
        assert oldend==oldfinal==newfinal==list(range(n))
        assert z==[0,n-2]+list(range(2,n-2))+[1,n-1]
        assert added==dict(W=1,C=1,B=1,TOTAL=3)
        assert oldg==newg==dict(W=2,C=2,B=2,TOTAL=6)
        assert oldtail['W']==0 and oldtail['C']==n-1
        assert newtail['W']==2*n-7 and newtail['C']==3*n-8
        assert 2*(x[0]-x[-1])-1==2*n-7
        assert close(n,[g])=={0,g} and close(n,[q,g])=={0,g,q}
        oldW=oldg['W']+oldtail['W'];newW=added['W']+newg['W']+newtail['W']
        oldC=oldg['C']+oldtail['C'];newC=added['C']+newg['C']+newtail['C']
        assert (oldW,newW,oldC,newC)==(2,2*n-4,n+1,3*n-5)
        rows.append(dict(kind='sharp_transport',n=n,source=x,added_gap=q,
                         old_batch=[g],new_batch=[q,g],suffix=[1],added=added,
                         old_batch_fee=oldg,new_original_gap_fee=newg,
                         old_suffix_fee=oldtail,new_suffix_fee=newtail,
                         whole_old_C=oldC,whole_new_C=newC,rank_span=n-3))
        paired+=1;histories+=2;stages+=5
    for n in range(6,131):
        x=[n-3,n-2]+list(range(2,n-3))+[0,1,n-1]
        q=n-2;m=n-1;h=n-3
        oldentry,oldbatch=execute(x,[m]);afterq,added=execute(x,[q])
        newentry,newm=execute(afterq,[m])
        oldz,oldh=execute(oldentry,[h]);newz,newh=execute(newentry,[h])
        oldfinal,oldtail=execute(oldz,[1]);newfinal,newtail=execute(newz,[1])
        assert oldentry==x and newentry==afterq and oldz==oldfinal==newfinal==list(range(n))
        assert q<m and 2*q>=n and m%q==1
        assert close(n,[m])=={0,m} and close(n,[q,m])=={0,q,m}
        assert oldbatch==newm==dict(W=0,C=1,B=1,TOTAL=2)
        assert added==dict(W=1,C=2,B=2,TOTAL=5)
        assert oldh==newh==dict(W=2,C=3,B=3,TOTAL=8)
        assert newtail['W']-oldtail['W']==newtail['C']-oldtail['C']==2*n-9
        oldC=oldbatch['C']+oldh['C']+oldtail['C']
        newC=added['C']+newm['C']+newh['C']+newtail['C']
        assert (oldC,newC)==(n+3,3*n-4)
        rows.append(dict(kind='strictly_smaller_modulus',n=n,source=x,added_gap=q,
                         old_batch=[m],new_batch=[q,m],suffix=[h,1],added=added,
                         old_batch_fee=oldbatch,new_original_gap_fee=newm,
                         common_first_suffix_fee=oldh,old_final_fee=oldtail,
                         new_final_fee=newtail,whole_old_C=oldC,whole_new_C=newC))
        paired+=1;histories+=2;stages+=7
    return dict(status='PASS',same_original_pairs=paired,actual_full_histories=histories,
                actual_complete_passes=stages,sharp_cases=125,smaller_modulus_cases=125,rows=rows)


def root_pointwise_batch_separation_audit():
    """Actual two-matching-pass extra-order batch, same sorting suffix."""
    rows=[];histories=0;boundaries=0
    for t in list(range(1,65))+[96,128]:
        n=8*t;q=4*t;g=7*t
        def blocks(order):return [b*t+i for b in order for i in range(t)]
        x=blocks((7,1,2,3,4,5,6,0))
        y,qcost=execute(x,[q]);z,gcost=execute(y,[g])
        assert y==blocks((4,1,2,0,7,5,6,3))
        assert z==blocks((3,1,2,0,7,5,6,4))
        ident,original_batch=execute(x,[g]);assert ident==list(range(n))
        end,old=execute(x,[g,1]);end2,new=execute(x,[q,g,1])
        final,tail=execute(z,[1]);assert end==end2==final==list(range(n))
        assert qcost['W']==2*t and qcost['C']==qcost['B']==4*t
        assert gcost['W']==gcost['C']==gcost['B']==t
        assert original_batch['W']==original_batch['C']==original_batch['B']==t
        assert tail['W']==10*t*t and tail['C']==10*t*t+8*t-3
        assert tail['B']+tail['W']-tail['C']==2
        assert old['W']==t and old['C']==9*t-1 and old['B']==9*t-1
        assert new['W']==10*t*t+3*t and new['C']==10*t*t+13*t-3
        assert new['B']==13*t-1 and new['C']>=t*old['C']
        assert close(n,[g])=={0,g} and close(n,[q,g])=={0,q,g}
        assert q<g and 1 not in close(n,[q,g])
        # Same old-suffix closure does not supply universal matching for1.
        assert 2 not in close(n,[q,g]) or 3 not in close(n,[q,g])
        rows.append(dict(t=t,n=n,extra_gap=q,original_gap=g,
                         original=old,replacement=new,extra_pass=qcost,
                         new_batch_last=gcost,new_tail=tail,
                         exact_comparison_ratio=[new['C'],old['C']],
                         batch_scan_factor=5,root_terminations=2))
        histories+=2;boundaries+=5
    return dict(status='PASS',scale_cases=len(rows),ordinary_full_histories=histories,
                actual_complete_passes=boundaries,rows=rows,
                scope='Unbounded SAME-INPUT whole comparison ratio for XR16 extra-order batching with arbitrary suffix; not a worst-over-input ratio theorem.')


def arbitrary_suffix_worst_bridge_audit():
    from itertools import permutations
    def smooth(n):
        z=set();a=1
        while a<n:
            b=a
            while b<n:z.add(b);b*=3
            a*=2
        return sorted(z,reverse=True)
    rows=[];histories=fixed_sources=0
    for n in range(5,9):
        for A in ([],[n-2]):
            G=[n-1];q=2;S=close(n,A);Q=[]
            for r in (q,n-1):
                for k in smooth((n-1)//r+1):
                    h=r*k
                    if h>=n or h in S:continue
                    assert all(t*h>=n or t*h in S for t in (2,3))
                    Q.append(h);S=close(n,A+Q)
            U=close(n,A+G);assert U<=S
            for V in ([1],[2,1],[3,2,1]):
                BA=sum(n-h for h in A);BG=sum(n-h for h in G)
                BV=sum(n-h for h in V);BQ=sum(n-h for h in Q)
                M=MN=MA=MV=0;count=0
                for x in permutations(range(n)):
                    a,ca=execute(x,A);b,cg=execute(a,G);f,cv=execute(b,V)
                    d,cq=execute(a,Q);ff,cn=execute(d,V)
                    assert f==ff==list(range(n))
                    assert all(d[i]<d[i+h] for h in U-{0} for i in range(n-h))
                    M=max(M,ca['C']+cg['C']+cv['C']);MN=max(MN,ca['C']+cq['C']+cn['C'])
                    MA=max(MA,ca['C'])
                    if all(x[i]<x[i+h] for h in U-{0} for i in range(n-h)):
                        assert a==b==list(x) and ca['C']==BA and cg['C']==BG
                        MV=max(MV,cv['C']);fixed_sources+=1
                    count+=1;histories+=2
                assert M>=MA+BG+BV and M>=BA+BG+MV
                assert MN<=MA+2*BQ+MV<=2*M+2*BQ-2*BG-BA-BV
                assert MN*BG<=max(2*BG,2*BQ)*M
                if not A:assert MN*BG<=max(BG,2*BQ)*M
                rows.append(dict(n=n,prefix=A,batch=G,macro=Q,suffix=V,
                                 BA=BA,BG=BG,BV=BV,BQ=BQ,old_max=M,new_max=MN,
                                 prefix_max=MA,fixed_suffix_max=MV,original_inputs=count))
    return dict(status='PASS',settings=len(rows),full_histories=histories,
                fixed_point_sources=fixed_sources,rows=rows)


def root_additive_prefix_budget_audit():
    """Exact worst values; include genuinely nonmatching old prefixes."""
    from itertools import permutations
    rows=[];histories=0
    def sm(n):
        out=set();a=1
        while a<n:
            b=a
            while b<n:out.add(b);b*=3
            a*=2
        return sorted(out,reverse=True)
    for n in (5,6,7):
        for A in ([],[n-2],[2]):
            G=[n-1];q=2;S=close(n,A);Q=[]
            for target in(q,n-1):
                for k in sm((n-1)//target+1):
                    g=k*target
                    if g>=n or g in S:continue
                    assert all(p>=n or p in S for p in(2*g,3*g))
                    Q.append(g);S=close(n,A+Q)
            assert close(n,A+G)<=S
            BA=sum(n-g for g in A);BG=sum(n-g for g in G);BQ=sum(n-g for g in Q)
            for V in ([1],[3,2,1]):
                MA=Mold=Mnew=0
                for x in permutations(range(n)):
                    _,a=execute(x,A);_,old=execute(x,A+G+V);_,new=execute(x,A+Q+V)
                    MA=max(MA,a['C']);Mold=max(Mold,old['C']);Mnew=max(Mnew,new['C']);histories+=2
                delta=MA-BA;bound=Mold+delta+2*BQ-BG
                assert Mnew<=bound and delta>=0
                if not A or A==[n-2]:assert 2*delta<=BA
                rows.append(dict(n=n,A=A,G=G,Q=Q,V=V,prefix_max=MA,prefix_scans=BA,
                                 prefix_excess=delta,old_max=Mold,new_max=Mnew,
                                 additive_upper=bound,replacement_scans=BQ,old_batch_scans=BG))
    return dict(status='PASS',settings=len(rows),full_histories=histories,rows=rows,
                scope='Exact additive one-block minimax budget, including nonmatching prefixes; iteration is by current-word telescoping.')


def forward_fiber_ledger_audit():
    from itertools import permutations
    def tables(n,word):
        states={x:(x,0) for x in permutations(range(n))}
        result=[{x:0 for x in states}];witness=[{x:x for x in states}]
        for h in word:
            F={};X={};new={}
            for x,(y,paid) in states.items():
                z,cost=execute(y,[h]);z=tuple(z);value=paid+cost['C'];new[x]=(z,value)
                if value>F.get(z,-1):F[z]=value;X[z]=x
            states=new;result.append(F);witness.append(X)
        return result,witness
    examples=[];observations=histories=events=0
    for P,q,y,expected in (
        ([6,4,3],2,(0,1,2,3,5,6,4,7),(13,12,1)),
        ([7,5,2,3],1,(0,1,2,4,3,6,5,7),(22,19,2))):
        F,X=tables(8,P);z,cost=execute(y,[q]);z=tuple(z)
        assert (F[-1][y],F[-1][z],cost['W'])==expected
        held=close(8,P);assert all(t*q>=8 or t*q in held for t in (2,3))
        for endpoint in (y,z):
            actual,paid=execute(X[-1][endpoint],P)
            assert tuple(actual)==endpoint and paid['C']==F[-1][endpoint]
        observations+=40320*len(P)
        examples.append(dict(n=8,prefix=P,q=q,y=list(y),z=list(z),Fy=F[-1][y],Fz=F[-1][z],
                             added=cost,witness_y=list(X[-1][y]),witness_z=list(X[-1][z]),
                             fiber_count=len(F[-1])))
    rng=random.Random(34110);rows=[]
    for n in range(5,9):
        word=[n-2,n-3,2,1];F,X=tables(n,word)
        observations+=factorial(n)*len(word)
        recipe=[];held={0}
        for i,h in enumerate(word):
            eligible=[q for q in range(1,n) if q not in held and all(t*q>=n or t*q in held for t in (2,3))]
            if eligible:
                q=min(eligible);recipe.append(('insert',i,[q]));held=close(n,list(held-{0})+[q])
            if i%2==0:
                helpers=set();a=h
                while a<n:
                    b=a
                    while b<n:helpers.add(b);b*=3
                    a*=2
                macro=[]
                for q in sorted(helpers,reverse=True):
                    if q in held:continue
                    assert all(t*q>=n or t*q in held for t in (2,3))
                    macro.append(q);held=close(n,list(held-{0})+[q])
                recipe.append(('replace',i,macro))
            else:
                recipe.append(('original',i,[h]));held=close(n,list(held-{0})+[h])
        runs=[]
        for _ in range(20):
            source=tuple(rng.sample(range(n),n));current=source;paid=deficit=slack=0;ledger=[]
            for kind,i,macro in recipe:
                nxt,cost=execute(current,macro);nxt=tuple(nxt);paid+=cost['C']
                if kind=='insert':
                    D=cost['C']+F[i][current]-F[i][nxt];deficit+=D
                    ledger.append(dict(kind=kind,prefix_length=i,word=macro,fee=cost['C'],D=D))
                elif kind=='replace':
                    D=cost['C']+F[i][current]-F[i+1][nxt];deficit+=D
                    ledger.append(dict(kind=kind,prefix_length=i,word=macro,fee=cost['C'],D=D))
                else:
                    sigma=F[i+1][nxt]-F[i][current]-cost['C'];assert sigma>=0;slack+=sigma
                    ledger.append(dict(kind=kind,prefix_length=i,word=macro,fee=cost['C'],sigma=sigma))
                current=nxt;events+=1
            maximum=F[-1][tuple(range(n))]
            assert current==tuple(range(n)) and paid==maximum+deficit-slack
            histories+=1;runs.append(dict(source=list(source),newC=paid,old_maxC=maximum,
                                           signed_deficit=deficit,slack=slack,ledger=ledger))
        rows.append(dict(n=n,original=word,recipe=recipe,runs=runs))
    return dict(status='PASS',exact_counterexamples=examples,original_prefix_observations=observations,
                full_modified_histories=histories,actual_ledger_events=events,rows=rows)


def one_scan_fiber_loss_audit():
    from itertools import combinations
    def targets(m):
        plus=list(range(2*m));plus[0],plus[1]=plus[1],plus[0]
        minus=list(plus);plus[-2],plus[-1]=plus[-1],plus[-2]
        return plus,minus
    def occupied(m):
        a=[0]*(2*m);counts=[0,0]
        for rank,r in enumerate([1]*3+[v for _ in range(m-3) for v in (0,1)]+[0]*3):
            a[2*counts[r]+r]=rank;counts[r]+=1
        return a
    def rankpattern(a):
        rank={x:i for i,x in enumerate(sorted(a))};return [rank[x] for x in a]
    exact=[];enumerated=0
    for m in range(3,10):
        plus,minus=targets(m);found={tuple(plus):[],tuple(minus):[]}
        for A in combinations(range(2*m),m):
            a=[0]*(2*m);a[::2]=A;a[1::2]=sorted(set(range(2*m))-set(A))
            out,c=execute(a,[3]);enumerated+=1
            if tuple(out) in found:found[tuple(out)].append(dict(source=a,fee=c))
        assert len(found[tuple(plus)])==2 and len(found[tuple(minus)])==1
        pmax=max(row['fee']['C'] for row in found[tuple(plus)])
        mmax=found[tuple(minus)][0]['fee']['C']
        assert pmax-mmax>=m-4 and pmax-mmax==m-3
        for row in found[tuple(plus)]+found[tuple(minus)]:
            original=list(row['source']);original[::2]=reversed(original[::2]);original[1::2]=reversed(original[1::2])
            mid,c=execute(original,[2]);assert mid==row['source'] and c['C']==m*(m-1)
        exact.append(dict(m=m,plus_fiber=found[tuple(plus)],minus_fiber=found[tuple(minus)],
                          plus_max_C=m*(m-1)+pmax,minus_max_C=m*(m-1)+mmax))
    rows=[];histories=passes=0
    for m,d in [(m,d) for m in (3,4,5,8,16,32,64) for d in (2,3,5)]+[(8,256),(10,1024)]:
        n=2*m;N=n*d;plus,minus=targets(m);occ=occupied(m)
        out,localfee=execute(occ,[3]);assert out==plus and localfee['W']==m-1
        Y=[0]*N;mid=[0]*N
        for r in range(d):
            offset=(d-1)*n if r==0 else (0 if r==d-1 else r*n)
            pattern=plus if r==d-1 else list(range(n))
            intermediate=occ if r==d-1 else list(range(n))
            Y[r::d]=[offset+x for x in pattern];mid[r::d]=[offset+x for x in intermediate]
        source=list(mid)
        for r in range(2*d):source[r::2*d]=reversed(source[r::2*d])
        actual,pcost=execute(source,[2*d,3*d]);assert actual==Y
        after,qcost=execute(Y,[N-1]);assert qcost==dict(W=1,C=1,B=1,TOTAL=3)
        assert rankpattern(after[0::d])==list(range(n))
        assert rankpattern(after[d-1::d])==minus
        assert all(after[i]<after[i+h] for h in (2*d,3*d) for i in range(N-h))
        assert (N-1)%d!=0 and 2*(N-1)>=N
        negative_source=list(after)
        for r in range(2*d):negative_source[r::2*d]=reversed(negative_source[r::2*d])
        negative_out,minuscost=execute(negative_source,[2*d,3*d]);assert negative_out==after
        baseline=d*(m*(m-1)+2*m-3)
        assert minuscost['C']==baseline
        assert pcost['C']-baseline==m-3 and pcost['C']-baseline>=m-4
        assert 6*pcost['C']<=5*N*m+12*N
        rows.append(dict(m=m,d=d,N=N,prefix=[2*d,3*d],added_gap=N-1,
                         source=source,output_plus=Y,output_minus=after,
                         actual_plus_prefix=pcost,actual_minus_max_prefix=minuscost,
                         added=qcost,fiber_loss_lower_bound=m-4,
                         explicit_attained_loss=m-3))
        histories+=2;passes+=5
    return dict(status='PASS',enumerated_local_Fix2_inputs=enumerated,exact_local_fiber_cases=len(exact),
                actual_global_cases=len(rows),actual_prefix_histories=histories,actual_complete_passes=passes,
                exact_local_fibers=exact,global_rows=rows)


def matching_comparison_cap(n,g):
    """Exact maximum of one g-pass over Fix(2g,3g), including root records."""
    if g>=n:return 0
    q,r=divmod(n,g)
    return n-g+r*(q//2)+(g-r)*((q-1)//2)


def root_matching_comparison_cap_audit():
    from itertools import permutations
    rows=[];checked=0
    for n in range(2,9):
        inputs=list(permutations(range(n)))
        for g in range(1,n):
            allowed=[x for x in inputs if all(x[i]<x[i+h]
                     for h in (2*g,3*g) for i in range(n-h))]
            actual=max(execute(x,[g])[1]['C'] for x in allowed)
            bound=matching_comparison_cap(n,g)
            assert actual==bound and 2*bound<=3*(n-g)
            checked+=len(allowed)
            rows.append(dict(n=n,g=g,exact_max=actual,scan_bill=n-g,
                             allowed_inputs=len(allowed)))
    barriers=[]
    for k in range(4,10):
        n=2**k
        def column(c):
            out=[]
            while c<n:out.append(c);c*=3
            return out
        G=sorted({g for c in (1,5,7) for g in column(c)},reverse=True)
        Q=column(1);BG=sum(n-g for g in G)
        HQ=sum(matching_comparison_cap(n,g) for g in Q)
        assert BG>HQ
        barriers.append(dict(quotient_length=n,G=G,Q=Q,BG=BG,HQ=HQ,margin=BG-HQ))
    return dict(status='PASS',settings=len(rows),matching_inputs=checked,rows=rows,
                small_barrier_budget=barriers)


def root_fiber_floor_budget_audit():
    """Full exact-output prefix fibers, not just prefix scan baselines."""
    from itertools import permutations
    rows=[];histories=0;fibers=0
    def smooth(n):
        s=set();a=1
        while a<n:
            b=a
            while b<n:s.add(b);b*=3
            a*=2
        return sorted(s,reverse=True)
    for n in (5,6,7):
        for A in ([n-2],[4,2],[n-2,2]):
            F={};inputs=list(permutations(range(n)))
            for x in inputs:
                y,c=execute(x,A);y=tuple(y);F[y]=max(F.get(y,-1),c['C'])
            MA=max(F.values());BA=sum(max(0,n-g) for g in A);fibers+=len(F)
            if A==[4,2] or len(A)==1:assert min(F.values())==MA
            G=[n-1];S=close(n,A);Q=[]
            for target in (2,n-1):
                for k in smooth((n-1)//target+1):
                    g=k*target
                    if g>=n or g in S:continue
                    assert all(p>=n or p in S for p in(2*g,3*g))
                    Q.append(g);S=close(n,A+Q)
            U=close(n,A+G);BG=1;BQ=sum(n-g for g in Q)
            allowed=[y for y in F if all(y[i]<y[i+h] for h in U-{0} for i in range(n-h))]
            floor=min(F[y] for y in allowed);assert BA<=floor<=MA
            for V in ([1],[3,2,1]):
                MV=max(execute(y,V)[1]['C'] for y in allowed)
                old=max(execute(x,A+G+V)[1]['C'] for x in inputs)
                new=max(execute(x,A+Q+V)[1]['C'] for x in inputs)
                assert old>=floor+BG+MV
                HQ=sum(matching_comparison_cap(n,g) for g in Q)
                assert new<=old+(MA-floor)+HQ-BG
                assert HQ<=2*BQ
                assert MA-floor<=MA-BA
                histories+=2*len(inputs)
                rows.append(dict(n=n,A=A,G=G,Q=Q,V=V,prefix_max=MA,
                                 prefix_scan_baseline=BA,retained_fiber_floor=floor,
                                 old_max=old,new_max=new,new_upper=old+MA-floor+2*BQ-BG,
                                 exact_matching_cap=HQ,sharper_upper=old+MA-floor+HQ-BG))
    return dict(status='PASS',settings=len(rows),exact_prefix_fibers=fibers,
                full_histories=histories,rows=rows,
                scope='Exact fiber-floor additive budget and completed-barrier constant fiber prices; no automatic budget existence.')


def main():
    exact=[]
    for n,prefix,g,expected in ((5,[2],3,1),(11,[4,5,6],7,1)):
        s=close(n,prefix)
        actual,x=max_fee(n,s,g)
        q,r=divmod(n,g)
        quotient={k for k in range(q+1) if k*g in s or k*g>=n}
        independent=r*max_fee(q+1,quotient,1)[0]+(g-r)*max_fee(q,quotient,1)[0]
        fixed,paid=execute(x,prefix)
        _,direct=execute(fixed,[g])
        assert fixed==x and paid['W']==0 and direct['W']==actual==expected
        assert independent==(2 if n==5 else 4)
        exact.append(dict(n=n,prefix=prefix,g=g,held=sorted(s),witness=x,
                          actual_maximum=actual,independent_runner_sum=independent,
                          prefix_cost=paid,target_cost=direct))
    family_checks=0
    for r in range(3,129):
        n=3*r-1;g=2*r-1;prefix=list(range(r,2*r-1));s=close(n,prefix)
        assert s=={0}|(set(range(r,n))-{g})
        order=list(range(1,r))+[g,0]+[i for i in range(r,n) if i!=g]
        x=[0]*n
        for rank,i in enumerate(order):x[i]=rank
        fixed,paid=execute(x,prefix)
        _,direct=execute(fixed,[g])
        assert fixed==x and paid['W']==0 and direct['W']==1
        for i in range(r):
            for j in range(i+1,r):assert g-(j-i) in s and g+(j-i) in s
        family_checks+=1
    rng=random.Random(281030)
    structural=[]
    for m,offsets,n,g in ((31,[5,26,24],310,34),(61,[28,12,7],610,63),
                          (127,[91,106,16],1270,128),(251,[114,169,98],2510,253)):
        prefix=sorted({m+a for a in offsets}|{2*m-a for a in offsets},reverse=True)
        s=close(n,prefix);q=n//g
        assert all(k*g not in s for k in range(1,(n-1)//g+1))
        helpers=set();a=1
        while a*g<n:
            b=a
            while b*g<n:helpers.add(b*g);b*=3
            a*=2
        macro=sorted(helpers,reverse=True)
        quotient_scans=sum(q-h//g for h in macro if h//g<q)
        physical_scans=sum(n-h for h in macro)
        assert physical_scans>=g*quotient_scans
        assert 3*quotient_scans>=2*(factorial(q)-1).bit_length()
        runs=[]
        for _ in range(3):
            source=rng.sample(range(n),n)
            entry,paid=execute(source,prefix)
            direct,dcost=execute(entry,[g]);refined,rcost=execute(entry,macro)
            assert direct==refined and rcost['W']<=dcost['W']
            assert rcost['B']==physical_scans
            runs.append(dict(prefix=paid,direct=dcost,refined=rcost))
        structural.append(dict(m=m,offsets=offsets,n=n,g=g,q=q,prefix=prefix,
                               quotient_scans=quotient_scans,physical_scans=physical_scans,runs=runs))
    repeated=whole_word_repeated_ray_audit()
    closure_grade=closure_batch_grade_audit()
    extra_batch=extra_order_batch_audit()
    suffix_exposure=finite_suffix_exposure_audit()
    suffix_damage=extra_order_suffix_damage_audit()
    matching_cap=root_matching_comparison_cap_audit()
    fiber_floor=root_fiber_floor_budget_audit()
    additive_prefix=root_additive_prefix_budget_audit()
    worst_bridge=arbitrary_suffix_worst_bridge_audit()
    forward_fiber=forward_fiber_ledger_audit()
    one_scan_loss=one_scan_fiber_loss_audit()
    pointwise_separation=root_pointwise_batch_separation_audit()
    out=dict(status='PASS',exact_small_cases=exact,all_r_family_checks=family_checks,structural_cases=structural,
             whole_word_repeated_ray=repeated,
             closure_batch_grade=closure_grade,
             extra_order_batch=extra_batch,
             finite_suffix_exposure=suffix_exposure,
             extra_order_suffix_damage=suffix_damage,
             root_fiber_floor_budget=fiber_floor,
             root_matching_comparison_cap=matching_cap,
             root_additive_prefix_budget=additive_prefix,
             arbitrary_suffix_worst_bridge=worst_bridge,
             forward_fiber_ledger=forward_fiber,
             one_scan_fiber_loss=one_scan_loss,
             root_pointwise_batch_separation=pointwise_separation,
             scope='Small spectral constants are NOT certified; asymptotic spectral premise reuses old sections84/116.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',exact_small_cases=exact,all_r_family_checks=family_checks,structural_cases=len(structural),paid_histories=12)))


if __name__=='__main__':main()
