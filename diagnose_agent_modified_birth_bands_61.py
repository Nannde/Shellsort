"""Modified birth-band inputs and protected internal-cost audit.

For Pratt the physical pass is a disjoint matching, enabling O(B*passes).
Use --audit only for a small exact semantic audit; no input optimization.
"""
import argparse
import itertools
import json
from pathlib import Path
from diagnose_agent_shared_birth_green_61 import gaps


def birth_data(n,word):
    S=bytearray(n);S[0]=1;sets=[S];birth=[len(word)+1]*n;birth[0]=0;gamma=[]
    for t,h in enumerate(word,1):
        seen=[0]*min(n,h);G=0
        for u in range(n):
            if S[u]:seen[u%h]+=1
            else:G+=seen[u%h]
        nxt=S[:]
        for u in range(h,n):
            if nxt[u-h]:nxt[u]=1
        for u in range(n):
            if nxt[u]and not S[u]:birth[u]=t
        S=nxt;sets.append(S);gamma.append(G)
    return sets,birth,gamma


def run(n,word,reverse=True,matching=False):
    sets,birth,gamma=birth_data(n,word)
    order=sorted(range(n),key=lambda i:(birth[n-1-i],-i if reverse else i))
    x=[0]*n;band=[]
    for rank,pos in enumerate(order):x[pos]=rank;band.append(birth[n-1-pos])
    restricted=x[:];groups={}
    for i in range(n):groups.setdefault(birth[n-1-i],[]).append(i)
    perpass=[]
    for j,h in enumerate(word,1):
        for t,positions in groups.items():
            if t>=j:
                assert {i for i,r in enumerate(x)if band[r]==t}==set(positions)
                assert all(x[i]==restricted[i]for i in positions)
        counts=dict(green=0,old=0,current=0,future=0)
        future_byband={}
        if not matching:
            for i in range(n):
                for l in range(i+h,n,h):
                    if x[i]<=x[l]:continue
                    a,b=band[x[i]],band[x[l]]
                    if a<j and b<j:counts['old']+=1
                    elif a==b:
                        assert a>=j
                        counts['current'if a==j else'future']+=1
                        future_byband[a]=future_byband.get(a,0)+1
                    else:
                        assert a==j and b<j
                        counts['green']+=1
        moves=0
        if matching:
            for i in range(n-h):
                l=i+h
                if x[i]<=x[l]:continue
                a,b=band[x[i]],band[x[l]]
                if a<j and b<j:counts['old']+=1
                elif a==b:
                    assert a>j  # Pratt current-band independent h-edges.
                    counts['future']+=1;future_byband[a]=future_byband.get(a,0)+1
                else:
                    assert a==j and b<j;counts['green']+=1
                x[i],x[l]=x[l],x[i];moves+=1
        else:
            for end in range(h,n):
                value=x[end];p=end
                while p>=h and x[p-h]>value:
                    x[p]=x[p-h];p-=h;moves+=1
                x[p]=value
        assert counts['green']==gamma[j-1]
        assert moves==sum(counts.values())
        protected=0
        for t,positions in groups.items():
            if t<j:continue
            chains={}
            for i in positions:chains.setdefault(i%h,[]).append(i)
            for chain in chains.values():
                values=[restricted[i]for i in chain]
                protected+=sum(a>b for p,a in enumerate(values)for b in values[p+1:])
                for i,r in zip(chain,sorted(values)):restricted[i]=r
        assert protected==counts['current']+counts['future']
        perpass.append(dict(h=h,actual=moves,protected=protected,
                            future_byband=future_byband,**counts))
    return dict(B=n,passes=len(word),green=sum(gamma),
                protected=sum(p['protected']for p in perpass),
                actual=sum(p['actual']for p in perpass),
                shared_lower=sum(gamma)+sum(p['protected']for p in perpass),
                perpass=perpass)


def pratt_fast(n):
    word=gaps(n,'pratt');_,birth,gamma=birth_data(n,word)
    order=sorted(range(n),key=lambda i:(birth[n-1-i],-i))
    x=[0]*n;band=[]
    for rank,pos in enumerate(order):x[pos]=rank;band.append(birth[n-1-pos])
    rows=[]
    for j,h in enumerate(word,1):
        cross=old=current=future=0
        for i in range(n-h):
            l=i+h
            if x[i]<=x[l]:continue
            a,b=band[x[i]],band[x[l]]
            if a<j and b<j:old+=1
            elif a==b:
                assert a>j;future+=1
            else:
                assert a==j and b<j;cross+=1
            x[i],x[l]=x[l],x[i]
        assert cross==gamma[j-1]
        rows.append(dict(h=h,green=cross,old=old,current=current,future=future,
                         actual=cross+old+future,protected=future))
    assert x==list(range(n))
    return dict(B=n,passes=len(word),green=sum(gamma),
                protected=sum(p['future']for p in rows),
                shared_lower=sum(gamma)+sum(p['future']for p in rows),
                actual=sum(p['actual']for p in rows),perpass=rows)


def main():
    p=argparse.ArgumentParser();p.add_argument('--audit',action='store_true')
    p.add_argument('--max-k',type=int,default=11);args=p.parse_args()
    if args.audit:
        words=stages=0
        for n in range(1,7):
            for length in range(4):
                for word in itertools.product(range(1,n+2),repeat=length):
                    row=run(n,word);words+=1;stages+=length
        for n in range(2,65):
            row=run(n,gaps(n,'pratt'),matching=True)
            fast=pratt_fast(n)
            assert all(row[k]==fast[k]for k in ('green','protected','actual','shared_lower'))
        for n in range(3,65):
            row=run(n,[n-1,1])
            assert row['green']==n-1 and row['protected']==(n-2)*(n-3)//2
            assert row['actual']==(n*n-3*n+4)//2
        print(json.dumps(dict(arbitrary_words=words,arbitrary_stages=stages,
                              pratt_fast_checks=63,cheap_family_checks=62,
                              all_checks_passed=True)));return
    rows=[]
    for k in range(3,args.max_k+1):
        row=pratt_fast(1<<k);rows.append(row)
        print(json.dumps({key:value for key,value in row.items()if key!='perpass'}),flush=True)
    Path('scratch-agent-modified-birth-bands-diagnostics-61.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
