"""Exact first-violation union score on canonical birth inputs."""
import argparse
import json
from pathlib import Path
from diagnose_agent_shared_birth_green_61 import gaps


def run(n,family):
    word=gaps(n,family)
    return run_word(n,word,family)


def run_word(n,word,family='arbitrary'):
    S=bytearray(n);S[0]=1;birth=[len(word)+1]*n;birth[0]=0;gamma=[]
    for t,h in enumerate(word,1):
        count=[0]*h;G=0
        for u in range(n):
            r=u%h
            if S[u]:count[r]+=1
            else:G+=count[r]
        T=S[:]
        for u in range(h,n):
            if T[u-h]:T[u]=1
        for u in range(n):
            if T[u]and not S[u]:birth[u]=t
        S=T;gamma.append(G)
    order=sorted(range(n),key=lambda i:(birth[n-1-i],i));x=[0]*n
    for r,i in enumerate(order):x[i]=r
    original=x[:]
    # First binary violations need only adjacent physical gap comparisons.
    tau=[len(word)]*n;nextfree=list(range(n+1))
    def find(a):
        while nextfree[a]!=a:
            nextfree[a]=nextfree[nextfree[a]];a=nextfree[a]
        return a
    for t,h in enumerate(word):
        for i in range(n-h):
            a,b=original[i],original[i+h]
            if a>b:
                k=find(b+1)
                while k<=a:
                    tau[k]=t;nextfree[k]=find(k+1);k=find(k)
    # Sparse-table range maximum of boundary times.
    table=[tau]
    width=2
    while width<=n:
        prev=table[-1];half=width//2
        table.append([max(prev[i],prev[i+half])for i in range(n-width+1)])
        width*=2
    union=[0]*len(word)
    for i,a in enumerate(original):
        for j in range(i+1,n):
            b=original[j]
            if a<=b:continue
            length=a-b;k=length.bit_length()-1;w=1<<k
            t=max(table[k][b+1],table[k][a-w+1])
            if t<len(word)and (j-i)%word[t]==0:union[t]+=1
    actual=[]
    for h,G,C in zip(word,gamma,union):
        moves=0
        for end in range(h,n):
            value=x[end];pos=end
            while pos>=h and x[pos-h]>value:
                x[pos]=x[pos-h];pos-=h;moves+=1
            x[pos]=value
        assert moves>=max(G,C)
        actual.append(moves)
    return dict(D=n,family=family,passes=len(word),sum_green=sum(gamma),
                sum_union=sum(union),birth_actual=sum(actual),
                union_minus_green=sum(union)-sum(gamma),
                old_queue=sum(actual)-sum(gamma),
                perpass=[dict(h=h,green=G,union=C,actual=M)for h,G,C,M in zip(word,gamma,union,actual)])


def main():
    p=argparse.ArgumentParser();p.add_argument('--max-k',type=int,default=11)
    args=p.parse_args();rows=[]
    for k in range(2,args.max_k+1):
        for family in ('pratt','hibbard','union'):
            row=run(1<<k,family);rows.append(row)
            print(json.dumps({key:value for key,value in row.items()if key!='perpass'}),flush=True)
    Path('scratch-agent-firstviolation-birth-diagnostics-61.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':main()
