# Old-order violations inside insertion localize to one key and one frontier

2026-10-14. Root continues after section358, alone. This is an all-input
standard-insertion refinement of the temporary old-constraint term, with
a genuine semigroup-hole bound for the exterior occupation. It uses the
classical complete-pass retained-order theorem, but does not incorrectly
apply it after each microscopic exchange. No Lean/priority claim. A small
all-scale whole-word occupation budget remains open.

## Two honest complete prefixes bracket the unfinished insertion

Let z be the actual array at entry to a complete q-pass. Suppose z is
h-sorted for every h in an old set G (its generated semigroup is included).
At outer insertion index e>=q, define

    B=T_q(z restricted to[0,e)),
    C=T_q(z restricted to[0,e+1)).

Both are REAL complete prefix sorts of the SAME original pass-entry array,
and so both retain every applicable old h-order on their finite domains.
The already processed prefix before this insertion equals B exactly.
The added original key K=z_e belongs to the q-class e mod q. All other
q-classes have identical arrays in B and C. In the active chain, insertion
is the usual sorted-list insertion: its current unfinished list is

    B_0,...,B_(r-1), K, B_r,...,

where K's current physical position is p=e-sq and its final chain position
in C is at or before p. Non-active prefix positions equal BOTH B and C;
active positions before p equal B; active positions after p equal C.
All unprocessed positions greater than e still equal z.

## Uniform localization theorem, at EVERY microscopic checkpoint

Within the current physical prefix[0,e], any violated old h-order MUST
have the active key K as its SMALLER right endpoint, at position p.
Every old h-pair wholly inside the unprocessed suffix is still ordered.
Thus every current old violation is either

    crossing the outer frontier e | e+1,
    or ending at the ONE active key inside the processed prefix.

Proof for prefix pairs not incident to K: if neither site is in the active
q-chain, B and C coincide there. If only the left site is active, the
right site has B=C, so B-order proves the pair if the active site is
before p, and C-order otherwise. If only the right site is active use
the same choice. If both sites are active and avoid K, they occur in the
same increasing chain of B-values even if they straddle K, so they are
ordered. These cases cover every prefix pair without K. For an outgoing
pair from K at p to p+h<=e, its right endpoint equals C_(p+h). The final
sorted active chain gives K<=C_p, while retained C h-order gives
C_p<C_(p+h). Therefore outgoing old violations are impossible; only an
incoming h-pair ending at K can fail.

For EACH old h<N, this gives a direct temporary-defect bound

    Z_h <= number of h-pairs crossing e | e+1 + 1,
    number crossing = max(0,min(e,N-h-1)-max(0,e-h+1)+1).

At completed insertion checkpoints the additional1 disappears because
the whole processed prefix equals C. This does not say the whole array
is h-sorted before the end of the PASS: crossing-frontier pairs may still
be inverted. At complete pass end the frontier is empty and the marker
is settled, so all original old orders are restored.

The marker exception is necessary: initial3-sorted(2,3,0,4,5,1), during
gap1 insertion of original key1 at outer index5, has state(0,2,3,4,1,5)
with active key at4 and internal old lag3 inversion fromsite1 to4. The
frontier exception is necessary in358's five-key example. Neither example
permits arbitrary violations away from these two actual supports.

## A microswap hole bound that does not drop temporary violations

At a PRE-successful-exchange checkpoint of that insertion, the active key
B=K is at j, its larger chain predecessor A is at i=j-q. Define the old
semigroup S of the pass-entry retained gaps and

    H_S(t)=#{1<=L<=t:L notin S}, H_S(0)=0.

For the exterior occupation E_e of358, every higher key to the left of i
forms a violated old pair with A if its distance to i belonged to S.
Both endpoints are in the processed prefix and neither is K, so this
cannot happen. These left corners are at most H_S(i).

Every lower right-corner key atsite l with j<l<=e similarly forms an
inversion with A at lag l-i>q; neither endpoint is K. Those lags must be
old holes, contributing at most H_S(e-i)-H_S(q). The remaining lower
keys lie in the still original suffix l>e and contribute at most N-e-1.
Therefore every actual microswap has the genuine bound

    E_e <= min(N-q-1,
               H_S(i)+H_S(e-i)-H_S(q)+N-e-1).

This applies to the WHOLE actual inner insertion, not only the first
exchange of a pass. The two temporary supports have been retained and
resolved rather than incorrectly assuming all old orders hold globally.
It is sharper than replacing the entire intermediate violation stock by
an arbitrary Z_S. It still does not prove the SUM of E_e is small: the
unprocessed suffix term can be large, and358's genuine linear-cost/
quadratic-stock family shows that this is real source geometry, not a
missing constant-factor payment by moves or scans.

Any proposed joint temporal potential can now distinguish completed-pass
constraints, completed-prefix constraints, and the one active numerical
key. These are different admission clocks; merging them silently loses
the actual old-order coupling. The remaining quantitative goal is to
bound or cancel the retained frontier traffic on the same full input,
along with scans/records and all divisor/rank-residue geometry.
