# A row-level lower survives when the cooling ratio exceeds the radix

2026-10-28, solo continuation. This is a rigorous local lemma for the
PB mixed-radix source; it does not provide the missing cross-anchor
history for theta<1/4.

Fix an anchor H=2^h, radix B=2^t, digit places d_j=B^j<H, and a
mixed-radix coefficient field with gamma_j >= H+2d_j. Execute the
offsets H+d_j in any order. At the moment digit j is processed, every
earlier offset H+d_l with l>j is a multiple of d_j, so it does not
change the lower digit u_j modulo its radix b_j. Higher carries do not
change that lower digit either.

For every phase u_j and every 1<=a<=b_j-1-u_j, adding
a(H+d_j) produces no carry out of digit j. Its raw value change is
exactly a(H+d_j-gamma_j)<0. Hence it is a genuine inversion in the
current complete H+d_j chain, independent of higher carry signs and of
the within-row offset order. These inversions are distinct over all
phases, so the complete pass makes at least H(b_j-1)/2 shifts per
H-period. Summing the row gives

    W_row >= (H/2) sum_j(b_j-1).               FRL1

No condition relating the next-anchor ratio R to B is used. The stronger
PB/AO equality and next-stage reactivation do require a carry cone.
FRL1 is only an entry-row lower.

For sparse cooling, all but at most one digit have b_j=B, so the first
actual row costs Omega(HBm) on this source even when R>B. Finite rank
stitching applies to this one row whenever its dependency radius fits N.

The unresolved step is cross-anchor transport: when R>B, the anchor output
is not known to retain a coefficient field with the same lower bounds at
the next stage. FRL1 cannot be summed across stages without a new
regeneration or transport payment, so it does not extend SW6 alone.
