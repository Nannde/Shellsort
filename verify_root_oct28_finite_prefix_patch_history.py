"""Literal finite once-ranked patched source, old prefix and real final1."""
from pathlib import Path
import json
import verify_root_oct28_monotone_defect_transfer as md


def insertion(x,g):
    W=C=0
    for root in range(g,len(x)):
        key=x[root]; at=root
        while at>=g:
            C+=1
            if x[at-g]<key: break
            x[at]=x[at-g]; at-=g; W+=1
        x[at]=key
    return W,C,max(0,len(x)-g)


def main():
    B=8; H=512; R=2; c=1; depth=2; N=131072
    K,A,base=md.source(H,B,R,c,exact=True)
    allg=md.oldgaps(H,B,R,c,depth)
    patched=md.closure(base,K,allg)
    raw=[(K*i+patched[i%H],i) for i in range(N)]
    ordered=sorted(raw)
    ranks={key:i for i,key in enumerate(ordered)}
    x=[ranks[key] for key in raw]
    old=[]; lam=2*R+3-B
    for a in reversed(range(1,depth+1)):
        P=H*R**a; cold=pow(lam,a,P)*c%P
        old.append(P)
        old.extend(P+cold*d%P for d in md.places(P,B)[::-1])
    old.append(H)
    W=C=S=0; oldW=0
    records=[]
    for g in old:
        w,cc,ss=insertion(x,g)
        assert w==0
        W+=w; C+=cc; S+=ss; oldW+=w
        records.append(dict(gap=g,kind='actual_old_prefix',moves=w,comparisons=cc,scans=ss))
    v=patched[:]; z=[0]*H; D=max(base); checks=0; rowW=0
    for t,d in enumerate(md.places(H,B)[::-1],1):
        g=H+c*d%H
        v,z,periodW,_,_=md.pass_graph(v,z,K,g)
        w,cc,ss=insertion(x,g)
        margin=4*D*(t+1)
        assert 2*margin<N
        for i in range(margin,N-margin):
            assert ordered[x[i]]==(K*i+v[i%H],i+z[i%H])
            checks+=1
        W+=w; C+=cc; S+=ss; rowW+=w
        records.append(dict(gap=g,kind='current_row',moves=w,period_moves=periodW,comparisons=cc,scans=ss,bulk_margin=margin))
    w,cc,ss=insertion(x,1)
    W+=w; C+=cc; S+=ss
    records.append(dict(gap=1,kind='actual_final_sort',moves=w,comparisons=cc,scans=ss))
    assert x==list(range(N))
    output=dict(scope='literal finite ordinary input obtained by once ranking full-prefix patched raw keys with original-index ties; all old,current,final passes paid',
                B=B,H=H,R=R,depth=depth,N=N,passes=len(records),moves=W,row_moves=rowW,
                comparisons=C,scans=S,bulk_key_and_original_id_checks=checks,
                old_prefix_moves=oldW,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2),encoding='utf8')
    print(json.dumps({k:v for k,v in output.items() if k!='records'}))


if __name__=='__main__': main()
