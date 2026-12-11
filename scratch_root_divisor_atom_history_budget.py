"""Actual complete-pass divisor atom transport and paid regeneration.

Relies on registered 497 nonexpansion. No atomwise decrease is assumed.
Energy transport is an exact accounting coupling, not a routing of keys.
"""
from fractions import Fraction as F
from scratch_root_multiperiod_energy_transport import atom_energies,energy
from scratch_root_fast_affine_pass import step


def atom_transport(before,after):
    levels=sorted(before)
    if levels!=sorted(after) or any(x<0 for x in list(before.values())+list(after.values())):
        raise ValueError('matching nonnegative atom levels required')
    for e in levels:
        if sum(after[f] for f in levels if f>=e)>sum(before[f] for f in levels if f>=e):
            raise ValueError('tail dominance is required')
    remaining={f:F(before[f]) for f in levels};plan={}
    for e in reversed(levels):
        need=F(after[e])
        for f in reversed(levels):
            if f<e:continue
            mass=min(need,remaining[f])
            if mass:plan[(f,e)]=mass;remaining[f]-=mass;need-=mass
        assert need==0
    for f,mass in remaining.items():
        if mass:plan[(f,0)]=mass
    return plan


def potential(atoms,weights):
    return sum((F(atoms[d])*F(weights[d]) for d in atoms),F(0))


def actual_history(v,word,alpha=1):
    k=len(v)
    if k<2 or k&(k-1) or any(not isinstance(x,int) for x in v) or sum(v)!=0 or len({(i+x)%k for i,x in enumerate(v)})!=k:
        raise ValueError('zero-charge integer affine bijection required')
    if not isinstance(alpha,int) or alpha<1:raise ValueError('positive integer alpha required')
    levels=[1<<i for i in range(k.bit_length()-1)];weights={d:d**alpha for d in levels}
    initial=atom_energies(v);atoms=initial['atoms'];V0={d:energy(v)-initial['projection'][d] for d in levels+[k]}
    production={d:F(0) for d in levels};variation={d:F(0) for d in levels}
    P0=potential(atoms,weights);weightedmoves=0;rows=[];current=list(v)
    for g in word:
        if not isinstance(g,int) or g<1:raise ValueError('positive integer gaps required')
        before=atoms;oldP=potential(before,weights)
        out,W,span=step(current,g);atoms=atom_energies(out)['atoms']
        plan=atom_transport(before,atoms)
        D=min(k,g&-g)
        if D<k:
            assert oldP-potential(atoms,weights)>=weights[D]*(energy(current)-energy(out))
            assert span>=W
            weightedmoves+=2*g*weights[D]*W
        else:assert W==0
        for d in levels:
            change=atoms[d]-before[d]
            production[d]+=max(F(0),change);variation[d]+=abs(change)
            assert production[d]<=V0[2*d]
            assert variation[d]==initial['atoms'][d]+2*production[d]-atoms[d]
        rows.append(dict(g=g,W=W,D=D,plan=plan,potential_drop=oldP-potential(atoms,weights)))
        current=out
    for d in levels:
        assert variation[d]<=initial['atoms'][d]+2*V0[2*d]
    production_weighted=potential(production,weights)
    assert production_weighted<=P0/F(2**alpha-1)
    assert weightedmoves<=P0-potential(atoms,weights)<=P0
    return dict(output=tuple(current),initial=initial['atoms'],final=atoms,
                production=production,variation=variation,P0=P0,
                weighted_moves=weightedmoves,weighted_production=production_weighted,
                rows=rows)
