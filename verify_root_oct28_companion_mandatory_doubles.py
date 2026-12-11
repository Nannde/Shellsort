"""Exact target-semigroup representations and real omitted-double-tower words."""
from pathlib import Path
import json
import random
from math import gcd
from scratch_root_companion_membership import contains


def close(S, h, n):
    mask=(1<<n)-1
    while h<n:
        S=(S|S<<h)&mask
        h*=2
    return S


def build(k, j):
    g=3**k;n=3*4**k+1
    hs={l:4**l*3**(k-l)-g for l in range(2,k+1)}
    h=hs[j];a=h+hs[j-1];b=3*h-hs[j-1]
    assert b==4*hs[j-2]+2*g and a+b==4*h
    targets=[2*g,3*g]+[hs[l] for l in hs if l!=j]+[a,b]
    S=1;word=[]
    def acquire(t):
        nonlocal S
        if t>=n or S>>t&1:return
        acquire(2*t);acquire(3*t)
        if S>>t&1:return
        assert all(d>=n or S>>d&1 for d in (2*t,3*t))
        S=close(S,t,n);word.append(t)
    for t in targets:
        assert 4*h%t!=0
        acquire(t)
    assert 4*h not in word and S>>(4*h)&1
    assert S>>(3*h)&1 and not S>>(2*h)&1 and not S>>h&1
    for t in (2*h,h):
        assert all(d>=n or S>>d&1 for d in (2*t,3*t))
        S=close(S,t,n);word.append(t)
    expected=1
    for t in [2*g,3*g]+list(hs.values()):expected=close(expected,t,n)
    assert S==expected and 4*h not in word
    return n,g,hs,word


def literal(original, word):
    a=list(original);n=len(a);W=C=B=0
    for h in word:
        used=set();w=c=0
        assert all(a[i]<=a[i+d] for d in (2*h,3*h) for i in range(n-d))
        for i in range(h,n):
            j=i
            while j>=h:
                c+=1
                if a[j-h]<=a[j]:break
                assert j-h not in used and j not in used
                used.update((j-h,j))
                a[j-h],a[j]=a[j],a[j-h];j-=h;w+=1
        B+=n-h;W+=w;C+=c
    assert 2*C<=3*B and W+C+B<=3*B
    return W,C,B


def main():
    counts=dict(exact_missing_representations=0,omitted_tower_words=0,
                actual_histories=0,actual_passes=0)
    rows=[];rng=random.Random(281032)
    for k in range(2,10):
        n=3*4**k+1;g=3**k
        hs=[4**j*3**(k-j)-g for j in range(2,k+1)]
        for h in hs:
            # ALL other primitive generators, not merely a chosen prefix.
            others=1
            for t in [2*g,3*g]+[x for x in hs if x!=h]:
                others=close(others,t,2*h+1)
            assert not others>>h&1 and not others>>(2*h)&1
            counts['exact_missing_representations']+=2
        mandatory=sum((n-h)+(n-2*h) for h in hs)
        assert mandatory>n*(k-1)
        for j in range(4,k):
            n,g,hd,word=build(k,j)
            row=dict(k=k,j=j,n=n,omitted_gap=4*hd[j],passes=len(word),
                     scans=sum(n-h for h in word),universal_prefix_scan_lower=mandatory)
            counts['omitted_tower_words']+=1
            if k<=6:
                row['actual_W_C_B']=[]
                for x in [list(range(n-1,-1,-1)),rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)]]:
                    row['actual_W_C_B'].append(literal(x,word))
                    counts['actual_histories']+=1;counts['actual_passes']+=len(word)
            rows.append(row)
    cut_checks=ray_checks=sharp_checks=0;dependency_cuts=[]
    for k in range(3,9):
        g=3**k;hs={l:4**l*3**(k-l)-g for l in range(2,k+1)}
        for j in range(2,k):
            cutoff=3*hs[j+1];unit=3**(k-j)
            for with_seeds in (False,True):
                generators=list(hs.values())+([2*g,3*g] if with_seeds else [])
                whole=1;lower=1
                for h in generators:whole=close(whole,h,cutoff+1)
                for h in list(hs[l] for l in range(2,j+1))+([2*g,3*g] if with_seeds else []):
                    lower=close(lower,h,cutoff+1)
                higher=[hs[l] for l in range(j+1,k+1)]
                for y in range(unit,cutoff,unit):
                    any_high=any(y>=h and whole>>(y-h)&1 for h in higher)
                    assert not any_high
                    assert bool(whole>>y&1)==bool(lower>>y&1)
                    cut_checks+=1
                for t in (1,2,3,4):
                    y=t*hs[j];assert y<cutoff and y%unit==0
                    assert not any(y>=h and whole>>(y-h)&1 for h in higher)
                    ray_checks+=1
                assert cutoff%unit==0 and whole>>(cutoff-hs[j+1])&1
                sharp_checks+=1
            dependency_cuts.append(dict(k=k,j=j,cutoff=cutoff,divisor=unit,
                                        covered_multiples=(cutoff-1)//unit))
    eighth_checks=one_helper_checks=0;power_boundary=[]
    for k in range(3,11):
        g=3**k;hs={j:4**j*3**(k-j)-g for j in range(2,k+1)}
        for j,h in hs.items():
            n=8*h+1;others=1
            for l,x in hs.items():
                if l!=j:others=close(others,x,n)
            assert not others>>(8*h)&1;eighth_checks+=1
            # Any one-pass way to add4h must use a<=4h. Enumerate small
            # candidates directly; larger cases use the exact implication.
            if k<=6:
                for a in range(1,4*h+1):
                    if others>>a&1:continue
                    if not all(p>=n or others>>p&1 for p in(2*a,3*a)):continue
                    T=close(others,a,n)
                    assert not T>>(4*h)&1;one_helper_checks+=1
            if j==4 and k>=5:
                assert 16*h==25*hs[2]+4*hs[3]+3*hs[5]
                power_boundary.append(dict(k=k,h4=h,represented_multiple=16))
    small_solutions=[(a,b,c) for a in range(7) for b in range(5) for c in range(4)
                     if 36*a+48*b+64*c==216]
    assert small_solutions==[(2,3,0),(6,0,0)]
    stable_ray_cases=[];stable_ray_memberships=0
    for k,j in ((10,9),(11,9),(11,10)):
        g=3**k;hs={l:4**l*3**(k-l)-g for l in range(2,k+1)};h=hs[j]
        assert 7*h==3*hs[j+1]+4*hs[j-1]
        assert 11*h==6*hs[j+1]+hs[j-1]+4*hs[j-2]
        limit=18*h+1;D=1
        for l,x in hs.items():
            if l!=j:D=close(D,x,limit)
        ray=1
        for a in(3,7,11):ray=close(ray,a,19)
        for t in range(19):
            assert bool(D>>(t*h)&1)==bool(ray>>t&1);stable_ray_memberships+=1
        n=9*h+1;S=1;prefix=[]
        def acquire(t):
            nonlocal S
            if t>=n or S>>t&1:return
            acquire(2*t);acquire(3*t)
            if S>>t&1:return
            assert all(p>=n or S>>p&1 for p in(2*t,3*t))
            prefix.append(t);S=close(S,t,n)
        for l,x in hs.items():
            if l!=j:acquire(x)
        assert S==D&((1<<n)-1)
        suffix=[8*h,4*h,2*h,h]
        for a in suffix:
            assert not S>>a&1 and all(p>=n or S>>p&1 for p in(2*a,3*a))
            S=close(S,a,n)
        expected=1
        for x in hs.values():expected=close(expected,x,n)
        assert S==expected and sum(n-a for a in suffix)==4*n-15*h
        stable_ray_cases.append(dict(k=k,j=j,n=n,paid_prefix=prefix,suffix=suffix,
                                      prefix_scans=sum(n-a for a in prefix),suffix_scans=4*n-15*h,
                                      scope='arithmetic_schedule_and_closure_only'))
    block_threshold_cases=[];block_missing_checks=0
    for j,w,k in ((9,1,10),(9,2,11),(10,1,11)):
        g=3**k;hs={l:4**l*3**(k-l)-g for l in range(2,k+1)};h=hs[j]
        lowpower=2**(2*w+1);n=lowpower*h+1
        E=1
        for l,x in hs.items():
            if l<j or l>=j+w:E=close(E,x,n)
        for d in range(2*w+2):
            assert not E>>(2**d*h)&1;block_missing_checks+=1
        assert E>>(3*h)&1
        assert (4**(w+1)-3**(w+1))*h==3**w*hs[j+w]+4*(4**w-3**w)*hs[j-1]
        S=1;prefix=[]
        def get(t):
            nonlocal S
            if t>=n or S>>t&1:return
            get(2*t);get(3*t)
            if S>>t&1:return
            assert all(p>=n or S>>p&1 for p in(2*t,3*t))
            prefix.append(t);S=close(S,t,n)
        for l,x in hs.items():
            if l<j or l>=j+w:get(x)
        assert S==E
        suffix=[2**d*h for d in range(2*w+1,-1,-1)]
        for a in suffix:
            assert not S>>a&1 and all(p>=n or S>>p&1 for p in(2*a,3*a))
            S=close(S,a,n)
        assert S>>h&1
        bill=sum(n-a for a in suffix)
        assert bill==(2*w+2)*n-(4**(w+1)-1)*h
        block_threshold_cases.append(dict(j=j,w=w,k=k,n=n,entry_prefix=prefix,
                                          prefix_scans=sum(n-a for a in prefix),suffix=suffix,
                                          suffix_scans=bill,scope='arithmetic_schedule_only'))
    symbolic_blocks=[]
    for j,w,k in ((9,3,12),(12,8,24),(32,16,64),(64,32,128)):
        g=3**k;h=4**j*3**(k-j)-g
        prev=4**(j-1)*3**(k-j+1)-g;upper=4**(j+w)*3**(k-j-w)-g
        assert (4**(w+1)-3**(w+1))*h==3**w*upper+4*(4**w-3**w)*prev
        assert 3**w*upper>4**w*h
        symbolic_blocks.append(dict(j=j,w=w,k=k,first_dyadic_exponent=2*w+2,
                                     scope='integer_identity_only'))
    overlap_cases=[];overlap_targets=0;overlap_actual_histories=0
    for k in(5,6,10,11):
        g=3**k;n=3*4**k+1;hs={j:4**j*3**(k-j)-g for j in range(2,k+1)};r=hs[2]
        targets=[4*hs[j] for j in range(9,k)] if k>=10 else[8*hs[3]]
        companions=[y-r for y in targets]
        assert all(contains(k,a) for a in companions)
        expected=1
        for a in [2*r,3*r]+companions:expected=close(expected,a,n)
        assert not expected>>r&1 and all(not expected>>y&1 for y in targets)
        S=1;prefix=[]
        def acq(a):
            nonlocal S
            if a>=n or S>>a&1:return
            acq(2*a);acq(3*a)
            if S>>a&1:return
            assert all(p>=n or S>>p&1 for p in(2*a,3*a))
            prefix.append(a);S=close(S,a,n)
        for a in[2*r,3*r]+companions:acq(a)
        assert S==expected
        prefix_end=len(prefix);prefix.append(r);S=close(S,r,n)
        assert all(S>>y&1 for y in targets);overlap_targets+=len(targets)
        for a in hs.values():acq(a)
        exact=1
        for a in hs.values():exact=close(exact,a,n)
        assert S==exact
        row=dict(k=k,n=n,intervention=r,new_targets=targets,entry_prefix=prefix[:prefix_end],
                 exact_C_word=prefix,entry_prefix_scans=sum(n-a for a in prefix[:prefix_end]),
                 intervention_scans=n-r,exact_C_scans=sum(n-a for a in prefix),
                 scope='arithmetic_only' if k>=10 else 'ordinary_history_calibration')
        if k<=6:
            row['actual_W_C_B']=[]
            for x in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                row['actual_W_C_B'].append(literal(x,prefix));overlap_actual_histories+=1
        overlap_cases.append(row)
    symbolic_overlap=[]
    for k in(16,32,64,128):
        g=3**k;r=7*3**(k-2);n=3*4**k+1
        for j in range(9,k):
            h=4**j*3**(k-j)-g;a=4*h-r
            assert contains(k,a) and 2*a>4*h and 4*h<n
            next_a=4*(4**(j+1)*3**(k-j-1)-g)-r
            assert 3*next_a>4*h
        symbolic_overlap.append(dict(k=k,simultaneous_targets=k-9,scope='integer_arithmetic_only'))
    anchor_ray_cases=[];anchor_ray_checks=0
    for J in range(3,9):
        A=3*(4**J-3**J);B=4**(J+1)-3**(J+1);H=7*3**(J-1)
        assert gcd(A,B)==1
        G=gcd(A,H);P=A//G;assert G in(3,21)
        inv=pow(B,-1,A);maxhole=-1
        for r in range(P):
            y=(r*H*inv)%A;z=max(0,-((H*r-B*y)//(H*P)))
            if z:maxhole=max(maxhole,r+P*(z-1))
            assert B*y<=(r+P*z)*H
            if z:assert B*y>(r+P*(z-1))*H
            anchor_ray_checks+=1
        c=maxhole+1
        assert c*H>=B*(A-G)-(P+1)*H
        assert c<=-(-((A-1)*(B-1))//H)
        if J<=4:
            upper=-(-((A-1)*(B-1))//H)
            literal_holes=[t for t in range(upper) if B*((t*H*inv)%A)>t*H]
            assert c==max(literal_holes)+1
            coins=1;limit=100*H+1
            coins=close(coins,A,limit);coins=close(coins,B,limit)
            for t in range(101):
                assert bool(coins>>(t*H)&1)==(B*((t*H*inv)%A)<=t*H)
                anchor_ray_checks+=1
        firstpowers=[]
        for base in(2,3):
            value=1;exponent=0
            while B*((value*H*inv)%A)>value*H:value*=base;exponent+=1
            firstpowers.append(exponent)
        anchor_ray_cases.append(dict(J=J,A=A,B=B,H=H,period=P,exact_conductor=c,
                                     first_held_power2=firstpowers[0],first_held_power3=firstpowers[1]))

    paid_anchor_cases=[];paid_anchor_histories=0
    for k,J in((5,4),(6,3),(7,4),(8,7),(9,8)):
        n=3*4**k+1;g=3**k;hs={j:4**j*3**(k-j)-g for j in range(2,k+1)}
        S=1;word=[];phases=[]
        def aq(h):
            nonlocal S
            if h>=n or S>>h&1:return
            aq(2*h);aq(3*h)
            if S>>h&1:return
            assert all(p>=n or S>>p&1 for p in(2*h,3*h))
            word.append(h);S=close(S,h,n)
        begin=0
        for j in(J+1,J):aq(hs[j])
        phases.append(dict(name='upper_anchors',begin=begin,end=len(word),scans=sum(n-h for h in word[begin:])))
        begin=len(word)
        for j in range(2,min(8,k)+1):aq(hs[j])
        phases.append(dict(name='low_base',begin=begin,end=len(word),scans=sum(n-h for h in word[begin:])))
        begin=len(word)
        for j in range(9,k+1):aq(hs[j])
        phases.append(dict(name='remaining_companions',begin=begin,end=len(word),scans=sum(n-h for h in word[begin:])))
        exact=1
        for h in hs.values():exact=close(exact,h,n)
        assert S==exact;prefix_end=len(word)
        for h in(12*g,6*g,4*g,3*g,2*g,g):
            if h>=n or S>>h&1:continue
            assert all(p>=n or S>>p&1 for p in(2*h,3*h))
            word.append(h);S=close(S,h,n)
        aq(1);assert S==(1<<n)-1
        row=dict(k=k,J=J,n=n,phases=phases,exact_C_prefix=word[:prefix_end],complete_word=word,
                 prefix_scans=sum(n-h for h in word[:prefix_end]),whole_scans=sum(n-h for h in word),
                 scope='ordinary_history' if k<=6 else 'arithmetic_schedule_only')
        if k<=6:
            row['actual_W_C_B']=[]
            for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                row['actual_W_C_B'].append(literal(x,word));paid_anchor_histories+=1
        paid_anchor_cases.append(row)
    result=dict(status='PASS',counts=counts,rows=rows,
                dependency_cut_membership_checks=cut_checks,dependency_ray_checks=ray_checks,
                sharp_boundary_checks=sharp_checks,dependency_cuts=dependency_cuts,
                missing_eighth_checks=eighth_checks,one_helper_checks=one_helper_checks,
                coefficient_solutions=small_solutions,sixteenth_boundary=power_boundary,
                stable_ray_memberships=stable_ray_memberships,stable_ray_cases=stable_ray_cases,
                block_missing_checks=block_missing_checks,block_threshold_cases=block_threshold_cases,
                symbolic_blocks=symbolic_blocks,
                overlap_cases=overlap_cases,overlap_targets=overlap_targets,
                overlap_actual_histories=overlap_actual_histories,symbolic_overlap=symbolic_overlap,
                anchor_ray_checks=anchor_ray_checks,anchor_ray_cases=anchor_ray_cases,
                paid_anchor_cases=paid_anchor_cases,paid_anchor_histories=paid_anchor_histories,
                scope='Exact target closure, MD7--13 dependency/ray thresholds and paid anchor words; no unrestricted acquisition lower or mandatory doubling tower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,dependency_cut_membership_checks=cut_checks,
                         dependency_ray_checks=ray_checks,sharp_boundary_checks=sharp_checks,
                         missing_eighth_checks=eighth_checks,one_helper_checks=one_helper_checks,
                         stable_ray_memberships=stable_ray_memberships,stable_ray_cases=len(stable_ray_cases),
                         block_missing_checks=block_missing_checks,block_threshold_cases=len(block_threshold_cases),
                         overlap_targets=overlap_targets,overlap_actual_histories=overlap_actual_histories,
                         anchor_ray_checks=anchor_ray_checks,paid_anchor_histories=paid_anchor_histories)))


if __name__=='__main__':main()
