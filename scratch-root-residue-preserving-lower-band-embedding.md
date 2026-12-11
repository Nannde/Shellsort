# The residue counterexample can retain q-sortedness at a real lower-band entry

2026-10-14. Root alone. Strengthens415's lower-band construction,
whose middle higher fills did not preserve global q-sortedness.
Not Lean-verified. Selected-support mean counterexample only.

Fix p>=1,q=16^p,t=2p,n=tq. Let H be the smallest dyadic integer
at least2n, N=4H. Since q is a power of2 dividing2n, q divides H.
Write T=H/q and M=T+t. Define the distinct-key input

    x_i=M(q−1−(i mod q))+floor(i/q),   0<=i<H+n,
    x_i=i,                           H+n<=i<N.

The core contains EXACTLY ranks0,...,H+n−1: it has q residue chains,
each M slots and M consecutive increasing values. The tail has all
higher ranks in increasing order. Thus x is genuinely q-sorted.
Every inversion is inside the core of lengthH+n<2H, so all gaps>=2H
are initially sorted. Executing EVERY such older gap in ANY order
has zero successful shifts and leaves x fixed. All comparisons are paid.

Use415's SAME selected offsets
S={4^j:0<=j<p} union{q,2q,...,pq} with gaps H+a. Participants are
positions[0,n) and[H,H+n); middle core[n,H) consists of extra
q-chain ranks. The participant rank order is EXACTLY that of415:
within residue r the t left keys are lower than the t right keys,
and all keys of residue r are higher than all of residue r+1.
Their relative rank compression is2t(q−1−r)+k on the left and
2t(q−1−r)+t+k on the right, as in415.

Every chain for gap H+a has at most two participants. A right
participant at H+j has its only possible participant predecessor
at j−a, inside[0,n); subsequent positions are in the higher tail.
Middle core keys have no chain predecessor (their position<H),
and their successors lie after H+n in the higher tail. No middle
key moves, and no extra success involves it or the tail. Complete
ordinary insertion therefore executes exactly the original macro
participant comparisons, even though some chains have four slots.

As in415 the t rows have identical current profiles plus row index k.
Within a fixed residue r the left participants remain increasing,
and right participants remain increasing. Left values only fall, so
the last left participant stays below the first untouched middle
q-chain key. Right values only rise, so the last middle key stays
below the first right participant. The tail is always higher. Hence
GLOBAL q-sortedness is retained at EVERY complete selected pass.
Grid gaps H+aq, being multiples of q, are truly inert throughout;
the direct participant proof also checks this, without freezing gates.

Uniform selected colors consequently have EXACT expectation

    E_WORD W=t sum_(j=0)^(p−1)(q−4^j)/(p−j)=Theta(NloglogN),

since N=Theta(n). The wordwise record formula and negligible actual
competition from415 are preserved. Thus globally held q-order and
all held long gaps>=2H can coexist with this sparse-band traffic.
They do not imply that the numeric grid is active or supplies feedback.

This is NOT a full-support band lower: omitted offsets may be active
and suppress the records. It does not exclude a differently ordered
selected word, arbitrary schedules, or the secondary average TOTAL
target. Only the selected band usesO(logN)passes; ALL older support
in this reachability demonstration scansquadratically, so the entire
demonstration is not an efficient comparison algorithm. The point is
compatibility of the actual entry constraints and rank×residue source.

The verifier independently constructs the whole numeric array, executes
every older complete pass, and compares each selected pass to a separate
ordinary macro array after relative rank compression. It checks middle
and tail immobility, global q-sortedness and every record fee. All-size
claims follow from the explicit core ranks and chain simulation.
Main matching and secondary uniform-INPUT expected TOTAL goals remain
OPEN/ACTIVE; no new Lean verification or final optimum claim is made.

Completed audit:four literal input families,5264 genuinely older
zero-move passes paying8923848 key comparisons;754 selected words
(746 complete andeight larger sampled),4484 participant checkpoints
and4484 global q-sorted selected-prefix checks. Fifty exact dyadic
parameter cases verify the all-size constructor bounds. All final
checks passed; the all-size mean uses the explicit simulation and415.
