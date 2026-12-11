"""One all-prefix-held high-triangle source through every actual future stage."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('qo','scratch-agent-oct28-algebra-global-periodic-quantile-operator.py')
qo=importlib.util.module_from_spec(spec);spec.loader.exec_module(qo)


def run(B,m,c,stats):
    R=2;rho=7;lam=rho-B;H=B**m;P=H
    K=1
    while (rho+1)**K<B:K+=1
    assert H*R**(K-1)%(K*B)==0
    delta=H*R**(K-1)//(K*B)
    inv=pow(c,-1,H)
    v=[delta*sum(min((inv*i//B**j)%B,B-1-(inv*i//B**j)%B) for j in range(m)) for i in range(H)]
    ids=[0]*P;D=max(v)-min(v);initial=v[:]
    oldH=2*H;oldc=c*lam%oldH
    for k in range(1,3):
        gaps=[oldH];d=1
        while d<oldH:gaps.append(oldH+oldc*d%oldH);d*=B
        for g in gaps:
            nv,ni,w=qo.fullpass(v,ids,g)
            assert w==0 and nv==v and ni==ids
            stats['actual_inert_old_passes']+=1
        oldH*=R;oldc=oldc*lam%oldH
    assert oldH>D
    records=[];total=0
    while H>=1:
        ds=[];d=1
        while d<H:ds.append(d);d*=B
        row=[]
        for kind,g in [('anchor',H)]+[('offset',H+c*d%H) for d in ds[::-1]]:
            A,L=qo.robust_edges(v,g,g)
            v,ids,w=qo.fullpass(v,ids,g)
            row.append(dict(kind=kind,gap=g,moves=w,robust_margin=g,
                            robust_inversions=A,robust_max_outdegree=L))
            stats['actual_future_passes']+=1
            stats['actual_future_moves']+=w
        price=sum(x['moves'] for x in row);total+=price
        if not records:assert price==0 and v==initial
        records.append(dict(H=H,c=c,moves_per_period=price,height_span=max(v)-min(v),
                            mean_height_numerator=sum(v),mean_height_denominator=P,row=row))
        if H==1:break
        H=max(1,H//R);c=c*pow(lam,-1,H)%H if H>1 else 0
    assert all((v[i],ids[i])<(1+v[(i+1)%P],1+ids[(i+1)%P]) for i in range(P))
    stats['same_original_complete_histories']+=1
    return dict(B=B,m=m,R=R,rho=rho,K=K,delta=delta,initial_c=records[0]['c'],
                period=P,initial_height_span=D,records=records,
                total_moves_per_period=total,final_height=v,final_id_offsets=ids)


def finite_original(stats):
    N=131072;Hcurrent=1024;B=32;lam=7-B;P=Hcurrent;c_current=1;delta=32
    rawheight=[delta*sum(min((i//B**j)%B,B-1-(i//B**j)%B) for j in range(2)) for i in range(P)]
    raw=[i+rawheight[i%P] for i in range(N)]
    order=sorted(range(N),key=lambda i:(raw[i],i));rank=[0]*N
    for a,i in enumerate(order):rank[i]=a
    arr=list(range(N));H=Hcurrent;c=c_current
    while H<N:H*=2;c=c*lam%H
    v=rawheight[:];ids=[0]*P;records=[];started=False
    while H>=1:
        ds=[];d=1
        while d<H:ds.append(d);d*=B
        row=[]
        for g in [H]+[H+c*d%H for d in ds[::-1]]:
            w=comp=0
            for i in range(g,N):
                key=arr[i];j=i
                while j>=g:
                    comp+=1
                    if rank[arr[j-g]]<rank[key]:break
                    arr[j]=arr[j-g];j-=g;w+=1
                arr[j]=key
            if H>=Hcurrent:assert w==0
            if H<=Hcurrent:
                v,ids,_=qo.fullpass(v,ids,g)
                for i in range(N//4,3*N//4):
                    assert raw[arr[i]]==i+v[i%P]
                    assert arr[i]==i+ids[i%P]
                    stats['finite_bulk_value_id_checks']+=1
            row.append(dict(gap=g,moves=w,comparisons=comp,scans=max(0,N-g)))
            stats['finite_actual_passes']+=1;stats['finite_actual_moves']+=w
            stats['finite_actual_comparisons']+=comp;stats['finite_actual_scans']+=max(0,N-g)
        records.append(dict(H=H,c=c,row=row))
        if H==1:break
        H//=2;c=c*pow(lam,-1,H)%H if H>1 else 0
    assert arr==order
    assert max(v)-min(v)>0
    stats['finite_once_ranked_originals']+=1
    return dict(N=N,B=B,Hcurrent=Hcurrent,c_current=c_current,records=records,
                final_raw_height_span=max(v)-min(v),once_original_rank_sorted=True)


def main():
    stats=dict(same_original_complete_histories=0,actual_inert_old_passes=0,
               actual_future_passes=0,actual_future_moves=0)
    stats.update(finite_once_ranked_originals=0,finite_actual_passes=0,finite_actual_moves=0,
                 finite_actual_comparisons=0,finite_actual_scans=0,finite_bulk_value_id_checks=0)
    records=[]
    for B,m in ((32,2),(32,3),(64,2),(1024,1)):
        for c in (1,17):records.append(run(B,m,c,stats))
    finite=finite_original(stats)
    result=dict(scope='One exact HT original per case, old/current rows inert, then all later real rotating stages and gap1; one finite complete once-ranked realization; actual diagnostics only',counts=stats,records=records,finite=finite)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],counts=stats,
                         summary=[dict(B=x['B'],m=x['m'],c=x['initial_c'],delta=x['delta'],
                                       row_moves_per_key=[y['moves_per_period']/x['period'] for y in x['records']],
                                       span_over_H=[y['height_span']/y['H'] for y in x['records']],
                                       total=x['total_moves_per_period']/x['period']) for x in records])))


if __name__=='__main__':main()
