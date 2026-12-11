"""Actual adjacent-rank coalescence witnesses for conditional endpoint rigidity."""
from itertools import permutations
from pathlib import Path
import json


def semigroups(n):
    for mask in range(1,1<<n,2):
        s={i for i in range(n) if mask>>i&1}
        if all(a+b>=n or a+b in s for a in s for b in s):yield s


def run(source,word):
    a=list(source);w=c=b=0
    for h in word:
        for i in range(h,len(a)):
            v,j=a[i],i;b+=1
            while j>=h:
                c+=1
                if a[j-h]<v:break
                a[j]=a[j-h];j-=h;w+=1
            a[j]=v
    return tuple(a),(w,c,b)


def adjacent_pair(n,s,h):
    # All strict predecessors of h form a downset excluding site0.
    before=sorted(i for i in range(h) if h-i in s)
    assert 0 not in before
    rest=[i for i in range(n) if i not in set(before)|{0,h}]
    order=before+[0,h]+rest
    x=[0]*n
    for rank,i in enumerate(order):x[i]=rank
    y=x[:];y[0],y[h]=y[h],y[0]
    assert abs(x[0]-x[h])==1
    for a in (x,y):
        assert all(a[i]<a[i+d] for d in s if d for i in range(n-d))
    return tuple(x),tuple(y)


def main():
    counts=dict(semigroups=0,pairs=0,targets=0,prefix_passes=0)
    examples=[]
    for n in range(2,13):
        for s in semigroups(n):
            counts['semigroups']+=1
            prefix=sorted(s-{0},reverse=True)
            for h in range(1,n):
                if h in s:continue
                x,y=adjacent_pair(n,s,h)
                px,xcost=run(x,prefix);py,ycost=run(y,prefix)
                assert px==x and py==y
                assert xcost==ycost==(0,sum(n-d for d in prefix),sum(n-d for d in prefix))
                hx,hxcost=run(x,[h]);hy,hycost=run(y,[h])
                assert hx==hy
                counts['pairs']+=1;counts['prefix_passes']+=2*len(prefix)
                for g in range(2,n):
                    if h%g==0:continue
                    gx,_=run(x,[g]);gy,_=run(y,[g])
                    assert gx!=gy
                    assert any(sorted(x[r::g])!=sorted(y[r::g]) for r in range(g))
                    counts['targets']+=1
                    if n==6 and s=={0,3} and h==5 and g==2:
                        examples.append(dict(n=n,prefix=prefix,g=g,h=h,x=x,y=y,
                                             after_h=hx,direct_x=gx,direct_y=gy,
                                             prefix_cost=xcost,h_cost_x=hxcost,h_cost_y=hycost))
    # Independently check full-map characterization for all short words at N<=5.
    counts['word_maps']=0
    from itertools import product
    for n in range(3,6):
        for s in semigroups(n):
            inputs=[x for x in permutations(range(n))
                    if all(x[i]<x[i+d] for d in s if d for i in range(n-d))]
            for g in range(2,n):
                desired=[run(x,[g])[0] for x in inputs]
                for length in range(4):
                    for word in product(range(1,n),repeat=length):
                        t=set(s);active=[]
                        for h in word:
                            if h in t:continue
                            active.append(h)
                            for d in range(h,n):
                                if d-h in t:t.add(d)
                        predicted=all(h%g==0 for h in active) and g in t
                        actual=all(run(x,word)[0]==z for x,z in zip(inputs,desired))
                        assert actual==predicted
                        counts['word_maps']+=1
    out=dict(status='PASS',counts=counts,examples=examples,
             scope='All-size theorem proved analytically; finite witnesses verify exact conditional endpoint criterion.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out))


if __name__=='__main__':main()
