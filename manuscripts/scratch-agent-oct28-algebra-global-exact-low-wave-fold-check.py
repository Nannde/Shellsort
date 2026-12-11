"""Fresh exact nonlinear wave endpoints, followed through the next real row."""
from pathlib import Path
import json


def fullpass(v,ids,g):
    P=len(v);D=max(v)-min(v)
    out=[0]*P;incoming=[0]*P
    for r in range(P):
        for ell in range(1,D//g+2):
            s=(r+ell*g)%P
            if (v[r],ids[r])>(ell*g+v[s],ell*g+ids[s]):
                out[r]+=1;incoming[s]+=1
    nv=[None]*P;ni=[None]*P
    for r in range(P):
        motion=g*(out[r]-incoming[r]);s=(r+motion)%P
        assert nv[s] is None
        nv[s]=v[r]-motion;ni[s]=ids[r]-motion
    assert all((nv[r],ni[r])<(g+nv[(r+g)%P],g+ni[(r+g)%P]) for r in range(P))
    assert sum(nv)==sum(v) and sum(ni)==sum(ids)
    return nv,ni,sum(out)


def field(P,B,M,c,coefficients,C=0):
    inv=pow(c,-1,P)
    return [C-sum(a*((inv*i//(B**j))%M) for j,a in enumerate(coefficients))
            for i in range(P)]


def run(B,M,m,R,r,c,beta_mode,stats):
    H=B**m;P=M*B**(m-2);rho=(1<<r)-1;lam=rho-B
    assert rho>=2*R+3 and rho<B and H//R%P==0
    gaps=[H+(c*B**j%H) for j in range(m)]
    beta=[(H//4 if beta_mode=='constant' else (j%3)*H//2) for j in range(m-1)]
    gamma=[2*gaps[j]-beta[j] for j in range(m-1)]
    coefficients=gamma[:];C=0
    v=field(P,B,M,c,coefficients);ids=[0]*P
    initial=v[:]
    v,ids,w=fullpass(v,ids,H);assert w==0
    first=[]
    for j in reversed(range(m)):
        g=gaps[j]
        v,ids,w=fullpass(v,ids,g)
        if j<m-1:
            C+=(g-gamma[j])*(M-1);coefficients[j]=beta[j]
            assert w==P*(M-1)//2
            stats['exact_selected_folds']+=1
        else:assert w==0
        assert v==field(P,B,M,c,coefficients,C)
        stats['first_row_endpoint_values']+=P
        first.append(dict(j=j,gap=g,moves_per_period=w))
    assert coefficients==beta
    assert sum(x['moves_per_period'] for x in first)==P*(m-1)*(M-1)//2
    post=v[:]
    nextH=H//R;nextc=c*pow(lam,-1,nextH)%nextH
    v,ids,w=fullpass(v,ids,nextH)
    assert w==0 and v==post
    stats['exact_next_anchor_inert']+=1
    nextds=[];d=1
    while d<nextH:nextds.append(d);d*=B
    second=[]
    for j in reversed(range(len(nextds))):
        g=nextH+nextc*nextds[j]%nextH
        v,ids,w=fullpass(v,ids,g)
        second.append(dict(j=j,gap=g,moves_per_period=w,height_range=max(v)-min(v)))
        stats['actual_next_row_passes']+=1
        stats['actual_next_row_moves_per_period']+=w
    stats['periodic_histories']+=1
    return dict(B=B,M=M,m=m,R=R,r=r,rho=rho,c=c,beta_mode=beta_mode,
                H=H,period=P,first=first,next_c=nextc,second=second,
                original_height_range=max(initial)-min(initial),
                after_first_height_range=max(post)-min(post),
                after_second_height_range=max(v)-min(v),
                after_first_height=post,after_second_height=v)


def finite_realization(stats):
    B,M,m,R,r,c=16,2,3,2,3,17
    H=B**m;P=M*B**(m-2);N=262144
    beta=[H//4]*(m-1)
    gaps=[H+c*B**j%H for j in range(m)]
    gamma=[2*gaps[j]-beta[j] for j in range(m-1)]
    v=field(P,B,M,c,gamma);ids=[0]*P
    raw=[i+v[i%P] for i in range(N)]
    order=sorted(range(N),key=lambda i:(raw[i],i))
    rank=[0]*N
    for a,i in enumerate(order):rank[i]=a
    arr=list(range(N))
    nextH=H//R;nextc=c*pow((1<<r)-1-B,-1,nextH)%nextH
    nextds=[];d=1
    while d<nextH:nextds.append(d);d*=B
    prefix=[H]+gaps[::-1]+[nextH]+[nextH+nextc*d%nextH for d in nextds[::-1]]
    tail=[];g=H
    while g:tail.append(g);g//=2
    actual=[]
    for g in prefix+tail:
        moves=comps=0
        for i in range(g,N):
            key=arr[i];j=i
            while j>=g:
                comps+=1
                if rank[arr[j-g]]<rank[key]:break
                arr[j]=arr[j-g];j-=g;moves+=1
            arr[j]=key
        if len(actual)<len(prefix):
            v,ids,_=fullpass(v,ids,g)
            for i in range(N//4,3*N//4):
                assert raw[arr[i]]==i+v[i%P]
                assert arr[i]==i+ids[i%P]
                stats['finite_bulk_value_id_checks']+=1
        stats['finite_actual_passes']+=1
        stats['finite_actual_moves']+=moves
        stats['finite_actual_comparisons']+=comps
        stats['finite_actual_scans']+=N-g
        actual.append(dict(gap=g,moves=moves,comparisons=comps,scans=N-g))
    assert arr==order
    stats['finite_once_ranked_originals']+=1
    return dict(N=N,B=B,M=M,m=m,R=R,c=c,actual=actual,
                prefix_pass_count=len(prefix),sorted_by_once_original_rank=True)


def main():
    stats=dict(periodic_histories=0,exact_selected_folds=0,first_row_endpoint_values=0,
               exact_next_anchor_inert=0,actual_next_row_passes=0,actual_next_row_moves_per_period=0)
    stats.update(finite_once_ranked_originals=0,finite_actual_passes=0,finite_actual_moves=0,
                 finite_actual_comparisons=0,finite_actual_scans=0,finite_bulk_value_id_checks=0)
    records=[]
    for B,M,m,R,r in ((16,2,3,2,3),(32,4,3,4,4),(64,4,3,8,5),(64,8,3,8,5)):
        for c in (1,17):
            for mode in ('constant','varied'):
                records.append(run(B,M,m,R,r,c,mode,stats))
    finite=finite_realization(stats)
    result=dict(scope='Exact first-row low-wave folds and actual next-row trajectories, plus a finite complete once-ranked original; no prior-prefix compatibility or regeneration assertion',
                counts=stats,records=records,finite=finite)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(scope=result['scope'],counts=stats,
                         summary=[dict(B=x['B'],M=x['M'],R=x['R'],c=x['c'],beta=x['beta_mode'],
                                       first=sum(y['moves_per_period'] for y in x['first']),
                                       second=sum(y['moves_per_period'] for y in x['second']),
                                       initial_range=x['original_height_range'],
                                       post1_range=x['after_first_height_range'],
                                       post2_range=x['after_second_height_range']) for x in records])))


if __name__=='__main__':main()
