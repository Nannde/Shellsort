# Rolling birth-boundary cuts: an exact certificate for cross-band old queue

2026-10-10. Independent note; shared manuscript unchanged.

The static first-violation cuts of the canonical birth input charge only
the Green term. A safe partial repair is to keep every cumulative boundary
between original birth bands as a binary color projection and update that
projection after each actual pass.

For a boundary t, let M_t(j) be the binary word indicating whether the
current rank at a position is below t, immediately before stage j. At the
initial state these are the reflected semigroup cuts. A complete q_j-sort
acts on every binary projection by the same operation: on each q_j-chain,
move its low bits to the chain's low physical end while preserving their
count. Therefore M_t(j+1) is obtained from M_t(j) by chain compression;
this update uses only the binary mask and is simultaneous for all nested
birth boundaries. The nested masks are exactly the current projections of
the same actual rank word, so they are a valid common-cut history.

At stage j, take the union over all birth boundaries of target-chain
inversions of M_t(j). A pair of old tokens is counted iff its two current
ranks lie in different original birth bands and are inverted. Since every
pair of different bands is separated by at least one boundary, the union
has no overlap overcount and equals

\[
 X_j=\#\{x<y:x,y\in I_j, q_j\mid y-x,
          \operatorname{band}(a_j(x))>\operatorname{band}(a_j(y))\}.
\]

Here a_j is the current old queue from §139 and I_j is the old set. Thus
the exact stage identity refines to

\[
 \kappa_{q_j}=\Gamma_j+X_j+Y_j,
\]

where Y_j is the same-original-band old-old inversion count. The rolling
boundary score \(\sum X_j\) is a valid lower certificate on this one fixed
canonical input and pays the cross-band part of the old queue. It is not
the static Green score: masks can be inverted, repaired, and inverted again
after later passes, so the same physical pair may contribute at several
stages with different target gaps. This is the justified temporal rebirth
that the first-violation construction lacked.

The update is deterministic and compact. For each active boundary and each
residue r modulo q_j, replace its chain bits by (1^c0^{|chain|-c}), where
c is the number of low bits in that chain. Since all boundaries use one
rank word, one may instead maintain the old queue and derive all masks;
the binary formulation makes the common-cut compatibility explicit.

## Checks and finite values

`diagnose_agent_rolling_birthcuts_61.py` audits the recurrence against full
rank insertion. Exhaustive words of lengths 0,...,4, gaps 1,...,B+1 for
B<=6 (5,630 words, 21,354 stages) pass all checks, including repeated and
non-descending words. The script verifies at each stage:

* compressed masks equal the actual rank-threshold projections;
* their union score equals the current old queue's cross-band inversion;
* full insertion cost is Green plus cross-band plus same-band terms.

Selected totals:

| D | family | Green | rolling Green+cross | actual | same-band remainder |
|---:|---|---:|---:|---:|---:|
| 1,024 | Pratt | 1,023 | 3,136 | 5,141 | 2,005 |
| 2,048 | Pratt | 2,047 | 6,931 | 12,123 | 5,192 |
| 65,536 | Pratt | 65,535 | 327,594 | 731,009 | 403,415 |
| 1,024 | Hibbard | 4,827 | 5,027 | 8,999 | 3,972 |
| 65,536 | Hibbard | 2,211,148 | 2,310,947 | 4,299,679 | 1,988,732 |
| 1,024 | four-family union | 2,617 | 3,683 | 8,245 | 4,562 |
| 65,536 | four-family union | 1,295,943 | 1,818,970 | 4,918,025 | 3,099,055 |

The remaining same-band term is substantial. Splitting each birth band into
post-birth rank cuts would charge it, but those cuts are not protected by
the initial birth-band argument. If one updates all such cuts from the full
rank state, their union is exactly the complete insertion cost and hence is
an exact simulation in disguise. A useful asymptotic theorem therefore needs
a nontrivial restriction on dynamic refinement or a bound on the same-band
remainder; this note supplies neither.
