"""Fresh actual Gray graph probe; no frozen imports or writes."""
from itertools import combinations, permutations
from random import Random

def gray(n):
    if n == 1: return [0]
    z = gray(n//2)
    return [2*x for x in z]+[2*x+1 for x in z[::-1]]

def word(m):
    return [(i,j) for d in gray(2*m) for i in range(m)
            if 0 <= (j:=i+d-m+1) < m]

def graph(src, edges, m):
    a=list(src); h=[0]*m; log=[]
    for i,j in edges:
        if a[i] > a[m+j]:
            log.append((i,j,a[i],a[m+j]))
            a[i],a[m+j]=a[m+j],a[i]
            h[i] |= 1<<j
    return h,log

def cycle6(h,m):
    for rows in combinations(range(m),3):
        a,b,c=(h[i] for i in rows)
        ab=a&b&~c; ac=a&c&~b; bc=b&c&~a
        if ab and ac and bc:
            return rows,tuple((v&-v).bit_length()-1 for v in (ab,ac,bc))

if __name__=='__main__':
    rng=Random(19102631)
    for m in (2,4,8,16):
        edges=word(m); count=0
        if m <= 4: sources=permutations(range(2*m))
        else:
            def samples():
                for _ in range(50000):
                    a=list(range(2*m));rng.shuffle(a);yield a
            sources=samples()
        for src in sources:
            h,log=graph(src,edges,m); count+=1
            c=cycle6(h,m)
            if c:
                print(dict(status='actual_C6',m=m,input=list(src),cycle=c,
                           graph=h,events=log),flush=True)
                raise SystemExit
        print(dict(status='no_C6_in_probe',m=m,inputs=count),flush=True)
