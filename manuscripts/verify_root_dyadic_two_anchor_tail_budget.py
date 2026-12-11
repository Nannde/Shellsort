"""Independent uniform dyadic-tail implementation and boundary audit.

No old verifier, discovery driver, candidate constructor, or affine module
is imported. Analytic identities in the note supply the all-arity proof.
"""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import hashlib
import json
import random


def coin_reachable(a,b,limit):
    yes=[False]*(limit+1)
    yes[0]=True
    for t in range(1,limit+1):
        yes[t]=(t>=a and yes[t-a]) or (t>=b and yes[t-b])
    return yes


def sorted_at(x,q):
    return all(x[i]<x[i+q] for i in range(len(x)-q))


def literal(x,q):
    a=list(x)
    w=c=0
    for i in range(q,len(a)):
        key=a[i]
        j=i
        while j>=q:
            c+=1
            if a[j-q]<key:
                break
            a[j]=a[j-q]
            j-=q
            w+=1
        a[j]=key
    return a,w,c


def backbone(m):
    word=[]
    h=m//2
    while h>=2:
        word.extend([h,h-1])
        h//=2
    return word


def stage_caps(n,m,word):
    base=set(backbone(m))
    assert base<=set(word)
    caps=[]
    for q in word:
        if q in base:
            if q>1 and q&(q-1)==0:
                h=q
            else:
                h=q+1
            caps.append(n*(h-1)//2)
        else:
            s=1
            while s<=q:
                s*=2
            assert s<=m and s//2<q<s-1
            c=(s-1)*(s-2)
            caps.append(n*((c-1)//q)//2)
    return caps


def independently_construct(n):
    H=(n-1).bit_length()
    K=1
    while (1<<K)<H+2:
        K+=1
    R=(H+K-1)//K
    rng=random.Random(332061+n*1000003)
    values={1}
    for j in range(H):
        scale=1<<(H-j)
        for q in [scale,scale-1]:
            if 0<q<n:
                values.add(q)
        if j%K:
            continue
        width=scale//2
        count=min(R,width)
        for t in range(count):
            lo=width+t*width//count
            hi=width+(t+1)*width//count
            gap=rng.randrange(lo,hi)
            if gap<n:
                values.add(gap)
    return sorted(values,reverse=True),H,K,R


def main():
    root=Path(__file__).resolve().parent
    quotient=conductor=histories=passes=scaled=rows_checked=0
    for h in range(2,129):
        first=coin_reachable(2*h-1,2*h,4*h*h)
        second=coin_reachable(h,2*h-1,4*h*h)
        for ell in range(4*h+1):
            assert first[ell*h] == (ell%2==0 or ell>=2*h-1)
            assert second[ell*(h-1)] == (ell==0 or ell>=h)
            quotient+=2
    for exponent in range(2,9):
        s=1<<exponent
        c=(s-1)*(s-2)
        yes=coin_reachable(s-1,s,c+2*s)
        assert all(yes[c:]) and not yes[c-1]
        for q in range(s//2+1,s-1):
            bound=(c-1)//q
            actual=sum(not yes[ell*q] for ell in range(1,(c+2*s)//q+1))
            assert actual<=bound and bound<=2*s
            conductor+=1

    # Exhaustive genuine finite entry states, including odd N and unequal chains.
    for n in range(2,9):
        for m in [2,4,8]:
            if m>n:
                continue
            word=backbone(m)
            caps=stage_caps(n,m,word)
            for x in permutations(range(n)):
                if not sorted_at(x,m-1) or not sorted_at(x,m):
                    continue
                a=list(x)
                wtotal=ctotal=0
                old={m-1,m}
                for q,cap in zip(word,caps):
                    a,w,c=literal(a,q)
                    assert w<=cap and c<=w+n-q
                    old.add(q)
                    assert all(sorted_at(a,g) for g in old)
                    wtotal+=w
                    ctotal+=c
                    passes+=1
                assert a==list(range(n))
                B=2*(m.bit_length()-2)*n-(2*m-(m.bit_length()-1)-3)
                assert B==sum(n-q for q in word)
                assert wtotal<=sum(caps)<=n*(m-(m.bit_length()-1)-1)
                assert ctotal<=sum(caps)+B
                histories+=1

    rng=random.Random(20261014343)
    # Genuine arbitrary interspersed connectors and scaled residue boundaries.
    for m in [4,8,16,32,64,128]:
        for n in [m,m+1,2*m+3,4*m+1]:
            for variant in range(3):
                raw=list(range(n))
                rng.shuffle(raw)
                raw,_,_=literal(raw,m)
                raw,_,_=literal(raw,m-1)
                assert sorted_at(raw,m) and sorted_at(raw,m-1)
                extras=[q for q in range(1,m-1) if rng.randrange(3)==0]
                word=sorted(set(backbone(m)+extras),reverse=True)
                a=raw[:]
                caps=stage_caps(n,m,word)
                old={m-1,m}
                W=C=0
                for q,cap in zip(word,caps):
                    a,w,c=literal(a,q)
                    assert w<=cap and c<=w+n-q
                    old.add(q)
                    assert all(sorted_at(a,g) for g in old)
                    W+=w;C+=c;passes+=1
                assert a==list(range(n)) and W<=sum(caps)
                assert C<=sum(caps)+sum(n-q for q in word)
                histories+=1
        for d in [2,3,5]:
            n=m*d+7
            a=list(range(n))
            rng.shuffle(a)
            a,_,_=literal(a,m*d)
            a,_,_=literal(a,(m-1)*d)
            W=C=0
            word=[d*q for q in backbone(m)]
            for q in word:
                a,w,c=literal(a,q)
                W+=w;C+=c;passes+=1
            b=m.bit_length()-1
            assert sorted_at(a,d) and W<=n*(m-b-1)
            scans=2*(b-1)*n-d*(2*m-b-3)
            assert scans==sum(n-q for q in word) and C<=n*(m-b-1)+scans
            scaled+=1

    path=root/'scratch-root-dyadic-tail-candidate-table.json'
    data=json.loads(path.read_text())
    selected=[]
    for c in data:
        n=int(c['n'])
        word,H,K,R=independently_construct(n)
        assert H==c['H'] and word==list(map(int,c['word']))
        assert (K,R)==(c['parameters']['K'],c['parameters']['R'])
        whole_scans=sum(n-q for q in word)
        affordable=[]
        for row in c['probes']:
            m=int(row['m']);b=m.bit_length()-1
            cut=word.index(m-1)+1
            tail=word[cut:]
            caps=stage_caps(n,m,tail)
            actual=sum(caps)
            assert actual==int(row['moveUpper'])
            assert (cut,len(tail))==(row['prefixLength'],row['remainingPasses'])
            assert F(actual,n)==F(row['movesPerN'])
            assert actual+sum(n-q for q in tail)==int(row['comparisonUpper'])
            delta=(b-H)%K
            phase=F(m-b-1)+F(R*m,1<<delta)/(1-F(1,1<<K))
            assert F(actual,n)<=phase==F(row['phaseUpperPerN'])
            if (H-b)%K==1:
                bound=F(m)*(1+F(2*R,(1<<K)-1))
                assert phase<=bound<=F(m)*(1+F(2,K)+F(2,H+1))
            if actual<=whole_scans:
                affordable.append(row)
            rows_checked+=1
        selected_row=max(affordable,key=lambda z:int(z['m']))
        assert selected_row==c['selected']
        selected.append({key:selected_row[key] for key in
                         ['m','prefixLength','remainingPasses','movesPerN','burstDistance']})
        selected[-1]['H']=H
    # General nonpower N phase/count checks against actual retained gap lists.
    nonpower=0
    for n in [31,33,63,65,127,129,511,513,1000,4093,8193,65537]:
        word,H,K,R=independently_construct(n)
        for b in range(1,H):
            m=1<<b
            if m>=n:
                continue
            tail=word[word.index(m-1)+1:]
            upper=sum(stage_caps(n,m,tail))
            delta=(b-H)%K
            phase=n*(F(m-b-1)+F(R*m,1<<delta)/(1-F(1,1<<K)))
            assert upper<=phase
            nonpower+=1
    audit=dict(scope='Uniform conditional dyadic tail and actual connector fees; earlier prefix unpaid, final optimum unresolved.',
               quotientMembershipChecks=quotient,conductorPassChecks=conductor,
               literalCompleteHistories=histories,literalPasses=passes,scaledHistories=scaled,
               candidateCheckpointBudgets=rows_checked,nonpowerCheckpointChecks=nonpower,
               selected=selected,dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-dyadic-two-anchor-tail-budget-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
