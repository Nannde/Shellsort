"""Moves transfer derived from the registered §536 energy transport cap."""
from fractions import Fraction as F
from math import isqrt
from scratch_root_centered_residue_transport import centered_transport_cap as anchor_transport_cap
from scratch_root_nested_atom_rank_transport import universal_atom_caps
from scratch_root_anchor_residue_transport import floor_surd_plus


def anchor_transport_move_cap(n,anchor,frame,*,coarse_cap=None):
    if any(type(v) is not int or v<1 for v in (n,anchor,frame)):
        raise ValueError('positive length, held anchor and frame required')
    cap=anchor_transport_cap(n,anchor,frame,coarse_cap=coarse_cap)
    d=frame;U=F(cap['energy_upper'])
    # Local ranks are dimensionless rows, not physical positions.
    # A key with s smaller inverted partners has distinct rank spans and
    # pays at least s(s+1)/2. Hence E_d/d >= (W^2/n+W)/2.
    bound=F(2*n,d)*U
    root=floor_surd_plus(F(-n,2),F(n*n,4)+bound)
    root=min(root,universal_atom_caps(n,d)['inversions'])
    return dict(status='PROVED_ANCHOR_MOVE_TRANSFER',successful_moves_upper=root,
                move_bound_squared=bound,move_quadratic_budget=bound,energy_upper=U,
                transport=cap,
                scope='ALL anchor-sorted ordinary inputs; exact rational square-root '
                      'rounding and no additional gap or free scan')
