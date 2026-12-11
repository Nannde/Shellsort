# One central residue pass kills the explicit resonant macro orbit

2026-10-14. Root alone. Exact ordinary-array repair of415–417's
q-major rank profile; not Lean-verified. Not a general q-sorted-input
bound or a complete sorting theorem.

## Input and exact within-row central pass

Let q>=2,t>=1,n=tq,N=2n. Take the ordinary input

    x_(kq+r)=2t(q−1−r)+k, 0<=r<q,0<=k<2t.

It is q-sorted and each of its t participant row pairs has relative
numeric order E_q from412. Let a*=ceil(q/2), and perform ONE complete
standard insertion pass of gap n+a*. Each nonwrapping gate stays
inside a row pair and has the same comparison as E_q at offset a*.
Wrapping gates move to the next right row and are initially ordered:
their numerical difference2t(a*−q)−t−1<0. They make no exchanges.

413 identifies E_q with one D_(q−1) child on left residues0,...,q−2
and right residues1,...,q−1. Its local color is c=a*−1.399 gives
the remaining child size

    max((q−1)−2c−1,2c−(q−1),0)=0.

For q even both expressions are nonpositive; for q odd one is0
and the other−1. Hence the central pass eliminates ALL available
within-row macro inversions, and its exact cost is q−a*=floor(q/2)
per row. The full array costs exactly

    W_(n+a*)(x)=t floor(q/2)<=n/2,
    C_(n+a*)(x)=n−a*.

All actual numerical keys and row-rank interleaving are retained;
the comparison simulation uses only relative order. The t rows share
this one actual pass, not t separately chosen words or fresh inputs.

## ALL subsequent macro offsets are inert, not only the old sparse support

Initially a general macro offset a=kq+r compares a left participant
row u to right row u+k for a nonwrapping residue r, or u+k+1 for
wrapping. The row index k is nonnegative. Initially wrapping edges
are ordered and remain so forever under fixed left-min/right-max.
For nonwrapping edges, the post-central profiles have the form

    left(u,r0)=ell_(r0)+u,
    right(v,r0)=vprof_(r0)+v.

Within-row macro order gives ell_(r0)<vprof_(r0+r) whenever r0+r<q.
Adding a nonnegative row displacement only strengthens that inequality.
Zero residue compares the same profile indices and is ordered as well.
Thus EVERY available pair of the COMPLETE H=n macro graph is now
ordered. In particular all gaps n,...,2n−1 are held, and every later
macro pass is zero-move in ANY order, including repeated colors.

The input's internal left and right halves can remain far from sorted.
The statement does not say that the complete array is sorted or that
smaller gaps are inert. Their cost needs a separate actual proof.

## Contrast on one source and one candidate suffix

For415's support L={4^j} plus q-multiple grid, the random suffix
before the central pass has mean n h_p+o(n) on q=16^p,t=2p. For417's
quotient-shifted nonmultiples, numeric descending suffix has pn+o(n)
on q=t=16^p. Prepending this SAME central pass makes either suffix
entirely inert, with total successful shifts <=n/2, independently of
their order distribution. Thus the large lower examples do not
exclude a schedule which pays a suitable retained-residue connector
before the sensitive offsets.

If the old suffix has O(p) macro passes, adding one pass keeps the
whole prefix/suffix comparison budget O(pn). This is a source-specific
repair with an explicit real fee, not suppression of background gates.
The central offset can be chosen from a known retained divisor q
without observing the input. However, the cheap-cost theorem depends
on the input's particular q-major rank profile; arbitrary q-sorted
inputs are not known to enjoy the same payment or output property.

## Reachable lower-band repair with the q-order also preserved

In416's lower dyadic constructor let H be a q-multiple withH>=2n,
T=H/q,M=T+t and core values

    x_i=M(q−1−(i modq))+floor(i/q), i<H+n,

followed by the higher ascending tail. Participants at[0,n) and
[H,H+n) have exactly the same relative q-major order. Complete gap
H+a* has only the same nonwrapping successful participant gates;
middle q-chain ranks and tail are inert by416's chain proof.
It costs t floor(q/2) and eliminates ALL future available inversions
with lengths in[H,2H), not just selected offsets. Globally held
q-order remains held by01's preservation theorem, and the older
gaps>=2H were genuinely completed before this pass.

Every old inverse band edge involved two participants: middle slots
are beforeH and their band successors are already in the high tail.
The post-central participant inequalities above order those edges;
previously ordered band edges cannot become inverted under the span
barrier387. This proves the full-band termination claim in the
real longer-chain array, with no free truncation or boundary omission.
It does not imply a cheap arbitrary band on every retained q state.

## Audit and research consequence

The independent verifier runs literal standard insertion at many
q,t, checks the exact central fee, all post-state macro gap orders,
real q-sortedness, and numerical inertness of quotient-shifted and
grid suffixes. The lower-band constructor is built independently,
executes all older passes and compares the central and later passes
to a separately ranked participant array. All-size claims use the
exact D-child disappearance and coordinate inequalities above.

417 shows global gap magnitude does not encode residue priority;
this result supplies one explicit residue-aware priority with paid
cost on that family. The unresolved extension is a uniform bound
for arbitrary inputs with retained divisor orders and a compatible
choice of such connectors across all scales. Main matching and
secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.
