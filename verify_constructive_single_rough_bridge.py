"""Independent arithmetic/deletion/two-rough audit; no old solver imports."""
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import json
import random


def smooth(n):
    out=set();a=1
    while a<n:
        b=a
        while b<n:out.add(b);b*=3
        a*=2
    return out


def close(n,gaps):
    S={0}
    for g in gaps:
        for i in range(g,n):
            if i-g in S:S.add(i)
    return S


def matching_word(n,word):
    S={0}
    for g in word:
        assert all(p>=n or p in S for p in (2*g,3*g)),(n,g,word,S)
        S=close(n,sorted(S|{g}))
    assert 1 in S


def saturate(n,allowed):
    S={0};word=[]
    while True:
        candidates=[g for g in sorted(allowed) if g not in S
                    and all(p>=n or p in S for p in (2*g,3*g))]
        if not candidates:return S,word
        g=candidates[0];word.append(g);S=close(n,sorted(S|{g}))


def factor23(r):
    u=v=0;q=r
    while q%2==0:u+=1;q//=2
    while q%3==0:v+=1;q//=3
    return u,v,q


def service(q):
    out=[]
    for s in sorted(smooth(q+1)):
        p,t,_=factor23(s)
        S=close(3*q+1,[2**(p+1),3**(t+1)])
        if q not in S and 2*q in S and 3*q in S:out.append(s)
    return out


def service_arithmetic(q):
    out=[]
    for s in sorted(smooth(q+1)):
        if 6*s<=q:continue
        a,b,_=factor23(s);A=2**(a+1);B=3**(b+1)
        held=lambda r:B*((r*pow(B,-1,A))%A)<=r
        if not held(q) and held(2*q) and held(3*q):out.append(s)
    return out


def run(x,word):
    a=list(x);n=len(a);W=C=B=R=0
    for g in word:
        # Literal inversion graph of each actual runner must be a matching.
        degree=[0]*n
        for i in range(n):
            for j in range(i+g,n,g):
                if a[i]>a[j]:degree[i]+=1;degree[j]+=1
        assert max(degree,default=0)<=1
        for i in range(g,n):
            key=a[i];j=i;success=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;W+=1;success+=1
            a[j]=key;R+=int(success>0 and j<g)
    assert a==sorted(x)
    assert C==B+W-R and 2*C<=3*B and W+C+B<=3*B
    return dict(W=W,C=C,B=B,R=R,TOTAL=W+C+B)


def main():
    rng=random.Random(1111034);arithmetic=0;bundle_members=0
    for n in (16,24,32,48,64,96,128):
        P=smooth(n)
        for _ in range(180):
            generators=rng.sample(sorted(P),rng.randrange(1,min(7,len(P))+1))
            S=close(3*n,generators)
            R=[r for r in range(1,n) if r not in P and r not in S
               and 2*r in S and 3*r in S]
            T=close(n,generators+R)
            assert T&P==S&P
            arithmetic+=1;bundle_members+=len(R)

    deleted_cases=[];histories=0
    for n in (16,17,24,32,48,64,96,128):
        # Before r=5 the actual smooth image contains3,4 but lacks5.
        prefix=sorted(smooth(n)-{1,2},reverse=True)
        S=close(3*n,prefix)
        assert 5 not in S and 10 in S and 15 in S and 15<n
        word=prefix+[5,2,1];deleted=prefix+[2,1]
        matching_word(n,word);matching_word(n,deleted)
        assert set(deleted)==smooth(n)
        for _ in range(24):
            x=list(range(n));rng.shuffle(x)
            a=run(x,word);b=run(x,deleted)
            assert b['B']==a['B']-(n-5);histories+=2
        deleted_cases.append(dict(n=n,word=word,deleted_word=deleted,
                                  saved_scans=n-5))

    chronological_bundles=[]
    for n in (160,256,512):
        P=smooth(n)
        prefix=sorted([g for g in P if g%8==0 or g%27==0],reverse=True)
        S=close(3*n,prefix)
        R=[r for r in range(1,n) if r not in P and r not in S
           and 3*r<n and 2*r in S and 3*r in S]
        assert R
        completion=sorted(P-S,reverse=True)
        word=prefix+R+completion;deleted=prefix+completion
        matching_word(n,word);matching_word(n,deleted)
        assert set(deleted)==P
        assert sum(n-g for g in word)>=sum(n-g for g in P)+sum(n-r for r in R)
        pure=[];rough=[]
        for g in word:
            if g in P:pure.append(g)
            else:
                genuine=close(3*n,pure)
                assert 2*g in genuine and 3*g in genuine
                rough.append(g)
            assert close(n,pure+rough)&P==close(n,pure)&P
        for _ in range(12):
            x=list(range(n));rng.shuffle(x)
            a=run(x,word);b=run(x,deleted)
            assert a['B']-b['B']==sum(n-r for r in R);histories+=2
        chronological_bundles.append(dict(n=n,rough=R,saved_scans=sum(n-r for r in R)))

    minimality_checks=0;first=None
    for n in range(2,35):
        P=smooth(n)
        for r,s in combinations([r for r in range(1,n) if r not in P and 3*r<n],2):
            for h in sorted(P):
                S,word=saturate(n,(P-{h})|{r,s});minimality_checks+=1
                if 1 in S:
                    assert n==34
                    if first is None:first=dict(n=n,rough=[r,s],omitted=h,word=word)
    assert first and first['rough']==[5,11] and first['omitted']==9

    constructive=[]
    for n in (34,35,48,64,96,128,256,512):
        P=smooth(n);prefix=sorted(P-{1,3,9},reverse=True)
        word=prefix+[11,5,3,1]
        matching_word(n,word)
        assert 33<n and 9 not in close(n,prefix)
        bill=sum(n-g for g in word);baseline=sum(n-g for g in P)
        assert bill-baseline==n-7
        inputs=[list(range(n)),list(range(n-1,-1,-1)),list(range(n//2,n))+list(range(n//2))]
        for _ in range(5):
            x=list(range(n));rng.shuffle(x);inputs.append(x)
        for x in inputs:run(x,word);histories+=1
        constructive.append(dict(n=n,word=word,scans=bill,pratt_scans=baseline))

    separator_table=[];separator_checks=0
    for a in range(5):
        for b in range(3):
            h=2**a*3**b;A=2**(a+1);B=3**(b+1);n=max(34,3*h+1)
            S=close(n,[A,B]);steps=[]
            while True:
                ready=[r for r in (5,11) if r not in S and 2*r in S and 3*r in S]
                if not ready:break
                r=min(ready);steps.append(r);S=close(n,sorted(S|{r}))
            smooth_exit=[g for g in sorted(smooth(n)) if g not in S
                         and all(p>=n or p in S for p in (2*g,3*g))]
            assert smooth_exit==([3] if h==9 else [h])
            assert steps==({2:[5],3:[5],6:[11],8:[11],9:[11,5]}.get(h,[]))
            separator_table.append(dict(h=h,A=A,B=B,rough_steps=steps,smooth_exit=smooth_exit))
    for n in (34,35,64,128,256,512,1024):
        P=smooth(n)
        for h in P-{9}:
            v=h;a=b=0
            while v%2==0:a+=1;v//=2
            while v%3==0:b+=1;v//=3
            S=close(n,[2**(a+1),3**(b+1)])
            while True:
                ready=[r for r in (5,11) if r not in S and 2*r in S and 3*r in S]
                if not ready:break
                S=close(n,sorted(S|{min(ready)}))
            F=[g for g in sorted(P|{5,11}) if g not in S
               and all(p>=n or p in S for p in (2*g,3*g))]
            assert F==[h];separator_checks+=1

    bounded_library_checks=0
    for R in (5,11,17,32,63,100):
        n=8*R+1;P=smooth(n);library=set(range(1,R+1))-P
        for h in P:
            v=h;a=b=0
            while v%2==0:a+=1;v//=2
            while v%3==0:b+=1;v//=3
            A=2**(a+1);B=3**(b+1)
            if max(A,B)<=3*R:continue
            S=close(n,[A,B])
            F=[g for g in sorted(P|library) if g not in S
               and all(p>=n or p in S for p in (2*g,3*g))]
            assert F==[h];bounded_library_checks+=1

    exponent_corner_checks=0
    for R in (5,11,17,32,63,100):
        d=1<<((3*R).bit_length()-1)
        assert 3*R<2*d and d<=3*R
        for n in (8*R+1,32*R+1,128*R+1):
            mandatory=[d*u for u in smooth(n) if 2*d*u<n]
            assert all(h in smooth(n) for h in mandatory)
            assert 2*sum(n-h for h in mandatory)>=n*len(mandatory)
            for h in mandatory:
                a=(h&-h).bit_length()-1
                assert 2**(a+1)>3*R
            exponent_corner_checks+=1

    service_sets={q:service(q) for q in range(1,201) if q%2 and q%3}
    assert service_sets[1]==[1] and service_sets[5]==[2,3] and service_sets[11]==[6,8,9]
    for q,E in service_sets.items():
        assert all(q<6*s and s<=q for s in E)
        assert len(E)<=2*q.bit_length()
    geometry_checks=canonical_checks=quotient_checks=0
    for n in (12,18,34,64,128,256,512):
        for h in smooth(n):
            a,b,_=factor23(h);A=2**(a+1);B=3**(b+1)
            finite=close(n,[A,B])
            for r in range(1,n):
                if r in finite or any(p<n and p not in finite for p in(2*r,3*r)):continue
                assert h<=3*r and r<6*h;geometry_checks+=1
                if 3*r>=n:continue
                assert h<=r
                x=(r*pow(B,-1,A))%A;y=(B*x-r)//A
                assert 1<=x<A and y>=1 and 0<A*y<B*x<A*B
                assert all(B*((j*x)//A)>=j*y for j in(2,3));canonical_checks+=1
                u,v,q=factor23(r);d=2**u*3**v
                assert u<=a and v<=b and h%d==0
                assert h//d in service(q);quotient_checks+=1

    support_assignment_cases=[]
    for n in (128,256,512,1024,2048):
        P=smooth(n);allowed=P|{c*d for c in (5,11) for d in P if c*d<n}
        S,word=saturate(n,allowed);assert 1 in S
        assigned={}
        for h in P:
            if 18*h>=n:continue
            a,b,_=factor23(h);M=close(n,[2**(a+1),3**(b+1)])
            r=next(r for r in word if r not in M)
            assert 3*r<n and 2*r in M and 3*r in M
            u,v,q=factor23(r);d=2**u*3**v
            assert q in (1,5,11) and h%d==0 and h//d in service_sets[q]
            assigned.setdefault(r,[]).append(h)
        for r,targets in assigned.items():
            _,_,q=factor23(r);assert len(targets)<=len(service_sets[q])
        target_count=sum(map(len,assigned.values()));bill=sum(n-r for r in word)
        assert 9*bill>=2*n*target_count
        support_assignment_cases.append(dict(n=n,targets=target_count,charged_gaps=len(assigned),scans=bill))

    large_service_cases=[];incidence_count=0
    for L in (72,144,288,576,1152,2304):
        incidence={};targets=[];a=3
        while 9*2**a<=L:
            b=2
            while 2**a*3**b<L:b+=1
            h=2**a*3**b;A=2**(a+1);B=3**(b+1);targets.append(h)
            assert L<=h<3*L and A>=16 and B>=27
            xs=[x for x in range(3*A//4,A) if x%2]
            ys=[y for y in range((B+3)//4,B//2+1) if y%3]
            assert len(xs)*8==A and len(ys)*12>=B
            local=set()
            for x in xs:
                for y in ys:
                    q=B*x-A*y
                    assert q%2 and q%3 and 3*L<=2*q<27*L
                    assert B*((q*pow(B,-1,A))%A)>q
                    assert all(B*((j*q*pow(B,-1,A))%A)<=j*q for j in(2,3))
                    assert q not in local;local.add(q)
                    incidence.setdefault(q,set()).add(h);incidence_count+=1
            assert 16*len(local)>=h
            a+=1
        assert 16*sum(map(len,incidence.values()))>=len(targets)*L
        winner=max(incidence,key=lambda q:(len(incidence[q]),-q))
        E=service_arithmetic(winner)
        assert incidence[winner]<=set(E) and 224*len(E)>=len(targets)
        large_service_cases.append(dict(L=L,targets=len(targets),incidences=sum(map(len,incidence.values())),
                                        witness_core=winner,service=E))
    for q,E in service_sets.items():assert service_arithmetic(q)==E

    two_phase_cases=[]
    for q in (5,11,47):
        for n in (4*q+1,8*q+1,16*q+1):
            acquisition=sorted([q*s for s in smooth(n) if q*s<n],reverse=True)
            S=close(n,acquisition);assert S==set(range(0,n,q))
            second=[]
            while 1 not in S:
                g=min(g for g in smooth(n) if g not in S
                      and all(p>=n or p in S for p in(2*g,3*g)))
                second.append(g);S=close(n,sorted(S|{g}))
            word=acquisition+second;matching_word(n,word)
            mandatory=smooth(q)
            assert mandatory<=set(second) and not set(acquisition)&set(second)
            lower=sum(n-g for g in acquisition)+sum(n-g for g in mandatory)
            bill=sum(n-g for g in word);assert bill>=lower
            lower_terms=len([s for s in smooth(n) if 2*q*s<n])+len(smooth(min(q,(n+1)//2)))
            assert 2*bill>=n*lower_terms
            for x in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                run(x,word);histories+=1
            two_phase_cases.append(dict(n=n,q=q,acquisition_passes=len(acquisition),completion_passes=len(second),
                                       actual_scans=bill,forced_scan_lower=lower))

    interleaved_cases=[];interleaved_membership_checks=0
    for q,p,n in ((5,7,128),(11,13,256),(17,19,512),(23,25,512),(47,49,1024)):
        P=smooth(n);allowed={c*s for c in (q,p) for s in P if c*s<n}
        S={0};core_gaps={q:[],p:[]};prefix=[];last_core=p;switches=0
        while q not in S or p not in S:
            ready=[g for g in sorted(allowed) if g not in S
                   and all(j>=n or j in S for j in(2*g,3*g))]
            assert ready
            other=[g for g in ready if (q if g%q==0 else p)!=last_core]
            g=min(other or ready);c=q if g%q==0 else p
            switches+=c!=last_core;last_core=c
            prefix.append(g);core_gaps[c].append(g//c);S=close(n,sorted(S|{g}))
            for c,otherbase in ((q,p),(p,q)):
                M=min(otherbase,(n+c-1)//c);quotient=close(M,core_gaps[c])
                for d in range(c,min(q*p,n),c):
                    assert (d in S)==(d//c in quotient);interleaved_membership_checks+=1
        for c,otherbase in ((q,p),(p,q)):
            M=min(otherbase,(n+c-1)//c)
            restricted=[s for s in core_gaps[c] if s<M]
            matching_word(M,restricted)
            assert smooth(M)<=set(restricted)
        forced={c*s for c in(q,p) for s in P if c*s<min(q*p,n)}
        assert forced<=set(prefix)
        prefix_bill=sum(n-g for g in prefix);forced_bill=sum(n-g for g in forced)
        assert prefix_bill>=forced_bill
        suffix=[]
        while 1 not in S:
            g=min(g for g in P if g not in S and all(j>=n or j in S for j in(2*g,3*g)))
            suffix.append(g);S=close(n,sorted(S|{g}))
        word=prefix+suffix;matching_word(n,word)
        for x in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
            run(x,word);histories+=1
        interleaved_cases.append(dict(q=q,p=p,n=n,prefix=prefix,core_switches=switches,
                                      prefix_scans=prefix_bill,forced_scans=forced_bill,suffix=suffix))

    adjacent_separator_checks=0;adjacent_cases=[]
    for q in (5,11,17,23,47,101):
        p=q+2
        for n in (3*p+1,8*p+1):
            P=smooth(n)
            for h in P:
                a,b,_=factor23(h);S=close(n,[2**(a+1),3**(b+1)]);before=S&P
                while True:
                    ready=[r for r in (q,p) if r not in S and 2*r in S and 3*r in S]
                    if not ready:break
                    S=close(n,sorted(S|{min(ready)}))
                assert S&P==before
                F=[g for g in sorted(P|{q,p}) if g not in S
                   and all(j>=n or j in S for j in(2*g,3*g))]
                assert F==[h];adjacent_separator_checks+=1
            adjacent_cases.append(dict(q=q,p=p,n=n,smooth_targets=len(P)))

    odd_threshold_optima=0
    for n in range(2,129):
        best={1:0}
        for m in range(3,n+2,2):
            best[m]=min(n-r+best[r] for r in range(1,m,2) if 3*r>=m)
            p=0;power=1
            while power<m:p+=1;power*=3
            assert best[m]==p*n-(power-1)//2
            odd_threshold_optima+=1

    shared_chain_cases=[]
    for L in range(1,6):
        n=6*3**(L+1)+1;P=smooth(n)
        omitted={3**j for j in range(L+2)}
        prefix=sorted(P-omitted,reverse=True)
        entry=close(n,prefix);m=3**(L+2)
        assert entry=={i for i in range(n) if i%2==0 or i>=m}
        rough=[5*3**j for j in range(L,-1,-1)]
        word=prefix+rough+[3,1];matching_word(n,word)
        bill=sum(n-g for g in word);pratt_bill=sum(n-g for g in P)
        assert bill-pratt_bill==n-3**(L+1)-2
        optimal_completion=(L+2)*n-(3**(L+2)-1)//2
        assert sum(n-g for g in omitted)==optimal_completion
        assert sum(n-g for g in rough+[3,1])>optimal_completion
        for x in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
            run(x,word);histories+=1
        shared_chain_cases.append(dict(L=L,n=n,prefix_scans=sum(n-g for g in prefix),
                                       rough_chain=rough,scans=bill,pratt_scans=pratt_bill,
                                       conditional_min_scans=optimal_completion))

    held3_state_checks=held3_transition_checks=0
    for n in (4,5,8,12,18,24,32,48,64,96):
        @lru_cache(None)
        def shortest(A,B):
            if (A,B)==(1,2):return 0
            S={i for i in range(n) if i%3==0 or (i%3==1 and i>=A) or (i%3==2 and i>=B)}
            options=[]
            for r in range(1,n):
                if r in S or any(j<n and j not in S for j in (2*r,3*r)):continue
                T=close(n,sorted(S|{r}))
                aa=min([i for i in T if i%3==1]+[n+(1-n)%3])
                bb=min([i for i in T if i%3==2]+[n+(2-n)%3])
                options.append(n-r+shortest(aa,bb))
            assert options
            return min(options)
        for A in range(1,n+3,3):
            if A>n+(1-n)%3:continue
            for B in range(2,n+3,3):
                if B>n+(2-n)%3 or 2*A<B or 2*B<A:continue
                S={i for i in range(n) if i%3==0 or (i%3==1 and i>=A) or (i%3==2 and i>=B)}
                assert all(a+b>=n or a+b in S for a in S for b in S)
                power=1;t=0
                while power<n and power not in S:power*=2;t+=1
                assert shortest(A,B)==t*n-(power-1);held3_state_checks+=1
                for r in range(1,n):
                    if r in S or any(j<n and j not in S for j in(2*r,3*r)):continue
                    T=close(n,sorted(S|{r}))
                    aa=min([i for i in T if i%3==1]+[n+(1-n)%3])
                    bb=min([i for i in T if i%3==2]+[n+(2-n)%3])
                    assert (aa,bb)==((r,B) if r%3==1 else(A,r))
                    held3_transition_checks+=1

    held3_paid_cases=[]
    for n,m in ((32,5),(64,7),(64,11),(128,17),(256,31),(512,47)):
        S={0};prefix=[]
        def acquire(g):
            nonlocal S
            if g>=n or g in S:return
            acquire(2*g);acquire(3*g)
            if g in S:return
            assert all(j>=n or j in S for j in(2*g,3*g))
            prefix.append(g);S=close(n,sorted(S|{g}))
        acquire(3);acquire(m)
        assert S==close(n,[3,m])
        power=1;t=0
        while power<n and power not in S:power*=2;t+=1
        suffix=[2**j for j in range(t-1,-1,-1)]
        assert sum(n-g for g in suffix)==t*n-(power-1)
        word=prefix+suffix;matching_word(n,word)
        for x in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
            run(x,word);histories+=1
        held3_paid_cases.append(dict(n=n,m=m,prefix=prefix,suffix=suffix,
                                     prefix_scans=sum(n-g for g in prefix),optimal_suffix_scans=t*n-(power-1)))

    held4_state_checks=held4_transition_checks=0
    def ceil3(x):
        p=0;v=1
        while v<x:p+=1;v*=3
        return p,v
    for n in (4,5,8,12,16,24,32,48):
        @lru_cache(None)
        def shortest4(mask):
            if mask&2:return 0
            choices=[]
            for g in range(1,n):
                if mask>>g&1 or any(j<n and not(mask>>j&1) for j in (2*g,3*g)):continue
                out=mask
                for j in range(g,n):
                    if out>>(j-g)&1:out|=1<<j
                choices.append(n-g+shortest4(out))
            assert choices
            return min(choices)
        tails=[n+(-n)%4,n+(1-n)%4,n+(2-n)%4,n+(3-n)%4]
        for A in range(1,tails[1]+1,4):
            for B in range(2,tails[2]+1,4):
                for C in range(3,tails[3]+1,4):
                    vals=[0,A,B,C]
                    if any(vals[i]+vals[j]<vals[(i+j)%4] for i in range(4) for j in range(4)):continue
                    S={i for i in range(n) if i>=vals[i%4]}
                    mask=sum(1<<i for i in S);b=B//2;O=min(A,C)
                    pb,vb=ceil3(b);po,vo=ceil3(O)
                    assert shortest4(mask)==(pb+po)*n-(vb-1)-(vo-1)//2
                    held4_state_checks+=1
                    for g in range(1,n):
                        if g in S or any(j<n and j not in S for j in (2*g,3*g)):continue
                        T=close(n,sorted(S|{g}))
                        aa=min([i for i in T if i%4==1]+[tails[1]])
                        bb=min([i for i in T if i%4==2]+[tails[2]])
                        cc=min([i for i in T if i%4==3]+[tails[3]])
                        bnew=bb//2;Onew=min(aa,cc)
                        if g%2==0:assert bnew==g//2 and 3*bnew>=b and Onew==O
                        else:
                            assert bnew==b
                            if Onew<O:assert Onew==g and 3*Onew>=O
                        held4_transition_checks+=1

    held4_paid_cases=[]
    for n,m in ((32,5),(64,7),(64,11),(128,17),(256,31),(256,47)):
        S={0};prefix=[]
        def acquire4(g):
            nonlocal S
            if g>=n or g in S:return
            acquire4(2*g);acquire4(3*g)
            if g in S:return
            assert all(j>=n or j in S for j in(2*g,3*g))
            prefix.append(g);S=close(n,sorted(S|{g}))
        acquire4(4);acquire4(m);assert S==close(n,[4,m])
        B=min([i for i in S if i%4==2]+[n+(2-n)%4])
        O=min([i for i in S if i%2]+[n+(1-n)%2])
        pb,vb=ceil3(B//2);po,vo=ceil3(O)
        suffix=[2*3**j for j in range(pb-1,-1,-1)]+[3**j for j in range(po-1,-1,-1)]
        price=(pb+po)*n-(vb-1)-(vo-1)//2
        assert sum(n-g for g in suffix)==price
        matching_word(n,prefix+suffix)
        for x in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
            run(x,prefix+suffix);histories+=1
        held4_paid_cases.append(dict(n=n,m=m,prefix=prefix,suffix=suffix,
                                     prefix_scans=sum(n-g for g in prefix),optimal_suffix_scans=price))

    out=dict(status='PASS',arithmetic_bundles=arithmetic,bundle_members=bundle_members,
             actual_histories=histories,deletion_cases=deleted_cases,
             chronological_bundles=chronological_bundles,
             minimality_checks=minimality_checks,first_two_rough_bridge=first,
             all_n_construction_cases=constructive,
             separator_table=separator_table,separator_checks=separator_checks,
             bounded_library_checks=bounded_library_checks,
             exponent_corner_checks=exponent_corner_checks,
             service_sets=service_sets,geometry_checks=geometry_checks,
             canonical_checks=canonical_checks,quotient_checks=quotient_checks,
             support_assignment_cases=support_assignment_cases,
             large_service_cases=large_service_cases,incidence_count=incidence_count,
             two_phase_cases=two_phase_cases,
             interleaved_cases=interleaved_cases,interleaved_membership_checks=interleaved_membership_checks,
             adjacent_separator_checks=adjacent_separator_checks,adjacent_cases=adjacent_cases,
             odd_threshold_optima=odd_threshold_optima,shared_chain_cases=shared_chain_cases,
             held3_state_checks=held3_state_checks,held3_transition_checks=held3_transition_checks,
             held3_paid_cases=held3_paid_cases,
             held4_state_checks=held4_state_checks,held4_transition_checks=held4_transition_checks,
             held4_paid_cases=held4_paid_cases,
             scope='Finite audit of sections RB1--7, RB9--10 and RB12--16; RB8/RB11 have separate root audits. Universally matching class only, no unrestricted optimum or pointwise move domination.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k not in
                     ('deletion_cases','all_n_construction_cases','separator_table','service_sets','scope','large_service_cases','two_phase_cases','interleaved_cases','adjacent_cases','shared_chain_cases','held3_paid_cases','held4_paid_cases')}))


if __name__=='__main__':main()
