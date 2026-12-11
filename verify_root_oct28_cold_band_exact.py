"""All-size cold-band formulas and actual retained-column support bounds."""
from pathlib import Path
import json
from scratch_root_oct28_rough_cutoff_transducer import words,execute
from verify_root_oct28_band_trace_collisions import traced_band


def main():
    audit=dict(cold_formulas=0,cold_source_points=0,actual_layers=0,
               retained_column_orders=0,candidate_pass_checks=0)
    cold=[];layers=[]
    for m in range(2,15):
        R=1<<m;band,_=words(m);inv3=pow(3,-1,R)
        v=[R-1-2*((inv3*i)%R) for i in range(R)]
        initial=v.copy();active=[]
        for g in band:
            v,e=execute(v,[g])
            if e:active.append((g,e))
        assert active==[(5*R//4,R//4)]
        out,fee,records=traced_band([0]*R,band)
        assert out==v and fee==R//4
        assert sorted(records.values())==[R//4,R//4,R//2]
        assert sum(n*n for n in records.values())==3*R*R//8
        assert sum(x*x for x in initial)==R*(R*R-1)//3
        assert 96*sum(x*x for x in v)==17*R**3-32*R
        g=5*R//4
        for i in range(R):
            j=(inv3*i)%R
            span=initial[i]-initial[(i+g)%R]-g
            assert (span>0)==(j<R//4)
            if span>0:assert span==R//4
            audit['cold_source_points']+=1
        audit['cold_formulas']+=1
        cold.append(dict(m=m,R=R,active_gap=g,moves=fee,max_fiber=R//2,
                         collision_pairs=3*R*R//8))
    for m in range(2,11):
        R=1<<m;inv3=pow(3,-1,R);band,_=words(m);state=[0]*R
        for k in range(1,m+1):
            lifted=[]
            for i in range(R):
                z=i+3*state[(inv3*i)%R]
                lifted.append(z+R-1-2*((inv3*z)%R)-i)
            state=lifted;active=0;fee=0;eligible=0
            for g in band:
                assert all(3**k+state[(i+3**k)%R]>state[i] for i in range(R))
                reduced=g;a=b=0
                while reduced%2==0:a+=1;reduced//=2
                while reduced%3==0:b+=1;reduced//=3
                assert reduced in [1,5,11]
                if a<m and b<k:eligible+=1
                state,e=execute(state,[g])
                if a>=m or b>=k:assert e==0
                if e:active+=1
                fee+=e
                audit['candidate_pass_checks']+=1
                audit['retained_column_orders']+=1
            assert eligible<=6*k and active<=eligible and fee<=3*R*k
            audit['actual_layers']+=1
            layers.append(dict(m=m,k=k,eligible=eligible,active=active,moves=fee))
    result=dict(status='PASS',counts=audit,cold_cases=cold,actual_layers=layers,
                scope='exact first band and O(Rk) actual-layer upper; no uniform diagonal lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=audit,last_cold=cold[-1])))


if __name__=='__main__':main()
