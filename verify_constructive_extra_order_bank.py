"""Independent literal audit of a paid first-q pass and matching bank suffix."""
from pathlib import Path
import json
import random
from scratch_constructive_extra_order_bank import build,smooth,adjacent_build


def add(S,g,n):
    T=set(S)
    for i in range(g,n):
        if i-g in T:T.add(i)
    return T


def run(x,row):
    n=len(x);a=list(x);S={0};W=C=B=R=0;first=None
    for index,g in enumerate(row['word']):
        if index:
            assert all(p>=n or p in S for p in(2*g,3*g))
            assert all(a[i]<=a[i+p*g] for p in(2,3) for i in range(n-p*g))
        start=(W,C,B)
        for i in range(g,n):
            v=a[i];j=i;shifts=0;B+=1
            while j>=g:
                C+=1
                if a[j-g]<=v:break
                a[j]=a[j-g];j-=g;W+=1;shifts+=1
            a[j]=v;R+=int(shifts>0 and j<g)
        S=add(S,g,n)
        if index==0:first=dict(W=W-start[0],C=C-start[1],B=B-start[2])
    assert a==sorted(x) and C==B+W-R and B==row['scans']
    assert first['W']<=row['first_pass_max_moves'] and first['C']<=row['first_pass_max_moves']
    assert 2*C<=row['twice_comparison_upper'] and W+C+B<=row['total_upper']
    return dict(W=W,C=C,B=B,R=R,first=first)


def main():
    rng=random.Random(618);cases=[];histories=0
    data=json.loads(Path('scratch_constructive_extra_order_bank.json').read_text())
    for saved in data:
        for name in('best','best_nonsmooth'):
            row=saved[name];assert build(row['n'],row['q'],row['include_companions'])==row
            n=row['n'];q=row['q'];cases.append(dict(n=n,q=q,companions=row['include_companions'],
                costs=[run(x,row) for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n),[rng.randrange(2) for _ in range(n)])]))
            histories+=3
            assert cases[-1]['costs'][0]['first']['W']==row['first_pass_max_moves']
            assert cases[-1]['costs'][0]['first']['C']==row['first_pass_max_moves']
    pair_checks=0
    for n in range(2,257):
        for q in range(1,n):
            a,r=divmod(n,q);I=r*a*(a+1)//2+(q-r)*a*(a-1)//2
            assert 2*q*I>=n*n-n*q
            pair_checks+=1
    size_checks=[]
    for k in range(2,129):
        n=3*4**k+1;h2=7*3**(k-2)
        assert h2*h2>=n
        q=n-2;assert q%2 and q%3 and q>1 and q>n//2
        size_checks.append(dict(k=k,n_bits=n.bit_length(),h2_squared_ge_n=True))
    adjacent_cases=[];block_cases=[]
    def execute(x,word):
        a=list(x);n=len(a);fees=[]
        for g in word:
            W=C=B=R=0
            for i in range(g,n):
                key=a[i];j=i;z=0;B+=1
                while j>=g:
                    C+=1
                    if a[j-g]<=key:break
                    a[j]=a[j-g];j-=g;W+=1;z+=1
                a[j]=key;R+=int(z>0 and j<g)
            assert C==W+B-R;fees.append(dict(W=W,C=C,B=B,R=R))
        return a,fees
    for n,a,q in((49,7,2),(193,19,3),(193,31,5),(769,53,7),(769,97,11),(3073,193,13)):
        row=adjacent_build(n,a,q);S={0}
        for index,h in enumerate(row['word']):
            if index>=3:assert all(p>=n or p in S for p in(2*h,3*h))
            S=add(S,h,n)
        assert S==set(range(n))
        costs=[]
        for x in(list(range(n-1,-1,-1)),rng.sample(range(n),n)):
            y,fees=execute(x,row['word']);assert y==sorted(x)
            for fee,bound in zip(fees[:3],row['direct_phases']):
                assert fee['W']<=bound['move_upper'] and fee['C']<=bound['comparison_upper']
            assert 2*sum(f['C'] for f in fees)<=row['twice_comparison_upper']
            costs.append(dict(W=sum(f['W'] for f in fees),C=sum(f['C'] for f in fees),B=sum(f['B'] for f in fees)))
            histories+=1
        adjacent_cases.append(dict(construction=row,actual=costs))
    for n,a,q in((1024,64,4),(4096,128,7),(16384,256,11),(65536,512,17)):
        m=min(a,n//4);guard=m-1;copies=(n-guard)//m
        x=list(range(guard))
        for _ in range(copies):
            start=len(x);x.extend(range(start+m-1,start-1,-1))
        x.extend(range(len(x),n));y,fees=execute(x,[a,a+1,q])
        assert fees[0]['W']==fees[1]['W']==0
        aa,rr=divmod(m,q);local=rr*aa*(aa+1)//2+(q-rr)*aa*(aa-1)//2
        assert fees[2]['W']==copies*local and fees[2]['R']==0
        assert 8*q*fees[2]['W']>=n*m
        block_cases.append(dict(n=n,a=a,q=q,m=m,copies=copies,fees=fees))
    result=dict(status='PASS',actual_histories=histories,cases=cases,exact_first_pass_checks=pair_checks,
                arithmetic_size_checks=len(size_checks),
                adjacent_cases=adjacent_cases,block_cases=block_cases,
                scope='Paid first-q/adjacent-prefix constructions and block witnesses; global lower also invokes OLD guarded AW cutoff theorem.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in('cases','adjacent_cases','block_cases')}|dict(adjacent_cases=len(adjacent_cases),block_cases=len(block_cases))))


if __name__=='__main__':main()
