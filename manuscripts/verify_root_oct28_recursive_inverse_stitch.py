"""Two-level ONE-original inverse/stitch oracle; small nonproduction parameters.

Every needed conjugated old order and isolated ordinary block is checked
exactly. The asymptotic GI parameter thresholds are proved separately.
"""
from pathlib import Path
import json


def places(H,B):
    ds=[];d=1
    while d<H:ds.append(d);d*=B
    return ds


def stages(N,B,R,rho):
    H=1<<(N-1).bit_length();c=1;out=[]
    while H>1:
        ds=places(H,B)
        out.append(dict(H=H,c=c,gaps=[H]+[H+c*d%H for d in ds[::-1]]))
        H=max(1,H//R)
        c=c*pow(rho-B,-1,H)%H if H>1 else 0
    out.append(dict(H=1,c=0,gaps=[1]))
    return out


def inverse_original(L,H,c,B,M,y,oldgaps):
    ds=[d for d in places(H,B) if H//d>=B]
    cinv=pow(c,-1,H)
    p=[0]+list(range(M-2,0,-1))+[M-1]
    def pi(i):
        u=cinv*i%H
        return i+sum((H+c*d%H)*(p[(u//d)%M]-(u//d)%M) for d in ds)
    checks=0
    for g in oldgaps:
        for i in range(H):
            assert pi(i+g)-pi(i)>=H
            checks+=1
    def value(i):
        at=pi(i);a,r=divmod(at,H)
        return a*H+y[r]
    raw=[value(i) for i in range(L)]
    ordered=sorted(raw);assert len(set(raw))==L
    rank={v:i for i,v in enumerate(ordered)}
    ordinary=[rank[v] for v in raw]
    D=max(abs(value(i)-i) for i in range(H))
    return ordinary,ordered,D,checks,len(ds)


def run(x,g,block_id=None):
    W=C=inside=0
    for root in range(g,len(x)):
        key=x[root];at=root
        while at>=g:
            C+=1
            if x[at-g]<key:break
            if block_id is not None:
                a=block_id[at];b=block_id[at-g]
                if a>=0 or b>=0:
                    assert a==b
                    inside+=1
            x[at]=x[at-g];at-=g;W+=1
        x[at]=key
    return W,C,max(0,len(x)-g),inside


def isolated_blocks(x,H,y,minimum_margin=0):
    N=len(x)
    pref=[-1]*(N+1);suff=[N]*(N+1)
    for i in range(N):pref[i+1]=max(pref[i],x[i])
    for i in range(N-1,-1,-1):suff[i]=min(suff[i+1],x[i])
    blocks=[]
    for a in range(0,N-H+1,H):
        if a<minimum_margin or a+H>N-minimum_margin:continue
        if x[a:a+H]==[a+v for v in y] and pref[a]<a and suff[a+H]>=a+H:
            blocks.append(a)
    return blocks


def main():
    N=65536;B=16;R=4;M=4;rho=15
    word=stages(N,B,R,rho)
    outer=next(i for i,s in enumerate(word) if s['H']==256)
    inner=next(i for i,s in enumerate(word) if s['H']==16)
    base=list(range(15,-1,-1))
    old_inner=[g for s in word[:inner] for g in s['gaps']]
    child,child_raw_order,childD,child_orders,child_digits=inverse_original(256,16,word[inner]['c'],B,M,base,old_inner)
    original_child=child[:]
    child_records=[];child_total=0;child_row=0;child_blocks=[]
    for si,s in enumerate(word):
        for g in s['gaps']:
            w,c,scan,_=run(child,g)
            if si<inner:assert w==0
            if si>outer:child_total+=w
            if si==inner:child_row+=w
            child_records.append(dict(stage=si,gap=g,moves=w,comparisons=c,scans=scan,state=child[:]))
        if si==inner:
            child_blocks=isolated_blocks(child,16,base)
            assert child_blocks
    assert child==list(range(256))
    old_outer=[g for s in word[:outer] for g in s['gaps']]
    x,raw_order,D,outer_orders,chosen=inverse_original(N,256,word[outer]['c'],B,M,original_child,old_outer)
    original=x[:]
    T=len(word[outer]['gaps']);Gamma=(4*T+2)*D+2*256
    W=C=S=rowW=futureW=internalW=statechecks=rawchecks=0
    blocks=[];block_id=None;record_index=0
    for si,s in enumerate(word):
        for g in s['gaps']:
            w,c,scan,wi=run(x,g,block_id)
            W+=w;C+=c;S+=scan
            if si<outer:assert w==0
            if si==outer:rowW+=w
            if si>outer:
                futureW+=w;internalW+=wi
                ref=child_records[record_index]
                assert ref['stage']==si and ref['gap']==g
                assert wi==len(blocks)*ref['moves']
                for a in blocks:
                    assert x[a:a+256]==[a+v for v in ref['state']]
                    statechecks+=256
            record_index+=1
        if si==outer:
            blocks=isolated_blocks(x,256,original_child,Gamma)
            assert blocks
            # Compare actual raw output too, before interpreting ordinary ranks.
            for a in blocks:
                for r in range(256):
                    assert raw_order[x[a+r]]==a+original_child[r]
                    rawchecks+=1
            block_id=[-1]*N
            for b,a in enumerate(blocks):block_id[a:a+256]=[b]*256
    assert x==list(range(N))
    K=len(blocks)
    inv=(M-2)*(M-3)//2
    assert rowW>=K*256*chosen*inv//M
    assert futureW>=K*child_total and internalW==K*child_total
    assert W>=K*(256*chosen*inv//M+child_total)
    out=dict(scope='ONE static two-level ordinary input, fixed original N-word, exact old conjugated orders and globally separated recursive child trajectories; small case outside P87 asymptotic parameter guards',
             N=N,B=B,R=R,M=M,rho=rho,selected_anchors=[256,16],actual_source_envelope=D,
             guard_using_actual_envelope=Gamma,protected_outer_blocks=K,
             protected_inner_blocks=len(child_blocks),old_order_phase_checks=outer_orders+child_orders,
             child_row_moves=child_row,child_same_suffix_moves=child_total,
             outer_row_moves=rowW,outer_suffix_moves=futureW,protected_suffix_moves=internalW,
             total_moves=W,total_comparisons=C,total_scans=S,
             exact_future_ordinary_block_values=statechecks,exact_raw_export_values=rawchecks,
             original_checksum=sum((i+1)*(v+1) for i,v in enumerate(original)))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out))


if __name__=='__main__':main()
