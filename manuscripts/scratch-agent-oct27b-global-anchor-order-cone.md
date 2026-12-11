# Changing the sparse-anchor order does not remove the tensor's stage bill

2026-10-27. An all-size ordinary same-source result for ANY permutation
of the m distinct sparse anchors H+B^j. It extends the descending-only
tensor lower; it does not refute a whole-history bound for the full
cooling word. The descending word retains the useful exact output
release DR, which is the continuing positive route.

## AC1. One ordinary tensor, all actual anchor orders

Let B>=64 be a power of two, H=B^m, m>=1, and set

    X_i=i+C-2H S_B(i mod H),
    C=H m(B-1),       g_j=H+B^j.

The numeric residues modulo H are physical residues, so this is an
integer rank-bijection with X_(i+H)=X_i+H. It holds H and every
K H+B^j for K>=2. Start from this SAME input and execute each complete
g_j-pass once in ANY fixed permutation. A possible initial H-pass is
inert. No independent worst entry is supplied to a later macro.

## AC2. Every actual macro has a uniformly local runner endpoint

For a>=1 the digit-sum inequality gives

    S_B(r+aB^j mod H)-S_B(r)<=S_B(a)
                              <=a/B+B-1.

Therefore whenever

    a>=K:=ceil[2(B-1)/(1-2/B)],

the actual source holds distance a g_j, because
X_(i+a g_j)-X_i>=a(H+B^j)-2H S_B(a)>=aB^j>0.
All these actual orders survive every intervening complete pass. Note
K<=2B+4 for B>=4, and in particular K<3B.

At any later complete g_j-pass, every entry inversion in that runner
has runner distance <K. A key's sorted destination is within K-1
runner slots of its entry position. To find the output at a given slot,
one therefore needs only candidate entries within K-1 and each such
candidate's inversion partners within a further K-1. The complete
endpoint is determined by the input runner window of radius 2(K-1).
This is locality of the ACTUAL complete insertion endpoint, not a
substituted network or an omission of distant scans.

## AC3. Earlier small anchors cannot destroy a whole large digit

Fix the next requested anchor j and put d=B^j. Composing the exact
locality windows of all earlier macros shows that its current value at
physical site i depends only on initial sites of the form

    i+sum_(l already requested) epsilon_l g_l,
    |epsilon_l|<=2(K-1).                              (AC1)

Modulo Bd, contributions from l>j vanish. The absolute UNWRAPPED
residue perturbation from all l<j is at most

    2K sum_(l<j)B^l < [2K/(B-1)]d.

Let v=ceil(2K/(B-1))+2. For B>=64, v<=8 and hence
M=B-2v>=B/2. If the current initial physical j-digit eta and eta+a
both lie in

    {v,v+1,...,B-1-v},

then the initial dependency cones at i and i+ad can be paired by that
physical translation without ANY j-digit carry. At every paired initial
site the raw numeric translation is exactly

    X_(z+ad)-X_z=a(d-2H).

Complete insertion commutes with a common physical translation and a
common addition to all compared numeric values. Applying this along the
paired finite cones in AC1 therefore gives the EXACT current relation

    Y_(i+ad)-Y_i=a(d-2H).                             (AC2)

Higher requested anchors do not invalidate it: their cone increments
are multiples of Bd, while all low increments were already included.
The current actual state remains H-periodic up to numeric translation.
Consequently

    Y_(i+a g_j)-Y_i=a(d-H)<0.                         (AC3)

Thus the next macro still has all those ordinary entry g-runner
inversions, regardless of the chosen earlier anchor order.

## AC4. Actual fee and finite scope

Per H-period, each of the M allowed consecutive j-digit values occurs
H/B times. All pairs of such values give the distinct AC3 entry
inversions. Their count is

    Wper_j >=(H/B)binom(M,2)>=H B/16.                 (AC4)

Complete insertion pays every entry runner inversion exactly once. Sum
over all m REAL macros on this ONE history to get

    Wper_block>=m H B/16.                            (AC5)

The same bounded-displacement finite ordinary transfer as in the root's
FD theorem applies to any macro order: the source has
|X_i-i|<=D=H m(B-1), every inverted swap preserves that envelope, and
a whole endpoint has physical radius4D. At original length sufficiently
large compared with Dm, a fixed positive fraction of complete periods
survives throughout. Rank standardizing once preserves every comparison
and hence all the counted ordinary fees. The resulting finite block
lower is Omega(NmB), including the ascending order.

This rules out fixing SC7 merely by permuting its anchors. It does not
rule out additional paid gaps, a different fixed global word, or a
whole-history output-release estimate. The exact descending digit
reflection has a very cheap later trajectory (DR6--7), so the mB stage
bill is still not an independently reset budget for all scales.

The fresh finite periodic ordinary calculations in
`scratch-agent-oct27b-global-anchor-order-tensor.py/-audit.json` agree
with the result in descending, ascending, middle-out and outside-in
orders. AC1--5, not those small observations, supply the all-size argument.
