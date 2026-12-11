"""Pure common-word controller for ALL isolated arithmetic D_m atoms.

Special source class ONLY; not all ordinary inputs/divisor atom disorders.
Uses399's actual one-child law. Full scans paid, no INPUT randomness.
"""
from fractions import Fraction as F
from time import monotonic


def child(K,d):
    if any(type(v)is not int for v in(K,d))or K<1 or not 0<=d<K:raise ValueError('0<=pivot<K required')
    new=max(K-2*d-1,2*d-K,0)
    shift=2*d+1 if K-2*d-1>0 else 0
    return K-d,new,shift


def arithmetic_atoms(H,*,max_atoms=100000):
    if type(H)is not int or H<1 or type(max_atoms)is not int or max_atoms<0:raise ValueError('H>=1, nonnegative atom limit required')
    # Distinct singleton sets have one canonical stride1.
    if H>max_atoms:return dict(status='UNKNOWN',reason='explicit atom enumeration limit')
    rows=[(a,1,1)for a in range(H)]
    for q in range(1,H):
        for m in range(2,(H-1)//q+2):
            for a in range(H-q*(m-1)):
                rows.append((a,q,m))
                if len(rows)>max_atoms:return dict(status='UNKNOWN',reason='explicit atom enumeration limit')
    return dict(status='exact_arithmetic_atom_family',atoms=tuple(rows),count=len(rows),
                scope='Complete nonnegative-start arithmetic color sets within0..H-1, special isolated D_m sources')


def arithmetic_D_input(H,a,q,m,*,translation=0,N=None,max_sites=100000):
    if N is None:N=2*H
    if any(type(v)is not int for v in(H,a,q,m,translation,N,max_sites))or H<1 or a<0 or q<1 or m<1 or translation<0 or N<2*H or max_sites<0:
        raise ValueError('Valid positive width/stride and nonnegative positions required')
    if translation+a+q*(m-1)>=H:raise ValueError('Participants must fit both physical halves')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit input-site limit')
    x=[None]*(2*H);base=H-m
    for i in range(m):
        x[translation+q*i]=base+2*m-1-2*i
        x[H+translation+a+q*i]=base+2*m-2-2*i
    low=iter(range(base));high=iter(range(H+m,2*H))
    for i in range(H):
        if x[i]is None:x[i]=next(low)
    for i in range(H,2*H):
        if x[i]is None:x[i]=next(high)
    x+=list(range(2*H,N));assert sorted(x)==list(range(N))
    return dict(status='exact_isolated_arithmetic_D_input',input=tuple(x),activeOffsets=tuple(a+q*d for d in range(m)),
                scope='Special D_m source; extra available participant edges with u>v are genuinely ordered. No arbitrary numeric atom claim.')


def source_cost(H,a,q,m,word):
    if any(type(v)is not int for v in(H,a,q,m))or H<1 or a<0 or q<1 or m<1 or a+q*(m-1)>=H:
        raise ValueError('Valid arithmetic color atom required')
    start=a;K=m;paid=0
    for c in word:
        if type(c)is not int or not 0<=c<H:raise ValueError('Parent macro offset required')
        if not K or c<start or(c-start)%q or(c-start)//q>=K:continue
        fee,K,shift=child(K,(c-start)//q);paid+=fee;start+=q*shift
    return dict(status='exact_special_source_cost',actualMoves=paid,residualWidth=K,residualStart=start)


def rational_common_atom_word(H,*,max_atoms=100000,max_updates=10000000,timeout_seconds=30):
    if type(max_updates)is not int or max_updates<0 or timeout_seconds<=0:raise ValueError('Nonnegative update limit and positive time required')
    fam=arithmetic_atoms(H,max_atoms=max_atoms)
    if fam['status']=='UNKNOWN':return fam
    start_time=monotonic();updates=0
    class Limit(Exception):pass
    def check():
        nonlocal updates
        updates+=1
        if updates>max_updates or monotonic()-start_time>timeout_seconds:raise Limit()
    try:
        # P[m][K]=E(1+1/(2m))^W(D_K); remaining K<=original m.
        P={};powers={}
        for m in range(1,H+1):
            z=F(2*m+1,2*m);p=[F(1)];pw=[F(1)]
            for j in range(1,m+1):pw.append(pw[-1]*z)
            for K in range(1,m+1):
                total=F(0)
                for d in range(K):
                    fee,J,_=child(K,d);total+=pw[fee]*p[J];check()
                p.append(total/K)
            P[m]=p;powers[m]=pw
        # [original a,q,m,current a,current K,paid,multiplier]
        states=[[a,q,m,a,m,0,F(1)]for a,q,m in fam['atoms']]
        initial=sum((P[m][m]for _,_,m in fam['atoms']),F(0));mass=initial
        assert initial<=8*fam['count']
        remaining=set(range(H));word=[];trace=[]
        while remaining:
            delta={c:F(0)for c in remaining}
            for a,q,m,s,K,paid,mult in states:
                if not K:continue
                for d in range(K):
                    c=s+q*d;assert c in remaining
                    fee,J,_=child(K,d)
                    delta[c]+=mult*(powers[m][fee]*P[m][J]-P[m][K]);check()
            assert sum(delta.values(),F(0))==0
            chosen=min(remaining,key=lambda c:(delta[c],c))
            assert delta[chosen]<=0
            old=mass;mass+=delta[chosen]
            for row in states:
                a,q,m,s,K,paid,mult=row
                if not K or chosen<s or(chosen-s)%q or(chosen-s)//q>=K:continue
                fee,J,shift=child(K,(chosen-s)//q)
                row[3]=s+q*shift;row[4]=J;row[5]=paid+fee;row[6]=mult*powers[m][fee]
            assert sum((mult*P[m][K]for a,q,m,s,K,paid,mult in states),F(0))==mass
            pack=lambda r:dict(numeratorHex=hex(r.numerator),denominatorHex=hex(r.denominator))
            trace.append(dict(offset=chosen,before=pack(old),after=pack(mass)))
            word.append(chosen);remaining.remove(chosen)
        assert all(row[4]==0 for row in states)and mass<=initial
        costs=[]
        for a,q,m,s,K,paid,mult in states:
            assert mult<=initial
            costs.append(dict(start=a,stride=q,width=m,moves=paid))
        return dict(status='certified_common_atom_word',H=H,offsets=word,atomCount=fam['count'],
                    initialRisk=pack(initial),finalRisk=pack(mass),riskEncoding='exact rational hexadecimal numerator/denominator',trace=trace,atomCosts=costs,
                    updates=updates,everyFullWordComparisons=H*(H+1)//2,
                    scope='ONE input-independent word, ALL isolated arithmetic D_m sources, W<=3m ln(8 atomCount). Not arbitrary inputs or a full sorting schedule.')
    except Limit:
        return dict(status='UNKNOWN',reason='explicit common-word update/time bound; no word/risk/cost claimed')
