# An executable all-N recursion with actual seeds, runner acquisition, and cleanup

2026-10-27. Root constructive integration of SR7/8, SS1, and the minimal
Gray interval. Unregistered; not Lean verified. This supplies a complete
fixed word and a precise all-cost improvement gate. Its unconditional
bound remains O(Nlog²N); no final optimality claim is made.

## RS1. Capacity is a word parameter, not a padded actual array

Define one word P_ell for every dyadic capacity C=2^ell. The SAME word
must sort every actual length n<=C with a per-real-key upper n f(ell).
This convention makes uneven runners exact rather than repeatedly using
H ceil(n/H) in place of n. No dummy key is stored, compared or scanned.

For ell<=1, use the single gap1 when ell=1; ell0 has no gap. For ell>=2,
put

    h=min(ell-1,max(1,ceil(log2 ell))), H=2^h.

The complete fixed word consists of:

1. P_(ell-h) with every gap multiplied by H. This sorts all real H-runners.
2. Every gap H+r,1<=r<H, in reflected bit-reversed Gray residue order.
   At the first residue of each valuation, use the paid special-seed
   compilation below. All other requests are one complete insertion.
3. ONE actually executed complete gap1 insertion, for the final cleanup.

All gaps>=n are vacuous and may be omitted from actual execution. Choosing
the word uses only ell, not input values, numerical rank profiles, or
observed costs. The multiplied prefix is exactly independent complete
insertion on each original runner; every runner length is<=C/H.

## RS2. The actual seed programs, with their separate currencies

The first residue in valuation v<=h-2 is r=3*2^v; the highest valuation
has r=H/2. These are the special requests. At their actual entry, all
higher-valuation gaps>=H are held, because their q1 representatives and
H itself have completed. The old C-tail is vacuous for n<=C.

For a special g=H+r, execute descending powers3 times g that are<C,
ending with g. Every 2-parent has higher valuation and is actually held;
every 3-parent is the previous completed helper or the vacuous C-tail.
Thus EVERY such actual pass is matching. There are at most ell+1 passes
per seed and at most h seeds. Their actual TOTAL is at most3nh(ell+1),
using W<=n/2,C<=W+n-g,scans=n-g for each executed pass.

The earlier Gray positive-parent certificate proves that each nonspecial
H+r is genuinely2g/3g-held at its actual entry. Earlier residue q1 orders,
positive multiples of H and already completed higher valuations suffice;
no skipped higher quotient pass is assumed executed. These general
requests cost at most3nH TOTAL in aggregate. Extra seed orders never
invalidate the required held orders.

There is also a LITERAL version which executes each special only once,
without helpers. It still legally acquires that order, preserves all old
orders, and permits the later general passes; but its seed moves have no
small all-input upper here. It is a DIFFERENT actual word. Its lower scan
bill cannot be combined with the compiled word's move proof. Known
H-sorted inputs make its first special quadratically expensive.

## RS3. The final small gaps are not free

After step2, every gap in[H,2H) and H itself is held. Positive addition
therefore gives every gap>=H. This is a dense tail, NOT full sorting when
H>1. Every remaining inversion has physical distance<H, so the actual
final1-pass has

    W_finish=Inv(current)<=sum_(d=1)^(H-1)(n-d)_+<=n(H-1),
    C_finish<=W_finish+n-1, scans_finish=n-1,
    TOTAL_finish<=2nH.                                RS3

This cleanup is in the executable word and in every cost ledger. The
recursively multiplied child's own cleanup is also executed; it only
sorts the parent node's H-runners and is not confused with this final1.

## RS4. Complete all-N baseline with exact runner normalization

By induction assume the child capacity word has TOTAL<=m f(ell-h) on
EVERY actual length m<=C/H. Sum it over the actual H-runner lengths m_j:

    sum_j m_j=n, so prefixTOTAL<=n f(ell-h).

It follows without padding overhead that

    f(ell)<=f(ell-h)+5H+3h(ell+1), f(1)<=4.          RS4

Here H<=2ell,1<=h<=ell. The added term is at most15ell*h for ell>=2,
while ell²-(ell-h)²>=ell*h. Hence f(ell)<=16ell² is a safe all-size
bound (with the finite base cases checked directly). Thus P_ceil(log2N)
is a genuinely complete all-input O(Nlog²N) standard Shellsort family.

This does not improve Pratt's order. Its purpose is to provide a concrete
legal replacement point for the special acquisition, with actual all-N
runner endpoints, subsequent array states, final cleanup and all fees.

## RS5. What seed improvement would actually improve the full TOTAL

Suppose for each capacity node a fixed legal replacement is proved to:

* start from every ordinary H-sorted state of length n<=2^ell;
* acquire the needed seed orders before they are used (or give a new,
  separately proved parent certificate for each general request);
* preserve old gap orders, as real complete passes do;
* cost at most c n ell TOTAL for all such states, with ONE absolute c.

It may be a collective seed prefix or correctly interleaved modules;
it need not preserve the compiled word's intermediate arrays. Its own
entry/output premises must actually hold along the replacement history.
With general requests and RS3 cleanup included, the SAME recursion then
has

    f(ell)<=f(ell-h)+(c+10)ell.

Along a recursion chain, when its current exponent lies in[2^j,2^(j+1)),
each step decreases it by at least j (apart from fixed small cases).
There are at most2^j/j+1 such steps, each costing O(2^j). Summing these
geometrically increasing shell bounds gives

    f(ell)=O_c(ell²/log(ell+2)),
    TOTAL=O_c(N log²N/loglog(4N)).                    RS5

This is a sufficient constructive gate, NOT an assumed property of the
literal seeds or the existing h-by-ell special rectangle. That rectangle
still has too many scans to satisfy RS5 just by improving moves. A real
replacement must reduce its TOTAL, or use a different proven architecture.
Even RS5 would not by itself match the known comparison lower; final
optimality still requires the remaining gap and proof obligations.

## Fresh implementation and scope

`scratch_root_oct27_recursive_seed_sorter.py` materializes these two actual
fixed words, executes all ordinary passes and final cleanups, checks the
real2g/3g parents when claimed, and checks every cleanup's true dense-tail
entry. It separately records top seed, general and cleanup costs.

92464 histories (both modes on ALL ordinary permutations N2..8) and36
larger ordinary histories through N513 passed. Small-history totals are
823520moves,1987352comparisons,1504888scans and355728parent checks. The
compiled mode is checked against the integer recurrence RS4. The literal
mode is checked only for correctness, its real fees and the premises
actually claimed; no nonexistent cheap-special upper is asserted.

These finite checks validate the executable integration, not a new rate.
No frozen audit/registration was run. The main goal remains active; the
parallel routes are pursuing a seed replacement or a broader construction
with a genuinely smaller complete all-input bill.
