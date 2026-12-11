# Closed retained image of every binary static-window node

2026-10-18. Unregistered all-parameter arithmetic continuation, intended
to expose the EXACT input constraints for wholeword fee research. This
does not supply a fee bound or a global asymptotic improvement.

Use the actual static-window constructor in
scratch-route-entropy-fee-continuation-window-sweep.py. Let d=2^J,
R=bd+1, b>=1 integer. Its complete output Apéry vector modulo d is,
for J>=4,

    w_r = r+d min(br, b(J-1)+b*1_(r even)-1_(r>=d-3)).       (CF1)

Its conductor and minimum gap in the complete compiled word are

    c_d=bdJ-3,       min(word)=K_d=bd(J-1)-3.                (CF2)

The actual new odd phase purchases exactly the odd residues r>=J.
There are d/2-floor(J/2) such passes. Their numerical representatives
are

    t_r=r+d[b(J-1)-1_(r>=d-3)].                            (CF3)

All order variants share this exact set. In particular each true child
entry class for an inverse-fiber analysis is an explicit truncated
linear function with a parity plateau and a three-residue end correction.
It need not be replaced by a conductor-only relaxation.

## Bases and the exact induction

For d=4 one has w=(0,R,2R,R+2), c=2R-3, and word=(R+2).
For d=8 direct clipping gives

    w=(0,R,2R,2R+1,3R+1,2R+3,2R+4,2R-3).

Thus c=3R-6=bdJ-3 and min(word)=2R-3. These formulas follow from
the already proved parity clipping recurrence, not from numerical
extrapolation. Substitution of these eight entries into that recurrence
at d16 proves CF1 at J4 for every b. The four possible small-index
exceptions are retained by the min(br,...) term.

For the induction J>=5 let e=d/2. Write the child entries

    a_s=s+e m_s,
    m_s=min(2bs, 2b(J-2)+2b*1_(s even)-1_(s>=e-3)).

The child conductor is bd(J-1)-3 and exceeds R. Hence K=bd(J-1)-3,
and the odd representatives are exactly CF3. The old parent even and
odd Apéry entries are 2a_s and R+2a_s respectively. In height units
d this means m_s at r=2s, and b+m_s at r=2s+1.

For an odd r, clipping its old height to the representative height
T_r=b(J-1)-1_(r>=d-3) gives min(b+m_s,T_r). The child's capped
alternative is at least 2b(J-2)-1, so after adding b it is at least
b(2J-3)-1 >= T_r. The uncapped alternative b+2bs is br. Thus the
odd output height is precisely min(br,T_r), as in CF1.

For an even r>0, the alternative R+t_(r-1) has height
U_r=bJ-1_(r>=d-2). The child's capped alternative is at least
2b(J-2)-1 >= bJ for J>=5 and b>=1. The uncapped alternative is br.
Therefore the even height is min(br,U_r). At r0 the old height is0,
so its minimum remains0. This proves all entries of CF1.

The maximum entry is at r=d-4, namely bdJ+d-4: its uncapped
alternative is larger, and no other residue exceeds this value.
Subtracting d-1 proves the conductor in CF2.

An odd representative is missing exactly when its old height exceeds
T_r. The capped old alternative is strictly larger than T_r in this
induction (and in the explicit J4 base), so the test is br>T_r.
Away from the last three residues this is r>J-1; the last odd
residues satisfy it too. This proves the exact acquisition set/count.
In particular r=d-3 supplies the gap K itself. Every other new odd
gap is at least K. All scaled child gaps are larger: for J>=5,
their minimum is 2bd(J-2)-6 > bd(J-1)-3; the J4 base uses
2(2R-3)>3bd-3. Thus the whole-word minimum in CF2 is also proved.

## What this makes available, and what remains unpaid

These formulas specify the entire real retained image at every node,
including helix parameters b that increase down physical residue chains.
They can be substituted into the exact ordinary inverse 2-CNF or into
the same-input marked rank graph. They do NOT bound the cost of any
such trajectory. In particular each odd phase can still have growing
cost, so the separate phase maxima must not be added as one input.

A fresh pure inline comparison checked all entries on42 parameter
pairs J4..10 and b in{1,2,3,5,8,17}; every entry agreed. The algebraic
induction above is the all-parameter proof. No frozen verifier or
registration was rerun, and no new section has been registered.
