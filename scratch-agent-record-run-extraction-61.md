# Extracting an actual router from a running-minimum gap run

2026-10-11. Independent note; registered files and shared manuscript
unchanged. This gives an order-dependent successful-move lower bound on
one explicit actual input. It covers a subset of words; a universal
statement for arbitrary full-gap orderings remains open.

## 1. A condition read directly from the gap word

Let Q=(q_1,...,q_P) be any finite word of positive integer gaps on N
positions. A strict running-minimum record is q_j<min_(i<j) q_i;
the first gap is a record. Repeated gaps are allowed in this definition.
Suppose consecutive entries in the RECORD LIST are

    H,H-1,...,H-L+1,

where 1<=H<N and 1<=L<=H. Earlier records can be arbitrary values above
H. Let s=min(H,N-H), so H+s<=N and 1<=s<=H.

**Record extraction theorem.** There is one explicit permutation x on
N ranks for which all passes before the record H are inert, every
nonrecord pass between the selected records is inert, and the selected
record-h pass makes exactly min(h,s) successful moves. Therefore

    W_Q(x)>=C(H,L,s):=sum_(h=H-L+1)^H min(h,s)
                       >=s*L/2.                  (RE1)

This counts only the actual prefix through the last selected record.
All remaining passes may appear in any order. If Q contains gap 1,
the complete word sorts as usual; sorting completion is not needed
for this already-paid prefix lower bound.

A gap H which occurs after an earlier gap below H is not eligible: it
is not a running-minimum record. The record condition, rather than an
arbitrary descending subsequence, is what excludes interfering smaller
gaps before the selected trajectory.

## 2. The fixed input and all actual selected-pass states

Use positions/ranks 0,...,N-1. The input on [0,H+s) is

    x_i=1+2i           if 0<=i<s;
        s+i            if s<=i<H;
        2(i-H)         if H<=i<H+s;

and x_i=i elsewhere. This is a permutation: the first block contains
odd ranks 1,...,2s-1, the middle contains 2s,...,H+s-1, and the last
contains even ranks 0,...,2s-2. For H<=N/2 it is the simple two-block
shuffle (1,3,...,2H-1,0,2,...,2H-2), followed by identity padding.

For every 1<=h<=H, put p=H-h. Define X_h as follows.

If h>=s:

    X_h(i)=i                       if i<p or i>=H+s;
           p+1+2(i-p)              if p<=i<p+s;
           s+i                     if p+s<=i<H;
           p+2(i-H)                if H<=i<H+s.

If h<=s:

    X_h(i)=i                       if i<p or i>=H+h;
           p+1+2(i-p)              if p<=i<H;
           p+2(i-H)                if H<=i<H+h.

The formulas agree at h=s. X_H is the specified original input and
X_0 is identity. At input X_h the complete gap-h chain inversion set
is precisely the matching

    positions (p+j,H+j), 0<=j<c_h:=min(h,s),
    rank endpoints (p+2j+1,p+2j).                (RE2)

All its pairs have GLOBAL rank span one. Exchanging them gives X_(h-1)
by substitution, so the formulas describe the actual complete-pass
trajectory, not separately chosen feasible states.

To see that RE2 lists every chain inversion, the alternating left and
right blocks have an inversion only if their left/right indices j,k
satisfy j>=k. Their physical distance is h+k-j. Same-gap-chain distance
requires h+k-j to be a positive multiple of h; since |k-j|<h, this
forces k=j. In the h>=s phase, a middle-block vertex and a right-block
vertex have distance at most h-1, so cannot share an h-chain. All other
pairs within a segment are increasing, and the identity prefix/suffix
have ranks entirely below/above the active interval. Thus complete
insertion exchanges exactly the displayed matching, once per pair.

## 3. Exact geometric barrier against intervening passes

In X_h EVERY ordinary inversion has physical span at most h.
The alternating-block calculation gives distance h+k-j<=h for its
inverted pairs. The middle-to-right inversions have distance<h.
No inversion meets the identity prefix/suffix or lies within an
increasing segment. The displayed h-matching is nonempty, so the
maximum inversion span is exactly h.

Consequently every complete gap g>h is inert on X_h: any two vertices
in one g-chain have separation at least g and are already ordered.
This barrier is stronger than saying those gaps were previously sorted;
it proves their actual input chains are increasing directly.

All gaps before the selected record H exceed H, so the original input
X_H survives that entire prefix unchanged. Once selected gap h has
completed, the state is X_(h-1), with maximum inversion span h-1.
Until the next strict record h-1, every intervening gap is at least h,
so each of those complete passes is inert. Induction proves every
selected state and the prefix cost asserted in RE1.

This permits missing gaps above H, arbitrary reordering of that dense
large-gap prefix, arbitrary interspersed larger gaps, and any suffix
after the last target. A skipped smaller record inside the selected
run is not covered by this theorem.

## 4. The same-input episode ledger and layer budget

The adjacent-rank inversion set in X_h is precisely

    {p+2j:0<=j<min(h,s)}.

Every selected-pass success directly kills one of these incoming
GLOBAL adjacent-rank episodes. All selected swaps have disjoint rank
endpoints, so a newborn cannot be killed by another selected swap in
the same complete pass. Every edge in the actual output X_(h-1) is
therefore a real newborn. Its physical span is h-1.

For the L selected stages, exact ledger totals are

    deaths/payment D=sum_(h=H-L+1)^H c_h=C(H,L,s),
    births B=sum_(h=H-L+1)^H c_(h-1),
    initial episodes J_0=s,
    unpaid output episodes J_out=min(H-L,s),
    D-B=J_0-J_out.                              (RE3)

The output reserve is retained, not counted as an additional payment.
The same edge can recur only after actual death and subsequent birth.
The nonrecord passes change no state, so every newborn also survives
all inserted passes until its next target. Thus the record condition
extracts a genuine multi-generation routing trajectory from Q.

The construction uses H+s<=N active positions and ranks; the remaining
positions are fixed identity padding. It has L selected layers, global
swap rank span one, and newborn physical spans descending by one.
No independent band rank assignments or independent stage witnesses
are summed.

For the exact closed prefix count set

    k=max(0,L-(H-s+1)).

Then C=L*s-k(k+1)/2. Its mean over an upper suffix of h=1,...,H is at
least the full mean, and

    (1/H)sum_(h=1)^H min(h,s)
      =s-s(s-1)/(2H)>=s/2,

proving RE1's lower bound.

## 5. Infinite schedule families covered by the extraction

For any family Q_N with such record runs H_N,L_N, the worst successful
move count obeys

    max_x W_(Q_N)(x)>=0.5*min(H_N,N-H_N)*L_N.     (RE4)

If alpha*N<=H_N<=(1-alpha)*N for a fixed alpha>0, this is at least
(alpha/2)*N*L_N. Hence L_N=omega(log N) yields omega(N log N) on that
schedule family, and L_N=Theta(N) yields Omega(N^2).

For a concrete dense-prefix family take N=2H, arbitrarily permute all
gaps H+1,...,N-1 before the target H, then execute H,H-1,...,1. Some
of the unused larger gaps can instead be inserted after any target;
all are inert. The one original shuffle above has exact complete-word
cost H(H+1)/2. More generally a target run may stop after L layers and
an arbitrary suffix then follows; the prefix lower C remains paid.

A full-gap word can have no long consecutive record run, so this
criterion by itself does not give a universal lower. Large skipped
record decreases can actively compress the reserve. That case needs
an additional proof and is not silently treated as an inert insertion.

## 6. Audit

Run python verify_agent_record_run_extraction_61.py. The verifier checks
the explicit entry states, all actual input chain inversions, maximum
inversion span, real insertion events and birth/death counts, then
executes words with arbitrary reordered large-gap prefixes, interspersed
nonrecords, and arbitrary suffixes. It does not infer universal growth
from finite examples.
