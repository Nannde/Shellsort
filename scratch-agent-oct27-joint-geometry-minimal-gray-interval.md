# Minimal Gray interval with literal seeds and a paid real final sort

2026-10-27. New legal all-input construction interface. Unregistered and
not Lean verified. This isolates special-seed successful shifts as the
sole expensive part of a sparse actual word; general comparisons/scans
and the finishing sort have explicit prices. It does not assert a small
combined special-seed bill or a new final asymptotic complexity order.

## MG1. No old tail is needed for the general matching suffix

Let H be a power of two. Start with ANY actual H-sorted lengthN array.
Execute each gap in[H+1,min(2H,N)) exactly once, in reflected bit-reversed
Gray order restricted from[0,2H). Do NOT compile the special gaps; execute
them as literal ordinary insertion passes. At valuation v<H/2 the first
residue is r=3*2^v. At the largest nonzero valuation it is r=H/2. Call
these at mostlog2H requests SPECIAL. All later gaps of that valuation
are GENERAL.

Every completed residue r supplies H+r and, using H-order, every gap
qH+r for q>=1. By actual descending valuation, before a general g=H+r,
all higher-valuation gaps>=H are held. Because r is not the first special
residue, TG's odd-prefix certificate has d<H and g+d's residue is a
TRUE earlier same-valuation residue. Thus g+d is held by its completed
H+r' and H-order. The second summand2g-d is positive,>=H and higher
valuation. Therefore the actual state BEFORE g holds2g and

    3g=(g+d)+(2g-d).

The general complete insertion pass is a real disjoint matching. This
proof does not need DenseTail(C) for a largeC or the old qrecord word.
Each special pass really establishes its own H+r before its general
successors use it. Nonmatching special traffic is never passed through
JG as though its keys were disjoint.

## MG2. Exact support and simultaneous W/C/scans accounting

After the interval all gaps>=H are held: H was given, every residue
representative in[H,2H) was completed, and all larger gaps are their
positive sums withH. Finite-N vacuous representatives are already held.
Thus the actual output has DenseTail(H).

There are at mostH-1 interval requests, of which at mostlog2H are special.
The general portion has at mostN/2 successful swaps per actual pass and
at mostN scans per pass. Its actual comparisons are at most its moves
plus scans. Consequently its complete W/C/scans bill isO(NH).

Let S be the ACTUAL sum of successful insertion shifts in all literal
special passes. Each such pass has at mostN scans and at most its own
moves plusN comparisons. Therefore the entire interval satisfies

    W_interval <= S+NH/2,
    C_interval <= S+(3/2)NH+Nlog2H,
    scans_interval <= NH.                           MG2

Constants can be tightened by subtracting special supports, but are
irrelevant to the interface. In particular a proof ofS<=K Nlog(2N/H)
would immediately control special TOTAL as well: its actual support is
onlylogH passes, notlogHlogB. No scan deletion is inferred from a moves
bound on a larger word.

## MG3. Execute an explicit real finishing word

DenseTail(H) implies every inverted physical pair has distance<H, so
Inv<=N(H-1). A final REAL1-insertion pass sorts the array with at most
N(H-1) moves, at mostN(H-1)+N-1 comparisons andN-1 scans. This finishing
pass is part of the new fixed input-independent word. It is not a free
interpretation of DenseTail(H), which alone is not final sorting.

To obtain the actual H-sorted input, one may recursively execute a
common shorter fixed word on all H-runners, multiplying each of its
gaps byH. This is exactly a complete ordinary multiplied pass on the
lengthN array, with each real runner preserving its original key
multiset. The word length is input independent. Use actual runner
lengths or a universal declared capacity with high-key padding solely
in the correctness proof; no padding site is actually scanned.

For a uniform all-input cost boundF, the exact construction thus has

    F(N) <= sum_(H actual runners)F(length_runner)
                          +S(actual inherited entry)+O(NH).  MG3

A hypothetical uniform special priceS=O(Nlog(2N/H)) would yield a
stronger all-cost recurrence; it is not established here. Without it,
the literal special insertion costs may dominate. An upper bound may
sum uniform shorter-input bounds across inherited runners; an alleged
matching lower bound cannot independently maximize all runner inputs.
The actual original-input compatibility remains intact.

## MG4. Literal fresh validation, with no hidden parent helpers

scratch-agent-oct27-joint-geometry-minimal-gray-interval.py first executes
a REAL H-pass as a charged acquisition for its test inputs, then executes
the literal interval. It checks every general2g/3g order before the pass,
actual matching site disjointness, H-order preservation and final every-
gap>=H held. It separately records prefix/special/general W/C/scans.
This diagnostic uses a direct acquisition to avoid claiming a recursive
cost theorem from testing; the all-size recursive interface is MG3.

138662 exhaustive ordinary histories throughN8 and132 larger arbitrary
histories throughN512 all pass, totaling138794 histories. There are95166
true general-parent checks and47583 actual general passes. Full actual
fees are retained by source class:

| class | moves | comparisons | scans |
|---|---:|---:|---:|
|real H-acquisition|1249381|1764559|783947|
|literal special seeds|67395|433057|408549|
|general interval|19192|361991|358149|

The audit is
scratch-agent-oct27-joint-geometry-minimal-gray-interval-audit.json.
The all-size MG1--3 proofs supply the theorem; these are finite checks,
not complexity maxima. No frozen validator, shared handoff/goal/index,
Lean source or earlier construction file was edited.

The global construction route is now focused on a signed/common price
for the logH REAL special seed passes, together with this legal general
suffix and explicit final sort. Main final complexity goal remains active.

## MG5. Literal first-seed source and the required constructive repair

The hypothetical smallS in MG3 is FALSE for all arbitrary H-sorted
entries. This scope boundary changes the next constructive action rather
than ending it. Letd=H/2 andN=6kd, k>=1. On consecutive blocks ofd sites,
alternate LOW and HIGH rank bands, each color internally increasing with
position. The array is genuinely2d=H-sorted. The first special gap3d
has3d runners of length2k;2d runners startLOW andd startHIGH. Their
literal inversion-merge counts are respectivelyk(k-1)/2 andk(k+1)/2.
Hence the actual first seed alone costs

    W_(3d)=d(3k²-k)/2=Theta(N²/H).

A recursive H-runner sorting prefix is move-inert on this original
source, so the entry is reachable in the SAME original history, not an
independently selected adversarial state. The old tailC>=N is vacuous
and does not exclude it. Finite direct checks forH2/4/8/16 andk2/4/8
confirm the exact formula, whose proof is the two increasing color streams.
This rejects only a uniform cheap price for the literal minimal seed
word. It does not exclude matching compiled seed acquisition or new
preconditioning schedules.

The positive compatible repair is to replace a special seed s by its
true TG5 descending3-power kernel whenever2s is already held. Every
actual helper is matching and the kernel has exactly the same final
s-runner sorted output as the literal pass. It costsO(NlogB) at most,
including comparisons and scans. The combined parent-shared special
rectangle from the algebraic route also supplies legal true2g/3g
acquisition with shared parents. Those constructions prevent this
quadratic seed source while retaining MG1's general suffix and MG3's
real finishing suffix. The remaining target is to pay/acquire these
special seeds across valuations with fewer actual passes or additional
numeric sharing, rather than assert a small literalS contrary to the
source above. No main goal completion is claimed.
