from pathlib import Path
from random import Random
from fractions import Fraction as F
import json
from scratch_root_multiperiod_energy_transport import (
    project,energy,distance,real_step,independent_rank_span,atom_energies,
    divisor_drift_upper,robust_drift_upper,swap_orbit,predicted_projection_increment,
    conditional_cooling_budget)
from scratch_root_fast_affine_pass import step


def main():
    rng=Random(497);A={}
    def add(key,n=1):A[key]=A.get(key,0)+n
    def state(k):
        pi=list(range(k));rng.shuffle(pi)
        z=[rng.randrange(-5,6) for _ in range(k-1)];z.append(-sum(z))
        return tuple(pi[r]-r+k*z[r] for r in range(k))
    for k in [2,4,8,16]:
        for _ in range(16):
            v=state(k)
            # Non-bijective rational analytic comparison states are intentional.
            w=[F(rng.randrange(-50,51),rng.randrange(1,6)) for _ in range(k)]
            mean=sum(w)/k;w=tuple(x-mean for x in w)
            for q in [1,2,3,5,7,11,2*k+1]:
                out=real_step(v,q);rout=real_step(w,q)
                assert out==tuple(step(list(v),q)[0])
                assert energy(w)-energy(rout)==2*q*independent_rank_span(w,q)
                assert distance(out,rout)<=distance(v,w)
                add('rational_periodic_sort_nonexpansion_and_literal_span')
                d=1
                while d<=k:
                    assert energy(out)-energy(project(out,d))<=energy(v)-energy(project(v,d))
                    add('all_divisor_tail_energy_never_regrows')
                    d*=2
                for lag in range(1,k):
                    oldshift=tuple(v[(i+lag)%k] for i in range(k))
                    newshift=tuple(out[(i+lag)%k] for i in range(k))
                    assert distance(out,newshift)<=distance(v,oldshift)
                    add('all_translation_l2_seminorms_contract')
            data=atom_energies(v)
            d=1
            while d<k:
                h=2*(k//d)+1;gaps=list(range(h|1,2*h,2))
                meanQ=sum((energy(real_step(v,d*q)) for q in gaps),F(0))/len(gaps)
                assert meanQ<=divisor_drift_upper(v,d,h)
                assert all(project(real_step(v,d*q),d)==project(v,d) for q in gaps)
                add('complete_conditional_divisor_atom_drift')
                d*=2
            d=2
            while d<=k:
                h=2*d+1;gaps=list(range(h|1,2*h,2))
                meanQ=sum((energy(real_step(v,q)) for q in gaps),F(0))/len(gaps)
                bd=robust_drift_upper(v,d,h)
                assert meanQ<=bd['sharp']<=bd['coarse']
                low=project(v,d)
                for q in gaps:
                    out=real_step(low,q)
                    assert all(out[r]==out[r%d] for r in range(k))
                    assert distance(real_step(v,q),out)<=bd['tail_energy']
                    add('actual_projection_tail_nonexpansion')
                add('complete_low_period_robust_drift')
                d*=2
            for i in range(k):
                for g in range(1,2*k):
                    if i%k==(i+g)%k or v[i]-v[(i+g)%k]<=g:continue
                    out,delta=swap_orbit(v,i,g);d=1
                    while d<=k:
                        change=energy(project(out,d))-energy(project(v,d))
                        assert change==predicted_projection_increment(v,d,i,g,delta)
                        add('exact_signed_divisor_charge_production')
                        d*=2
    # Independent finite ordinary complete sorting of rational analytic inputs.
    for k in [2,4,8]:
        for _ in range(12):
            v=state(k);d=rng.choice([2**j for j in range(k.bit_length())]);w=project(v,d)
            for q in [1,3,5,7]:
                R=k*q*((int(max(map(abs,w)))+k+q)//(k*q)+4)
                x=[F(i)+w[i%k] for i in range(-R,R)]
                for i in range(q,len(x)):
                    value=x[i];j=i
                    while j>=q and x[j-q]>value:x[j]=x[j-q];j-=q
                    x[j]=value
                actual=tuple(x[R+i]-i for i in range(k))
                assert actual==real_step(w,q)
                add('ordinary_finite_rational_projection_sort_bridges')
    # Nonexpansion/tail claims above apply to EVERY divisor and charge,
    # beyond the power-two/zero-charge hypotheses of the drift theorem.
    for k in [3,6,9,10,12]:
        for _ in range(16):
            v=tuple(F(rng.randrange(-50,51),rng.randrange(1,5)) for _ in range(k))
            w=tuple(F(rng.randrange(-50,51),rng.randrange(1,5)) for _ in range(k))
            assert sum(v)!=0 or sum(w)!=0
            for q in [1,2,3,4,5,6,7,9]:
                out=real_step(v,q);outw=real_step(w,q)
                assert distance(out,outw)<=distance(v,w)
                for d in range(1,k+1):
                    if k%d:continue
                    assert energy(out)-energy(project(out,d))<=energy(v)-energy(project(v,d))
                    add('arbitrary_period_charge_all_divisor_nonexpansion')
    # A real lower-temperature use case: huge period, small-period signal,
    # finite explicitly paid high-period perturbation. No fresh input law.
    k=64;d=2;v=[64 if i%2==0 else -64 for i in range(k)]
    v[0]+=1;v[2]-=1;v=tuple(v);h=4
    assert h<2*k and h>=2*d
    bound=robust_drift_upper(v,d,h)
    exact=sum((energy(real_step(v,q)) for q in range(5,8,2)),F(0))/2
    assert exact<=bound['sharp']<energy(v)
    add('genuine_below_full_period_temperature_contraction')
    for k in [16,64,256]:
        d=2;H=256;h0=1024
        v=[4096 if i%2==0 else -4096 for i in range(k)]
        v[0]+=2;v[2]-=2;v=tuple(v)
        tail=energy(v)-energy(project(v,d))
        budget=conditional_cooling_budget(k,d,h0,H,energy(v),tail)
        assert budget['status']=='CONDITIONAL_COOLING_BOUND'
        current=list(v);W=0
        for h in budget['temperatures']:
            q=rng.randrange(h|1,2*h,2)
            current,fee,_=step(current,q);W+=fee
            assert energy(current)-energy(project(current,d))<=tail
            add('complete_conditional_cooling_actual_tail_histories')
        current,fee,_=step(current,1);W+=fee
        assert all(x==0 for x in current)
        # A single sampled W is not an expectation certificate; verify only
        # exact sorting/history and the analytic invariant constants here.
        for h,nxt in zip(budget['temperatures'],budget['temperatures'][1:]):
            assert 128*nxt>=127*h and 256*nxt<=255*h
        assert F(31,32)*64+F(2,3)<=64*F(127,128)**2
        add('complete_conditional_cooling_words_sort')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='all-divisor signed ledger + rational L2 transport and robust drift; tail not assumed small')
    Path('scratch-root-multiperiod-energy-transport-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
