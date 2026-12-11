"""Exact held8 matching scan audit; independent closure graph and price oracle."""
from functools import lru_cache
from pathlib import Path
import json


def add(n,S,g):
    T=set(S)
    for i in range(g,n):
        if i-g in T:T.add(i)
    return frozenset(T)


def thresholds(n,S):
    out=[]
    for d in (1,2,4):
        tail=(n+d-1)//d
        if tail%2==0:tail+=1
        out.append(min([i//d for i in S if i and i%d==0 and i//d%2]+[tail]))
    return out


def column(n,d,m):
    p=0;power=1
    while power<m:p+=1;power*=3
    return p*n-d*(power-1)//2,[d*3**j for j in range(p-1,-1,-1)]


def potential(n,S):
    return sum(column(n,d,m)[0] for d,m in zip((1,2,4),thresholds(n,S)))


def execute(a,word):
    a=list(a);n=len(a);W=C=B=R=0
    for g in word:
        for i in range(g,n):
            v=a[i];j=i;shift=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<v:break
                a[j]=a[j-g];j-=g;shift+=1;W+=1
            a[j]=v;R+=int(shift>0 and j<g)
    assert C==B+W-R
    return a,dict(W=W,C=C,B=B,R=R)


def audit(n):
    initial=add(n,{0},8);seen={initial};todo=[initial];edges=0;multi=0
    @lru_cache(None)
    def optimum(S):
        if 1 in S:return 0
        return min(n-g+optimum(add(n,S,g)) for g in range(1,n)
                   if g not in S and all(p>=n or p in S for p in(2*g,3*g)))
    while todo:
        S=todo.pop();old=thresholds(n,S);assert old[2]<=old[1]<=old[0]
        phi=potential(n,S)
        assert optimum(S)==phi
        T=S;word=[]
        for d,m in reversed(list(zip((1,2,4),old))):
            _,part=column(n,d,m)
            for g in part:
                assert g<n and g not in T and all(p>=n or p in T for p in(2*g,3*g))
                T=add(n,T,g);word.append(g)
        assert 1 in T and sum(n-g for g in word)==phi
        for g in range(1,n):
            if g in S or any(p<n and p not in S for p in (2*g,3*g)):continue
            T=add(n,S,g);new=thresholds(n,T);edges+=1
            assert phi-potential(n,T)<=n-g
            drops=sum(column(n,d,a)[0]>column(n,d,b)[0]
                      for d,a,b in zip((1,2,4),old,new))
            assert drops<=1
            multi+=sum(b<a for a,b in zip(old,new))>1
            if T not in seen:seen.add(T);todo.append(T)
    return dict(n=n,states=len(seen),transitions=edges,multiple_raw_threshold_updates=multi)


def counter():
    n=16;S=add(n,{0},8)
    for g in (10,14,7):
        assert all(p>=n or p in S for p in (2*g,3*g));S=add(n,S,g)
    T=add(n,S,5)
    assert all(p in S for p in (10,15))
    assert thresholds(n,S)==[7,5,5] and thresholds(n,T)==[5,5,3]
    # Legal real acquisition of8 includes its matching parents.
    prefix=[8,10,14,7]
    suffix=[12,4,6,2,3,1]
    original=[i%8*2+i//8 for i in range(n)]
    entry,paid=execute(original,prefix)
    result,tail=execute(entry,suffix)
    assert result==list(range(n)) and tail['B']==potential(n,S)
    return dict(n=n,before=sorted(S),after=sorted(T),
                normalized_thresholds_before=thresholds(n,S),
                normalized_thresholds_after=thresholds(n,T),
                prefix=prefix,prefix_cost=paid,attaining_suffix=suffix,suffix_cost=tail)


def held16_boundary():
    n=32;S=frozenset({0});prefix=[16,17,21,28,14]
    for g in prefix:
        assert all(p>=n or p in S for p in (2*g,3*g));S=add(n,S,g)
    assert all(p in S for p in (14,21))
    T=add(n,S,7)
    def price(S):
        total=0
        for d in (1,2,4,8):
            tail=(n+d-1)//d
            if tail%2==0:tail+=1
            m=min([i//d for i in S if i and i%d==0 and i//d%2]+[tail])
            total+=column(n,d,m)[0]
        return total
    assert price(S)-price(T)==31>n-7
    original=[i%16*2+i//16 for i in range(n)]
    entry,prefix_cost=execute(original,prefix)
    @lru_cache(None)
    def optimum(U):
        if 1 in U:return 0
        return min(n-g+optimum(add(n,U,g)) for g in range(1,n)
                   if g not in U and all(p>=n or p in U for p in (2*g,3*g)))
    assert optimum(S)==213
    families=[]
    for length in (32,64,128,257):
        held=frozenset({0});paid=[]
        def acquire(g):
            nonlocal held
            if g>=length or g in held:return
            acquire(2*g);acquire(3*g)
            assert all(p>=length or p in held for p in (2*g,3*g))
            held=add(length,held,g);paid.append(g)
        for g in prefix:acquire(g)
        expected=frozenset({0})
        for g in prefix:expected=add(length,expected,g)
        assert held==expected
        columns=[24,8,12,4,6,2,9,3,1];mixed=[7,8,12,4,6,2,3,1]
        costs=[]
        for suffix in (columns,mixed):
            U=held
            for g in suffix:
                assert g not in U and all(p>=length or p in U for p in(2*g,3*g))
                U=add(length,U,g)
            assert 1 in U
            output,cost=execute(list(range(length-1,-1,-1)),paid+suffix)
            assert output==list(range(length));costs.append(cost)
        assert costs[0]['B']-costs[1]['B']==length-26
        families.append(dict(n=length,paid_prefix=paid,columns=costs[0],mixed=costs[1]))
    return dict(n=n,prefix=prefix,target=7,before=sorted(S),after=sorted(T),
                price_drop=price(S)-price(T),actual_scans=n-7,
                exact_conditional_scan_optimum=213,paid_families=families)


def deployment_audit():
    def smooth(n):
        out=set();a=1
        while a<n:
            b=a
            while b<n:out.add(b);b*=3
            a*=2
        return out
    def core(g):
        for p in (2,3):
            while g%p==0:g//=p
        return g
    def member(g,A,B):return B*((g*pow(B,-1,A))%A)<=g
    service={}
    for q in (1,7,17):
        cells=[]
        for s in smooth(q+1):
            a=b=0;t=s
            while t%2==0:a+=1;t//=2
            while t%3==0:b+=1;t//=3
            A=2**(a+1);B=3**(b+1)
            if not member(q,A,B) and all(member(j*q,A,B) for j in (2,3)):cells.append(s)
        service[q]=sorted(cells)
    assert service=={1:[1],7:[3,4],17:[8,9]}
    rows=[]
    for n in (32,64,128,256,513):
        S=frozenset({0});word=[];macro_count=0
        def acquire(g):
            nonlocal S
            if g>=n or g in S:return
            acquire(2*g);acquire(3*g)
            assert all(p>=n or p in S for p in (2*g,3*g))
            S=add(n,S,g);word.append(g)
        for d in sorted(smooth(n),reverse=True):
            for seed in (16,17,21,28,14):acquire(d*seed)
            for g0 in (7,8,12,4,6,2,3,1):
                g=d*g0
                if g>=n or g in S:continue
                assert all(p>=n or p in S for p in (2*g,3*g))
                S=add(n,S,g);word.append(g);macro_count+=1
        assert 1 in S and all(core(g) in service for g in word)
        assert word==sorted(smooth(n),reverse=True)
        P={h for h in smooth(n) if 18*h<n};assigned={}
        for h in P:
            a=b=0;t=h
            while t%2==0:a+=1;t//=2
            while t%3==0:b+=1;t//=3
            A=2**(a+1);B=3**(b+1)
            g=next(g for g in word if not member(g,A,B))
            q=core(g);d=g//q
            assert 3*g<n and h%d==0 and h//d in service[q]
            assigned.setdefault(g,[]).append(h)
        assert all(len(v)<=2 for v in assigned.values())
        out,cost=execute(list(range(n-1,-1,-1)),word)
        assert out==list(range(n)) and 3*cost['B']>=n*len(P)
        rows.append(dict(n=n,word=word,macro_requests=macro_count,whole_cost=cost,
                         pratt_scans=sum(n-g for g in smooth(n)),targets=len(P)))
    return dict(service_sets=service,cases=rows)


def main():
    rows=[audit(n) for n in (8,12,16,20,24,28,32)]
    result=dict(status='PASS',rows=rows,counterexample=counter(),held16_boundary=held16_boundary(),
                smooth_scale_deployment=deployment_audit(),
                scope='Exact matching scan optimum conditional on held8; no actual move optimum.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',states=sum(r['states'] for r in rows),
                         transitions=sum(r['transitions'] for r in rows),
                         multiple_updates=sum(r['multiple_raw_threshold_updates'] for r in rows))))


if __name__=='__main__':main()
