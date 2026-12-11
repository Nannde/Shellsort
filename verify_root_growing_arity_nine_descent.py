"""Independent packed physical-threshold audit of the growing-arity diagnostic.

No optimizer or registered map imported. Enumerates the actual normalized
rank graph, verifies all saved rational edge prices, and realizes its
critical rank-color cycle as one finite original input.
"""
from collections import deque, Counter
from fractions import Fraction as F
from pathlib import Path
import json


K=9
WORD=tuple(range(8,0,-1))
LIMIT=K*K+K+1
FULL=(1<<LIMIT)-1
MASKS={(q,r):sum(1<<i for i in range(r,LIMIT,q)) for q in WORD for r in range(q)}
PREFIX={(q,r,count):sum(1<<(r+q*j) for j in range(count))
        for q in WORD for r in range(q) for count in range((LIMIT-1-r)//q+2)}


def normalize(a):
    low=min(a)
    return tuple(z-low for z in a)


def admissible(a):
    return all(a[(r+K+1) % K]<=a[r]+(r+K+1)//K for r in range(K))


def packed_fee(a,color):
    low=sum(1<<(r+K*j) for r,count in enumerate(a) for j in range(count))
    marker=color+K*a[color]
    assert marker<LIMIT and low<FULL
    total=0
    stage=[]
    for q in WORD:
        r=marker % q
        charge=(low&MASKS[q,r]&(FULL^((1<<(marker+1))-1))).bit_count()
        stage.append(charge)
        total+=charge
        counts=[(low&MASKS[q,s]).bit_count() for s in range(q)]
        marker=r+q*counts[r]
        low=sum(PREFIX[q,s,counts[s]] for s in range(q))
        assert not(low>>marker&1)
    return total,stage


def physical_fee(a,color):
    low={r+K*j for r,count in enumerate(a) for j in range(count)}
    marker=color+K*a[color]
    total=0
    stage=[]
    for q in WORD:
        charge=sum(p>marker and p % q==marker % q for p in low)
        total+=charge
        stage.append(charge)
        counts=[sum(p % q==s for p in low) for s in range(q)]
        marker=marker % q+q*counts[marker % q]
        low={s+q*j for s,count in enumerate(counts) for j in range(count)}
        assert marker not in low
    return total,stage


def insertion(x):
    a=list(x)
    moves=cost=0
    rows=[]
    records=[]
    for q in WORD:
        w=c=0
        rcount=0
        for r in range(q):
            chain=a[r::q]
            minimum=chain[0] if chain else len(a)
            for z in chain[1:]:
                rcount+=z<minimum
                minimum=min(minimum,z)
        for i in range(q,len(a)):
            key,j=a[i],i
            while j>=q:
                c+=1
                if a[j-q]<key:
                    break
                a[j]=a[j-q]
                j-=q
                w+=1
            a[j]=key
        assert c==w+max(0,len(a)-q)-rcount
        moves+=w
        cost+=c
        rows.append(w)
        records.append(rcount)
    assert a==list(range(len(a)))
    return moves,cost,rows,records


def color_source(colors):
    counts=[0]*K
    assigned={}
    for rank,color in enumerate(colors):
        site=color+K*counts[color]
        assert site not in assigned
        assigned[site]=rank
        counts[color]+=1
        assert admissible(counts)
    n=max(assigned)+1
    for site in range(n):
        if site not in assigned:
            assigned[site]=len(assigned)
    x=tuple(assigned[i] for i in range(n))
    assert sorted(x)==list(range(n))
    assert all(x[i]<x[i+q] for q in [K,K+1] for i in range(n-q))
    return x


def main():
    root=Path(__file__).resolve().parent
    cert_path=root/'scratch-root-growing-arity-nine-full-descent-certificate.json'
    cert=json.loads(cert_path.read_text())
    assert cert['k']==K and cert['p']==K+1 and cert['word']==list(WORD)
    assert cert['exactGraphRate']=='28/5'
    prices={tuple(row['state']):5*F(row['h']) for row in cert['potentials']}
    assert all(z.denominator==1 for z in prices.values())
    origin=(0,)*K
    todo=deque([origin])
    seen={origin}
    parent={origin:None}
    edge_checks=physical_checks=0
    while todo:
        a=todo.popleft()
        assert a in prices and min(a)==0 and max(a)<=K and admissible(a)
        for color in range(K):
            b=list(a)
            b[color]+=1
            if not admissible(b):
                continue
            b=normalize(b)
            fee,stages=packed_fee(a,color)
            assert 5*fee<=28+prices[b]-prices[a]
            edge_checks+=1
            if edge_checks % 137==0:
                assert physical_fee(a,color)==(fee,stages)
                shifted=tuple(z+3 for z in a)
                assert physical_fee(shifted,color)==(fee,stages)
                physical_checks+=2
            if b not in seen:
                seen.add(b)
                todo.append(b)
                parent[b]=(a,color)
        if len(seen) % 10000==0:
            pass
    assert seen==set(prices) and len(seen)==43758 and edge_checks==218790
    for rem in range(K):
        terminal=tuple(int(r<rem) for r in range(K))
        assert prices[terminal]==prices[origin]
    flow={tuple(e['source']):e for e in cert['optimalFlow']}
    assert len(flow)==len(cert['optimalFlow'])==90
    start=tuple(cert['optimalFlow'][0]['source'])
    a=start
    cycle=[]
    total=0
    per_stage=[0]*len(WORD)
    while not cycle or a!=start:
        e=flow[a]
        color=e['color']
        b=tuple(e['target'])
        assert F(e['weight'])==F(1,90)
        after=list(a)
        after[color]+=1
        assert admissible(after) and normalize(after)==b
        fee,stages=physical_fee(a,color)
        assert fee==e['fee']
        assert 5*fee==28+prices[b]-prices[a]
        total+=fee
        per_stage=[x+y for x,y in zip(per_stage,stages)]
        cycle.append(color)
        a=b
        assert len(cycle)<=90
    assert len(cycle)==90 and total==504 and all(cycle.count(r)==10 for r in range(K))
    assert F(total,len(cycle))==F(28,5)>F(11,2)
    prefix=[]
    a=start
    while parent[a] is not None:
        a,color=parent[a]
        prefix.append(color)
    prefix.reverse()
    sources=[]
    for repetitions in [1,2,3,5,10,20]:
        x=color_source(prefix+cycle*repetitions)
        w,c,stage,records=insertion(x)
        assert 5*w<=28*len(x)
        sources.append(dict(repetitions=repetitions,n=len(x),moves=w,comparisons=c,
                            stageMoves=stage,nonrootRecords=records,
                            moveRate=str(F(w,len(x))),densityDeficit=str(F(28*len(x),5)-w)))
    assert all(row['n']==sources[0]['n']+90*(row['repetitions']-1) for row in sources)
    assert all(row['moves']==sources[0]['moves']+504*(row['repetitions']-1) for row in sources)
    assert all(row['densityDeficit']==sources[0]['densityDeficit'] for row in sources)
    result=dict(scope='One exact arity9 conditional suffix; disproves an interpolated coefficient, not the global optimum.',
                k=K,anchors=[K,K+1],suffix=list(WORD),states=len(seen),edges=edge_checks,
                physicalReferenceChecks=physical_checks,exactRate='28/5',
                proposedFormulaRate='11/2',formulaRejected=True,
                prefixColors=prefix,cycleColors=cycle,cycleLength=90,
                cycleMoves=total,cycleStageMoves=per_stage,sources=sources)
    (root/'scratch-root-growing-arity-nine-descent-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
