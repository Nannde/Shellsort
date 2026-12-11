"""Fresh exact mixed-radix arbitrary-mask and literal finite AO checks."""
from itertools import product
from collections import Counter
from pathlib import Path
from random import Random
import json


def digits(H,B):
    ds=[]; bs=[]; d=1
    while d<H:
        ds.append(d); bs.append(min(B,H//d)); d*=B
    return ds,bs


def plan(Hs,B):
    result=[None]*len(Hs); ds,_=digits(Hs[-1],B)
    result[-1]={d:2*Hs[-1] for d in ds}
    for s in range(len(Hs)-2,-1,-1):
        ds,_=digits(Hs[s],B)
        result[s]={d:2*(Hs[s]+d)-result[s+1].get(d,2*d) for d in ds}
    return result


def field(H,B,gamma):
    ds,bs=digits(H,B); C=sum(gamma[d]*(b-1) for d,b in zip(ds,bs))//2
    return [r+C-sum(gamma[d]*((r//d)%b) for d,b in zip(ds,bs)) for r in range(H)]


def periodic_pass(values,g):
    P=len(values); D=max(abs(v-i) for i,v in enumerate(values)); out=[None]*P; W=0
    def val(i): return values[i%P]+P*(i//P)
    for i,a in enumerate(values):
        right=left=0
        for k in range(1,2*D//g+2):
            right+=a>val(i+k*g); left+=val(i-k*g)>a
        W+=right; dest=i+g*(right-left)
        assert out[dest%P] is None
        out[dest%P]=a-P*(dest//P)
    return out,W


def check_masks(B,Hs,totals):
    plans=plan(Hs,B)
    for s,H in enumerate(Hs[:-1]):
        ds,bs=digits(H,B); upper=plans[s]; lower={d:plans[s+1].get(d,2*d) for d in ds}
        assert 2<=H//Hs[s+1]<=B//2
        for mask in product(range(2),repeat=len(ds)):
            gamma={d:(lower[d] if mask[j] else upper[d]) for j,d in enumerate(ds)}
            assert all(B*gamma[ds[j]]>=gamma[ds[j+1]] for j in range(len(ds)-1))
            values=field(H,B,gamma)
            for j,d in enumerate(ds):
                if mask[j]: continue
                out,w=periodic_pass(values,H+d)
                changed=gamma.copy(); changed[d]=lower[d]
                assert out==field(H,B,changed)
                assert w==H*(bs[j]-1)//2
                totals.update(mask_passes=1,mask_moves=w)
        endpoint=field(H,B,lower); out,w=periodic_pass(endpoint,Hs[s+1])
        expected=field(Hs[s+1],B,plans[s+1])
        assert out==[expected[r%len(expected)]+len(expected)*(r//len(expected)) for r in range(H)]
        totals.update(anchor_reductions=1,anchor_moves=w,partial_rows=bs[-1]<B)


def check_histories(B,Hs,totals):
    plans=plan(Hs,B); P=Hs[0]; rng=Random(281028)
    for trial in range(10):
        values=field(P,B,plans[0]); rowmoves=0
        for s,H in enumerate(Hs[:-1]):
            if s==0:
                out,w=periodic_pass(values,H); assert w==0; values=out
            ds,bs=digits(H,B); rng.shuffle(ds)
            for d in ds:
                values,w=periodic_pass(values,H+d); rowmoves+=w
            values,w=periodic_pass(values,Hs[s+1])
            expected=field(Hs[s+1],B,plans[s+1])
            assert values==[expected[r%len(expected)]+len(expected)*(r//len(expected)) for r in range(P)]
        expectedrows=P*sum(sum(b-1 for b in digits(H,B)[1]) for H in Hs[:-1])//2
        assert rowmoves==expectedrows
        values,w=periodic_pass(values,1)
        assert values==list(range(P))
        totals.update(arbitrary_order_histories=1,arbitrary_order_row_moves=rowmoves)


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


def finite_history(B,Hs,totals):
    plans=plan(Hs,B); P=Hs[0]; values=field(P,B,plans[0])
    ds,bs=digits(P,B); D=sum(plans[0][d]*(b-1) for d,b in zip(ds,bs))//2
    requests=[(2*P+d,'old') for d in ds]+[(P,'anchor')]
    for s,H in enumerate(Hs[:-1]):
        order=digits(H,B)[0]
        if s%2: order=order[::-1]
        requests += [(H+d,'offset') for d in order]+[(Hs[s+1],'anchor')]
    requests.append((1,'tail')); T=len(requests); N=P*((64*D*(T+1)+32*P+P-1)//P)
    original=[values[i%P]+P*(i//P) for i in range(N)]
    ordered=sorted(original); ranks={v:i for i,v in enumerate(ordered)}; x=[ranks[v] for v in original]
    assert len(ranks)==N
    W=C=S=rowW=0
    for t,(g,kind) in enumerate(requests):
        out,pw=periodic_pass(values,g); w,c,s=literal_pass(x,g)
        W+=w; C+=c; S+=s
        if kind=='old': assert w==pw==0
        if kind=='offset': rowW+=w
        margin=4*D*(t+1)
        for i in range(margin,N-margin):
            assert ordered[x[i]]==out[i%P]+P*(i//P)
            totals['finite_bulk_checks']+=1
        values=out
    assert x==list(range(N))
    lower=N*sum(sum(b-1 for b in digits(H,B)[1]) for H in Hs[:-1])/4
    assert rowW>=lower
    totals.update(finite_histories=1,finite_passes=T,finite_moves=W,finite_row_moves=rowW,finite_comparisons=C,finite_scans=S)
    return dict(B=B,Hs=Hs,N=N,D=D,passes=T,moves=W,row_moves=rowW,comparisons=C,scans=S)


def main():
    totals=Counter(); rows=[]
    for B,Hs in [(4,[64,32,16,8,4]),(8,[128,32,16,4]),(8,[64,32,8,4]),(16,[64,16,8]),(16,[256,32,8]),(32,[256,32,4])]:
        check_masks(B,Hs,totals); check_histories(B,Hs,totals)
    for B,Hs in [(4,[16,8,4]),(8,[16,8,2])]:
        rows.append(finite_history(B,Hs,totals))
    for h in range(256,200000):
        t=(h.bit_length()-1)//4
        if not t: continue
        B=1<<t; m=(h+t-1)//t
        ratio=m/(64*B*B)
        if ratio<4: continue
        r=(int(ratio).bit_length()-1)//2
        if r>=1:
            assert (1<<r)<=B//2
            totals['actual_SC_ratio_parameters']+=1
    result=dict(scope='AO arbitrary mixed masks, arbitrary full row permutations, exact split anchors, and finite ordinary original histories; no old verifier imports.',totals=dict(totals),finite_histories=rows)
    Path('scratch-agent-oct28-lower-plateau-arbitrary-order-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),finite_cases=len(rows))))


if __name__=='__main__': main()
