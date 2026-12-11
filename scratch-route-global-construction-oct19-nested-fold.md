# A whole ordinary nested-fold bill read from one original preimage array

2026-10-19. Independent constructive continuation. This gives an exact
same-input cost formula for complete nested folds; it gives no new
asymptotic worst-case bound. The global construction work continues.
No frozen registration, old verifier, Lean source or guide was touched.

Let x be any ordinary permutation of length N, and execute the literal
complete insertion passes 2^J,2^(J-1),...,1, with 2^J>=N. All earlier
gaps at the gap-h checkpoint are multiples of 2h. They preserve EACH
original 2h-chain multiset. The completed 2h pass has sorted those exact
multisets, so the actual input of the h pass is exactly Q_(2h)x, where
Q denotes complete chain sorting. In particular it is not a separately
chosen worst member of Fix(2h), nor a new periodic source.

For 0<=r<h, put n_r=|{i<N:i=r modh}|. Sort the ORIGINAL keys on this
h-chain by their numerical values. Let e_(r,k) be 1 if its kth key had
original position congruent r modulo 2h, and 0 otherwise. Put

    A_(r,k)=sum_(j<=k) e_(r,j).

Then the exact actual successful-shift count of the h pass is

    W_h(Q_(2h)x)
      = sum_(r<h) sum_(1<=k<n_r)
            |A_(r,k)-ceil(k/2)|.                       (NF1)

Empty chains contribute zero. The whole nested-word bill is the sum of
these expressions over h, always evaluated on the ONE original x.
The sorted ORIGINAL key lists at different h are nested restrictions;
they cannot be replaced independently in a proposed upper estimate.

Proof: Q_(2h)x has two internally sorted streams on an h-chain. Its
physical stream-type word is 0101..., starting with the r stream, and
the numerical final type word is e_(r,1),...,e_(r,n_r). Every inversion
exchange in the literal insertion merge crosses unlike stream types.
The total is precisely the binary earthmover distance between these
two type words. For binary words of equal weight that distance equals
the sum of absolute prefix-count differences, giving NF1. Equivalently
it equals the sum of absolute differences between their successive
positions of the r-stream keys. The true complete insertion merge
performs exactly this many adjacent h exchanges. QED.

This formula retains every ordinary endpoint and each original local
key multiset. It has no per-pass choice of numerical interleaving.
Its constructive use would be to choose or augment a fold so that the
sum of the actual nested imbalance terms has a common account; a
separate genus/arity maximum on every h discards that structure.
NF1 by itself does not provide such an account.

The fresh standalone diagnostic
`scratch-route-global-construction-oct19-nested-fold.py` compares both
forms of this bill against every literal insertion pass, and checks
that each actual checkpoint equals Q_(2h)x from its original source.
It uses arbitrary ordinary permutations and genuine p,R positional
linear extensions, with no free periodic completion.
Its completed fresh run checked1584 whole ordinary histories,
11451 literal complete passes and329976 actual successful shifts;
all exact identities passed. This is implementation validation of
the all-size argument, not an estimate of its worst growing sum.

The separate oct19 dyadic-fold probe also replaces coarse b-sized
chip piles by full stars-and-bars compositions of R. Those sources
exhibit sustained fine-scale fees missed by the old sparse calibration.
This changes the constructive route selection; it is not used to
assert a lower theorem or an unproved additive-arity upper bound.
