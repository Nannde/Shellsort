# Actual consecutive-generator acquisition can exceed its exact closure saving

2026-10-14. Root alone, continuing423's paid local comparison identity.
Reuses415/418's explicit q-major profile and the standard fact that an
insertion pass costs its entry-chain inversions. The new calculation
prices the lower, longer-chain q+1 pass exactly and compares it with
the SAME-input Apéry saving. Not Lean-verified. No priority claim.

## One input, one retained order, two actual closure options

Let t>=1, q>=2t, L=2t, N=Lq and H=tq. The ordinary permutation

    x_(kq+r)=L(q-1-r)+k,    0<=k<L, 0<=r<q,

is q-sorted: each residue chain rises by1. Its values are exactly0..N-1.
Let S=<q>, S'=<q,q+1>. At the band[H,2H),420 gives

    B={H+r:1<=r<q},
    B'={H+r:t+1<=r<q}.

All gaps in these bases are >=H; at N=2H their comparison counts equal
their mandatory scans on EVERY entry. Both options below are legal fixed
words, close the entire band for every q-sorted input, and are executed
literally on the SAME entry x:

    direct:    B;
    acquire:   (q+1), then B'.

The comparison saving from the removed t basis gaps is exactly

    D=sum_(r=1)^t(H-r)=t^2 q-t(t+1)/2.

Whether acquiring q+1 pays for this saving depends on its actual cost,
which is not its scan count N-q-1 alone.

## Exact acquisition moves on the q-major profile

Put g=q+1. The unconstrained inversion ceiling for its chains is

    U_g(N)=sum_(a=1)^(L-1)(N-a g)=(q-1) binom(L,2).

Here floor((N-1)/g)=L-1 because q>=L. A possible inverse pair begins
at i=kq+r and ends at i+a(q+1), with1<=a<=L-1. If r+a<q, its raw
key difference is a(L-1)>0, so it IS inverted. If r+a>=q, exactly one
residue wrap occurs and the difference is

    L(a-q)-a-1 <0,

so it is ordered. These are all possible pairs; no initial constraints
or external background are omitted. For lag a there are precisely
a(L-a-1) wrapped pairs: the valid start interval has L-a-1 complete
q-rows, followed by a final partial row ending before residue q-a.
Thus the complete standard insertion pass costs EXACTLY

    W_g(x)=(q-1) binom(L,2)-binom(L,3).

The loss binom(L,3) uses sum_(a=1)^(L-1) a(L-a-1)=binom(L,3).
All successful shifts, including long insertion episodes, are counted.

## Exact comparison correction from actual prefix minima

Every physical g-chain descends until its unique possible residue wrap,
then ascends across that seam and descends again. Every value in the
post-wrap segment exceeds every value in the pre-wrap segment: their
residue ranges are disjoint and the q-major rank blocks are disjoint.
Thus nonroot positions before the seam are exactly the chain's strict
prefix minima; no post-wrap key is a new prefix minimum.

For chain root r=q-s,1<=s<=L-2, the chain length is L-1 and it has
L-1-s post-wrap keys. No other chain has a post-wrap segment. The total
number of nonroot insertions that are NOT new prefix minima is therefore

    sum_(s=1)^(L-2)(L-1-s)=binom(L-1,2).

The exact insertion identity C=W+(nonroot nonrecords) gives

    C_g(x)=(q-1) binom(L,2)-binom(L,3)+binom(L-1,2).

This is not an inferred W+scan equality; the actual record correction is
derived from the original chain sequences. Empty sums at t=1 are zero.

## The exact SAME-input net fee is positive, not a uniform saving

Since both basis-only comparison counts are exact on every state,
423's local comparison identity now evaluates explicitly to

    C_(g,B')(x)-C_B(x)=C_g(x)-D
      =(t-1) [t q-(8t^2-7t+6)/6].

For t=1 this difference is zero. For every t>=2 and q>=2t it is strictly
positive, because the bracket is at least(4t^2+7t-6)/6>0. Thus adding
q+1 can remove many generic obligations while being strictly more
expensive than directly executing those obligations on an ordinary
q-sorted input. It cannot be justified as an ALL-entry comparison
improvement merely by its large Apéry-window saving.

The example persists at growing geometry. For q=2t and N=4t^2, the exact
excess is

    (4t^3+3t^2-13t+6)/6
     =N^(3/2)/12+N/8-13 sqrt(N)/12+1.

So the SAME-input net fee of this particular local substitution is
Theta(N^(3/2)), not a boundary-sized loss. Both local tasks here have
many basis comparisons; no universal Shellsort complexity lower follows.

## The retained q-order can be acquired on the same original input

The entry x is fixed by q itself, so the direct and acquire options can
both be preceded by an actual q-pass starting at x, paying C_q=N-q and
zero moves. More strongly, reverse x along every physical q-chain to
form a common original input z. A complete q-pass returns EXACTLY x and
has W_q(z)=C_q(z)=q binom(L,2), the maximum first-pass fee. Both complete
prefixes

    (q,B),       (q,q+1,B')

therefore pay their shared acquisition and have the same net difference
above on this ONE z. The calculation has not silently given q-order
for free or chosen a different worst input for each charged term.

The two outputs can differ. Adding the same smaller-gap sorting suffix
may favor either output; this calculation does not determine that
suffix difference. These are universally band-closing prefixes, not
complete sorting algorithms or a lower excluding every schedule.

## Use for the main and secondary directions

The result supplies a real paid acquisition counterweight to423's exact
semantic benefit. A new generator must be charged by actual C_g and
combined with subsequent output-compatible costs, rather than credited
with removed basis scans alone. The earlier central large-gap repair418
remains cheap on this profile; it is a different pass and source-specific
theorem, so it does not replace generic acquisition analysis here.

The family is one worst-input witness and has no proved uniform-input
mass. It gives no secondary average-total lower. Distributional costs
still require the actual pushforward law, as421 shows. A positive
cross-scale construction could use a stronger paid entry class, another
generator, a joint multi-pass move potential, or subsequent real savings.
No such final construction is supplied by this local result.

The independent verifier computes literal passes, direct inversions and
record counts separately; runs both actual alternatives on the SAME
entry and common reverse-chain original; and checks the all-size
polynomial identity with integer arithmetic. Finite tests verify the
implementation; the formulas above prove the unbounded family.
