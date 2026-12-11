"""Exact lift pump and actual joint gap/key-span energy ledger."""
from pathlib import Path
from fractions import Fraction
import json
from scratch_root_oct28_rough_cutoff_transducer import words,transition


def main():
    counts=dict(lift_identities=0,pass_energy_identities=0,
                actual_periodic_moves=0,checkpoint_matches=0)
    cases=[]
    for m in range(1,11):
        R=1<<m;iv=pow(3,-1,R);band,_=words(m);v=[0]*R
        cumulative=0;weighted=0;pumps=0;rows=[]
        for k in range(1,m+1):
            old=v.copy()
            Q=sum(x*x for x in old);F=sum(map(abs,old))
            pi=[(i+old[i])%R for i in range(R)]
            u=[R-1-2*p for p in pi]
            cross=sum(x*y for x,y in zip(old,u))
            C=R*(R*R-1)//3
            assert sum(u)==0 and sum(x*x for x in u)==C
            lifted=[0]*R
            for j in range(R):
                lifted[3*j%R]=3*old[j]+u[j]
            Qlift=sum(x*x for x in lifted)
            assert Qlift==9*Q+6*cross+C
            Flift=sum(map(abs,lifted))
            assert Flift>=3*F-R*R//2
            counts['lift_identities']+=1
            v=lifted;fee=rankgap_weight=0;hist={};foot_drop=0
            for g in band:
                assert all(2*g+v[(i+2*g)%R]>v[i] and
                           3*g+v[(i+3*g)%R]>v[i] for i in range(R))
                inv=[i for i in range(R) if v[i]>g+v[(i+g)%R]]
                S=set(inv)
                assert all((i+g)%R not in S for i in inv)
                before=sum(x*x for x in v)
                Fbefore=sum(map(abs,v));out=v.copy();charge=0
                for i in inv:
                    j=(i+g)%R
                    span=v[i]-v[j]-g
                    assert span>=1
                    charge+=2*g*span
                    hist[span.bit_length()-1]=hist.get(span.bit_length()-1,0)+1
                    out[i]=v[j]+g;out[j]=v[i]-g
                assert before-sum(x*x for x in out)==charge
                assert abs(Fbefore-sum(map(abs,out)))<=2*g*len(inv)
                foot_drop+=Fbefore-sum(map(abs,out))
                v=out;fee+=len(inv);rankgap_weight+=charge
                counts['pass_energy_identities']+=1
            direct,directfee=transition(old,band)
            assert v==direct and fee==directfee
            assert rankgap_weight==Qlift-sum(x*x for x in v)
            assert 11*R*fee>=3*F-R*R//2-sum(map(abs,v))
            cumulative+=fee;weighted+=rankgap_weight;pumps+=Qlift-Q
            assert weighted==pumps-sum(x*x for x in v)
            counts['actual_periodic_moves']+=fee
            counts['checkpoint_matches']+=1
            rows.append(dict(k=k,moves=fee,energy_before=Q,energy_lift=Qlift,
                             energy_after=sum(x*x for x in v),cross=cross,
                             weighted_drop=rankgap_weight,
                             mean_gap_times_span=(str(Fraction(rankgap_weight,2*fee)) if fee else None),
                             raw_key_span_dyadic_hist=hist))
        cases.append(dict(m=m,R=R,total_band_moves=cumulative,total_energy_drop=weighted,
                          rows=rows))
    result=dict(status='PASS',counts=counts,cases=cases,
                scope='raw affine-label energy, not ordinary compressed numeric energy; no uniform fee lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,last=cases[-1]['rows'][-1])))


if __name__=='__main__':
    main()
