"""Actual paid-lineage pairing and exact-r quasiuniform drift-killer audit."""
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import random

from verify_agent_all_local_drift_obstruction_61 import phase_size
from verify_agent_all_local_deterministic_net_actual_61 import valid_drift_subset
from verify_agent_atom_record_fragmentation_61 import atom, emit, modelpass
from verify_agent_budget_guarded_extraction_61 import sortpass
from verify_agent_all_local_relative_mesh_actual_61 import counterpass, phi, numerical_cases


def local_cases(totals):
    for q in range(4,81):
        for b in range(1,q//4+1):
            for eta in range(b):
                h=q+eta;qp=q-b;ep=b-eta-1
                blocks=[h];x=atom(h);cost=0
                for gap in (q,qp):
                    blocks,w=modelpass(blocks,gap)
                    x,_,actual,_=sortpass(x,gap)
                    assert x==emit(blocks) and w==actual
                    cost+=w
                expected=Counter(v for v in (eta,eta,ep,ep,h-2*b) if v)
                assert Counter(v for v in blocks if v)==expected
                assert sum(v==0 for v in blocks)==4
                drop=2*h*math.log(2*h)-phi(expected)
                assert cost==2*q-b
                assert drop+1e-9>=4*b*math.log(h/b)
                assert drop/cost+1e-10>=2*(b/q)*math.log(q/b)
                totals['actual_local_two_pass_cases']+=1
    # Paid steps separated by inert records on the big lineage.
    for q in range(8,81):
        for eta in range(1,q//4):
            qp=q-eta-1
            x=atom(q+eta);blocks=[q+eta];cost=0
            for gap in range(q,qp-1,-1):
                blocks,w=modelpass(blocks,gap)
                x,_,actual,_=sortpass(x,gap)
                assert x==emit(blocks) and w==actual
                assert w==(gap if gap in (q,qp) else 0)
                cost+=w
            delta=q-qp
            drop=2*(q+eta)*math.log(2*(q+eta))-phi(Counter(v for v in blocks if v))
            assert cost==q+qp and drop+1e-9>=4*delta*math.log((q+eta)/delta)
            totals['actual_inert_intermediate_pair_cases']+=1


def existence_parameters(totals):
    for j in range(512,2049):
        M=1<<j;J=M//2;L=j*math.log(2);r=phase_size(M)
        b=Fraction(J,r)
        wmin=J//r;ellmin=wmin//2-2
        assert L>math.exp(5) and r<=4*L and b>=128 and ellmin>=r
        assert (8*b+12)/(b/2-2)<17
        f=.5*r*math.log(r/80)
        assert f>7*L/3
        assert r*(7/8)**r<.25
        assert math.log(r*(7/8)**r+math.exp(L-f))<0
        totals['jitter_existence_parameter_checks']+=1


def geometry(M,selected,r):
    J=M//2;b=Fraction(J,r)
    assert len(selected)==r and selected==sorted(set(selected))
    distances=[selected[0]-J]+[v-u for u,v in zip(selected,selected[1:])]+[M-selected[-1]]
    assert max(distances)<=2*b
    assert all(4*(v-u)>=b for u,v in zip(selected,selected[1:]))
    return dict(r=r,b=str(b),minimum_spacing=min(distances[1:-1]),maximum_hole=max(distances))


def phases(totals):
    rng=random.Random(61223);result={}
    for j in range(8,15):
        M=1<<j;J=M//2;r=phase_size(M)
        if M==256:selected=list(range(J,M))
        else:
            windows=[]
            for k in range(r):
                a=J+k*J//r;w=(k+1)*J//r-k*J//r
                lo=(w+3)//4;hi=3*w//4
                assert lo<=hi
                windows.append((a+lo,a+hi))
            for attempt in range(200):
                selected=[rng.randint(lo,hi) for lo,hi in windows]
                if valid_drift_subset(M,selected):break
            else:raise AssertionError('finite central-jitter sample failed')
        assert valid_drift_subset(M,selected)
        row=geometry(M,selected,r);row['selected']=selected;result[M]=row
        totals['exact_r_quasiuniform_AL3_phase_sets']+=1
    return result


def tracked_source(n,word,phase_rows,blocks,totals):
    # Pending records are attached to exact big descendants, not to pass numbers.
    state=Counter((h,None) for h in blocks if h)
    H0=sum(h*c for (h,_),c in state.items());initial=phi(Counter(h for h in blocks if h))
    accounted=Counter();paired_drop=0.;run_enter=H0;band_runs=Counter()
    current_band=None

    def flush():
        nonlocal state
        charge=sum(p[0]*c for (_,p),c in state.items() if p)
        assert charge<=run_enter
        accounted['unpaired']+=charge
        fresh=Counter()
        for (h,_),c in state.items():fresh[(h,None)]+=c
        state=fresh

    for q in word:
        M=1<<q.bit_length();J=M//2
        if M!=current_band:
            flush();current_band=M
            run_enter=sum(h*c for (h,_),c in state.items())
            band_runs[M]+=1
        regular=q>=256 and q not in (J,3*M//4,M-1)
        if not regular:
            flush()
            hist=Counter()
            for (h,_),c in state.items():hist[h]+=c
            assert all(h<2*q for h in hist if h>=q)
            out,w=counterpass(hist,q)
            accounted['exceptional' if q>=256 else 'low']+=w
            state=Counter({(h,None):c for h,c in out.items()})
            run_enter=sum(h*c for (h,_),c in state.items())
            if q>=256:band_runs[M]+=1
            continue
        r=phase_rows[M]['r'];b=Fraction(J,r);fresh=Counter()
        for (h,p),count in state.items():
            if h<q:fresh[(h,p)]+=count;continue
            eta=h-q
            assert h<2*q and eta<=2*b-1 and eta<J
            if eta:fresh[(eta,None)]+=2*count
            big=q-eta-1
            if p is None:
                pending=(q,h,eta)
            else:
                first,original,e=p;delta=first-q
                assert h==first-e-1
                assert e+eta==delta-1 and big==original-2*delta
                assert e<=2*b-1 and delta<=4*b-1
                assert delta>=b/4 and delta<4*b
                drop=(2*original*math.log(2*original)
                      -(4*e*math.log(2*e) if e else 0)
                      -(4*eta*math.log(2*eta) if eta else 0)
                      -(2*big*math.log(2*big) if big else 0))
                cost=first+q
                assert drop+1e-8>=4*delta*math.log(original/delta)
                assert drop+1e-8>=math.log(r/4)*cost/(4*r)
                accounted['paired']+=count*cost;paired_drop+=count*drop
                pending=None;totals['tracked_paid_pairs']+=count
            if big:fresh[(big,pending)]+=count
            else:
                assert pending is None
        state=fresh
        totals['tracked_regular_passes']+=1
    flush()
    assert not state
    assert all(count<=4 for M,count in band_runs.items() if M>=512)
    assert paired_drop<=initial+1e-7
    hist=Counter(h for h in blocks if h);predicted=0
    for q in word:hist,w=counterpass(hist,q);predicted+=w
    assert sum(accounted.values())==predicted
    coefficient=max(4*row['r']/math.log(row['r']/4) for row in phase_rows.values())
    assert accounted['paired']<=coefficient*initial+1e-7
    assert accounted['unpaired']+accounted['exceptional']<=7*H0*len(phase_rows)
    assert accounted['low']<=255*H0
    totals['fully_accounted_actual_source_trajectories']+=1
    return dict(moves=predicted,initial_potential=initial,paired_potential_drop=paired_drop,
                payment_categories=dict(accounted),maximum_runs=max(band_runs.values()))


def main():
    totals=Counter();local_cases(totals);existence_parameters(totals)
    phase_rows=phases(totals);rows=[];words={}
    for n in (1024,4096,16384):
        for kind in ('jitter','pure_grid_control'):
            gaps=set(range(1,256));active={}
            for j in range(8,n.bit_length()):
                M=1<<j;J=M//2
                if kind=='jitter':row=phase_rows[M]
                else:
                    r=1<<(phase_size(M).bit_length()-1)
                    selected=list(range(J,M,J//r));row=geometry(M,selected,r)
                    row['selected']=selected
                active[M]=row;gaps.update(row['selected']);gaps.update((J,3*M//4,M-1))
            word=sorted(gaps,reverse=True);words[f'{n}_{kind}']=word
            blocks_list=[[n//2],[n//4,n//8,n//16]+[0]*(n//8)]
            tracked=[tracked_source(n,word,active,blocks,totals) for blocks in blocks_list]
            numerical=numerical_cases(n,word,blocks_list,totals)
            assert [numerical[f'atom_source_{j}'] for j in range(2)]==[a['moves'] for a in tracked]
            rows.append(dict(N=n,kind=kind,budget=sum(n-q for q in word),
                             passes=len(word),source_trajectories=tracked,numerical_costs=numerical))
    result=dict(all_checks_passed=True,scope='actual ordered atom sources; quasiuniform family only',
                summary=dict(totals),phase_sets=phase_rows,trajectory_rows=rows,words=words)
    Path('scratch-agent-atom-two-paid-step-matching-net-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(totals),sort_keys=True))
    print(json.dumps([{k:v for k,v in row.items() if k!='source_trajectories'} for row in rows],indent=2))


if __name__=='__main__':main()
