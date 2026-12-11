# Numeric support density alone fails: q-sorted rank profiles make the grid inert

2026-10-14. Root alone. All-size actual macro input and SAME support
uniform-law contrast. Not Lean-verified. This restricts414's density
theorem to its proved source class; no general schedule exclusion is
claimed. The construction explicitly retains rank×residue structure.

## A sparse support with a uniformly good numeric upper-tail fraction

Fix p>=1, q=16^p, t=2p, n=tq, N=2n. Choose offsets

    S=L union G,
    L={1,4,...,4^(p−1)},
    G={q,2q,...,pq}.

All2p offsets are distinct, positive and at most A=pq=n/2; the legal
gap word uses n+a,a in S, once each in uniform random order sampled
before the input. There are O(log N) passes and every insertion chain
has at most2 elements.

For EVERY integer0<=s<A, define414's numeric termination fraction

    rho_S(s)=#{a in S:a>(A+s)/2}/#{a in S:a>s}.

If s>=q the lacunary offsets are absent and only the arithmetic
grid remains; at least half the grid tail lies above its midpoint.
If s<q, at least p/2 grid offsets lie above(A+s)/2, and the full
tail has at most2p offsets. Therefore rho_S(s)>=1/4 uniformly.
414 applies to E_n and proves E_WORD W(E_n,S)<=4n. The SAME support
and law will fail a general-input O(n) mean below.

## One ordinary q-sorted input, chosen before this same word

For positions i=0,...,N−1, write i=kq+r,0<=r<q,0<=k<2t, and set

    x_i=2t(q−1−r)+k.

These are precisely the distinct ranks0,...,N−1. Every q-residue
chain is increasing in k; the input is genuinely q-sorted. The grid
gaps n+aq=(t+a)q are multiples of q and initially inert. The proof
below establishes their continued inertness directly throughout
the actual lacunary passes, without relying on a guessed static
right-value model or freezing any comparator.

Separate the left and right halves at n=tq. For each row0<=k<t,
left side coordinates kq+r contain2t(q−1−r)+k, and corresponding
right coordinates kq+r contain2t(q−1−r)+t+k. Within that row their
relative numeric order is EXACTLY412's E_q: decreasing evens on
the left and decreasing odds on the right, with slope2t and half
offset t. The t different rows' global ranks are interleaved, but
their rowwise threshold order is identical.

For lacunary offset a<q, an actual gate compares left(k,r) with
right(k,r+a) if r+a<q; these are same-row E_q gates. A wrapping
gate goes to right(k+1,r+a−q) if still inside the array. Its INITIAL
value difference is2t(a−q)−t−1<0, hence it is ordered. All macro
left values only fall and right values rise, so these wrapping
edges stay ordered forever. Therefore every lacunary success lies
in one of the t rows, and the rows run the SAME actual relative
E_q history under the SAME lacunary word, not independent words.

Induction also gives current values

    left(k,r)=ell_r+k, right(k,r)=u_r+k,

with ell_r,u_r independent of k; selected row swaps are synchronized.
Initially u_r−ell_r=t, and each row's left falls/right rises, so
u_r−ell_r>=t. A grid offset aq compares same residue r at left row k
and right row k+a, when k+a<t. Its difference is
ell_r+k−(u_r+k+a)<0. Thus EVERY grid pass is truly inert, at every
prefix and in ANY interspersed order. It does not change the rows'
state or synchronization. These inequalities also show the whole
q-residue chains remain sorted across their left/right boundary.

The t base copies are real simultaneous components of available
traffic; their rank sets need not be contiguous for relative-order
simulation. No cost is assigned to a different fresh input or hidden
rank-block sorting between passes.

## Exact cost, negligible feedback, and comparisons

Since q>=2·4^(p−1),412's exact finite record law applies to E_q.
The uniform FULL selected2p-color word restricts to a uniform p-color
lacunary word; grid colors are genuinely inert. Hence

    W(x,pi)=t sum_(lacunary record a)(q−a),
    E_WORD W=t sum_(j=0)^(p−1)(q−4^j)/(p−j)
            =n h_p−t sum_j4^j/(p−j).

Because q=16^p and max lacunary offset4^(p−1)=o(q),

    E_WORD W=n h_p+o(n)=Theta(NloglogN).

Thus the UNIFORM numeric tail density bound rho_S>=1/4 does not
imply a linear mean on arbitrary inputs, even for legal sparse
macro supports and genuine q-sorted arrays. Proper coloring, density
in the numerical list of offsets and small pass count are jointly
insufficient: whether the grid colors are actually eligible depends
on the input's residue/rank state.

Every initial inverse edge is a nonwrapping lacunary row edge. Its
actual source degree is exactly its E_q row degree, while all grid
edges are ordered.411 therefore gives

    B_initial=t sum_j(q−4^j)/(j+1),
    E actual competition loss
      =t sum_j4^j[1/(p−j)−1/(j+1)]<4t·4^(p−1)/3=o(n).

The added grid creates no feedback on this input, in sharp contrast
to414's E_n repair. This is direct actual-history inertness, not an
analysis which ignores potentially successful background colors.

The total key comparisons for EVERY input and EVERY selected order
remain fixed, because each macro chain has length2:

    C=2pn−q p(p+1)/2−(4^p−1)/3=Theta(NlogN).

So this successful-shift lower again does not disprove the secondary
average TOTAL NlogN existence target. Randomness is WORD order, the
input is designed rather than uniform, and the macro word alone
does not sort all q-residue or inter-residue relations. A fixed
descending lacunary relative order pays only t(q−4^(p−1))=O(n)
on this source; the theorem excludes this RANDOM support law from
a general linear macro-MOVE certificate, not all possible orders.

## Long-term implication and independent verification

The source also fits an ACTUAL lower dyadic band with paid older orders.
Choose a dyadic H with2n<=H<4n and N'=4H. Put its2n participant ranks
at global positions[0,n) and[H,H+n), and fill every other position
with higher ascending ranks2n,...,N'−1. The selected gaps are nowH+a.
Every ordinary inversion has span<2H: participant pairs span at most
H+n−1, while middle fillers' inversions with right participants span
less than H. Thus every older gap>=2H is genuinely sorted and its
complete pass has zero successful moves, in any order. These passes
still pay their real comparisons.

For g=H+a each complete insertion chain has at most two participants;
any earlier chain participant of a right key is the left key at its
coordinate minus a, and all later fillers are higher and ascending.
Every successful shift is therefore exactly the original macro gate,
even when a global chain has more than two positions. Literal
participant arrays, all grid inertness and the shared-row cost formula
are preserved throughout the selected band. N'=Theta(n), so the
same superlinear WORD mean persists after all larger support has
actually been completed. No output distribution is assumed fresh.

This is still a SELECTED-support band. Executing ALL intermediate
gaps in[H,2H) could alter these participant histories; they are not
asserted inert. The full-support387/407 law is not refuted by this
embedding. It proves that older long orders plus numeric density
of a sparse chosen support are insufficient without rank/residue
compatibility. The higher-only fills need not preserve global
q-sortedness; grid inertness follows from the exact participants.

The SAME selected support has E_n mean<=4n by414 but the displayed
q-sorted input has growing n h_p mean. Any all-input support-density
argument must retain its actual rank×residue eligibility or prove
that paid preceding passes remove this resonance. A scalar offset
threshold from E_n cannot be silently attached to arbitrary arrays.
This reconnects the local traffic problem to the main residue/atom
compatibility objective rather than a graph-only potential.

The verifier directly executes standard insertion on full distinct-key
arrays, confirms all grid passes have zero successful shifts and every
q-chain remains sorted, and checks SAME-word row trajectories against
independent E_q arrays after every pass. Complete bounded full selected
words and separate larger sampled words are distinguished. Exact
support-density counts, arithmetic means and actual competition
telescopes are separately checked; all-size results follow from the
row/residue proof. New results not Lean-verified; main matching and
secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.

Completed audit:746 complete C++ selected words at p1..3, through
N49152, with212533504 same-row slot comparisons;746 independent
Python complete words on smaller literal arrays andthree exact whole-
input feedback telescopes. There are2282 real inert-grid pass checks,
4564 q-sorted prefix checks and832528 actual source-feedback checks;
16 larger sampled words remain diagnostics. Numeric density has5517840
integer checks and100 exact parameter-scale checks. The lower-band
embedding executes1168 genuinely older move-inert passes, paying533192
key comparisons, and144 same-input selected-band checkpoints.
All final checks passed; all-size claims follow from the row and
participant simulation, not numerical extrapolation.
