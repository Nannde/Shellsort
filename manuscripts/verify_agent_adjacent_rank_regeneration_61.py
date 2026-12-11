"""Small actual rank-lineage flux audit, not a universal growth experiment."""
import itertools,json
from pathlib import Path


def edges(x):
    p=[0]*len(x)
    for i,v in enumerate(x):p[v]=i
    return {t for t in range(len(x)-1) if p[t+1]<p[t]}


def event(x,i,j):
    a,b=x[i],x[j];assert a>b
    p=[0]*len(x)
    for k,v in enumerate(x):p[v]=k
    inside=lambda c: i<p[c]<j
    born=set()
    if b>0 and inside(b-1):born.add(b-1)
    if a+1<len(x) and inside(a+1):born.add(a)
    if a-b==1:dead={b}
    else:
        dead=set()
        if inside(b+1):dead.add(b)
        if inside(a-1):dead.add(a-1)
    old=edges(x);x[i],x[j]=b,a;new=edges(x)
    assert new-old==born and old-new==dead
    assert len(dead)<=2-(a-b==1) and len(born)<=2
    return len(born),len(dead),int(a-b==1)


def run(values,word,half=False,reverse=False):
    x=list(values);j0=len(edges(x));b=d=m1=w=0
    for h in word:
        oldj=len(edges(x));bb=dd=mm=ww=0
        if half:assert oldj==min(h,len(x)-h)
        for end in range(h,len(x)):
            k=end
            while k>=h and x[k-h]>x[k]:
                eb,ed,em=event(x,k-h,k)
                bb+=eb;dd+=ed;mm+=em;ww+=1;k-=h
        newj=len(edges(x))
        assert dd-bb==oldj-newj
        assert oldj-newj+bb+mm<=2*ww
        if half:
            assert ww==min(h,len(x)-h) and mm==ww
            assert bb==min(h-1,len(x)-h+1)
        if reverse:assert bb==0
        b+=bb;d+=dd;m1+=mm;w+=ww
    assert x==list(range(len(x))) and d-b==j0 and j0+b+m1<=2*w
    if m1==w:assert w==j0+b
    return dict(J0=j0,B=b,D=d,M1=m1,W=w)


def main():
    swaps=assignments=trajectories=0
    for n in range(2,7):
        for p in itertools.permutations(range(n)):
            for i in range(n):
                for j in range(i+1,n):
                    if p[i]>p[j]:event(list(p),i,j);swaps+=1
            words={(1,),tuple(range(n-1,0,-1)),tuple(range(2,n))+(1,)}
            if n<=5:
                words.update(tuple(q)+(1,) for q in itertools.permutations(range(2,n)))
            for word in words:run(p,word);trajectories+=1
            assignments+=1
    for n in range(2,65):
        word=tuple(range(n-1,0,-1))
        r=run(tuple(range(n-1,-1,-1)),word,reverse=True)
        assert r['W']==n//2 and r['J0']+r['M1']==2*r['W']
        if n%2==0:
            k=n//2
            p=tuple(range(k,n))+tuple(range(k))
            r=run(p,word,half=True)
            assert r['W']==k*k and r['J0']==1 and r['B']==k*k-1
    x=[1,3,2,0,4];y=[1,3,4,0,2]
    assert edges(x)==edges(y)=={0,2}
    assert x[0]<x[2] and y[0]<y[2]
    assert x[1]==y[1]==3 and x[3]==y[3]==0
    bx,dx,mx=event(x,1,3);by,dy,my=event(y,1,3)
    assert bx==0 and by==1
    result=dict(permutation_assignments=assignments,exact_inverted_swap_vectors=swaps,
                completepass_trajectories=trajectories,reverse_sizes=63,halfrotation_sizes=32,
                all_checks_passed=True)
    Path('scratch-agent-adjacent-rank-regeneration-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
