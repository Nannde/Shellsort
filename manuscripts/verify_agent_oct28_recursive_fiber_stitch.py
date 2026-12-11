"""Independent two-level ordinary inverse recursion and guarded suffix isolation.

Small mechanics oracle only: R4/M4 is outside GI's sufficient production
guard. Every relevant original old order is checked directly instead.
"""
from pathlib import Path
import json


B=16;R=4;M=4;N=262144;TOPC=N-1
P=[0,2,1,3]


def word():
    stages=[];H=N;c=TOPC
    while H>=1:
        ds=[];d=1
        while d<H:ds.append(d);d*=B
        stages.append(dict(H=H,c=c,gaps=[H]+[H+c*d%H for d in ds[::-1]]))
        if H==1:break
        H//=R;c=(-c)%H if H>1 else 0
    return stages


STAGES=word()


def inverse(L,H,y):
    stage=next(s for s in STAGES if s['H']==H);c=stage['c'];inv=pow(c,-1,H)
    ds=[];d=1
    while B*d<=H:ds.append(d);d*=B
    raw=[]
    for i in range(L):
        u=inv*i%H;dest=i
        for d in ds:
            z=u//d%M;dest+=(H+c*d%H)*(P[z]-z)
        quotient,residue=divmod(dest,H)
        raw.append(quotient*H+y[residue])
    order=sorted(range(L),key=lambda i:raw[i]);assert len(set(raw))==L
    ranks=[0]*L
    for a,i in enumerate(order):ranks[i]=a
    return ranks,raw,len(ds)


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))


def insertion(a,g,protected=None,stats=None):
    w=c=0;blockfees={b:0 for b in protected} if protected is not None else None
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            c+=1
            if a[j-g]<key:break
            if protected is not None:
                left=(j-g)//256;right=j//256
                if left in protected or right in protected:
                    assert left==right
                    blockfees[left]+=1
                    stats['protected_actual_exchanges']+=1
            a[j]=a[j-g];j-=g;w+=1
        a[j]=key
    return w,c,max(0,len(a)-g),blockfees


def global_separated_blocks(a,H,y):
    n=len(a);prefix=[];mx=-1
    for x in a:prefix.append(mx);mx=max(mx,x)
    suffix=[0]*n;mn=n
    for i in range(n-1,-1,-1):suffix[i]=mn;mn=min(mn,a[i])
    good=[]
    for start in range(0,n-H+1,H):
        if a[start:start+H]!=[start+x for x in y]:continue
        if prefix[start]<start and suffix[start+H-1]>=start+H:good.append(start//H)
    return good


def main():
    stats=dict(original_old_orders_checked=0,child_actual_passes=0,child_actual_moves=0,
               top_actual_passes=0,top_actual_moves=0,top_actual_comparisons=0,top_actual_scans=0,
               protected_endpoint_values=0,protected_suffix_trace_values=0,
               protected_actual_exchanges=0)
    child,childraw,jchild=inverse(256,16,list(range(16)))
    assert jchild==1
    child_state=child[:];child_records=[];child_selected_fee=0;child_before=True
    for stage in STAGES:
        if stage['H']>16:
            for g in stage['gaps']:
                assert held(child,g);stats['original_old_orders_checked']+=1
        stagefee=0
        for g in stage['gaps']:
            w,c,s,_=insertion(child_state,g);stagefee+=w
            stats['child_actual_passes']+=1;stats['child_actual_moves']+=w
        if stage['H']==16:
            child_selected_fee=stagefee
            goodchild=global_separated_blocks(child_state,16,list(range(16)))
            assert goodchild and child_selected_fee>0
        child_records.append(dict(H=stage['H'],moves=stagefee))
    assert child_state==sorted(child_state)
    top,raw,jtop=inverse(N,256,child)
    assert jtop==2
    for stage in STAGES:
        if stage['H']<=256:break
        for g in stage['gaps']:
            assert held(top,g);stats['original_old_orders_checked']+=1
    H=256;m=2;D=H*(1+2*m*M);T=m+1;Gamma=(4*T+2)*D+2*H
    protected=set(range((Gamma+H-1)//H,(N-Gamma)//H))
    assert len(protected)==544
    a=top[:];reference=child[:];outer_done=False;records=[]
    child_expected_fee=0;actual_protected_fee={b:0 for b in protected}
    for stage in STAGES:
        stagefee=0;stagecomp=0;stagescan=0
        for g in stage['gaps']:
            if outer_done:
                rw,_,_,_=insertion(reference,g);child_expected_fee+=rw
                w,c,s,fees=insertion(a,g,protected,stats)
                for block,fee in fees.items():
                    assert fee==rw
                    actual_protected_fee[block]+=fee
                for block in protected:
                    start=block*H
                    assert a[start:start+H]==[start+x for x in reference]
                    stats['protected_suffix_trace_values']+=H
            else:w,c,s,_=insertion(a,g)
            stagefee+=w;stagecomp+=c;stagescan+=s
            stats['top_actual_passes']+=1
        if stage['H']==256:
            assert stagefee>=len(protected)*H*jtop//M
            goodtop=set(global_separated_blocks(a,H,child))
            assert protected<=goodtop
            stats['protected_endpoint_values']+=len(protected)*H
            outer_done=True
        if stage['H']>256:assert stagefee==0
        records.append(dict(H=stage['H'],moves=stagefee,comparisons=stagecomp,scans=stagescan))
        stats['top_actual_moves']+=stagefee
        stats['top_actual_comparisons']+=stagecomp
        stats['top_actual_scans']+=stagescan
    assert a==sorted(a) and reference==sorted(reference)
    assert all(x==child_expected_fee for x in actual_protected_fee.values())
    assert child_expected_fee==stats['child_actual_moves']
    result=dict(scope='Independent TWO-level one-original ordinary recursion, exact actual old orders and protected suffix traces; R4/M4 is outside formal asymptotic sufficient guard',
                parameters=dict(N=N,B=B,R=R,M=M,top_unit=TOPC,checkpoints=[256,16],
                                outer_D=D,outer_Gamma=Gamma,protected_outer_blocks=len(protected)),
                counts=stats,child_selected_row_fee=child_selected_fee,
                child_actual_protected_blocks=goodchild,child_total_moves=child_expected_fee,
                child_rows=child_records,top_rows=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],parameters=result['parameters'],counts=stats,
                         child_selected_row_fee=child_selected_fee,child_total_moves=child_expected_fee,
                         child_actual_protected_blocks=len(goodchild))))


if __name__=='__main__':main()
