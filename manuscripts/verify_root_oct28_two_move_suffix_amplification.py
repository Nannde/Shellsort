"""Independent literal audit of an all-size, two-move cleanup amplification."""
from pathlib import Path
import json


def source(q):
    m=3*q
    A=[m-1,0]+list(range(m+1,2*m-1))
    B=list(range(1,m-1))+[2*m-1,m]
    return [v for pair in zip(A,B) for v in pair]


def one(a,g):
    a=list(a);W=C=B=R=0
    for i in range(g,len(a)):
        key=a[i];j=i;B+=1
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;W+=1
        if j<g:R+=1
        a[j]=key
    assert C==W+B-R
    return a,(W,C,B,R)


def word(a,gaps):
    costs=[0]*4
    for g in gaps:
        a,c=one(a,g);costs=[x+y for x,y in zip(costs,c)]
    return a,costs


def formula_y(q):
    out=list(range(6*q))
    for offset in (0,3*q):
        for t in range(q-1):
            i=offset+3*t+2
            out[i],out[i+1]=out[i+1],out[i]
    return out


def main():
    rows=[];pairs=0;tailchecks=0
    for q in list(range(1,61))+[80,120,180]:
        x=source(q);n=len(x)
        assert sorted(x)==list(range(n))
        entry,pc=word(x,[4,6]);assert entry==x and pc[0]==0
        y,c2=one(entry,2);assert c2[0]==2 and c2[3]==1
        z,c3=one(x,3);v,d3=one(y,3)
        assert z==[r for i in range(0,n,3) for r in (i+2,i+1,i)]
        assert v==formula_y(q)
        assert c3[0]==d3[0] and c3[3]==d3[3]
        _,c1=one(z,1);_,d1=one(v,1)
        assert c1[0]==6*q and d1[0]==2*(q-1)
        assert c1[3]==2 and d1[3]==0
        old,co=word(x,[4,6,2,3,1]);new,cn=word(x,[4,6,3,1])
        assert old==new==list(range(n))
        delta=[b-a for a,b in zip(co,cn)]
        assert delta[:3]==[4*q,1-2*q,2-6*q]
        assert sum(delta[:3])==3-4*q
        D=sum((x[i]<x[j])!=(y[i]<y[j]) for i in range(n) for j in range(i+1,n))
        X=D-c2[0];assert X==2*n-8
        refund=X-delta[0];assert refund==8*q-8
        _,directold=word(x,[4,6,2,1]);_,directnew=word(x,[4,6,1])
        if q>=2:assert directnew[0]-directold[0]==4
        # Paid block stitching on the SAME gap word; no independent maxima.
        if q<=12:
            original=x+[v+n for v in x]+[2*n,2*n+1]
            _,a=word(original,[4,6,2,3,1]);_,b=word(original,[4,6,3,1])
            assert b[0]-a[0]==8*q
            pairs+=1
            for r in range(6):
                padded=x+list(range(n,n+r))
                _,a=word(padded,[4,6,2,3,1]);_,b=word(padded,[4,6,3,1])
                assert [b[i]-a[i] for i in range(3)]==[4*q,1-2*q-r,2-6*q-r]
                tailchecks+=1
        rows.append(dict(q=q,N=n,prefix_W_C_B=pc[:3],cleanup_W_C_B=c2[:3],
                         baseline_W_C_B=co[:3],pruned_W_C_B=cn[:3],delta_W_C_B=delta[:3],
                         delta_TOTAL=sum(delta[:3]),cross_price=X,move_refund=refund))
    output=dict(status='PASS',whole_histories=2*len(rows),source_sizes=len(rows),
                stitched_checks=pairs,allN_tail_checks=tailchecks,rows=rows,
                scope='Explicit same-input deletion family, not all-word lower or competitive upper')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'}))


if __name__=='__main__':main()
