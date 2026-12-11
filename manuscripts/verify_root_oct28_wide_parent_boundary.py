"""Full genuine width-three complement family, with complete costs retained."""
from pathlib import Path
from random import Random
import json


def one(a,g,events=False):
    W=C=I=0;records=[]
    for i in range(g,len(a)):
        key=a[i];j=i;moved=False
        while j>=g:
            C+=1
            if a[j-g]<key:break
            high=a[j-g]
            if events:
                records.append(dict(root=i,left=j-g,right=j,high=high,low=key,
                                    occupancy=sum(key<v<high for v in a[j-g+1:j]),
                                    nonlast=j>=2*g and a[j-2*g]>key))
            a[j]=high;j-=g;W+=1;moved=True
        a[j]=key;I+=moved
    return dict(W=W,C=C,S=max(0,len(a)-g),I=I),records


def check(g):
    N=2*g+1
    original=[g+1]+list(range(g-1))+[g]+list(range(g+2,2*g+1))+[g-1]
    assert sorted(original)==list(range(N))
    x=original[:];fees=[]
    prefix=list(range(2*g-1,g,-1))
    for d in prefix:
        f,_=one(x,d);assert f['W']==0;fees.append(f)
    assert x==original
    assert all(g+r in prefix and 2*g-r in prefix for r in range(1,g))
    target,events=one(x,g,True);fees.append(target)
    assert target==dict(W=3,C=g+2,S=g+1,I=2)
    assert len(events)==3 and all(e['occupancy']==0 for e in events)
    assert sum(e['nonlast'] for e in events)==1
    final,_=one(x,1);fees.append(final)
    assert x==list(range(N)) and final['W']==2*g-2 and final['C']==4*g-3
    prefix_scans=(g-1)*(g+2)//2
    assert sum(f['S'] for f in fees[:-2])==prefix_scans
    totals={k:sum(f[k] for f in fees) for k in ['W','C','S']}
    assert totals==dict(W=2*g+1,C=prefix_scans+5*g-1,S=prefix_scans+3*g+1)
    return dict(g=g,N=N,width=3,distinct_complement_residues=g-1,
                original=original if g<=8 else None,
                prefix_scans=prefix_scans,target=target,target_events=events,
                complete_word_totals=totals)


def main():
    cases=[check(g) for g in [2,3,4,5,8,16,32,64,128]]
    rng=Random(281133);aggregate=[]
    for N in [16,32,64,128]:
        for g in [3,4,7,11]:
            x=list(range(N));rng.shuffle(x);fees=[]
            for d in range(2*g-1,g,-1):
                f,_=one(x,d);fees.append(f)
            assert all(x[i]<x[i+d] for d in range(g+1,2*g) for i in range(max(0,N-d)))
            degrees=[0]*N
            for i in range(N):
                for j in range(i+g,N,g):
                    if x[i]>x[j]:degrees[i]+=1;degrees[j]+=1
            assert max(degrees)<=2
            f,_=one(x,g);fees.append(f)
            assert f['W']<=N and 2*f['W']==sum(degrees)
            z,_=one(x,1);fees.append(z)
            assert x==list(range(N))
            aggregate.append(dict(N=N,g=g,target_moves=f['W'],maximum_entry_degree=max(degrees),
                                  whole_word_totals={k:sum(a[k] for a in fees) for k in ['W','C','S']}))
    result=dict(scope='Exact width-three complementary held orders at every nonzero residue, yet actual nonlast empty rectangle; complete dense prefix,target,final1; g>=3 full-band aggregate entry-degree bound with real acquisitions; no global rate claim.',cases=cases,full_band_aggregate=aggregate,failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(dict(cases=len(cases),actual_target_events=sum(len(x['target_events']) for x in cases),
                          paid_full_band_histories=len(aggregate),failures=0)))


if __name__=='__main__':main()
