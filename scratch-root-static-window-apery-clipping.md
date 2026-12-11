# Exact common Apéry clipping for the static odd-window recursion

2026-10-17. Mutable positive arithmetic result; this is not a fee bound.
It keeps the entire true entry semigroup, rather than replacing the
entry by a conductor-only bound. No registered file is modified.

Let d=2e, R=bd+1, and let T be the genuinely acquired even-child output
in its own chain coordinate. It contains e and R. Write a_s for its
Apéry vector modulo e, and C=max a-e+1 for its conductor. The true
parent entry is exactly S=<2T,R>. Since R belongs to T and is odd,

    S_even=2T,       S_odd=R+2T.

Consequently the parent entry Apéry entries are EXACTLY

    w_(2s)=2a_s,       w_(2s+1)=R+2a_s.                 (AC1)

Set K=max(C,R). For each odd residue r modulo d let t_r be its unique
representative in [K,K+d). Execute every missing t_r once in any order.
All their doubles and triples are held at the real entry. The initial
minimum positive member of S is d: e is the child's minimum generator,
and all child static-window acquisitions are at least R.

Two new odd representatives have sum even and at least2C, hence that
sum already belongs to S. Therefore the new semigroup is simply

    S'=S union (union_r (t_r+S)),                       (AC2)

where an already held t_r makes no change. Products of two or more new
generators add no additional obligations. In particular, a new gap
cannot make a different missing window representative inert: any
positive old-semigroup increment is at least d, while the window
width is d. Thus the genuinely noninert set, the output semigroup and
all scan counts are independent of the order of the odd window.

The complete output Apéry vector has the following clipping recurrence:

    w'_(2s+1) = min(R+2a_s, t_(2s+1)),
    w'_(2s)   = min(2a_s, R+t_((2s-1) mod d)).         (AC3)

For the odd formula, a representation using one new odd gap adds an
even element of S. The zero element gives the same-residue window
representative. Any nonzero even element is at least d, making the
sum at least K+d, whereas that same-residue representative is <K+d.
Such an increment cannot lower the Apéry minimum.

For an even formula, the added old odd element is R+2u, u in T. The
choice u=0 gives R plus the appropriate window representative. If
u>0, then2u>=d, so its value is at least R+K+d, larger than that
available bound. This proves AC3. The proof does not assume the odd
representatives are processed in numerical order, or that outputs of
different passes can be optimized separately.

AC3 supplies an explicit binary hierarchy of the ENTIRE retained entry
for every subsequent actual phase. It recovers the earlier conductor
upper max(C,R)+R, but retains the low-order constraints that a conductor
summary discards. It also removes semigroup randomness when analyzing
alternative odd orders: the random word changes only the actual cost
orbit; the acquired gap set and next semigroup are fixed in advance.

A new pure inline check compared AC3 with the full constructor and its
Apéry updates on45 parameter pairs through d512, b in{1,2,3,5,8}; all
entries agreed. These finite comparisons check the representation. The
parity and minimum-increment proofs establish AC1--3 for all parameters.
This result does not control actual rank/runner congestion or prove a
small ordinary cost for any of the allowed orders. That global positive
obligation remains the active work.
