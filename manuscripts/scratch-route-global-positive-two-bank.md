# A uniformly bounded conductor from two genuinely paid matching banks

2026-10-18. New actual recursive prefix, allowing many low-move passes.
Every pass below is a real fundamental acquisition on the same ordinary
input. Its uniform small-conductor theorem is proved; its required
wholeword move price is not. Research continues at the shared fee.

Let d=2^J, R=bd+1, b>=1. Initially hold d,R. Recursively execute twice
P_(d/2)(R) on the original array. At the resulting true checkpoint the
even ray is the child output T, and the retained set is <2T,R>.

Inductively c(T)<=2R-1. Put e=d/2 and execute these two finite banks:

1. EVEN AUXILIARY: for each h in [R,R+e), buy the gap 2h if missing.
2. ODD PRIMARY: for each odd g in [R,R+d), buy g if missing.

Choose any fixed order inside each bank. Gray order on the residue
indices is the current fee candidate. Every skip is compiled from the
actual semigroup, so the entire finite word is input independent.

At auxiliary entry, 4h and 6h are even with half at least 2R. They
are genuinely held by the completed child. Thus every 2h acquisition
has its true 2g,3g parents. After this bank every even integer >=2R
is genuinely held: its half has a representative in [R,R+e), and
the corresponding multiple of the retained child modulus e fills
the remainder. Retained R then gives every odd integer >=3R.

Consequently every primary g has held even double >=2R and held odd
triple >=3R. After all primary representatives, every odd integer >=R
is held. Even integers >=2R were already held. Therefore

    c(P_d output)<=2R-1.                              (TB1)

This proves the induction from d=1. No bounded-arity pass remains:
the auxiliary bank converts the tempting nonmatching R-window into
a fully matching true word, with all acquisition explicitly paid.

## Each bank has the actual fixed-role property

Every pair sum of auxiliary gaps is even >=4R and entry-held. Every
triple sum is even >=6R and entry-held. More generally all adverse
longer path sums have their real retained barrier. Thus the established
fixed-role argument applies to the WHOLE auxiliary bank, not merely
to each individual matching pass.

At primary entry every pair sum of its supported odd gaps is even
>=2R, and every triple sum is odd >=3R. Both are actually held.
The same fixed-role argument therefore applies to the whole primary
bank. Roles can differ between banks, so their numeric fees still
require one shared history argument.

## Exact retained output, count, and physical scales

In fact for d>=2 the output numerical semigroup is exactly

    d N_0 union {odd n>=R} union {even n>=2R}.          (TB2)

Every acquired gap belongs to this set, including the recursively
scaled child acquisitions; conversely the two banks establish all
listed members. This set is closed under addition. For d>=4 its
conductor is 2R-3, since 2R-4 is the last even nonmultiple of d below
2R. For d=2 it is R-1. The cofinite set is the actual retained output
of the executed word, not a claim about its full numerical image.

For d>=4 the primary bank has exactly d/2-1 noninert gaps: its first
odd R was already held and all others differ from it by less than d.
The auxiliary child-coordinate h window has only even missing
members. Every odd h>=R was child-held by TB2, and the unique child
modulus multiple in the window is also held. Its exact active count
is d/4-1. Since P_2 is empty,

    |P_d|=|P_(d/2)|+3d/4-2
         =3d/2-2 log_2 d-1.                          (TB3)

An actual bank at physical stride s=2^v uses primary gaps in
[sR,sR+sd), or auxiliary gaps in [2sR,2sR+sd). At the main node
sd=q and R=q+1, so all gaps of either bank lie in [sR,3sR).
Each bank spans O(1) dyadic physical scales and each physical scale
meets only O(1) adjacent hierarchy levels. This is an exact uniform
layout, avoiding the unproved stronger conductor claim for the old
least-residue sweep. It is not a fee estimate.

## An explicit reverse-predecessor relation

In local coordinates the active primary word consists of

    R+2t,              1<=t<=d/2-1.

Its order under reflected residue Gray is reverse reflected Gray on
t, deleting t=0. The active auxiliary word consists of

    2(R-1+2t),         1<=t<=d/4-1,

in forward reflected Gray order on t. Therefore this auxiliary word
is EXACTLY the reverse of the already executed child's last physical
primary word, with every gap decreased by2. At stride s the decrease
is 2s. The child prefix and the auxiliary predecessor word share the
same real input history; they are not independently maximized.

This explicit adjacent-gap pairing is a possible shared transport or
recording mechanism. It does not make the predecessor pass inert or
identify its numerical fee with the earlier pass's fee.

## Finite calibration and the remaining target

The pure constructor is `scratch-route-global-positive-two-bank.py`.
It checks real parent eligibility at every actual Apéry update. Literal
q-periodic matching replays on one unchanged initial source gave:

    q       passes     c       canonical density    sampled maximum
    16          15     31             .75                1.0625
    32          37     63            1.00                2.0625
    64          83    127            1.25                2.6875
    128        177    255            1.50                3.25
    256        367    511            1.75                4.43359375
    512        749   1023            2.00                4.8984375

The sources include a genuine affine input and fixed sparse/fractal
chip profiles. These values are calibration, not all-input upper
bounds. The decisive positive objective is a uniform ordinary
wholeword price o(log^2 q) per key, using the reverse-predecessor
pairing and the actual fixed-role banks across their constant-overlap
physical hierarchy. Since TB1 gives conductor O(q), any such paid
price would enter the established all-N bootstrap. The O(q) scan
count stays explicit; no comparison improvement follows from a
successful moves-only theorem without its separate scan bound.

Independent `scratch-route-global-positive-two-bank-paid-check.py`
recomputed18 complete outputs with Dijkstra coin shortest paths and
checked954 genuinely fundamental acquisitions. Fifteen ordinary
linear-extension histories then executed120 whole banks,423 passes
and91527 successful shifts. It checked the fixed source/sink roles
for each entire actual bank, numerical monotonicity on those roles,
every2g/3g parent and the terminal retained orders. These are indexing
and actual-execution diagnostics; TB1--3 are the all-size proof.
