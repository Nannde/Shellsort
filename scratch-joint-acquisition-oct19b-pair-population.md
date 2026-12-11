# Original middle-rank depletion in ascending digital acquisition

2026-10-19. Genuine same-history partial fee for the digital dictionary.
This corrects and REPLACES an earlier unproved stage-window suggestion.
An individual helper exchange does not freeze its endpoints' fine
residues: later helpers in that same kernel can change those residues.
Only the exact complete-kernel ENDPOINT is used below.

Fix B>=2, K=B^t, and request g_j=K+B^j in ascending j=0,...,t-1.
Implement each request by ANY fixed word of multiples of g_j ending
in g_j, so its output is exactly the direct g_j-sort. All future
requests and helpers in stages k>j are divisible by B^(j+1).
One may use the finite FM truncated Pratt kernel with multiplier h<m;
its boundary passes need not be matching.

Consider ONE fixed pair of original numeric labels lo<hi, and put
delta=hi-lo. If it exchanges anywhere in stage j, both keys lie in
one g_j-runner throughout that entire kernel. At its sorted endpoint,
their normalized runner positions differ by

    r=1+# {original middle ranks in this actual g_j-runner},
    1<=r<=delta.

Their physical position difference is exactly r*g_j. If B does not
divide r, they lie in different residue classes modulo B^(j+1).
Every later stage preserves those classes, so the pair can NEVER
exchange in another stage.

If B divides r, count the middle keys between their two final runner
positions. Since g_j/B^j=K/B^j+1 is congruent to1 modulo B, exactly
r/B-1 of these middle keys share the endpoints' finer residue, while
the other (B-1)r/B>=B-1 keys occupy different finer residues.
They are distinct ORIGINAL intermediate numeric ranks, and can never
rejoin the endpoints' frozen class at any later stage.

Track all intermediate ranks whose keys share the pair's current
frozen B^j-residue. This set only shrinks as j increases. Other
g_j-runners may retain all their middle keys in the endpoints' next
class, but cannot restore the at least B-1 ranks just removed from
the pair's own runner. Thus every interacting stage EXCEPT the last
consumes at least B-1 distinct original intermediate ranks, giving

    # {stages where this original pair exchanges}
        <=1+floor((delta-1)/(B-1)).

In particular, if delta<B, that pair can exchange in only ONE stage.
This is not a claim that the interacting stages form a bounded window;
they need not. It is an irreversible shared middle-population budget.

There is a stronger group-incidence form for a fixed original numeric
interval I with |I|<B. If two I-keys merely belong to the same g_j-runner
at the start of a stage, their final runner-rank separation is less
than B, whether or not they ever exchange. They therefore enter
different frozen finer classes and can NEVER share a later-stage
runner. Actual I-population groups from distinct stages intersect in
at most one original key. This statement holds uniformly over EVERY
relabeling within I: the nondecreasing quotient collapsing I to one
color commutes with every complete pass, so its coarse site history
and group sizes are independent of that relabeling. Key membership
within those coarse groups may differ between histories; it is not
silently frozen across relabelings.

If each stage uses at most P complete insertion passes, an original
pair exchanges at most once in each pass, even for nonmatching top
boundary passes. Therefore the WHOLE phase has

    W_(numeric span<=D)
      <= P sum_(delta=1)^D (N-delta)
                       [1+floor((delta-1)/(B-1))]
      <= NP[D+D(D-1)/(2(B-1))].

For D<B this simplifies to NP D, with NO t multiplier. Taking the
FM law P=O(log^2(2+d)), B comparable to L=logR, d a fixed power ofL,
and D=floor(c L/log^2L), this part of the actual phase costs O(NL).
The global original-rank spans larger than D remain unpaid, so this
is NOT yet an improved complete ordinary phase or wholeword bound.

To retain K=B^t in the DA architecture, choose B a power of two
comparable to logR and round R/L^4 DOWN to the nearest power ofB.
Then R/K lies between L^4 and O(L^5); the FM cutoff and pass count
stay polylogarithmic, and the acquired digit conductor still gives
a true shrinking next checkpoint. No input-dependent choice is used.

Fresh literal checker scratch_joint_acquisition_oct19b_pair_population.py
executed120 original histories, with41,855 distinct original pairs and
41,862 pair-stage incidences. It checks exact final runner separations,
actual removed ORIGINAL middle-rank sets, and the all-pair stage bound.
No frozen verifier or registration was invoked. The all-size proof is
the exact-sort endpoint and nested residue-class argument above.
