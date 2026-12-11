"""Independent ordinary all-N complete-word split; all zero-prefix costs kept."""
import json
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_mixed_span_successors import requests
from scratch_root_oct27_gray_residue_record_compiler import bands, word


def parameters(n):
    L=(n-1).bit_length()
    if n<=1:return 0,1,Fraction(0)
    b=max(1,L-(L-1).bit_length())
    K=(2*L-1).bit_length()
    upper=Fraction(9,4)*n*(4*L+1)+24*n*K*(L+3)+Fraction(n*(L+3),2)
    bs=list(bands(n,b))
    assert len(bs)<=3
    assert sum(H for H,C,bi in bs)<=4*L+1
    assert all(H<=2*L for H,C,bi in bs)
    assert sum(bi+1 for H,C,bi in bs)<=L+3
    return L,b,upper


def analyze(source):
    n=len(source);L,b,upper=parameters(n);a=list(source);cost={k:Counter() for k in ('zero','exception','ordinary')};details={}
    description=list(requests(n,b))
    assert [g for H,C,o,g in description]==word(n,b)[0]
    for H,C,o,g in description:
        if o%H==0:category='zero'
        elif o==3*(o&-o):category='exception'
        else:category='ordinary';assert g==o
        tally=cost[category];tally['passes']+=1;tally['scans']+=n-g
        used=set();w=0
        for i in range(g,n):
            j=i
            while j>=g:
                tally['comparisons']+=1
                if a[j-g]<a[j]:break
                assert a[j-g] not in used and a[j] not in used
                used.update((a[j-g],a[j]));a[j-g],a[j]=a[j],a[j-g]
                tally['moves']+=1;w+=1;j-=g
        row=details.setdefault(H,dict(H=H,B=C//H,ordinary=0,exception=0,zero=0))
        row[category]+=w
    assert a==list(range(n))
    for row in details.values():
        logH=row['H'].bit_length()-1;bactual=row['B'].bit_length()-1
        assert row['ordinary']<=Fraction(9,4)*n*row['H']+24*n*max(logH-1,0)*(bactual+1)
    assert cost['exception']['passes']<=L+3
    nonzero=cost['ordinary']['moves']+cost['exception']['moves']
    assert nonzero<=upper
    total=Counter()
    for c in cost.values():total.update(c)
    assert total['moves']==cost['zero']['moves']+nonzero
    assert total['passes']<=4*(L+1)**2
    assert total['scans']<=4*n*(L+1)**2
    assert total['comparisons']<=total['moves']+total['scans']
    return dict(n=n,L=L,b=b,total=dict(total),split={k:dict(v) for k,v in cost.items()},
                nonzero_moves=nonzero,nonzero_bound=str(upper),bands=list(details.values()))


def main():
    rng=Random(271070);count=0;totals=Counter();rows=[]
    for n in range(2,8):
        for x in permutations(range(n)):
            r=analyze(x);count+=1;totals.update(r['total'])
    for n in (9,17,33,65,129,257,513,1025,2049):
        for _ in range(3):
            x=list(range(n));rng.shuffle(x);rows.append(analyze(x))
    for k in range(7,12):
        n=1<<k;offset=4*((n+5)//6)
        raw=[2*i+2*offset if i%2==0 else 2*i+1 for i in range(n)]
        rank={v:i for i,v in enumerate(sorted(raw))}
        rows.append(analyze([rank[v] for v in raw]))
    for r in rows:totals.update(r['total'])
    for n in list(range(2,10001))+[(1<<k)+s for k in range(14,201) for s in (-1,0,1)]:parameters(n)
    out=dict(exhaustive_histories=count,larger_histories=len(rows),totals=dict(totals),rows=rows,
             scope='All-N positive theorem supplied by WB plus arithmetic; finite checks replay full actual word including zero residue and helper costs. No overall sub-Pratt conclusion.')
    Path(__file__).with_name('scratch-root-oct27-global-nonzero-bill-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(dict(exhaustive_histories=count,larger_histories=len(rows),totals=totals,
                         examples=[dict(n=r['n'],total_moves=r['total']['moves'],nonzero_moves=r['nonzero_moves'],zero_moves=r['split']['zero']['moves']) for r in rows[-5:]])),flush=True)


if __name__=='__main__':main()
