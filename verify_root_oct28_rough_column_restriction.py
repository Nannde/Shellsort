"""Exact 3-runner source conjugacy and high-priority paid-prefix recursion."""
from fractions import Fraction
from pathlib import Path
import json
from scratch_root_oct28_rough_core_history_probe import source_displacements, requests


def row0(z,R):
    return z+(R-1)-2*((pow(3,-1,R)*z)%R)


def raw(v,i):
    return i+v[i%len(v)]


def matching(v,g):
    R=len(v)
    assert all(v[i]<2*g+v[(i+2*g)%R] and v[i]<3*g+v[(i+3*g)%R]
               for i in range(R))
    starts=[i for i in range(R) if v[i]>g+v[(i+g)%R]]
    chosen=set(starts)
    assert all((i+g)%R not in chosen for i in starts)
    out=v.copy()
    for i in starts:
        j=(i+g)%R
        out[i]=v[j]+g;out[j]=v[i]-g
    return out,len(starts)


def priority(g,core):
    return core*(g//core)**2


def main():
    counts=dict(source_identities=0,monotone_steps=0,prefix_state_identities=0,
                recursive_fee_equalities=0,inert_nonmultiple_requests=0,cases=0)
    records=[]
    for m in range(1,8):
        R=1<<m
        inv3=pow(3,-1,R)
        for z in range(-3*R,3*R):
            assert row0(z+3,R)>row0(z,R)
            counts['monotone_steps']+=1
        for k in range(1,9):
            large=source_displacements(m,k)
            small=source_displacements(m,k-1)
            def check(v,w,initial=False):
                for residue in range(3):
                    delta=(inv3*residue)%R
                    lam=(residue-3*delta)//R
                    for t in range(-R,2*R):
                        left=raw(v,3*t+residue)
                        right=row0(3*raw(w,t+delta)+lam*R,R)
                        assert left==right
                        name='source_identities' if initial else 'prefix_state_identities'
                        counts[name]+=1
            check(large,small,True)
            P=11*(R//2)**2
            U=2*max(max(map(abs,large)),3*max(map(abs,small)))+2
            large_fee=small_fee=0
            active=0
            for g,core in requests(U,[1,5,11]):
                if priority(g,core)<=P:
                    continue
                if g%3:
                    assert g%R==0
                    out,fee=matching(large,g)
                    assert out==large and fee==0
                    counts['inert_nonmultiple_requests']+=1
                else:
                    assert priority(g//3,core)==Fraction(priority(g,core),9)
                    large,fee=matching(large,g)
                    small,fee_small=matching(small,g//3)
                    assert fee==fee_small
                    large_fee+=fee;small_fee+=fee_small
                    check(large,small)
                    counts['recursive_fee_equalities']+=1
                    active+=fee>0
            # Replay the lower-level prefix directly from its own requests.
            direct=source_displacements(m,k-1)
            direct_fee=0
            Us=2*max(map(abs,direct))+2
            for g,core in requests(Us,[1,5,11]):
                if 9*priority(g,core)>P:
                    direct,fee=matching(direct,g);direct_fee+=fee
            assert direct==small and direct_fee==large_fee==small_fee
            counts['cases']+=1
            records.append(dict(m=m,k=k,R=R,priority_cutoff=P,
                                high_prefix_moves_per_period=large_fee,active_passes=active))
    result=dict(status='PASS',counts=counts,cases=records,
                scope='exact paid-prefix recursion; no positive per-layer fee lower proved')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status=result['status'],counts=counts,last_case=records[-1])))


if __name__=='__main__':
    main()
