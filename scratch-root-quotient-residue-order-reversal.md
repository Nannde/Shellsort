# Quotient shifts reverse the apparent gap order on a retained residue source

2026-10-14. Root alone. All-size ordinary-input bulk lower with an
explicit finite boundary error. Not Lean-verified. This excludes a
global descending-gap RECORD-suppression inference, not arbitrary
gap schedules or the final optimal complexity.

## Selected offsets and one globally q-sorted input

For p>=1 choose q=t=16^p, n=tq and N=2n. Use415's ordinary input

    x_(kq+r)=2t(q−1−r)+k, 0<=r<q,0<=k<2t.

It contains every rank0,...,N−1 once and is initially q-sorted.
Fix nonmultiple offsets

    a_j=(p−1−j)q+4^j, 0<=j<p,

and optionally include grid offsets q,2q,...,pq. All chosen offsets
are<n/2. Complete gapped insertion preserves every held q-order
(the foundational01 preservation theorem), so every grid gap n+kq
is truly inert throughout, in any interspersed ordering. No grid
exchange is suppressed artificially. All colors still pay scans.

The actual a_j are STRICTLY decreasing with j: q>3·4^(p−2) when
there is an adjacent pair. But their residues4^j are increasing.
The selected law and supports are fixed before the input; comparison
counts are real and every macro chain has at most2 keys.

## A two-coordinate affine interior

Write a_j=k_j q+r_j, k_j=p−1−j, r_j=4^j; K=p−1,R=4^(p−1).
For nonwrapping gate starts the color maps left(row u,residue r)
to right(row u+k_j,residue r+r_j). Wrapping initial pairs have value
difference2t(r_j−q)−t−k_j−1<0 and remain ordered forever because
the macro left value decreases/right value increases.

On an analytical integer row/residue grid set

    L_(u,r)=−2tr+u+ell,
    R_(u,r)=−2tr+u+v,
    initially ell=2t(q−1), v=ell+t.

The effective displacement is b_j=2t r_j−k_j. If D=v−ell, a
reference color succeeds iff b_j>D. On success it updates

    ell'=v−b_j, v'=ell+b_j, D'=2b_j−D.

Since K<t, every b_j exceeds initial D=t; the b_j strictly increase
with j and each next b is more than twice its predecessor. After
each reference success b<D'<2b. Thus reference successes are exactly
the increasing records of the RESIDUE index j, even though the
actual offsets a_j have the opposite order. They are synchronized
on the SAME shared word, with no rank/source independence assumed.

## Uniform finite-history boundary payment

After h of the nonmultiple colors, the actual array agrees with the
affine reference at every slot whose row is in[hK,t−hK) and residue
in[hR,q−hR). Initially this holds everywhere. A nonwrapping gate
changes row by at mostK and residue by at mostR, so shrinking each
interval by those bounds puts both endpoints in the previous core.
All actual gates are still processed. The q-grid colors do nothing
and may be discarded from this agreement induction only because
their real inertness was proved by preserved q-order.

At every nonmultiple pass, gate starts in the common rectangle

    pK<=u<t−pK−K, pR<=r<q−pR−R

have the reference decision and actual valid partners. At most
(2p+1)(Kq+Rt) left slots lie outside; if either core interval is
empty this upper exceeds n and the statement is trivially valid.
Hence WORD BY WORD,

    |W(x,pi)−n F_residue(pi)|<=E_p,
    E_p=p(2p+1)(Kq+Rt).

For q=t=16^p, E_p/n=p(2p+1)[(p−1)/16^p+4^(p−1)/16^p]->0.
The interior is not mistaken for an exact whole-array fee: boundary
events, quotient-row deficits and missing wrap partners are explicitly
paid in E_p. The retained q-order is a complete-pass assertion;
the proof does not assume it at unfinished insertion microsteps.

## SAME input, opposite numeric orders

The decreasing numeric gap word exposes j=0,1,...,p−1, making EVERY
nonmultiple reference event a residue record. The increasing numeric
gap word exposes j=p−1,...,0 and has only ONE reference event. Thus

    W_DESC=p n+o(n)=Theta(NlogN),
    W_ASC=n+o(n)=Theta(N).

The signs of the o(n) corrections are not specified. For the uniform
color word, its restricted nonmultiple order is uniform, so

    E_WORD W=n h_p+o(n)=Theta(NloglogN).

Adding arbitrary interspersed q-multiple grid colors does not alter
any of these move statements. Their comparisons do increase. With
the p grid offsets present, each word has exactly

    C=2pn−p²q−(4^p−1)/3=Theta(NlogN).

These are actual conditional/move lower statements for one fixed
input and family. They do NOT prove that all descending Shellsort
schedules have super-NlogN cost, nor that an ascending schedule is
universally good. The macro word does not sort all ranks, and a
smaller-gap sorting suffix is separately paid. Random WORD behavior
is not uniform-INPUT average TOTAL time.

## Relation to actual lower bands and the full research

416's globally q-sorted core embedding also applies: choose dyadic
H>=2n, shift participant locations to[0,n),[H,H+n), insert middle
q-chain ranks as there, and keep the higher tail. Participant-relative
ranks are exactly this source. All selected offsets are<n, so the
same predecessor/tail proof simulates each complete H+a insertion
pass. All older gaps>=2H remain genuinely initially sorted; global
q-order is preserved through selected passes by01. Thus the order
reversal is compatible with held divisor order and long-span entry,
not an abstract graph requiring unpaid side sorting. This invocation
uses416's proved constructor, not a claim that omitted full-band
colors are inert.

The next support/ordering interface must retain both quotient and
residue displacement. Merely biasing the original large gaps toward
descending order to suppress412's global records fails here: those
same descending gaps drive increasing effective displacement on the
retained divisor source. Which residue orders are simultaneously
payable across all atoms remains unproved. Main matching bounds and
secondary uniform-INPUT expected TOTAL goal remain OPEN/ACTIVE.

The independent reference executes ordinary complete insertion on
distinct keys and checks actual q-sortedness, real grid inertness,
affine core values and wordwise error against its own scalar process.
Selected large samples are marked as such. All-size conclusions use
the two-coordinate core induction and explicit scaling, not finite
extrapolation. New results not Lean-verified.
