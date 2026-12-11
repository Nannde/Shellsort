"""Literal finite original-rank occupation at every actual band/checkpoint.

Uses saved arbitrary permutations, not a periodic equality or an upper fit.
Finite coarea boundary counts independently agree with row-return totals.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parent


def positions(a):
    p=[None]*len(a)
    for i,x in enumerate(a):p[x]=i
    return p


def literal(a,q):
    b=a[:];W=C=0
    for i in range(q,len(a)):
        value=b[i];j=i
        while j>=q:
            C+=1
            if b[j-q]<value:break
            b[j]=b[j-q];j-=q;W+=1
        b[j]=value
    return b,W,C


def tail_budget(n,m,word):
    b=m.bit_length()-1
    anchors={q for j in range(1,b) for q in [(1<<j),(1<<j)-1]}
    cut=word.index(m-1)+1
    total=2*sum(n*((1<<j)-1)//2 for j in range(1,b))
    for q in word[cut:]:
        if q in anchors:continue
        s=1<<q.bit_length()
        total+=n*(((s-1)*(s-2)-1)//q)//2
    return cut,total


def main():
    path=ROOT/'scratch-root-burst-unrestricted-source-search.json'
    data=json.loads(path.read_text())
    total_coordinates=total_crossings=total_stage_checks=0
    results=[]
    for c in data:
        n=c['n'];a=c['input'][:];word=c['word'];cursor=0;bands=[]
        assert sorted(a)==list(range(n))
        while cursor<len(word):
            start=cursor;m=1<<word[cursor].bit_length()
            assert all(a[i]<a[i+m] for i in range(n-m))
            p=positions(a);initial=[x//m for x in p];old=initial[:]
            U=[0]*n;D=[0]*n
            up={};down={};TV=0;W=C=0;stages=[]
            while cursor<len(word) and 1<<word[cursor].bit_length()==m:
                q=word[cursor]
                a,w,comp=literal(a,q)
                assert (w,comp)==(c['passMoves'][cursor],c['passComparisons'][cursor])
                new=[x//m for x in positions(a)]
                stage_tv=2*sum(abs(x-y) for x,y in zip(old,new))
                assert w<=n+stage_tv and stage_tv<=F(4*q*w,m)+2*n
                assert all(a[i]<a[i+m] for i in range(n-m))
                for rank,(x,y) in enumerate(zip(old,new)):
                    U[rank]+=max(0,y-x);D[rank]+=max(0,x-y)
                    if y>x:
                        for boundary in range(x+1,y+1):
                            key=(rank,boundary);up[key]=up.get(key,0)+1;total_crossings+=1
                    else:
                        for boundary in range(y+1,x+1):
                            key=(rank,boundary);down[key]=down.get(key,0)+1;total_crossings+=1
                    total_coordinates+=1
                stages.append(dict(index=cursor,q=q,moves=w,comparisons=comp,rankRowTV=stage_tv))
                W+=w;C+=comp;TV+=stage_tv
                old=new;cursor+=1;total_stage_checks+=1
            net=2*sum(abs(x-y) for x,y in zip(initial,old))
            O=sum(min(u,d) for u,d in zip(U,D))
            boundaryO=sum(min(count,down.get(key,0)) for key,count in up.items())
            assert boundaryO==O and TV==net+4*O
            r=cursor-start
            assert F(net+4*O-2*n*r,4)<=W<=n*r+net+4*O
            row=dict(m=m,start=start,passes=r,moves=W,comparisons=C,rankTV=TV,
                     netRankTV=net,returnOccupation=O,returnPerNPass=str(F(O,n*r)),stages=stages)
            bands.append(row)
        assert a==list(range(n)) and sum(b['moves'] for b in bands)==c['moves']
        affordable=[]
        for b in range(1,n.bit_length()-1):
            m=1<<b;cut,upper=tail_budget(n,m,word)
            if upper<=c['scans']:affordable.append((m,cut,upper))
        m,cut,upper=max(affordable)
        prefix=sum(c['passMoves'][:cut]);tail=sum(c['passMoves'][cut:])
        assert tail<=upper
        prefixTV=sum(s['rankRowTV'] for b in bands for s in b['stages'] if s['index']<cut)
        assert prefix<=n*cut+prefixTV
        largest=max(bands,key=lambda b:F(b['returnPerNPass']))
        summary=dict(n=n,seed=c['seed'],cutM=m,cutIndex=cut,actualPrefixMoves=prefix,
                     actualTailMoves=tail,uniformTailUpper=upper,prefixRankTV=prefixTV,
                     prefixRankTVToWholeScans=str(F(prefixTV,c['scans'])),
                     prefixCostFraction=str(F(prefix,c['moves'])),
                     largestReturnPerNPass=largest['returnPerNPass'],selectedBand=largest['m'],
                     bands=bands)
        results.append(summary)
        print(json.dumps({k:v for k,v in summary.items() if k!='bands'}),flush=True)
    audit=dict(scope='Eight actual finite input histories and original-label boundary occupation; no uniform prefix upper.',
               completeFiniteHistories=len(results),actualStageChecks=total_stage_checks,
               originalRankRowCoordinates=total_coordinates,explicitLabelBoundaryCrossings=total_crossings,
               rows=results,dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (ROOT/'scratch-root-burst-finite-band-occupation-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
