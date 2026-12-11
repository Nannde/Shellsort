# Exact residue-record pruning of the ordinary Gray history

2026-10-27 solo continuation. Unregistered, not Lean verified. This
continues the actual-return analysis; it does not replace the final
worst-case problem with a semigroup or scan-only problem.

## GR1. The genuine H-order is acquired before nonzero residues

In a band [H,C), C=BH with H,B powers of two, all multiples of H are
visited before any nonmultiple of H in reflected bit-reversed Gray
order. Their complete insertion passes preserve each H-chain multiset,
and the last is H itself. Hence this entire prefix is exactly the
ordinary H-sort of its entry, including its paid exceptional helpers.
H is genuinely held throughout all subsequent nonzero-residue passes.

## GR2. Successful quotient records only

Write g=qH+r, 0<r<H, 1<=q<B. All gap requests with this fixed r form
one contiguous Gray block. Their quotient order is Gray(B) restricted
to positive q when popcount(r) is even, and its reverse when it is odd.
This follows directly from the low-bit recursive Gray definition.

If a smaller quotient q' has already occurred, g=(q'H+r)+(q-q')H
is a positive sum of two genuinely held orders. The g-pass is inert
on EVERY permitted actual input, regardless of numerical rank spans.

The positive decreasing records of Gray(B) are B/2,B/4,...,1. The
reversed order begins at1. Therefore any successful ORIGINAL g-pass
must satisfy

    popcount(r) odd:  q=1;
    popcount(r) even: q in {1,2,4,...,B/2}.          GR2

This is necessary, not sufficient for success. Other retained sums can
make more passes inert. Inserted helpers are not assigned original Gray
times and are not individually pruned by this rule.

## GR3. The zero residue and true checkpoint equivalence

For g=qH, retain only q=2^j or q=3*2^j below B. For any other odd part
p>=5, the original3*2^jH pass has already finished, and2^(j+1)H is
also held. Since every integer p>=2 lies in <2,3>, g is already held.
Keep the full actual TG5 helper expansion of every retained request.

If an omitted original request was already held, every helper multiple
of it is held as well. Removing that entire zero-move block changes no
array, no successful event, and no original checkpoint. Induction through
the band and the complete word proves equivalence on EVERY ordinary
input. Unlike replacing a nonmatching pass with a different factorization,
this deletion leaves the successful numeric-key graph exactly unchanged.
All CT1/BRN/UR/PR event accounting therefore remains applicable.

The actual comparison saving is EXACTLY the removed scan charge:

    C_full-C_pruned = scans_full-scans_pruned
                   = sum_omitted passes (N-g).

Each omitted zero-move pass has one failed key comparison per insertion
index. Successful moves are identical, not merely bounded above.

## GR4. Paid pass count and an all-n top without large padding

Put b=log2B, l=ceil(log3B). For H>=2, the nonzero residues contribute
at most H/2+(H/2-1)b original retained requests. Their only possible
nonmultiple-of-H exceptional request is3H/2; keeping its helpers adds
at most l passes. The zero-residue prefix contributes at most
b+(b-1)l passes. A convenient uniform bound, also valid for H1, is

    P_band <= H(b+1)/2 + b + (b+1)l.                GR4

Original top padding by a B-power can be retained for exact comparison
with the old constructor. Separately, an explicit all-n version starts
at C0=2^ceil(log2N), takes width B=2^b whenever possible, and takes a
smaller power-of-two width in the last band to end at H1. These are still
ordinary fixed input-independent complete insertion passes. All band
proofs apply with their actual widths; no padding entries are inserted.

For N>=2, 1<=b<=L=ceil(log2N), the lower endpoints obey
sum H <= C0/(B-1)+1, while sum b_i=L and ceil(log3B_i)<=b_i<=b.
Thus the number of executed passes has the explicit upper

    P <= (b+1)/2 [C0/(B-1)+1] + (b+2)L.

Every retained compiled pass is matching, so W<=NP/2, scans<=NP, and
C<=W+scans. In particular the all-n constructor has TOTAL upper
O(N^2 log(B)/B + N log(N)log(B)). Choosing B of orderN/logN recovers
O(Nlog^2N); this does NOT improve that known asymptotic order. For the
smaller B in the proposed joint-moves argument, its scans still exceed
the final target. Conversely no new joint-moves estimate follows from
this pass count. All acquisition and helper costs remain included.

## Fresh implementation

scratch_root_oct27_gray_residue_record_compiler.py generates the retained
word directly from residues and quotient records, sorting candidates by
an independently computed Gray rank. It does not enumerate discarded
colors when constructing the compact word. Its verifier compares with
literal complete insertion in the full original band sequence, checks
every original checkpoint, all true2g/3g parents, zero moves for omissions,
and the exact comparison/scan saving.

The initial run checked60ordinary histories with N7,16,25,32,65,128,
five b values, and both top conventions:2670matching checkpoints and
1115omitted zero passes. A separate elementary positive-sum membership
calculation checked5016original colors. Saved audit uses the same stem.
These validate the constructor; GR1--4 are the all-size argument.
