"""All-N sparse-parent compilation, with exact paid scans and real insertion."""
from pathlib import Path
from random import Random
import json


def word(N):
    values=set();five=1
    while five<N:
        two=five
        while two<N:
            values.add(two)
            if 3*two<N:values.add(3*two)
            two*=2
        five*=5
    return sorted(values,reverse=True)


def cone_stats(N,factor):
    count=total=0;v=factor
    while v<N:
        width=((N-1)//v).bit_length()
        count+=width;total+=v*((1<<width)-1)
        v*=5
    return count,total


def run(a,g):
    W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return W,C,max(0,len(a)-g)


def check(N,mode,rng):
    sequence=word(N);seen=set();original=list(range(N))
    if mode=='reverse':original.reverse()
    elif mode=='random':rng.shuffle(original)
    a=original[:];W=C=S=0;parent_checks=degree_checks=0
    for g in sequence:
        parents=[4*(g//3),5*(g//3)] if g%3==0 else [2*g,3*g]
        assert all(p>g and (p>=N or p in seen) for p in parents)
        for p in parents:
            assert all(a[i]<a[i+p] for i in range(max(0,N-p)));parent_checks+=1
        if N<=128:
            degree=[0]*N
            for i in range(N):
                for j in range(i+g,N,g):
                    if a[i]>a[j]:degree[i]+=1;degree[j]+=1
            assert max(degree,default=0)<=(2 if g%3==0 else 1)
            degree_checks+=N
        w,c,s=run(a,g)
        assert w<=(N if g%3==0 else N//2)
        assert w<=c<=w+s and c>=s
        W+=w;C+=c;S+=s;seen.add(g)
    assert a==list(range(N))
    A,sa=cone_stats(N,1);B,sb=cone_stats(N,3)
    assert A+B==len(sequence)
    assert S==N*(A+B)-sa-sb
    if mode=='sorted':assert W==0 and C==S
    return dict(N=N,mode=mode,passes=len(sequence),moves=W,comparisons=C,scans=S,
                actual_parent_checks=parent_checks,entry_degree_checks=degree_checks)


def main():
    rng=Random(281134);cases=[]
    sizes=list(range(1,34))+[47,63,64,65,97,127,128,129,257,511,512,513,1025]
    for N in sizes:
        for mode in ['sorted','reverse','random']:cases.append(check(N,mode,rng))
    large=[]
    for bits in [32,64,128,256,512,1024]:
        for offset in [-1,23]:
            N=(1<<bits)+offset;A,sa=cone_stats(N,1);B,sb=cone_stats(N,3)
            scans=N*(A+B)-sa-sb
            assert A+B>=bits*bits//4
            assert 0<=sa+sb<=4*N*(bits+1)
            assert scans>0
            large.append(dict(log2_size_near=bits,offset=offset,passes=A+B,
                              exact_scan_bits=scans.bit_length(),
                              scope='Exact integer count, no giant array executed'))
    result=dict(scope='Explicit two-state 2/5 parent DAG has genuine all-input linear-per-pass bounds, but exact scans Theta(N log^2 N); not an improved asymptotic schedule.',
                ordinary_histories=len(cases),actual_parent_checks=sum(c['actual_parent_checks'] for c in cases),
                exact_entry_degree_checks=sum(c['entry_degree_checks'] for c in cases),
                cases=cases,large_symbolic_counts=large,failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k not in ['cases','large_symbolic_counts']}))
    print(json.dumps(cases[-3:]))


if __name__=='__main__':main()
