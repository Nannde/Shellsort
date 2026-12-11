# First-small-gap bridges can contain a quadratic three-residue merge

CORRECTION: this source belongs only to Fix(H), not to DenseTail(H).
For k>=2 it violates gap4g>=H. The final dense-tail obstruction claimed
in the original draft was false; corrected constructive bounds are in
scratch-root-oct27-dense-tail-bridge-recovery.md.

2026-10-27. Solo, unregistered, not Lean verified. This calibrates the
bridge obligation; it is not a lower bound for all schedules.

Fix g>=1 and k>=1, let N=6kg and H=3g. Partition the array into 6k
consecutive blocks of length g. In block indices b=0,...,6k-1, put values
from three increasing rank bands according to b mod3:

    b mod3=0: LOW band,
    b mod3=1: MIDDLE band,
    b mod3=2: HIGH band,

and within each band order offsets r=0,...,g-1 and successive blocks
increasing. Every H-chain (fixed offset and block indices differing by3)
is increasing, so the input is genuinely H-sorted.

At gap g, each g-chain is

    L_0,M_0,H_0,L_1,M_1,H_1,...,L_(2k-1),M_(2k-1),H_(2k-1),

with every H above every M above every L, and each color internally
increasing. Counting the inversions between the three color pairs gives

    W_g = g(6k^2-3k) = N^2/(6g)-N/2.             FB1

Standard complete insertion executes exactly the chain inversion count.
The displayed H-order remains true at entry, so this is a legal bridge
source whenever a schedule has reached only the H-scale order and then
tries to cross to g=H/3.

For fixed g this is quadratic in N. For a growing bridge it is the exact
N^2/g scale, so a multiscale construction must either ensure g is large
at every unpaid bridge, pay this traffic through a stronger rank-residue
potential, or perform earlier nonmultiple work that destroys this
three-residue source. The balanced stencil cannot address the first bridge:
it needs a smaller retained support by the bridge-barrier lemma.

This family does not claim that arbitrary prior gaps preserve the source;
a different schedule can deliberately alter it. It only proves that the
entry condition "gap H alone is held" is insufficient for a cheap
first g=H/3 bridge. It does NOT apply when all gaps>=H are held: in that
stronger class the direct pass has fewer than2N moves.
