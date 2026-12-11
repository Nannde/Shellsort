"""Exact rolling birth-color and local-window cut certificates.

The lower certificate uses only semigroup sets and binary chain compression.
Actual ranks are simulated separately to audit compatibility and old charges.
"""
import argparse
import itertools
import json
from pathlib import Path
from diagnose_agent_shared_birth_green_61 import gaps


def compress(mask,h):
    n=len(mask)
    out=bytearray(n)
    for r in range(min(h,n)):
        count=sum(mask[r::h])
        for a in range(count):
            out[r+a*h]=1
    return out


def insertion(x,h):
    moves=0
    for end in range(h,len(x)):
        value=x[end];pos=end
        while pos>=h and x[pos-h]>value:
            x[pos]=x[pos-h];pos-=h;moves+=1
        x[pos]=value
    return moves


def old_union(I,masks,h):
    n=len(I);m=len(masks)
    seen=[[0]*(m+1) for _ in range(min(h,n))]
    total=0
    for i in range(n-1,-1,-1):
        if not I[i]:continue
        color=m-sum(A[i] for _,_,A in masks)
        frequencies=seen[i%h]
        total+=sum(frequencies[:color])
        frequencies[color]+=1
    return total


def run_word(n,word,windows=(1,2,4,8),family='arbitrary'):
    S=bytearray(n);S[0]=1;sets=[S];birth=[len(word)+1]*n;birth[0]=0;greens=[]
    for j,h in enumerate(word,1):
        seen=[0]*min(h,n);G=0
        for u in range(n):
            if S[u]:seen[u%h]+=1
            else:G+=seen[u%h]
        nxt=S[:]
        for u in range(h,n):
            if nxt[u-h]:nxt[u]=1
        for u in range(n):
            if nxt[u]and not S[u]:birth[u]=j
        S=nxt;sets.append(S);greens.append(G)
    positions=sorted(range(n),key=lambda i:(birth[n-1-i],i))
    actual=[0]*n
    for rank,pos in enumerate(positions):actual[pos]=rank
    rankband=[birth[n-1-i] for i in positions]
    colors=birth[::-1]
    masks=[];details=[]
    maxwindow=max(windows,default=0)
    for j,h in enumerate(word):
        I=sets[j][::-1];cut=sum(I)
        for _,threshold,A in masks:
            assert A==bytearray(value<threshold for value in actual)
        old_cross=0
        seen=[[]for _ in range(min(h,n))]
        for i in range(n-1,-1,-1):
            if I[i]:
                old_cross+=sum(c<colors[i]for c in seen[i%h])
                seen[i%h].append(colors[i])
        local={str(w):old_union(I,[a for a in masks if j-a[0]<=w],h)for w in windows}
        old_actual=0
        old_seen=[[]for _ in range(min(h,n))]
        for i in range(n-1,-1,-1):
            if I[i]:
                old_actual+=sum(v<actual[i]for v in old_seen[i%h])
                old_seen[i%h].append(actual[i])
        for score in local.values():assert score<=old_cross<=old_actual
        color_moves=insertion(colors,h)
        actual_moves=insertion(actual,h)
        assert colors==[rankband[value]for value in actual]
        assert actual_moves==greens[j]+old_actual
        assert color_moves==greens[j]+old_cross
        details.append(dict(h=h,green=greens[j],actual=actual_moves,
                            rolling_birth=color_moves,old_cross=old_cross,
                            old_same=old_actual-old_cross,local_old=local))
        masks.append((j,cut,I))
        masks=[(s,t,compress(A,h))for s,t,A in masks if j-s<maxwindow]
    return dict(D=n,family=family,passes=len(word),green=sum(greens),
                actual=sum(p['actual']for p in details),
                rolling_birth=sum(p['rolling_birth']for p in details),
                old_cross=sum(p['old_cross']for p in details),
                old_same=sum(p['old_same']for p in details),
                local_old={str(w):sum(p['local_old'][str(w)]for p in details)for w in windows},
                perpass=details)


def main():
    p=argparse.ArgumentParser();p.add_argument('--max-k',type=int,default=11)
    p.add_argument('--audit',action='store_true');args=p.parse_args()
    if args.audit:
        count=stages=0
        for n in range(1,7):
            for length in range(5):
                for word in itertools.product(range(1,n+2),repeat=length):
                    row=run_word(n,word,windows=(1,2,4))
                    assert row['local_old']['4']==row['old_cross']
                    count+=1;stages+=length
        print(json.dumps(dict(words=count,stages=stages,all_checks_passed=True)))
        return
    rows=[]
    for k in range(6,args.max_k+1):
        for family in ('pratt','hibbard','union'):
            row=run_word(1<<k,gaps(1<<k,family),family=family)
            rows.append(row)
            print(json.dumps({key:value for key,value in row.items()if key!='perpass'}),flush=True)
    Path('scratch-agent-rolling-birthcuts-diagnostics-61.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
