# Independent audit of the strengthened localized transport gate

This independent audit checks the conditional interface in
`scratch-root-affine-localized-transport-gate.md`, formulas LT1–LT9. It neither
modifies the frozen notes nor supplies the missing macroscopic entry-arm theorem.

The strengthened endpoint premise is sufficient: the final vector needs only the
same odd reflection and global positive `Q` sortedness. Along a symmetric path
from `c-x` to `c+x`, the sum of `Q+delta v` is
`2(v(c+x)+Qx)>=0`. This gives the favorable final error without an assumption on
its final falling arm, its center, or its final core slack. The input error on an
interval lying inside the entry falling core is between zero and half the entry
core slack. Consequently the exact tent inequality is

\[
\Phi(v_{\rm end})-\Phi(v_{\rm entry})\ge
\frac{\lceil h^2/2\rceil}{2}\big((p-Q)h-C_{\rm in}\big).
\]

The compact tent is exactly circle 1-Lipschitz. Its absolute mass is
`ceil(h^2/2)` and its first moment is `h/2` times that mass. These are exact
half-integer lattice identities, not continuum estimates.

Periodic bubble transport also checks exactly. A positive-residue adjacent swap
updates the two displacement entries by `(-z,+z)`, changes its potential by
`z(phi_(a+1)-phi_a)`, and decreases energy by `2qz`. Integer energy proves finite
termination. Each swap preserves the multiset of torus key residues as well as
the sum, so the terminal sorted vector is the same canonical fold. The verifier
also checks that the number of bubble swaps and their accumulated spans equal
the closed initial inversion count and closed inversion-span sum respectively.

The constants in LT7–LT9 follow with the displayed normalizations. In particular,
when `q_min>=M/2`, `p-Q>=M/4`, and `C_in<=(p-Q)h/2`,

\[
E_{\rm entry}-E_{\rm end}\ge M^2h^3/32,
\qquad
L_{\rm band}\ge r h^3/(128d).
\]

The entry normalization `p` is the previous last positive gap, retained unchanged
through the mandatory negative anchor. Its core cap is therefore inherited from
the previous band via exact negative-anchor core copying. It must not be
renormalized prematurely to the first positive gap of the new band.

The schedule's first decrement has the explicit bound
`Delta_first <= 9M/(8r)+1 <= 2M/r` whenever `M/r>=8/7`; for the source band it is
`Delta_first <= 3M/(8r)+2`. The registered trajectories below satisfy the stronger
fitting conditions and check every decrement exactly.

Independent verification with seed `2026101119` passed:

- 1,790 reflected-entry to actual folded-endpoint tent inequalities;
- 1,790 reflected-entry to independently generated globally `Q`-sorted endpoint
  inequalities, whose endpoints need not be unimodal or share the entry arm;
- 320 exact periodic bubble sorts containing 2,586 adjacent periodic swaps;
- four faithful registered trajectories, totaling 338 bands and 62,800 positive
  passes, with no replacement of profiles between passes or bands.

All 338 bands satisfied the entry-slack condition and the conditional energy and
move conclusions. This is evidence for the implemented conditional formulas;
the observed macroscopic arm lengths remain finite diagnostics.

|k|d|mesh|bands|minimum `(Eentry-Eend)/(M^2 h^3)`|maximum `Cin/((p-Q)h)`|
|---:|---:|---|---:|---:|---:|
|64|8|midpoint|53|3.7160712|0.0149618|
|64|8|alternating|53|3.7088505|0.0153122|
|128|16|midpoint|116|0.9302612|0.0180826|
|128|16|alternating|116|0.9215784|0.0246344|

No common ending core, fixed ending arm axis, strong pointwise rising-slope
floor, or continuum tracking theorem is used by this conditional argument. The
remaining asymptotic premise is a macroscopic entry falling core (or a sufficient
aggregate cubic entry-core bound) on the actual same orbit.

Artifacts: `verify_agent_affine_odd_tent_transport_61.py` and
`scratch-agent-affine-odd-tent-transport-audit-61.json`.
