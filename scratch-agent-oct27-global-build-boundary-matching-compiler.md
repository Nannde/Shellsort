# A bounded-lift compiler buys every boundary matching pass at linear boundary cost

2026-10-27. New constructive use of the established same-endpoint 2/3
parent compiler together with §§345/348. This changes the ACTUAL complete
word. It applies to any bounded integer lift with a proved infinite
matching normalization program, not only the RC affine source. The
arbitrary-input optimal Shellsort problem remains open. No Lean claim.

## BM1. Prescribed data and the actual standard-insertion word

Let D>=1 be a prescribed integer bound. Let Q=(g_1,...,g_p) be ONE fixed
finite gap list. Let F be ANY class of integer bijections X:Z->Z such that:

1. Every X in F satisfies |X(i)-i|<=D.
2. On every X in F, every infinite complete Q-pass is matching.
3. On every X in F, the infinite endpoint after Q is an increasing
   translation. Its translation need not be supplied to the algorithm.

These are proof obligations on the prescribed class and word. They are
not obtained by observing the input. For ANY positive integer N, start
on the finite restriction X[0:N), then rank-standardize. Put

    L=min(N,2D), seen=empty.

Process targets g_1,...,g_p,1 in that chronological order. For each
target g execute the finite recursive procedure

    acquire(h):
        if h>=L or h in seen: return
        acquire(2h)
        acquire(3h)
        execute one ordinary complete-insertion h-pass
        add h to seen

Every request is computed from N,D,Q. No key value or intermediate array
is inspected in choosing a gap. The procedure terminates because its
recursive gap arguments strictly increase. It makes one fixed finite
legal Shellsort word, with arbitrary gap increases permitted.

## BM2. Every skip and parent order is real

An inverted exchange preserves |raw key - physical site|<=D. Indeed,
for swapped a>b at i<j, the old inequalities imply

    b>=j-D>i-D, b<a<=i+D,
    a<=i+D<j+D, a>b>=j-D.

Thus every actual intermediate state retains this displacement bound.
For h>=2D, any pair at distance h has ordered distinct values: its
left value is <=i+D and its right value is >=i+h-D. If h>=N the order
is vacuous. Hence ALL h>=L are genuinely held throughout the compiled
history. A seen gap was actually completed and remains held under every
subsequent complete pass. Each executed h therefore has actual 2h and
3h parents, so its complete insertion consists of a genuine matching.

The module for target g only uses multiples of g. It preserves each
original g-runner's multiset and ends g-sorted, unless g was already
held. Consequently its endpoint is EXACTLY the direct complete g-sort.
This holds for every finite allowed input, not just interior keys. At
EVERY target boundary the compiled and original Q histories have the
same entire finite state. The final target 1 completes sorting. Within
a module, its matching inverted exchanges decrease the original runner
inversion count at least one each, so the module's W is pointwise no
larger than its direct g-pass W. Any common later suffix has identical
states and costs at the module boundary.

## BM3. Extra helper passes move only permanent boundary keys

Fix original numerical core A=[D,N-D) intersect Z, size M=(N-2D)_+.
Its complement E among the N original finite keys has EXACT size

    e=min(N,2D).

Every executed helper h for target g is h=mg with integer m>=2. At
this target's corresponding infinite entry, Q's matching premise gives
held 2g and 3g; positive addition therefore gives EVERY mg for m>=2.
Every helper is inert on that infinite reference. The same statement
holds for the final target 1, since its infinite entry is already sorted.

By the all-word numerical-core theorem §345, each original core key
agrees with this infinite execution at every compiled checkpoint. Thus
a helper has no finite pass-entry chain inversion with both endpoints
in A. It has NO core/core successful shift. Every move it makes touches
E. This is not a frozen-background inference: it follows on the actual
compiled state through the same full word and the permanent original
numerical identities.

At a target pass g, the infinite matching can use at most floor(M/2)
core/core pairs. The finite core/core fee equals that actual protected
pair count. At the last target 1 this count is zero. Therefore

    W_A(compiled complete word) <= p floor(M/2).         BM3a

Each executed pass is a finite matching, so it uses each E key at most
once. Its boundary fee is at most e. If T is the number of ACTUALLY
executed distinct passes, this gives W_E<=eT. The old §348 bank remains
valid on this same compiled history and also gives W_E<=R_E(initial).
Hence the new complete source-class upper is

    W <= p floor((N-2D)_+/2)
         + min(R_E(initial), min(N,2D)*T)
      <= p floor((N-2D)_+/2)
         + min(4D²-2D, min(N,2D)*T).                   BM3b

The second term is not charged p times from independent initial arrays.
It counts actual boundary matching events of ONE compiled history; the
alternative inversion reserve is likewise one original inventory.

## BM4. Full scan/comparison bill and a uniform pass bound

Let targets include the final 1. Before removal of globally seen gaps,
the request tree for g has at most

    P(L,g)=#{(a,b)>=0: 2^a3^b*g<L}

nodes (zero when g>=L). Thus the computable actual T obeys

    T <= sum_targets P(L,g)
       <= (p+1)(1+log_2 L)(1+log_3 L).                 BM4a

The actual distinct-gap word gives the EXACT scan bill

    B=sum_executed_h (N-h).

Every pass's real key comparisons are at most its real moves plus its
scans. Consequently

    scans=B<=NT,
    C_key<=W+B,
    TOTAL<=2W+2B.                                     BM4b

No small comparison/scan claim follows from BM3b alone. In particular
adding the helpers may increase comparisons and scans. Pointwise move
nonincrease is proved in BM2, while comparison dominance is not claimed.

As a clean sufficient range, N>=C D(1+log D)² implies W=O(Np) for p>=1,
with an absolute constant and every member of F treated by the same
word. This improves the earlier uncompiled sufficient range N>=C D²/p
when D is large relative to p log²D. It is a moves-only range statement;
BM4b continues to pay scans of O(Np(1+log D)²).

## BM5. Concrete rough programs and genuine finite verification

**Same-turn resource refinement:** global `seen` means the exact support
is a UNION of target parent cones, not their sum. The exact rough-core
antichain staircase and a new genuinely smooth shared-center source class
are proved in `scratch-agent-oct27-global-build-rough-union.md`. For that
new class T=O(k²), the sufficient move range is N>=C_E3^k k, and scans/C
are O_E(Nk²). This does not follow for RC from its smooth top layer:
its collapse targets include 5,13,41,121 and growing rough-core inventory.

RC, SA and TO supply exactly BM1's hypotheses with p=O_E(k), D=O_E(3^k).
Their compiled complete words therefore satisfy

    W=O_E(Nk) for N>=C_E 3^k k²,
    scans=O_E(Nk³), C_key=O_E(Nk³).                   BM5

This is a new ACTUAL word with a substantially broader useful move range
than the direct words' N>=C_E9^k/k bound. It is not an O(Nk) TOTAL result.
The original input class remains prescribed; this does not acquire RC/SA/TO
numeric/physical rank alignment on arbitrary ordinary permutations.

The new driver is

    python scratch-agent-oct27-global-build-paid-boundary.py

Its compiled branch runs literal insertion on the entire actual array,
compares EVERY module endpoint with the direct same-source pass, checks
both real finite parents before every executed helper, checks every
literal finite pass's matching count, checks helper core/core fee zero,
and retains the original boundary reserve. No registered checker is
imported or rerun. Its independent infinite updater uses explicit
physical neighbors, rather than importing an old periodic analyzer.

Seventeen compiled full histories through RC k7 and SA/TO k5 passed,
with 160507 actual moves and 1542 actual parent-order checks. Examples:

| source | N | compiled passes | compiled W | direct W | compiled comparisons | compiled scans |
|---|---:|---:|---:|---:|---:|---:|
|RC k4|331|53|1733|2363|13045|11495|
|RC k5|979|74|6660|13502|55640|49563|
|RC k6|2923|101|25174|94856|228361|204979|
|RC k7|8755|130|90481|739355|901385|816551|

These smaller-N cases include empty permanent cores; their exact direct
endpoint comparisons and move reductions remain valid. They are finite
implementation checks, not estimates of the all-size worst coefficient.
The general constructive upper is the BM1--4 argument.

## BM6. Exact distinction from one final repair

After an infinite normalized endpoint, one final parent-ready Pratt
acquisition of 1 also has no core/core work and costs O(Dlog²D) boundary
moves. On a finite state that is already an ACTUAL matching Q output,
this can be preferable to compiling every earlier target. However the
uncompiled Q prefix itself can already have spent Theta(D²)-scale
boundary inventory. Its fee must remain in the complete bill. BM3b
avoids that loss by making every ACTUAL prefix pass matching; BM2 then
keeps every original module endpoint exact. The different prefixes and
their real scan bills must not be interchanged.

The remaining broad construction task is an all-input normalization
program or an actual interior bound for general rank-residue profiles.
This compiler closes finite-source boundaries once such a program is
proved, and makes a potentially expensive boundary step reviewable.
It does not supply the missing all-input program or matching optimum.
