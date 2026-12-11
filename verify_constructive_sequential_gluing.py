"""Physical scan audit of SC7's sequential companion-gluing obstruction."""
from pathlib import Path
import json
import random
from functools import lru_cache
from fractions import Fraction
from math import factorial


def bank_budget_obstruction_audit():
    """A genuinely acquired q-order can have a bank much larger than word cost."""
    rows=[];ordinary=0
    for m in range(1,8):
        q=1<<m;n=q*q
        def smooth(limit):
            values=[];a=1
            while a<limit:
                b=a
                while b<limit:values.append(b);b*=3
                a*=2
            return sorted(set(values),reverse=True)
        prefix=[q*k for k in smooth(q)]
        # Process all original Pratt gaps, deleting only genuinely held ones.
        S=1;word=[]
        for a in prefix+smooth(n):
            if held(S,a,n):continue
            assert held(S,2*a,n) and held(S,3*a,n)
            S=close(S,a,n);word.append(a)
        entry=1
        for a in prefix:entry=close(entry,a,n)
        assert all(held(entry,x,n)==(x%q==0) for x in range(n))
        assert len(word)==len(set(word)) and set(word)<=set(smooth(n))
        assert S==(1<<n)-1
        apery_product=Fraction(1)
        for r in range(1,q):
            apery_product*=Fraction(n+r,r)
        hole_product=Fraction(1)
        for x in range(1,n):
            if x%q:hole_product*=Fraction(x+q,x)
        assert hole_product==apery_product
        assert apery_product>=q**(q-1)
        assert apery_product==Fraction(factorial(n+q-1),factorial(n)*factorial(q-1))
        bill=sum(n-a for a in word)
        assert bill<=n*(2*m+1)**2
        costs=[]
        if m<=4:
            for x in (list(range(n-1,-1,-1)),list(range(1,n,2))+list(range(0,n,2))):
                costs.append(literal(n,word,x));ordinary+=1
        rows.append(dict(m=m,q=q,n=n,prefix=prefix,word=word,actual_scans=bill,
                         log2_normalized_bank_lower=(q-1)*m,
                         bank_to_scan_ratio_lower=str(Fraction((q-1)*m,(2*m+1)**2)),
                         ordinary_costs=costs))
    return dict(status='PASS',cases=len(rows),ordinary_histories=ordinary,rows=rows,
                scope='Real exact-q acquisition followed by matching sorting; disproves constant payment of N*Gamma from whole comparisons, not the compiler upper bound.')


def first_arrival_audit():
    """All small closed entries and arbitrary matching gaps, not just h-multiples."""
    states_checked=targets_checked=transitions_checked=mixed_transitions=0
    for n in range(3,14):
        cap=(1<<n)-1
        states=[]
        for bits in range(1<<(n-1)):
            S=1|(bits<<1)
            members=[g for g in range(1,n) if S>>g&1]
            if all((S|(S<<g))&cap==S for g in members):states.append(S)
        states_checked+=len(states)
        for h in range(1,n):
            @lru_cache(None)
            def optimal(S):
                if held(S,h,n):return 0,()
                candidates=[]
                for a in range(1,n):
                    if not held(S,a,n) and held(S,2*a,n) and held(S,3*a,n):
                        tail,path=optimal(close(S,a,n))
                        candidates.append((n-a+tail,(a,)+path))
                return min(candidates)
            for S in states:
                if not held(S,3*h,n):continue
                targets_checked+=1
                D=0
                while not held(S,(1<<D)*h,n):D+=1
                bound=D*n-((1<<D)-1)*h
                price,path=optimal(S)
                assert price==bound,(n,S,h,D,price,bound)
                chain=[(1<<d)*h for d in reversed(range(D))]
                T=S
                for a in chain:
                    assert held(T,2*a,n) and held(T,3*a,n)
                    T=close(T,a,n)
                assert held(T,h,n) and sum(n-a for a in chain)==bound
                first=[None]*D;T=S
                for step,a in enumerate(path):
                    U=close(T,a,n)
                    for d in range(D):
                        x=(1<<d)*h
                        if first[d] is None and held(U,x,n):
                            assert not held(T,x,n) and a<=x
                            first[d]=(step,a)
                    T=U
                assert all(first[d+1][0]<first[d][0] for d in range(D-1))
                for a in range(1,n):
                    if held(S,a,n) or not(held(S,2*a,n) and held(S,3*a,n)):continue
                    U=close(S,a,n);transitions_checked+=1
                    mixed_transitions+=int(a%h!=0)
                    assert all(held(S,2*x,n) for x in range(n) if held(U,x,n))
    return dict(status='PASS',closed_states=states_checked,target_entries=targets_checked,
                arbitrary_transitions=transitions_checked,cross_runner_transitions=mixed_transitions,
                scope='Exact conditional scans with held3h; all matching helpers allowed. No general nonmatching optimum.')


def close(S,g,n):
    shift=g;mask=(1<<n)-1
    while shift<n:S=(S|S<<shift)&mask;shift*=2
    return S


def held(S,g,n):return g>=n or bool(S>>g&1)


def minimum(S,d,n):
    return next(x for x in range(d,n+3*d,d) if x%(3*d) and held(S,x,n))


def literal(n,word,source):
    a=list(source);W=C=B=R=0
    for g in word:
        assert all(a[i]<a[i+g*p] for p in(2,3) for i in range(n-g*p))
        for i in range(g,n):
            v=a[i];j=i;success=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<v:break
                a[j]=a[j-g];j-=g;W+=1;success+=1
            a[j]=v;R+=int(success>0 and j<g)
    assert C==B+W-R and 2*C<=3*B and W+C+B<=3*B
    return dict(W=W,C=C,B=B,R=R)


def build(k,policy):
    n=3*4**k+1;S=1;word=[];records=[];rng=random.Random(614+k)
    # Start with exact scaled C_2, acquired through genuine parent recursion.
    base=3**(k-2)*7
    def acquire(g):
        nonlocal S
        if held(S,g,n):return
        acquire(2*g);acquire(3*g)
        if held(S,g,n):return
        assert held(S,2*g,n) and held(S,3*g,n)
        word.append(g);S=close(S,g,n)
    acquire(base)
    for j in range(3,k+1):
        d=3**(k-j);r=4**j-3**j;target=d*r;begin=len(word)
        assert all(not(S>>x&1) for x in range(d,n,d) if x%(3*d))
        initial=minimum(S,d,n);assert n<=initial<n+3*d
        # Helpers use only smooth multiples of this stage's target. Policies
        # interleave ready requests differently while retaining exact closure.
        candidates=set();a=target
        while a<n:
            b=a
            while b<n:candidates.add(b);b*=3
            a*=2
        updates=[];M=initial
        while not held(S,target,n):
            ready=sorted(g for g in candidates if not held(S,g,n)
                         and held(S,2*g,n) and held(S,3*g,n))
            assert ready
            g=ready[0] if policy=='smallest' else ready[-1] if policy=='largest' else rng.choice(ready)
            word.append(g);S=close(S,g,n);new=minimum(S,d,n)
            if new<M:
                assert new==g and M<=2*g
                updates.append(dict(old=M,new=new,gap=g))
            M=new
        J=0
        while 2*target*(1<<(J+1))<=n:J+=1
        assert len(updates)>=J
        last=updates[-J:] if J else []
        assert all(2*u['gap']<=n for u in last)
        bill=sum(n-g for g in word[begin:]);assert 2*bill>=n*J
        expected=1
        for ell in range(2,j+1):expected=close(expected,d*(4**ell*3**(j-ell)-3**j),n)
        assert S==expected
        records.append(dict(j=j,d=d,target=target,initial_minimum=initial,record_updates=updates,
                            mandatory_small_records=J,passes=len(word)-begin,scans=bill))
    return n,word,records


def main():
    rows=[];histories=0;updates=0;rng=random.Random(615)
    for k in range(3,8):
        for policy in ('smallest','largest','random'):
            n,word,stages=build(k,policy);updates+=sum(len(s['record_updates']) for s in stages)
            row=dict(k=k,n=n,policy=policy,word=word,stages=stages,scans=sum(n-g for g in word))
            if k<=5:
                row['actual_costs']=[]
                for source in (list(range(n-1,-1,-1)),rng.sample(range(n),n)):
                    row['actual_costs'].append(literal(n,word,source));histories+=1
            rows.append(row)
    symbolic=[]
    for k in (32,64,128,256):
        n=3*4**k+1;counts=[]
        for j in range(9,k//2+1):
            target=3**(k-j)*(4**j-3**j);J=0
            while 2*target*(1<<(J+1))<=n:J+=1
            assert n*2>3*2*target # positive logarithmic range
            counts.append(J)
        symbolic.append(dict(k=k,stage_count=len(counts),required_small_records=sum(counts),
                             twice_global_scan_lower=n*sum(counts),scope='integer_arithmetic_only'))
    arrival=first_arrival_audit()
    bank=bank_budget_obstruction_audit()
    out=dict(status='PASS',prefix_cases=len(rows),minimum_updates=updates,
             literal_histories=histories,rows=rows,symbolic=symbolic,
             first_arrival=arrival,
             bank_budget_obstruction=bank,
             scope='SC7 sequential acquisition lower and SC8 exact held3h conditional scan optimum; no arbitrary joint companion acquisition lower.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','symbolic')}))


if __name__=='__main__':main()
