"""Exact first-band, same-orbit diagnostic for the proposed rising-core floor.

New independent artifact. Does not modify registered notes or verifiers.
"""
from fractions import Fraction
from pathlib import Path
import json
from verify_agent_affine_closed_cost_61 import cycles_fold, closed
from verify_agent_affine_nested_anchor_search_61 import reflection_source, allowed, unimodal
from verify_agent_affine_coset_band_energy_61 import registered_r
from verify_agent_affine_trimmed_core_61 import arm, core


def defect(grads, q):
    """Return doubled maximum q/2 block deficit and its half-open block."""
    prefix = maximum = bad = 0
    maxpos = 0
    interval = [0, 0]
    for j, z in enumerate(grads):
        prefix += 2*z-q
        if maximum-prefix > bad:
            bad = maximum-prefix
            interval = [maxpos, j+1]
        if prefix > maximum:
            maximum = prefix
            maxpos = j+1
    return bad, interval


def run(k, d=16, mode='midpoint'):
    m = 1 << k
    r = registered_r(m)
    assert r >= 8*d and m >= 4*r*d
    v = reflection_source(m, d)
    v = cycles_fold(v, m-1)
    p = m+1
    delta_max = 0
    for j in range(r-1, -1, -1):
        first, n = allowed(m, r, d, j)
        ix = n//2 if mode == 'midpoint' else (0 if j%2 else n-1)
        q = first+d*ix
        delta_max = max(delta_max, p-q)
        v = cycles_fold(v, q)
        assert unimodal(v)
        assert all(v[a]+v[(d//2-1-a)%d] == 0 for a in range(d))
        p = q
    assert core(v, p) <= d*delta_max
    anchor = m//2-1
    before = v[:]
    v = cycles_fold(v, anchor)
    reference, cost, span = closed(before, anchor)
    assert v == reference and unimodal(v)
    assert all(v[a]-v[(a-1)%d] < anchor for a in range(d))
    g = [-z for z in arm([-a for a in v])][1:-1]
    doubled, block = defect(g, anchor)
    frac = Fraction(doubled, 2*anchor)
    mesh = Fraction(doubled, 2*d*delta_max)
    return dict(k=k, d=d, mode=mode, regular_passes=r,
                anchor=str(anchor), previous_max_delta=str(delta_max),
                doubled_core_deficit=str(doubled), worst_core_block=block,
                core_gradients=[str(z) for z in g],
                deficit_over_q=str(frac), deficit_over_q_decimal=float(frac),
                deficit_over_d_delta=str(mesh), deficit_over_d_delta_decimal=float(mesh),
                end_core_over_d_delta=float(Fraction(core(before,p),d*delta_max)),
                anchor_cost=cost, anchor_span=str(span))


def counterfamily(q):
    assert q >= 63 and (q+1)%32 == 0
    h=[-9,-10,-6,-2,2,6,10,9,7,5,3,1,-1,-3,-5,-7]
    v=[((q+1)//2)*x+(7-2*a if a<8 else 0) for a,x in enumerate(h)]
    p=q+2
    expected=[-2*q,-(3*q+5)//2,-(q+7)//2,0,0,(q+7)//2,(3*q+5)//2,
              2*q,2*q,5*(q+1)//2,3*(q+1)//2,(q+1)//2,-(q+1)//2,
              -3*(q+1)//2,-5*(q+1)//2,-2*q]
    assert sum(v)==0 and sorted((a+v[a])%16 for a in range(16))==list(range(16))
    assert all(v[a]+v[(7-a)%16]==0 for a in range(16)) and unimodal(v)
    assert all(v[a]-v[(a+1)%16]<p for a in range(16))
    assert all(v[a]-v[(a-1)%16]<2*q+1 for a in range(16))
    assert core(v,p)==23
    actual=cycles_fold(v,q)
    assert actual==expected==closed(v,q)[0]
    g=[-z for z in arm([-x for x in actual])][1:-1]
    assert g==[0,(q-5)//2,q-1,(q+7)//2,0,(q+7)//2,q-1,(q-5)//2,0]
    bad,block=defect(g,q)
    assert bad==q+5 and block==[0,2]
    # Direct lattice-selector certificate for all members of the family.
    phases=[v[(-j)%16]+q*j for j in range(16)]
    order=sorted(range(16),key=lambda j:phases[j]%(16*q))
    assert order==[3,4,5,6,7,15,14,0,8,13,12,1,9,11,10,2]
    assert (sum(phases)-sum(z%(16*q) for z in phases))//(16*q)==-3
    return dict(q=str(q),old_positive=str(p),old_negative=str(2*q+1),
                old_trimmed_core=23,maximum_doubled_deficit=str(bad),worst_core_block=block)


def main():
    rows=[]
    for k in [128,256,512,1024,2048,4096,8192]:
        row=run(k)
        rows.append(row)
        print(json.dumps({key:row[key] for key in ['k','regular_passes','deficit_over_q_decimal',
                       'deficit_over_d_delta_decimal','worst_core_block'] }),flush=True)
    static=[counterfamily(32*s-1) for s in range(2,258)]
    static += [counterfamily((1<<k)-1) for k in [16,32,64,128,1024,8192]]
    result=dict(all_checks_passed=True,
                scope='exact local interface counterfamily plus finite faithful first-band diagnostics; no full-word conclusion',
                static_counterfamily_checks=len(static),static_examples=static[-6:],rows=rows)
    Path('scratch-agent-affine-rising-core-floor-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')


if __name__=='__main__': main()
