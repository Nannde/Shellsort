"""Independent actual inversion-partner audit for AF's all-radix history."""
from pathlib import Path
from collections import Counter
from itertools import permutations, product
from random import Random
import json


def coefficients(B,m):
    xs=[1]
    for l in range(1,m+1): xs.append(B**l+1-xs[-1])
    return [2*B**j*xs[m-j] for j in range(m)]


def field(B,gamma):
    P=B**len(gamma); C=(B-1)*sum(gamma)//2
    return [r+C-sum(c*((r//B**j)%B) for j,c in enumerate(gamma)) for r in range(P)]


def periodic_pass(values,g):
    """Count every actual finite-distance inversion partner of every key."""
    P=len(values); D=max(abs(v-i) for i,v in enumerate(values)); out=[None]*P; W=0
    def val(i): return values[i%P]+P*(i//P)
    for i,a in enumerate(values):
        right=left=0
        for k in range(1,2*D//g+2):
            right+=a>val(i+k*g); left+=val(i-k*g)>a
        W+=right
        dest=i+g*(right-left)
        assert out[dest%P] is None
        out[dest%P]=a-P*(dest//P)
    assert all(v is not None for v in out)
    return out,W


def word(B,m):
    return [(B**s,'anchor',s) if j==-1 else (B**s+B**j,'offset',j)
            for s in range(m,0,-1) for j in [-1]+list(range(s-1,-1,-1))]+[(1,'anchor',0)]


def periodic_history(B,m,totals):
    P=B**m; gamma=coefficients(B,m); values=field(B,gamma); total=0
    assert len({v%P for v in values})==P
    for t,(g,kind,j) in enumerate(word(B,m)):
        out,w=periodic_pass(values,g)
        if kind=='anchor':
            if t==0: assert g==P and w==0
            else:
                assert gamma[-1]==2*g; gamma.pop()
                assert w==P*(B-1)//2
        else:
            H=g-B**j
            assert gamma[j]>g and gamma[j]<=2*H
            gamma[j]=2*g-gamma[j]
            assert w==P*(B-1)//2
        expect=field(B,gamma)
        assert out==[expect[r%len(expect)]+len(expect)*(r//len(expect)) for r in range(P)]
        total+=w; values=out; totals['periodic_passes']+=1
    assert total==P*(B-1)*m*(m+3)//4
    assert values==list(range(P))
    totals.update(periodic_histories=1,periodic_moves=total)
    return dict(B=B,m=m,P=P,moves=total,fee_per_key=total/P)


def literal_pass(x,g):
    W=C=0
    for root in range(g,len(x)):
        at=root; key=x[at]
        while at>=g:
            C+=1
            if x[at-g]<key: break
            x[at]=x[at-g]; at-=g; W+=1
        x[at]=key
    return W,C,max(0,len(x)-g)


def finite_history(B,m,totals):
    P=B**m; gamma=coefficients(B,m); periodic=field(B,gamma)
    D=(B-1)*sum(gamma)//2
    requests=[(2*P+B**j,'old',j) for j in range(m-1,-1,-1)]+word(B,m)
    L=len(requests); R=4*D*(L+1)+2*B*P
    N=P*((8*R+8*P+P-1)//P)
    raw=[periodic[i%P]+P*(i//P) for i in range(N)]
    ordered=sorted(raw); rank={v:i for i,v in enumerate(ordered)}
    assert len(rank)==N
    x=[rank[v] for v in raw]; W=C=S=0; active=0; passrows=[]
    for t,(g,kind,j) in enumerate(requests):
        out,pw=periodic_pass(periodic,g)
        w,c,s=literal_pass(x,g); W+=w; C+=c; S+=s
        if kind=='old': assert w==pw==0
        if pw:
            assert w>=N*(B-1)/4
            active+=1
        margin=4*D*(t+1)
        for i in range(margin,N-margin):
            assert ordered[x[i]]==out[i%P]+P*(i//P)
            totals['finite_bulk_checks']+=1
        periodic=out
        passrows.append(dict(gap=g,kind=kind,moves=w,comparisons=c,scans=s,periodic_moves=pw))
    assert x==list(range(N))
    assert active==m*(m+3)//2
    assert 8*W>=N*(B-1)*m*(m+3)
    totals.update(finite_histories=1,finite_passes=L,finite_moves=W,finite_comparisons=C,finite_scans=S)
    return dict(B=B,m=m,P=P,D=D,R=R,N=N,moves=W,comparisons=C,scans=S,passes=passrows)


def arbitrary_masks(B,s,totals):
    H=B**s; U=coefficients(B,s)
    L=[2*(H+B**j)-U[j] for j in range(s)]
    for mask in product(range(2),repeat=s):
        gamma=[L[j] if mask[j] else U[j] for j in range(s)]
        values=field(B,gamma)
        for j in range(s):
            if mask[j]: continue
            out,w=periodic_pass(values,H+B**j)
            after=gamma[:]; after[j]=L[j]
            assert out==field(B,after)
            assert w==H*(B-1)//2
            totals.update(arbitrary_mask_passes=1,arbitrary_mask_moves=w)


def arbitrary_orders(B,m,totals):
    P=B**m; rng=Random(281027)
    for trial in range(8):
        values=field(B,coefficients(B,m)); W=0
        for s in range(m,0,-1):
            H=B**s; order=list(range(s)); rng.shuffle(order)
            for g in [H]+[H+B**j for j in order]:
                values,w=periodic_pass(values,g); W+=w
        values,w=periodic_pass(values,1); W+=w
        assert values==list(range(P))
        assert W==P*(B-1)*m*(m+3)//4
        totals['arbitrary_order_histories']+=1


def main():
    totals=Counter(); prows=[]; frows=[]
    for B,m in [(2,1),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(3,1),(3,2),(3,3),(3,4),(4,2),(4,3),(4,4),(5,2),(5,3),(6,2),(7,2),(8,2),(8,3),(9,2),(10,2),(16,2)]:
        prows.append(periodic_history(B,m,totals))
    for B,m in [(2,3),(3,2),(4,2),(5,2)]:
        frows.append(finite_history(B,m,totals))
    for B,s in [(2,5),(3,3),(4,3),(5,2),(8,2)]:
        arbitrary_masks(B,s,totals)
        arbitrary_orders(B,s,totals)
    result=dict(scope='AF exact all-radix fullword repeated activation, independently reconstructed from ALL actual inversion partners and real finite insertion.',totals=dict(totals),periodic_histories=prows,finite_histories=frows)
    Path('scratch-agent-oct28-lower-all-radix-fold-history-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),periodic_cases=len(prows),finite_cases=len(frows))))


if __name__=='__main__': main()
