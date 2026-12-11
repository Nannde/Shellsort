"""Exact chronological coarse-charge traffic and complete-pass energy birth."""
from fractions import Fraction
from pathlib import Path
import json
from scratch_root_oct28_rough_core_history_probe import source_displacements,requests
from scratch_root_oct28_rough_cutoff_transducer import execute


def means(v,D):
    L=len(v)//D
    return [Fraction(sum(v[c::D]),L) for c in range(D)]


def bank(v,D):
    L=len(v)//D
    return L*sum(x*x for x in means(v,D))


def main():
    counts=dict(complete_histories=0,actual_moves=0,scale_exchange_checks=0,
                complete_pass_checks=0,transport_bounds=0)
    examples=[];histories=[]
    for m,k in [(2,2),(3,3),(4,4),(5,3),(5,5),(6,4)]:
        v=source_displacements(m,k);original=v.copy();R=len(v)
        rawspans=[0]*(m+1);birth=[Fraction(0)]*(m+1);drop=[Fraction(0)]*(m+1)
        traffic=[Fraction(0)]*(m+1);prefix=[]
        for g,core in requests(2*max(map(abs,v))+2,[1,5,11]):
            before=v.copy();expected,fee=execute(v,[g])
            endpoints=[i for i in range(R) if v[i]>g+v[(i+g)%R]]
            assert len(endpoints)==fee
            for i in endpoints:
                j=(i+g)%R;d=v[i]-v[j]-g
                assert d>0
                after=v.copy();after[i]-=d;after[j]+=d
                for s in range(1,m+1):
                    D=1<<s;L=R//D
                    old=means(v,D);new=means(after,D)
                    a,b=i%D,j%D
                    if a==b:
                        assert old==new
                        predicted=0
                    else:
                        assert new[a]==old[a]-Fraction(d,L)
                        assert new[b]==old[b]+Fraction(d,L)
                        predicted=2*d*(old[b]-old[a])+Fraction(2*d*d,L)
                        rawspans[s]+=d
                        traffic[s]+=L*sum(abs(x-y) for x,y in zip(old,new))/2
                    assert bank(after,D)-bank(v,D)==predicted
                    counts['scale_exchange_checks']+=1
                v=after;counts['actual_moves']+=1
            assert v==expected
            for s in range(1,m+1):
                delta=bank(v,1<<s)-bank(before,1<<s)
                birth[s]+=max(0,delta);drop[s]+=max(0,-delta)
                if delta>0 and len(examples)<4:
                    examples.append(dict(m=m,k=k,R=R,g=g,core=core,s=s,moves=fee,
                        before=before,after=v.copy(),bank_before=str(bank(before,1<<s)),
                        bank_after=str(bank(v,1<<s)),actual_prior_gaps=prefix.copy()))
                counts['complete_pass_checks']+=1
            prefix.append(g)
        assert not any(v)
        for s in range(1,m+1):
            D=1<<s;L=R//D
            assert drop[s]-birth[s]==bank(original,D)
            assert traffic[s]==rawspans[s]
            required=L*sum(map(abs,means(original,D)))/2
            assert rawspans[s]>=required
            counts['transport_bounds']+=1
        histories.append(dict(m=m,k=k,raw_key_span_by_scale=rawspans,
            bank_birth=[str(x) for x in birth],bank_drop=[str(x) for x in drop]))
        counts['complete_histories']+=1
    witness=next(x for x in examples if x['m']==4 and x['k']==4 and x['g']==108 and x['s']==3)
    assert witness['bank_before']=='76840' and witness['bank_after']=='77320' and witness['moves']==4
    result=dict(status='PASS',counts=counts,complete_pass_birth_witnesses=examples,
                histories=histories,scope='actual raw-span traffic; not unweighted moves or monotone coarse banks')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,witness=witness)))


if __name__=='__main__':
    main()
