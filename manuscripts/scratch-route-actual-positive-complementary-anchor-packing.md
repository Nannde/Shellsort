# Complementary true old anchors give unconditional conflicts in the actual mask

2026-10-18. Positive actual-mass lemma using old anchors BOTH smaller and
larger than the current gap. It is not a wholeword price estimate.

Let one ordinary complete g-pass X->Y be an actual isolated matching,
and let b_i indicate its selected source i. Suppose 0<a<g and BOTH
g-a and g+a are genuinely held by its entry X. Then

    b_i b_(i+a)=0 for every integer i.                 (CP1)

Bits outside the actual finite source domain are zero. If both bits
were1, the old(g+a) comparison of i with i+a+g would give

    Y_(i+g) < Y_(i+a).

The old(g-a) comparison of i+a with i+g would give

    Y_(i+a+g) < Y_i.

The actual output has both g-orders Y_i<Y_(i+g) and
Y_(i+a)<Y_(i+a+g). These four inequalities form a strict cycle. All
coordinates exist because both selected pairs are real, proving CP1.

Thus a complementary pair of true old anchors creates a numeric-output
INDEPENDENT exclusion in the actual mask. It does not use the false
claim that a large old anchor R>g supplies a positive-lag MB1 gradient.

Let T be any finite integer set with diameter at most g. Suppose every
nonzero difference a between its elements is either g itself, or has
0<a<g with both g-a,g+a genuinely old-held. Then the translates A+t,
t in T, of the actual selected-source set A are pairwise disjoint:
CP1 handles smaller differences, and the true matching conflict handles
difference g. They all lie in an integer interval of length

    N-g+diam(T) <= N.

Consequently the genuine all-input fee obeys

    |T| W_g(X) <= N.                                 (CP2)

There is no padding error or reset of the source in this finite bound.
It is a schedule-only certificate when T and its complementary anchors
are compiled from the actual retained semigroup before the pass.

For an arithmetic progression T={0,a,...,La}, it suffices to have all
positive g+ka,g-ka old-held for1<=k<=L with ka<g, with a terminal ka=g
allowed by the matching conflict. Then W_g<=N/(L+1).

The fresh `scratch-route-actual-positive-symmetric-packing.py` compiles
these AP certificates on the true new two-bank semigroup history. Its
bounded AP search does not establish optimal packing. It also does not
give a sub-log-squared sum for that word: most early Gray choices still
have small packing numbers. A wholeword proof must additionally exploit
the same numeric state's defects, or the child/auxiliary reverse-minus2s
relation, rather than replace all pass fees by independent CP2 bounds.
