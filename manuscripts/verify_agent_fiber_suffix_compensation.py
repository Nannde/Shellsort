"""Independent literal audit of UP36; no shared verifier imports."""
from itertools import combinations
from pathlib import Path
import json
import random


def run(source, word):
    a=list(source);W=C=B=0
    for h in word:
        for i in range(h,len(a)):
            B+=1;v=a[i];j=i
            while j>=h:
                C+=1
                if a[j-h]<v:break
                a[j]=a[j-h];j-=h;W+=1
            a[j]=v
    return a,dict(W=W,C=C,B=B,TOTAL=W+C+B)


def local(m):
    n=2*m;yp=list(range(n));yp[0],yp[1]=1,0
    ym=list(yp);yp[-2],yp[-1]=yp[-1],yp[-2]
    occupied=[0]*n;counts=[0,0]
    for key,r in enumerate([1]*3+[v for _ in range(m-3) for v in (0,1)]+[0]*3):
        occupied[2*counts[r]+r]=key;counts[r]+=1
    out,fee=run(occupied,[3]);assert out==yp
    assert fee['W']==m-1 and fee['C']==3*m-6
    return yp,ym,occupied,fee


def main():
    rng=random.Random(11336);enumerated=0;small=[]
    for m in range(3,10):
        yp,ym,occupied,fee=local(m);buckets={tuple(yp):[],tuple(ym):[]}
        for A in combinations(range(2*m),m):
            a=[0]*(2*m);a[::2]=A;a[1::2]=sorted(set(range(2*m))-set(A))
            out,c=run(a,[3]);enumerated+=1
            if tuple(out) in buckets:buckets[tuple(out)].append(c['C'])
        assert sorted(buckets[tuple(yp)])==sorted([2*m-3,3*m-6])
        assert buckets[tuple(ym)]==[2*m-3]
        small.append(dict(m=m,plus_comparison_fees=buckets[tuple(yp)],
                          minus_comparison_fees=buckets[tuple(ym)]))
    rows=[];paired=passes=0;min_extra_slack=None
    settings=[(m,d) for m in (3,4,5,8,16,32) for d in (2,3,5)]+[(8,32)]
    for m,d in settings:
        n=2*m;N=n*d;yp,ym,occ,fee=local(m);Y=[0]*N;mid=[0]*N
        for r in range(d):
            offset=n if r==0 else (0 if r==d-1 else (r+1)*n)
            Y[r::d]=[offset+v for v in (yp if r==d-1 else range(n))]
            mid[r::d]=[offset+v for v in (occ if r==d-1 else range(n))]
        source=list(mid)
        for r in range(2*d):source[r::2*d]=reversed(source[r::2*d])
        entry,pfee=run(source,[2*d,3*d]);assert entry==Y
        Z,qfee=run(Y,[N-1]);assert qfee==dict(W=1,C=1,B=1,TOTAL=3)
        assert Y[0]-Y[-1]==2 and Y[0]==n and Y[-1]==n-2
        baseline=d*(m*(m-1)+2*m-3);loss=max(0,m-3)
        assert pfee['C']==baseline+loss
        minus_source=list(Z)
        for r in range(2*d):minus_source[r::2*d]=reversed(minus_source[r::2*d])
        minus_out,minus_fee=run(minus_source,[2*d,3*d]);assert minus_out==Z
        assert minus_fee['C']==baseline
        words=[[1],[d,1],[2,1],[3,2,1],[N//2,3,1]]
        words += [[rng.randrange(2,N) for _ in range(7)]+[1] for _ in range(5)]
        histories=[]
        for V in words:
            old,oc=run(Y,V);new,nc=run(Z,V)
            assert old==new==list(range(N))
            delta=nc['C']-oc['C'];assert abs(delta)<=3
            extra_slack=loss-delta
            assert extra_slack>=loss-3 and extra_slack>=m-7
            assert qfee['C']+nc['C']-oc['C']<=4
            assert 1+loss-extra_slack==1+delta
            histories.append(dict(suffix=V,original_suffix=oc,new_suffix=nc,
                                  comparison_difference=delta,exact_slack_difference=extra_slack,
                                  whole_original_C=pfee['C']+oc['C'],
                                  whole_modified_C=pfee['C']+qfee['C']+nc['C']))
            paired+=1;passes+=2*len(V)+5
            min_extra_slack=extra_slack if min_extra_slack is None else min(min_extra_slack,extra_slack)
        rows.append(dict(m=m,d=d,N=N,source=source,entry_plus=Y,entry_minus=Z,
                         original_prefix_fee=pfee,minus_max_prefix_fee=minus_fee,
                         added_fee=qfee,exact_fiber_loss=loss,histories=histories))
    result=dict(status='PASS',local_Fix2_arrays=enumerated,exact_local_cases=len(small),
                global_settings=len(rows),same_original_pairs=paired,full_histories=2*paired,
                conceptual_complete_passes=passes,local_cases=small,rows=rows,
                scope='Exact slack DIFFERENCES do not require claiming computed full worst M; '
                      'nonnegative individual slacks follow analytically from prefix fibers.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in ('local_cases','rows','scope')}))


if __name__=='__main__':main()
