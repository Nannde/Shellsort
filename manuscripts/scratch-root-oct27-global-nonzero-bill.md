# All-input mixed nonzero traffic in the complete large-width Gray word

2026-10-27. Root integration of the parallel geometry WB/DG theorem into
the original all-N full word. Unregistered, not Lean verified. This closes
the ordinary nonzero-residue move account for that word at a smaller order
than the former per-pass baseline; the real zero-residue prefix cost and
comparison/scan accounts remain explicit. It is NOT a new upper on the
minimum worst complexity over all Shellsort words.

## GN1. The exact original word and event partition

For N>=2 put L=ceil(log2N), b=max(1,L-ceil(log2L)), and B=2^b. Use the
next-dyadic-top, pruned, parent-compiled Gray constructor of GR4/PR9:
start at C0=2^L, take dyadic bands with widths at most B, and end at H=1.
Every actually executed pass is a complete insertion with true matching
parents. Vacuous and arithmetically proved inert requests are omitted by
the existing constructor, not by inspecting the input.

Label each actual pass by its ORIGINAL requesting gap o and original
band(H,C). Split actual moves on ONE ordinary input x into:

    Z_Q(x): all passes belonging to requests with o modH=0;
    E_Q(x): nonzero request o=3H/2 and all its actual helpers;
    R_Q(x): all other nonzero original requests.

There are no other nonzero helper requests: the compiled exceptions
g=3*2^v have nonzero H-residue only for v=log2H-1. Helpers are charged by
original request identity, NOT by their execution gap's residue.

Every move, including prefix work and exceptional helpers, belongs to
exactly one of these sets. In particular

    W_Q(x)=Z_Q(x)+E_Q(x)+R_Q(x).                         GN1

The same original word and input are used throughout this equation.

## GN2. The all-mixed band theorem supplied by the geometry route

The proved WB1/DG5 bound, valid for every actual band input with its paid
old-tail and earlier-order premises, is

    R_band <= (9/4)NH
             +24N max(log2H-1,0)(ln(C/H)+1/2).         GN2

It counts ALL ordinary nonzero nonexceptional successes: shared, fresh,
unit, nonunit, balanced and skew ancestry. It is not a bound only on a
selected thin subset. The proof truncates even-residue records at q=4,
uses SA6's one-terminal population bound, and pays all high multipliers
with dense, distinct physical donors. The remaining q2/q1 passes and
odd-popcount single passes are explicitly counted. Small B/H and finite
N truncations are covered in the cited proof.

Sources:
`scratch-agent-oct27-joint-geometry-whole-band-bound.md` WB1--4;
`scratch-agent-oct27-joint-geometry-dense-donors.md` DG1--5;
`scratch-agent-oct27-joint-geometry-shared-ancestry.md` SA1--7.

The proof chain retains the full same-source history. It uses distinct
physical donor pairs WITHIN each actual valuation bank, not independently
maximized per-residue inventories. A donor analysis host includes genuine
omitted physical gaps; it is not confused with executed gap support.

## GN3. Explicit all-N global consequence

Write (H_i,C_i), b_i=log2(C_i/H_i) for the actual bands. GR4/PR9 gives

    number of bands<=3,
    sum_i H_i<=4L+1,
    max_i H_i<=2L,
    sum_i(b_i+1)<=L+3.

The top lower endpoint is2^ceil(log2L)<=2L; later H decrease. Define
K_L=ceil(log2(2L)). Since ln(C_i/H_i)+1/2<=b_i+1, GN2 yields

    R_Q(x) <= (9/4)N(4L+1)+24N K_L(L+3).             GN3a

Each nonzero exceptional block is a descending3-power helper chain
starting from3H/2. Its number of actual passes is at most b_i+1; each
is a true matching and costs at most N/2 moves. Therefore

    E_Q(x)<=N(L+3)/2.                                GN3b

Combining with GN1 proves for EVERY original ordinary input, all N>=2,

    0<=W_Q(x)-Z_Q(x)
      <=N[(9/4)(4L+1)+24 K_L(L+3)+(L+3)/2]
      =O(N log N log log(4N)).                       GN3

N=1 has no passes and is trivial. This replaces the earlier unresolved
general nonunit account for the NONZERO part of this particular word.
No array is reset between bands. The bound includes all nonzero helpers,
not just original gap requests.

## GN4. The acquisition gap cannot be erased

Z_Q(x) is the actual cost of sorting the H-runners through the requesting
zero-residue blocks, including their matching helper expansions. The
earlier RC1 analysis in `scratch-root-oct27-apery-rough-collapse.md`
already supplies an expensive smooth-prefix family for the large-width
architecture. GN3 does not make that prefix cheap or remove it.

The proved overall statement is therefore the precise decomposition

    W_Q(x)=Z_Q(x)+O(N log N log log(4N)) uniformly in x,

not an O(N log N log log N) theorem for total moves. The constructor's
whole-word comparison/scan upper stays the existing O(Nlog²N), and the
nonzero scan bill alone need not have the smaller move order.

The original complete word has at most4(L+1)^2 actual passes, so

    S_Q=sum_(actual g)(N-g)<=4N(L+1)^2,
    C_Q(x)<=W_Q(x)+S_Q.

These are the actual scan and standard insertion comparison currencies.
If a new acquisition program is substituted, it must genuinely obtain
the needed orders and pay its own fees; the later arrays may change.
GN2 can be reused only after verifying its true entry premises on the
new common history. Nothing here authorizes deleting the original prefix
while retaining its output or its arithmetic order certificates.

The constructive next issue is now explicit: replace the expensive
zero-residue acquisition without restoring a log² loss elsewhere, or
generalize the mixed-bank argument to an entry obtained more cheaply.
The final all-schedule matching problem remains active and unresolved.

## Independent finite complete-word check

`scratch_root_oct27_global_nonzero_bill.py` uses its own literal insertion
loop, labels every helper by the true original request, checks matching,
compares the exact constructed gap list, and verifies the decomposition,
integer-relaxed per-band GN2 and global GN3. It does not run any old audit.

5912 ALL permutations for N2..7 and32 larger same-input histories through
N2049 passed, including uneven lengths and the five deep shared-ancestry
families. Whole actual totals:129365moves,1264562comparisons,1165139scans,
35871executed passes. Separate integer arithmetic checks cover N2..10000
and neighbors of powers2 through exponent200, without enumerating their
astronomically large arrays.

All-size scope follows from WB/DG and GN1--3, not from finite checks.
New statements have not been Lean formalized. No frozen registrations,
old audits or manuscript section numbers were changed.
