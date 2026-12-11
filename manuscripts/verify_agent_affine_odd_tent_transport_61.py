"""Independent conditional odd-tent displacement and exact periodic transport audit."""
from fractions import Fraction
from pathlib import Path
import json
import random
from verify_agent_affine_closed_cost_61 import cycles_fold, closed, window
from verify_agent_affine_trimmed_core_61 import arm, core, reflected_window
from verify_agent_affine_nested_anchor_search_61 import unimodal, reflection_source, allowed
from verify_agent_affine_coset_band_energy_61 import registered_r


def center2(v):
    if max(v)==min(v): return None
    d=len(v)
    a=next(a for a in range(d) if v[a]==max(v) and v[(a+1)%d]<max(v))
    return (2*a+len(arm(v)))%(2*d)


def tent2(d,axis2,h):
    """Twice the odd tent; doubled centered coordinates are odd integers."""
    out=[]
    for a in range(d):
        x=(2*a-axis2+d)%(2*d)-d
        value=min(abs(x),2*h-abs(x)) if abs(x)<2*h else 0
        out.append(value if x>0 else -value)
    assert all(abs(out[(a+1)%d]-out[a])<=2 for a in range(d))
    assert all(out[a]+out[((axis2-a)%d)]==0 for a in range(d))
    return out


def bubble(v,q,phi2):
    """Periodic adjacent swaps. Energy descent proves finite termination."""
    d=len(v)
    assert q%d==1
    initial=v[:]
    v=v[:]
    swaps=span_sum=0
    phi_initial=sum(a*b for a,b in zip(phi2,v))
    while True:
        a=next((a for a in range(d) if v[a]-v[(a+1)%d]>q),None)
        if a is None:break
        b=(a+1)%d
        span=v[a]-v[b]-q
        old_energy=sum(z*z for z in v)
        old_phi=sum(x*y for x,y in zip(phi2,v))
        v[a]-=span
        v[b]+=span
        assert old_energy-sum(z*z for z in v)==2*q*span
        assert sum(x*y for x,y in zip(phi2,v))-old_phi==(phi2[b]-phi2[a])*span
        assert abs(phi2[b]-phi2[a])<=2
        swaps+=1
        span_sum+=span
    target,cost,S=closed(initial,q)
    assert v==target==cycles_fold(initial,q)
    assert swaps==cost and span_sum==S
    assert abs(sum(x*y for x,y in zip(phi2,v))-phi_initial)<=2*S
    return swaps


def displacement(v,u,p,Q):
    """u needs only odd reflection and global Q-sortedness, not unimodality."""
    d=len(v)
    axis2=center2(v)
    if axis2 is None or len(arm(v))<3:return False
    assert all(v[a]+v[(axis2-a)%d]==0 for a in range(d))
    assert all(u[a]+u[(axis2-a)%d]==0 for a in range(d))
    assert all(u[(a+1)%d]-u[a]>=-Q for a in range(d))
    h=(len(arm(v))-1)//2
    phi2=tent2(d,axis2,h)
    Cin=core(v,p)
    Ah=Fraction(h*h+h%2,4)
    difference=sum(a*(y-x) for a,x,y in zip(phi2,v,u))
    lower=2*((p-Q)*h-Cin)*Ah
    assert difference>=lower
    # Direct pointwise checks distinguish favorable endpoint error from entry cap.
    for a in range(d):
        x=(2*a-axis2+d)%(2*d)-d
        if 0<x<2*h:
            e_in=Fraction(v[a])+Fraction(p*x,2)
            e_out=Fraction(u[a])+Fraction(Q*x,2)
            assert 0<=e_in<=Fraction(Cin,2)
            assert e_out>=0
    return True


def orbit(k,d,mode):
    v=reflection_source(1<<k,d)
    p=(1<<k)+1
    bands=passes=first_bounds=conditional=0
    min_energy=min_moves=Fraction(1000000)
    max_cap=Fraction(0)
    previous_cap=None
    for exponent in range(k,7,-1):
        M=1<<exponent
        r=registered_r(M)
        if r<8*d or M<4*r*d:break
        v=cycles_fold(v,M-1)
        assert all(v[a]-v[(a+1)%d]<p for a in range(d))
        entry=v[:]
        entry_p=p
        Cin=core(v,p)
        if previous_cap is not None:assert Cin<=previous_cap
        h=(len(arm(v))-1)//2
        assert h>=1 and 2*h<d
        phi2=tent2(d,center2(v),h)
        phi_entry=sum(a*b for a,b in zip(phi2,v))
        entry_energy=sum(z*z for z in v)
        Ssum=Lsum=0
        delta_max=0
        for j in range(r-1,-1,-1):
            f,n=allowed(M,r,d,j)
            ix=n//2 if mode=='midpoint' else (0 if j%2 else n-1)
            q=f+d*ix
            Delta=p-q
            assert 0<Delta<=Fraction(2*M,r)
            if j==r-1:first_bounds+=1
            out,L,S=closed(v,q)
            assert out==cycles_fold(v,q)
            assert S<=d*Delta*L
            assert abs(sum(a*(y-x) for a,x,y in zip(phi2,v,out)))<=2*S
            assert sum(z*z for z in v)-sum(z*z for z in out)==2*q*S
            Ssum+=S
            Lsum+=L
            delta_max=max(delta_max,Delta)
            v=out
            p=q
            passes+=1
        displacement(entry,v,entry_p,p)
        phi_difference=sum(a*b for a,b in zip(phi2,v))-phi_entry
        Ah=Fraction(h*h+h%2,4)
        assert phi_difference>=2*((entry_p-p)*h-Cin)*Ah
        energy_drop=entry_energy-sum(z*z for z in v)
        assert energy_drop<=Fraction(4*M*M*d*Lsum,r)
        assert energy_drop>=p*abs(phi_difference)
        assert core(v,p)<=d*delta_max
        previous_cap=d*delta_max
        max_cap=max(max_cap,Fraction(Cin,(entry_p-p)*h))
        if Cin<=Fraction((entry_p-p)*h,2):
            assert energy_drop>=Fraction(M*M*h**3,32)
            assert Lsum>=Fraction(r*h**3,128*d)
            min_energy=min(min_energy,Fraction(energy_drop,M*M*h**3))
            min_moves=min(min_moves,Fraction(Lsum*d,r*h**3))
            conditional+=1
        bands+=1
    return dict(k=k,d=d,mode=mode,faithful_bands=bands,positive_passes=passes,
                first_mesh_decrement_checks=first_bounds,applicable_conditional_band_checks=conditional,
                minimum_energy_drop_over_M2_h3=float(min_energy),
                minimum_moves_d_over_r_h3=float(min_moves),
                maximum_entry_core_over_total_drop_h=float(max_cap))


def main():
    rng=random.Random(2026101119)
    generic=nonunimodal=swap_cases=swaps=0
    for d in [4,8,16,32]:
        for trial in range(600):
            Q=d*rng.randrange(16,80)+1
            p=Q+d*rng.randrange(1,max(2,Q//d))
            if p>=2*Q:continue
            v=reflected_window(rng,d,p)
            if v is None or not unimodal(v) or any(v[a]-v[(a+1)%d]>=p for a in range(d)):continue
            u=cycles_fold(v,Q)
            generic+=displacement(v,u,p,Q)
            # Independently constructed globally Q-sorted odd reflected output;
            # its oscillatory shape usually has multiple rising/falling arms.
            C=d//2-1
            z=[0]*d
            for a in range(d):
                b=(C-a)%d
                if a<b:
                    z[a]=rng.randrange(-Q//4,Q//4)
                    z[b]=-z[a]
            assert all(z[(a+1)%d]-z[a]>=-Q for a in range(d))
            nonunimodal+=displacement(v,z,p,Q)
        for trial in range(80):
            q=d*rng.randrange(1,5)+1
            v=window(rng,d,3)
            phi2=tent2(d,d//2-1,d//2)
            swaps+=bubble(v,q,phi2)
            swap_cases+=1
    orbits=[orbit(k,d,mode) for k,d in [(64,8),(128,16)] for mode in ['midpoint','alternating']]
    result=dict(all_checks_passed=True,generic_fold_displacement_checks=generic,
                arbitrary_reflected_sorted_endpoint_checks=nonunimodal,
                bubble_sort_cases=swap_cases,adjacent_periodic_swaps=swaps,
                seed=2026101119,orbits=orbits,
                scope='conditional entry-core tent inequality and exact transport; no arm floor or full-word lower')
    Path('scratch-agent-affine-odd-tent-transport-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
