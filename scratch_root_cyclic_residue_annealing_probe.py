"""Exploratory exact affine trajectories, NOT a complexity certificate.

Test an input-independent geometric gap clock with cyclic residues for the
asymmetric fixed-q, R->infinity question. Imports frozen step read-only.
No registered audit/module is modified. No finite trend is an upper proof.
"""
from random import Random
from math import log,cos,pi
from scratch_root_fast_affine_pass import step


def word(period,radius,ratio_numerator=255,ratio_denominator=256):
    if not 0<ratio_numerator<ratio_denominator:raise ValueError('shrinking ratio')
    result=[];h=radius;t=0
    while h>=16*period:
        residue=t%period
        g=h+(residue-h)%period
        result.append(g);t+=1
        hn=ratio_numerator*h//ratio_denominator
        assert hn<h;h=hn
    return tuple(result)


def run(period,radius,trials=50):
    rng=Random(20261017+period);gaps=word(period,radius)
    largest=0;source=None;max_scaled_energy=0
    for trial in range(trials):
        if trial==0:charges=[2*r-(period-1) for r in range(period)]
        elif trial==1:charges=[(-1)**r for r in range(period)]
        elif trial==2:charges=[round(period*period*cos(2*pi*r/period)) for r in range(period)]
        else:charges=[rng.randrange(-period,period+1) for _ in range(period)]
        total_charge=sum(charges)
        charges=[period*a-total_charge for a in charges]
        norm=max(1,max(map(abs,charges)))
        unit=max(1,radius//(norm*period))
        v=[a*unit*period for a in charges]
        assert sum(v)==0 and len({(i+a)%period for i,a in enumerate(v)})==period
        initial=tuple(v);total=0
        for g in gaps:
            v,fee,span=step(v,g);total+=fee
            max_scaled_energy=max(max_scaled_energy,sum(a*a for a in v)/(period*g*g))
        density=total/(period*max(1,log(radius/period)))
        if density>largest:largest=density;source=initial
    return dict(period=period,radius=radius,trials=trials,passes=len(gaps),
                max_found_move_log_density=largest,max_found_scaled_energy=max_scaled_energy,
                source=source,scope='sampled fixed shapes; NO all-shape or ordinary-input bound')


if __name__=='__main__':
    import json,sys
    qs=tuple(map(int,sys.argv[1:])) or (2,3,5,7,11,17)
    for q in qs:print(json.dumps(run(q,1<<48,trials=10)),flush=True)
