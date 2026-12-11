"""Literal finite AW repair boundary audit; no imported research checker.

The theorem concerns this specified source/word, not all Shellsort words.
"""
from pathlib import Path
import json
from math import comb


def source(k,n):
    period=2**k; table={}
    for bits in range(period):
        w=sum(2**j*3**(k-j) for j in range(k) if bits>>j&1)
        table[w%period]=(w,bits)
    raw=[]
    for i in range(n):
        w,bits=table[i%period]
        raw.append(i-w+period-1-bits)
    assert len(set(raw))==n
    return raw


def run(a,g):
    w=c=r=0;n=len(a)
    for i in range(g,n):
        v=a[i];j=i;moved=False
        while j>=g:
            c+=1
            if a[j-g]<v:break
            a[j]=a[j-g];j-=g;w+=1;moved=True
        a[j]=v
        r+=int(moved and j<g)
    b=max(0,n-g)
    assert c==b+w-r
    return dict(g=g,W=w,C=c,B=b,R=r)


def heights(a):
    h=0;out=[0]
    for _,i in sorted((v,i) for i,v in enumerate(a)):
        h+=1 if i%2==0 else -1
        out.append(h)
    return out


def edge_fee(e,word):
    fee=0;digits=[]
    for g in word:
        d=(e+(g-1)//2)//g
        e=(-1 if d%2 else 1)*(e-g*d)
        fee+=abs(d);digits.append(d)
    assert e==0
    return fee,tuple(digits)


def signed_ball(p,K):
    return sum(2**j*comb(p,j)*comb(K,j) for j in range(min(p,K)+1))


def correction_audit(entry,r):
    if not r:return []
    power=1;ternary=[]
    while power<2*r:ternary.append(power);power*=3
    root=1
    while (root+2)**2<=r:root+=2
    words=[[1],[root,1],ternary[::-1],
           [2,2*r+1]+ternary[::-1]+[2,1]]
    constructions=[]
    for budget in (1,2,3,4):
        radix=1
        while radix**budget<r:radix+=2
        candidate=[radix**i for i in range(budget-1,-1,-1)]
        constructions.append((candidate,budget,radix))
        words.append(candidate)
    path=heights(entry);rows=[];n=len(entry)
    for word in words:
        normal=[];last=n+1
        for g in word:
            if g%2 and g<last:normal.append(g);last=g
        small=[g for g in normal if g<2*r+1];p=len(small)
        assert p and small[-1]==1
        codes=[edge_fee(e,small)[1] for e in range(r+1)]
        assert len(set(codes))==r+1
        area=sum(edge_fee(e,small)[0] for e in range(1,r+1))
        # Exact integer form of the distinct-code Gibbs entropy bound.
        assert 2**area*3**(p*(r+1)) >= (r+1)**(r+1)
        K=bound=0
        while signed_ball(p,K)<r+1:
            bound+=r+1-signed_ball(p,K);K+=1
        assert area>=bound
        a=list(entry);paid=[run(a,g) for g in word]
        W=sum(x['W'] for x in paid);B=sum(x['B'] for x in paid)
        C=sum(x['C'] for x in paid)
        assert a==sorted(a) and W>=area>=bound
        assert (r+1)**(p+1)<=2*(r+1+4*W)**p
        assert 2*W==sum(edge_fee(min(h,t),normal)[0] for h,t in zip(path,path[1:]))
        assert B>=p*(n-2*r) and C>=max(W,B)
        for candidate,budget,radix in constructions:
            if word==candidate:
                assert max(edge_fee(e,word)[0] for e in range(r+1))<=budget*(radix+1)
                assert W<=(n//2)*budget*(radix+1)
        rows.append(dict(word=word,effective_small_passes=p,area=area,
                         exact_ball_area_lower=bound,W=W,C=C,B=B))
    return rows


def audit(k,n):
    D=3**k;q=(D-1)//2;r=(q-1)//2
    assert k%2 and n>=10*D
    original=source(k,n);a=list(original)
    assert all(abs(v-i)<=3*D for i,v in enumerate(a))
    top=[2**j*3**(k-j) for j in range(k)]
    repair=[]
    for j in range(k-1,-1,-1):
        d=k-j;repair.append(2**j*((3**d+(-1)**d)//2))
        if d%2==0:repair.append(2**j)
    word=top+repair
    assert word[-1]==q
    if k>=3:assert word[-2]==2
    assert all(g%2==0 for g in word[1:-1])
    first=run(a,D);diag=list(original)
    for i in range(0,n-D,2):diag[i],diag[i+D]=diag[i+D],diag[i]
    assert a==diag
    # Endpoint-only diagnostic: all intervening passes preserve these sets.
    diag[::2]=sorted(diag[::2]);diag[1::2]=sorted(diag[1::2])
    rows=[first]
    for g in word[1:-1]:rows.append(run(a,g))
    assert a==diag and all(a[i]<a[i+2] for i in range(n-2))
    T=4*D+1
    imbalance=sum(v<=T for v in a[::2])-sum(v<=T for v in a[1::2])
    assert imbalance==-q
    path=heights(a)
    assert -q in path and -r in path
    rows.append(run(a,q));after=heights(a)
    fold=lambda h:-r+min((h+r)%(2*q),2*q-(h+r)%(2*q))
    assert after==[fold(h) for h in path]
    assert -r in after and all(a[i]<a[i+2] for i in range(n-2))
    corrections=correction_audit(a,r)
    cleanup=run(a,1);rows.append(cleanup)
    assert a==sorted(original)
    lower=r*(r+1)//2
    assert cleanup['W']>=lower
    total={key:sum(row[key] for row in rows) for key in ('W','C','B','R')}
    return dict(k=k,n=n,D=D,q=q,r=r,cleanup_lower=lower,
                cleanup=cleanup,whole=total,passes=rows,
                center_imbalance=imbalance,alternative_corrections=corrections)


def main():
    rows=[audit(k,100*3**k) for k in (1,3,5,7)]
    rows.extend(audit(k,10*3**k+extra) for k in (1,3,5) for extra in (0,1,7))
    result=dict(status='PASS',cases=len(rows),rows=rows,
                scope='Specified finite AW source and RC repair, odd k only.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',cases=len(rows),largest_n=max(x['n'] for x in rows),
                         correction_histories=sum(len(x['alternative_corrections']) for x in rows),
                         short_scale=[dict(k=x['k'],n=x['n'],cleanup=x['cleanup']['W'],
                                           lower=x['cleanup_lower']) for x in rows[:4]])))


if __name__=='__main__':main()
