"""Strict decreasing dyadic k3/k4 law and two equivalent insertion kernels.

Run from package root: python implementation/dyadic.py4096 --demo --seed281028
Ideal theorem: independent exact uniform randbelow. A PRNG seed provides
reproducibility only, not certification of its fixed-word INPUT mean.
"""
import argparse
import json
import random
import secrets
from pathlib import Path


def subset(population, size, randbelow):
    chosen=set()
    for j in range(population-size,population):
        x=randbelow(j+1)
        chosen.add(j if x in chosen else x)
    return chosen


def schedule(n,k=3,seed=None,randbelow=None):
    if n<0 or k not in (3,4):raise ValueError('n>=0 and k in{3,4} required')
    if n<2:return []
    if randbelow is None:
        randbelow=secrets.randbelow if seed is None else random.Random(seed).randrange
    word=[];h=(n-1)//2
    while h>=2:
        first=h+(h%2==0);count=(2*h-first+1)//2
        word.extend(sorted((first+2*i for i in subset(count,min(k,count),randbelow)),reverse=True))
        h//=2
    word.append(1)
    assert all(0<g<n for g in word) and all(a>b for a,b in zip(word,word[1:]))
    return word


def sort_count(values,word,guarded=True,less=lambda a,b:a<b,trace=False):
    a=list(values);W=C=B=Z=F=R=0;comparisons=[]
    def compare(left,right):
        nonlocal C
        C+=1
        answer=less(left,right)
        if trace:comparisons.append((left,right,answer))
        return answer
    for g in word:
        if not 0<g<len(a):raise ValueError('illegal gap')
        for i in range(g,len(a)):
            B+=1
            if guarded and not compare(a[i],a[i-g]):Z+=1;continue
            key=a[i];j=i;moved=False;failed=False
            if guarded:
                a[j]=a[j-g];j-=g;W+=1;moved=True
            while j>=g:
                if not compare(key,a[j-g]):failed=True;break
                a[j]=a[j-g];j-=g;W+=1;moved=True
            a[j]=key
            if not moved:Z+=1
            elif failed:F+=1
            if not failed:R+=1
    assert C-W==Z+F and B==Z+F+R
    result=dict(W=W,C=C,B=B,TOTAL=W+C+B,Z=Z,F=F,R=R,
                source_object_transfers=W+2*((B-Z) if guarded else B))
    if trace:result['comparison_trace']=comparisons
    return a,result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int);parser.add_argument('--k',type=int,choices=(3,4),default=3)
    parser.add_argument('--seed',type=int);parser.add_argument('--demo',action='store_true')
    parser.add_argument('--output',type=Path);args=parser.parse_args()
    word=schedule(args.n,args.k,args.seed)
    result=dict(n=args.n,k=args.k,seed=args.seed,gaps=word,passes=len(word),scans=sum(args.n-g for g in word),
                scope='randomWORD theorem; fixedseed is not certified INPUT-mean minimizer')
    if args.demo:
        original=list(range(args.n));random.Random(20261028).shuffle(original)
        a,c=sort_count(original,word,True);b,d=sort_count(original,word,False)
        assert a==b==sorted(original) and all(c[key]==d[key] for key in ('W','C','B','Z','F','R'))
        result['guarded']=c;result['standard']=d
    output=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(output,encoding='utf8')
    print(output)


if __name__=='__main__':main()
