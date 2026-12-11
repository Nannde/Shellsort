# A finite weighted resonance certificate for arbitrary fixed gap words

2026-10-14. Root working alone. Analytic finite-source theorem. No Lean
verification. This generalizes the actual-cost mechanism of §§368–369
to arbitrary orders/repetitions using gap-dependent phase bins and exact
annihilation of short old gaps. It does NOT prove the final universal
super-NlogN lower or a matching upper.

## Input-independent word and a real split

Fix N>=2 and ANY legal sorting word Q=(g_1,...,g_P), with1<=g_i<N,
chosen before the input. The word may be nonmonotone and have repetitions.
Choose an actual cut j<P and let G=max(g_(j+1),...,g_P)>=1. Every prefix
gap is retained, and G is the true suffix maximum, not merely its first
gap. This prevents accidentally assuming later gaps remain small.

Pick integers d>=2, A>=32 with dA<=N. For each DISTINCT prefix gap g
write c_g=floor((g-1)/d). Let

    k=gcd(d, {g in prefix: c_g=0}),                        (1)

where k=d if the set is empty. Define the active head set

    H_A={g in prefix: 1<=c_g<floor(A/2)}.

Old gaps with c_g>=floor(A/2) will be harmless by the full triangle's
height range, without a phase constraint. For each active head gap use
its own bin count

    b_g=ceil(A/c_g),  L_A=product_(g in H_A) b_g.            (2)

The empty product is1. Assume the explicit certificate condition

    k>=16 L_A.                                            (3)

Then a SINGLE ordinary finite input x exists with the entire real prefix
fixed, every prefix move fee zero, and the full true word satisfying

    W_Q(x)>=N d A/[8192(2G-1)],  C_Q(x)>=W_Q(x).           (4)

The certificate's data are the actual prefix, actual suffix, d,A and
their integer allowances/products. It is not an oracle on all inputs,
not a stagewise choice of different characters, and not a spectral upper
price. Different cuts/certificates may be compared by MAX; they cannot
be summed without a new common-input construction.

## One character with all constraints, including short old gaps

Use L_A+1 points u=0,...,L_A in the torus whose g-coordinate is ug/k
mod1. Partition that coordinate into b_g equal bins. There are exactly
L_A boxes, so two points share a box. Their positive difference gives

    1<=u<=L_A,
    ||ug/k||_(R/Z)<1/b_g for EVERY g in H_A.                (5)

If H_A is empty choose u=1 directly. Set t=(d/k)u, an integer. Then
t<d and its phase orbit has length

    D=d/gcd(t,d)=k/gcd(u,k)>=k/u>=16.                      (6)

Every zero-allowance gap g<d is divisible by k by definition (1), so
tg/d=ug/k is an integer. Its phase is EXACTLY zero. Approximate small
phase would not suffice for these old gaps, since ceil(positive)>0.
This explicit annihilation keeps all short old constraints and all
divisor interactions, rather than discarding them as a sampling tail.

Repeated prefix gaps require only one coordinate: their identical
ordering constraint is checked once but all actual comparison passes
remain present and paid. Nonzero gaps divisible by k also have exact
zero phase, although leaving their redundant factor in (2) is allowed
and only makes this sufficient criterion conservative.

## A genuine finite permutation and every prefix comparison

For0<=r<d define the integer triangle

    F_r=floor[A min(tr mod d,d-tr mod d)/d],
    S=sum_r F_r, v_r=dF_r-S, X_i=i+v_(i mod d), 0<=i<N.    (7)

The raw numerical residue map is r->r-S mod d, a bijection independent
of t's gcd. Thus the finite keys are distinct, and rank compression
creates one ordinary permutation while preserving all comparisons and
its actual word history.

Circular triangular distance is1-Lipschitz; its exact integer drop is
bounded by

    max_r(F_r-F_(r+g))<=ceil(A ||tg/d||).                  (8)

For an active g, (5) implies A||tg/d||<A/b_g<=c_g, hence
the integer ceiling is <=c_g. For c_g=0 its phase is0, so the drop is0.
For the remaining g, any triangle drop is <=floor(A/2)<=c_g. Therefore
ALL prefix gaps obey

    X_(i+g)-X_i >=g-dc_g>=1.                              (9)

The actual prefix in its given order fixes x. Its move fee is0, and its
comparison fee is exactly sum_(i<=j)(N-g_i). Neither earlier scanning
nor later large gaps are free assumptions in this theorem.

## Actual finite inversion pairs and full-word movement payment

By (6), every Dth root of unity occurs exactly d/D times among the
residue phases. At least d/8 residues have phase in[0,1/8] union[7/8,1),
and at least d/8 have phase in[3/8,5/8]. For D>=16 this follows from
each region's1/4 total length and endpoint count error at most2.
For these low and high residues, respectively,

    F_low<=A/8, F_high>=3A/8-1,
    F_high-F_low>=A/4-1>=A/8.                             (10)

Take high-residue roots i<N/2. Since N>=dA>=32d, each high residue
occurs at least floor(N/(2d))>=N/(4d) times, giving at least N/32 roots.
For each low residue s and1<=h<=floor(A/16), define j=i+hd+s-r, where
r=i mod d. Then

    1<=j-i<dA/8, X_j<X_i, j<N.

Here floor(A/16)>=A/32, and dA<=N guarantees the counted partner stays
inside the finite array. Different (root,s,h) choices are different
ordered inversion pairs. Consequently

    Inv(x)>= (N/32)(d/8)(A/32)=N d A/8192.               (11)

There is no periodic density or finite-core equality in this count.
After the entire inert prefix, every actual suffix gap is <=G, by the
definition of G. Each successful inverted exchange drops ordinary Inv
by at most2G-1. The word finally sorts, so on THIS ONE actual trajectory

    (2G-1)W_suffix>=Inv(x).

This proves (4), with prefix moves0. Actual comparisons are >=moves.
No old sortedness is assumed during unfinished insertion microswaps;
the elementary inversion-drop formula holds on arbitrary current arrays.

## A necessary inventory for any proposed all-input bound

If this actual word has max_x W_Q(x)<=N U, then EVERY actual cut and
EVERY d,A satisfying the explicit conditions must obey

    d A<=8192(2G-1) U.                                   (12)

The same holds if max comparisons<=NU. This is a direct necessary
condition on arbitrary legal words, including nonmonotone orders and
repeated passes; it does not alone optimize over all words.

The strong small-gap prefix escape is honest: when the gcd k of its
zero-allowance constraints is1, condition(3) cannot hold. Also a later
large gap increases the actual G and weakens(4). These are real limits
of this prefix-fixed/suffix-span mechanism. In particular, one cannot
prove an unrestricted super-NlogN move lower by pretending either
escape is absent. Report13's all-gap move-optimal representatives may
use precisely such ordering freedom.

The bin product is a computable conservative sufficiency criterion,
not a necessary characterization of triangular sources: a particular
word can have a good exact character even when(3) fails. Existing
§332 directed cone and §§354–356 targeted tent admissions retain
their stronger character-specific information. The new theorem supplies
guaranteed ONE-character existence from the entire heterogeneous prefix
and then an ACTUAL full-word finite cost lower, rather than an inverse
spectral price barrier.

## Explicit two-scale corollary

Suppose an arbitrary real prefix fixes some short gaps with gcd divisor
k of d, and contains s distinct active head gaps whose c_g>=a>=1. If
k>=16 ceil(A/a)^s, dA<=N and A>=32, (4) applies with its true suffix G.
No comparable group-count or geometric spectral-weight assumption is
needed. This can test irregular schedules with arbitrary prior choices
at a particular cut. It is a MAX-over-cuts necessary test, not a sum
of different adversaries and not a matching theorem.

## Monotone amplitude selection is a finite algorithm

For fixed cut and d, k does not depend on A. The per-gap factor in(2)
can be written as1 when c_g>=floor(A/2), and ceil(A/c_g) otherwise.
For every c_g>=1 this factor is nondecreasing with A: it stays1 until
becoming active, jumps to at least2, and then the ceiling is nondecreasing.
Thus L_A is nondecreasing, and the feasible amplitudes32<=A<=floor(N/d)
with k>=16L_A form an initial interval, possibly empty.

The largest CERTIFIED amplitude can be found by integer binary search;
compute products only up to k//16 and stop when they exceed it. This is
an exact optimization of THIS sufficient guaranteed-existence certificate,
not of actual word complexity or all exact triangular characters. Its
integer bit costs are charged normally. For each cut/d its lower(4)
increases with A, so the last feasible amplitude is the best certificate
of this type at that cut/d. No new input is selected during the actual
sorting execution: the final maximizer still specifies ONE initial input.

## A necessary local density at a separated gap threshold

Suppose a real cut has all prefix gaps>=d and all suffix gaps<=d-1,
and max_x W_Q(x)<=NU with U>=1. Any descending word supplies such cuts.
Set A=ceil(32768 U), and assume dA<=N. Let r be the number of DISTINCT
prefix gaps with1<=floor((g-1)/d)<floor(A/2). Since no zero-allowance
gap occurs in the prefix, k=d, and every bin factor is at most A.
If d>=16A^r, the certificate applies and forces

    W_Q/N>=dA/[8192(2d-3)]>A/16384>=2U,

contradicting the proposed upper. Consequently

    r>log(d/16)/log A.                                  (13)

For d<16 the right side is negative and the conclusion is merely
vacuous, as it should be. Multiples of d may be removed from this count
because their phase is exactly zero; counting them only weakens the
necessary condition. The relevant gaps lie in a multiplicative window
of size about A above d, not in an entire unconstrained old prefix.

This is a condition on an arbitrary sequence WITH the stated separated
cut. It is not asserted at every threshold of a nonmonotone word: such
a cut may be absent. Dense move-optimal representatives can supply
enough head constraints, so (13) does not alone exclude NlogN moves.
The condition helps distinguish a genuine design escape from a discarded
constraint in a proposed lower proof.

## Verification

`verify_root_arbitrary_word_resonance_move_certificate.py` independently
chooses finite variable-bin collision witnesses, constructs literal raw
arrays, checks every old gap and physical arc, executes arbitrary-order
sorting suffixes with their true maximum G, counts actual W/C and each
inversion decrease, and checks the true whole-word lower. It imports no
constructor, affine kernel, laboratory or earlier verifier. The all-word
scope follows from the analytic proof; finite checks supplement it.

The completed run passed15 finite same-input whole words with arbitrary
prefix order and repeated gaps, including6 exact zero-allowance cases
and6 heterogeneous-bin cases;186 actual complete passes,26244096 moves,
27358543 comparisons and2048 sampled exact exchange-drop identities.
It separately checked14400 monotone amplitude-factor comparisons and
the explicit gcd1 failure boundary. The audit is
`scratch-root-arbitrary-word-resonance-move-certificate-audit.json`.
