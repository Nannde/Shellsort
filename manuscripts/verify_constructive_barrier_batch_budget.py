"""Exact barrier-preserving multibatch compression with zero fiber penalty."""
from pathlib import Path
import json
import random
from itertools import combinations


def powers3(m,c=1):
    out=[]
    while c<m:out.append(c);c*=3
    return out


def build(K):
    n=1<<K;old=[];new=[];rows=[]
    for v in range(K-1,-1,-1):
        d=1<<v;m=n//d
        original=sorted({d*s for c in(1,5,7) for s in powers3(m,c)},reverse=True)
        short=sorted((d*s for s in powers3(m)),reverse=True)
        BG=sum(n-g for g in original);BQ=sum(n-g for g in short)
        replace=m>=1024
        if replace:assert BG>2*BQ
        old.extend(original);new.extend(short if replace else original)
        rows.append(dict(d=d,quotient_length=m,original=original,replacement=short,
                         replace=replace,BG=BG,BQ=BQ,margin=BG-2*BQ if replace else 0))
    return dict(K=K,n=n,old_word=old,new_word=new,rows=rows,
                old_scans=sum(n-g for g in old),new_scans=sum(n-g for g in new))


def audit_word(n,word,rows,compressed):
    S={0};position=0
    for row in rows:
        d=row['d'];initial={i for i in range(0,n,2*d)}
        assert initial<=S
        assert all(g%(2*d)==0 for g in word[:position])
        block=row['replacement'] if compressed and row['replace'] else row['original']
        least_odd=next(t for t in range(1,n//d+2,2) if t*d>=n or t*d in S)
        for g in block:
            assert g not in S and g//d%2 and 3*(g//d)>=least_odd
            assert all(p>=n or p in S for p in(2*g,3*g))
            for i in range(g,n):
                if i-g in S:S.add(i)
            least_odd=g//d;position+=1
        assert all(i in S for i in range(0,n,d))
    assert S==set(range(n))


def literal(x,word):
    a=list(x);n=len(a);W=C=B=R=0
    for g in word:
        assert all(a[i]<=a[i+p*g] for p in(2,3) for i in range(n-p*g))
        for i in range(g,n):
            v=a[i];j=i;z=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                a[j]=a[j-g];j-=g;W+=1;z+=1
            a[j]=v;R+=int(z>0 and j<g)
    assert a==sorted(x) and C==B+W-R and 2*C<=3*B
    return dict(W=W,C=C,B=B,R=R)


def main():
    cases=[];histories=0;checked_stages=0;rng=random.Random(620)
    for K in(4,6,8,10,11,12):
        row=build(K);audit_word(row['n'],row['old_word'],row['rows'],False)
        audit_word(row['n'],row['new_word'],row['rows'],True)
        checked_stages+=2*len(row['rows'])
        row['actual']=[]
        for x in(list(range(row['n']-1,-1,-1)),rng.sample(range(row['n']),row['n'])):
            row['actual'].append(dict(old=literal(x,row['old_word']),new=literal(x,row['new_word'])))
            histories+=2
        cases.append(row)
    symbolic=[]
    for K in(16,32,64,128):
        row=build(K)
        pratt={2**v*3**b for v in range(K) for b in range(K) if 2**v*3**b<row['n']}
        assert pratt<=set(row['new_word'])
        extra=set(row['new_word'])-pratt
        assert all(g>=row['n']//512 for g in extra)
        assert len(extra)<=100
        symbolic.append(dict(K=K,old_scans=row['old_scans'],new_scans=row['new_scans'],
                             pratt_scans=sum(row['n']-g for g in pratt),extra_passes=len(extra),
                             replacements=sum(r['replace'] for r in row['rows']),
                             total_certified_decrease=sum(r['margin'] for r in row['rows'])))
    exact_epochs=[]
    for m in(2,4,8,16):
        G=sorted({s for c in(1,5,7) for s in powers3(m,c)},reverse=True)
        Q=sorted(powers3(m),reverse=True)
        maxG=maxQ=0;attainG=attainQ=None;count=0
        for evens in combinations(range(m),m//2):
            even_set=set(evens);odds=[v for v in range(m) if v not in even_set]
            x=[v for pair in zip(evens,odds) for v in pair]
            gc=literal(x,G)['C'];qc=literal(x,Q)['C'];count+=1
            if gc>maxG:maxG=gc;attainG=x
            if qc>maxQ:maxQ=qc;attainQ=x
        exact_epochs.append(dict(m=m,inputs=count,G=G,Q=Q,max_old_C=maxG,max_new_C=maxQ,
                                 old_attainer=attainG,new_attainer=attainQ,
                                 exact_comparison_saving=maxG-maxQ))
    result=dict(status='PASS',checked_barrier_stages=checked_stages,actual_complete_histories=histories,
                cases=cases,symbolic=symbolic,
                exact_small_epochs=exact_epochs,
                scope='All requests active; zero prefix-fiber penalty at every replaced barrier; minimax comparison only.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in('cases','symbolic')}))
    print(json.dumps(symbolic[:2]))


if __name__=='__main__':main()
