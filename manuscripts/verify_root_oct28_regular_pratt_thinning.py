"""Same-original two-sorted witnesses for regular exponent thinning of Pratt."""
from pathlib import Path
from random import Random
import json


def gaps(N,B):
    out=set();v=1
    while v<N:
        q=v
        while q<N:out.add(q);q*=2
        v*=B
    return sorted(out,reverse=True)


def action(e,word):
    fee=0
    for q in word:
        if q%2==0:continue
        d=(e+(q-1)//2)//q
        fee+=abs(d);e=(-1 if d%2 else 1)*(e-q*d)
    assert e==0
    return fee


def witness(N,j):
    m=N//2
    colors=[1]*j+[v for _ in range(m-j) for v in [0,1]]+[0]*j
    if N%2:colors.append(0)
    nextsite=[0,1];p=[None]*N
    for rank,color in enumerate(colors):
        p[nextsite[color]]=rank;nextsite[color]+=2
    return p


def run(p,g):
    W=C=0
    for i in range(g,len(p)):
        key=p[i];j=i
        while j>=g:
            C+=1
            if p[j-g]<key:break
            p[j]=p[j-g];j-=g;W+=1
        p[j]=key
    return W,C,max(0,len(p)-g)


def check(N,B):
    m=N//2;power=1;k=0
    while power*B<=m:power*=B;k+=1
    if k:
        j=(power-1)//2
        assert action(j,gaps(N,B))==k*(B-1)//2
        lower=(m-j)*k*(B-1)//2
    else:
        j=min(m//2,(B-1)//2);lower=(m-j)*j
    word=gaps(N,B);x=witness(N,j);fees=[]
    predicted=sum(action(e,word) for e in range(1,j+1))+(m-j)*action(j,word)
    for g in word:
        W,C,S=run(x,g)
        if g%2==0:assert W==0
        assert all(x[i]<x[i+2] for i in range(N-2))
        fees.append(dict(g=g,W=W,C=C,S=S))
    assert x==list(range(N))
    total={a:sum(f[a] for f in fees) for a in ['W','C','S']}
    assert total['W']==predicted>=lower
    count=gap_sum=0;v=1
    while v<N:
        width=((N-1)//v).bit_length();count+=width
        gap_sum+=v*((1<<width)-1);v*=B
    assert total['S']==N*count-gap_sum
    return dict(N=N,B=B,odd_exponent_stride=next((s for s in range(1,20) if 3**s==B),None),
                original_path_peak=j,k=k,passes=len(word),exact_fold_moves=predicted,
                proved_same_input_move_lower=lower,actual_totals=total)


def arbitrary_columns(N,columns,rng=None,thin_cells=False):
    m=N//2;top=1;bstar=0
    while (top*3)**2<=m:top*=3;bstar+=1
    j=(top-1)//2;word=set()
    for b in columns:
        q=3**b
        while q<N:word.add(q);q*=2
    word=sorted(word,reverse=True)
    if thin_cells:
        assert rng is not None
        word=[q for q in word if q%2 or rng.randrange(4)==0]
    if rng is not None:
        rng.shuffle(word)
        word += [word[rng.randrange(len(word))] for _ in range(3)]
    small=[];record=N+1
    for q in word:
        if q%2==0 or q>=record:continue
        record=q;b=0;v=q
        while v>1:assert v%3==0;v//=3;b+=1
        if b<=bstar:small.append(b)
    assert 0 in small
    last=bstar;ratios=[]
    for b in small:ratios.append(3**(last-b));last=b
    exact_edge=sum(r-1 for r in ratios)//2
    assert action(j,word)==exact_edge
    assert len(ratios)==len(small)
    product=1
    for r in ratios:product*=r
    assert product==top
    x=witness(N,j);W=C=S=0
    for g in word:
        w,c,s=run(x,g)
        if g%2==0:assert w==0
        W+=w;C+=c;S+=s
    assert x==list(range(N))
    predicted=sum(action(e,word) for e in range(1,j+1))+(m-j)*exact_edge
    assert W==predicted
    return dict(N=N,kept_columns=sorted(columns),fixed_original_peak=j,
                virtual_top_exponent=bstar,lower_columns=sum(b<=bstar for b in columns),
                effective_low_odd_records=len(small),arbitrary_order=rng is not None,
                incomplete_columns=thin_cells,
                exact_edge_action=exact_edge,passes=len(word),actual_moves=W,
                actual_comparisons=C,actual_scans=S)


def main():
    rows=[check(N,B) for N in [31,64,127,256,513,1024,2049]
          for B in [3,9,27,81,243,2187]]
    rng=Random(281136);column_rows=[]
    for N in [127,513,2049,4097]:
        maxb=0
        while 3**(maxb+1)<N:maxb+=1
        masks=[set(range(maxb+1)),{0},set(range(0,maxb+1,2))]
        masks += [{0}|{b for b in range(1,maxb+1) if rng.randrange(2)} for _ in range(8)]
        for columns in masks:
            column_rows.append(arbitrary_columns(N,columns))
            column_rows.append(arbitrary_columns(N,columns,rng))
    thin_rows=[]
    for N in [127,513,2049,4097]:
        maxb=0
        while 3**(maxb+1)<N:maxb+=1
        for _ in range(8):
            columns={0}|{b for b in range(1,maxb+1) if rng.randrange(2)}
            thin_rows.append(arbitrary_columns(N,columns,rng,True))
    result=dict(scope='Exact common-input oddfold action for regular, whole-column and incomplete-cell Pratt masks; full-column scan theorem used only in its stated scope. Finite tests do not certify the asymptotic target-budget necessary conditions or a successful mask.',
                complete_histories=len(rows),cases=rows,
                arbitrary_column_histories=len(column_rows),arbitrary_columns=column_rows,
                incomplete_column_histories=len(thin_rows),incomplete_columns=thin_rows,failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(dict(complete_histories=len(rows),actual_passes=sum(r['passes'] for r in rows),failures=0)))
    print(json.dumps(rows[-6:]))
    print(json.dumps(dict(arbitrary_column_histories=len(column_rows),common_originals=4)))
    print(json.dumps(dict(incomplete_column_histories=len(thin_rows),failures=0)))


if __name__=='__main__':main()
