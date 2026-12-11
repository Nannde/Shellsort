# A legal sparse-radix quotient word isolates the special-seed obstruction

2026-10-27. Constructive all-size partial theorem, unregistered and not
Lean verified. This is a NEW fixed input-independent word; it is not
claimed checkpoint-equivalent to the old Gray word. Its ordinary general-
residue donor bill saves log A. The special-residue bill remains explicit.
No final asymptotic improvement is asserted.

## SR1. Actual input-independent construction

Choose dyadic H,B with C=BH, old tail C held, and an integer s>=2; A=2^s.
First execute the original zero-residue prefix and its TG5 helpers,
thereby really obtaining H-order. Process nonzero residues in the old
Gray residue order, so higher valuations come first. For odd-popcount
r retain only q1. For even-popcount r OTHER THAN3*lowbit(r), retain only
q=A^j<B. For the one SPECIAL residue r=3*2^v at each possible valuation,
retain all q=2^j<B. Execute those retained qH+r in the old Gray order.
The only nonzero original TG exception is3H/2; retain its original TG5
3-power compilation. Delete vacuous gaps>=N. Complete all actual bands.

## SR2. All held-order and matching premises are actually acquired

Induct on actual valuation/residue blocks. Every completed residue q1
and H-order supply every gap qH+r with that residue, q>=1. Thus all
higher-valuation gaps>=H are truly held before a lower-valuation block.
For a general nonexceptional r, TG's odd-prefix-bit choice can use d<H,
with v2(d)>v2(r). The residue r'=(r+d)modH occurs strictly EARLIER in the
Gray residue order and is nonzero. Its q1 was completed. Hence g+d is
held as(H+r') plus a nonnegative multiple of H. The second TG summand
2g-d is>=H and higher valuation. Thus3g=(g+d)+(2g-d) is held BEFORE g.
Also2g has higher valuation and is held. No skipped high-q record is
silently used as a prior order.

For r=3*2^v the relevant TG choice is d=qH, so g+d=2qH+r is the TRUE
previous retained dyadic record, or is in the old tail for the first
record. This is exactly why the construction retains all dyadic q for
special residues. Those matching premises remain valid. The sole
original3H/2 exception is handled by the paid original TG5 compilation.

The same actual d certificate gives2g+h=(g+d)+(g+h-d) for ANY h>=H of
this valuation; its second summand is positive,>=H and higher valuation.
Thus JG fixed-role/no-new-physical-inversion theorem holds across all
new retained records/residues. Every residue q1 is eventually completed,
so with H-order the actual output holds all gaps>=H. Repeated bands,
ending at H1, sort EVERY ordinary input. This is a legal Shellsort word.

## SR3. General-radix shared ancestry and constant terminal accounting

For three consecutive general records A²qH+r,AqH+r,qH+r, two shared
parents of a shared root have four ancestor starts

 i-(A²-1)qH, i-A(A-1)qH, i-(A-1)qH, i.

The middle two intervals overlap. Their separation is(A-1)²qH, strictly
less than source gap A²qH+r. Dense actual imports therefore give the
SA2 pool with m=(A-1)²q. BT uses m=(A-1)q. Root->recipient identities
remain unique; the recipient's designated BT predecessor is the
leftmost ancestor, whose high key is below the recipient low key by
the left shared-parent condition. Thus BT/SA2 pools remain disjoint.
SA5 and OP population identities do not depend on ratio two, so SA6
whole-record bound still holds with ONE true q1 terminal per residue.

## SR4. Uniform quotient windows save log A for general residues

All general-radix m>=3, and for A>=4 the dense pool bound beta>=mH/(2D)
holds for m>=4. At A4,q1 BT has m3 but beta=a+2>=3a/2 need not hold for
a>4. One may either use A>=8 (all m>=7), or pay that last BT transition
explicitly. The clean statement here assumes A>=8.

For one BT multiplier m=(A-1)q, charge each dense donor
12D/(mH). All corresponding donor lengths lie in[qH,AqH), an interval
of width mH. For each fixed physical source, same-valuation distances
have spacing D, so there are at most mH/D possible donors in this
window. Their total uniform charge is at most12. All q=A^j windows are
disjoint. A single physical donor pair is charged only once across ALL
general residues in this valuation bank.

For SA2, m=(A-1)²q, charge each donor2D/(mH). Donor lengths lie in
[(2A-1)qH,A²qH), an interval of width mH. Per source and q the total is
at most2. These windows may overlap for distinct q, but summing their
known separate ceilings costs only the number of ACTUAL q stages;
physical pair identities still forbid any double token charge.

Thus with J=ceil(log_A B), the combined general-residue donor charge in
ONE entire valuation bank is at most14NJ. Including all general-residue
terminals and odd-popcount passes costs O(NH) per band. Across the L
ordinary valuations, the joint general contribution is

    O(NH+N L ceil(log_A B)).                         SR4

No rank-cut or component entry is independently maximized. Every actual
donor lies in its own real source/q window with a common bank identity.

## SR5. Special contribution is retained; a rejected apparent shortcut

The special dyadic blocks are legal but currently retain the proved
O(N L log B) dense-Abel ceiling, plus their small terminal/low records.
Their imported dense-grid donors do NOT stay at one residue modH:
only their residue modD is fixed. Consequently multiplying their stock
by D/H on the grounds of a single original special residue is INVALID.
The apparent estimate special<=O(N(D/H)logB) was considered, then
rejected before being used in an all-size theorem. Some finite sources
satisfy it, which is not proof. The code preserves it solely as an
explicitly named OBSERVED diagnostic, not a theorem assertion.

Accordingly the rigorously paid NEW-word band bound presently reads

    W_nonzero = O(NH+N L ceil(log_A B))
                         +actual special-block fees
                         +actual nonzero-exceptional compiled fees.

The special fees may be bounded by the older O(N L logB) interface;
this means no new final asymptotic improvement follows yet. A shared
special-seed acquisition/payment theorem would remove the precise
remaining obstruction in this construction.

## SR6. Original comparisons and scans, with all acquisitions

Per band the ordinary general nonzero support has O(H(1+log_A B))
passes. The special retained support has O(L logB) passes. Original
zero-residue requests and their TG helpers add O(logB(1+logB)) as a
loose safe bound. Actual insertion comparisons are at most moves plus
sum_g(N-g), and actual scans are that sum; neither is deleted when a
move proof exploits fixed-role geometry. Thus this construction has a
finite explicit full W/C/scans bill for everyN. These upper counts do
not claim improved total comparisons; the zero acquisition remains
part of the actual word.

## Fresh independent arithmetic and literal execution

scratch-agent-oct27-joint-geometry-sparse-radix.py defines the NEW requests
without editing the old constructor. It verifies actual positive-
semigroup2g/3g and all future g+h/2g+h memberships BEFORE each pass:
160016 arithmetic checks through N1024 all pass. It separately replays
180 complete ordinary histories, including explicit deep sources, and
checks actual imported token identities, generalized shared ancestry,
global physical-pair injection, exact rational uniform-window charges,
constant terminal inequalities and all complete word costs. Totals:
143384 moves,1381298 comparisons,1262170 scans,5981 actual passes,
1878 bank inequalities,88812 dense actual tokens.

The audit is scratch-agent-oct27-joint-geometry-sparse-radix-audit.json.
Some audit runs also use A4 with its explicit directly checked last
transition; the all-size clean SR4 theorem above is stated for A>=8.
No frozen verifier, old word, root handoff/goal/index or Lean was edited.
The final main goal remains active.

## SR7. The saturated-radix specialization removes the scan obstacle

Choose A>=B (equivalently s>=log2B) in advance. Every GENERAL residue
now has only its q1 pass, including even-popcount residues. SR2's true
positive-order induction remains valid: earlier general residues supply
their q1, and the special residue3*2^v supplies its entire dyadic chain.
Therefore all original nonzero ordinary actual passes are matching.
At the end every residue q1 is held and the actual array has the full
new tailH. No intermediate skipped checkpoint equality is claimed or
needed in this NEW legal word.

There are at mostH-1 q1 original nonzero requests. At most
max(log2H-1,0) special residues have at mostlog2B-1 additional dyadic
requests. The one nonzero exceptional3H/2 has at mostceil(log3B) actual
TG5 helper passes. Consequently the entire nonzero original-request
portion, INCLUDING ALL its actual helpers, has at most

    Pnz <= H-1+max(log2H-1,0)(log2B-1)+ceil(log3B).

The displayed ceiling is intentionally loose at B2 and H1. H1 has no
nonzero request at all; helpers of ZERO-residue requests remain in the
zero-prefix account even if their executed gap happens to be nonzero
modH. Every actual nonzero-source pass is matching, so

    Wnz <=(N/2)Pnz,
    scans_nz <=N Pnz,
    comparisons_nz <=Wnz+scans_nz <=(3N/2)Pnz.

Thus the same new word simultaneously satisfies

    Wnz,Cnz,scans_nz = O(N[H+logH logB]).             SR7

This is a concrete all-input TOTAL account for the nonzero portion, not
only a successful-move charging bound on a quadratically scanned full
support. It follows directly from the LEGAL smaller support; it does not
delete comparisons from the old word's actual execution.

## SR8. Exact legal zero-prefix substitution, with all-integer runners

A further constructive operation is allowed: instead of the old costly
zero-residue acquisition, execute ANY complete fixed Shellsort word on
each real H-runner, with every gap multiplied byH. A complete multiplied
gap is exactly the corresponding insertion pass simultaneously on ALL
H-runners. Different runner lengths differ by at most one. One may
predeclare a common word that sorts lengthceil(N/H) and run it on all
actual shorter runners; padding each at the end with distinct larger
formal keys proves correctness and cannot increase actual W/C/scans.
No padding key is actually stored or scanned by the lengthN algorithm.

Every multiplied pass preserves the original oldC-tail because ordinary
insertion preserves all held gap orders. At completion H-order is truly
held on the inherited runner key multisets. SR1--7 therefore apply to
the resulting ACTUAL entry, for every original source. One cannot lower-
bound all runner costs by independently chosen worst inputs, but the
upper bound is valid by applying a uniform all-input shorter-word bound
to each runner. No independently chosen input enters the algorithm.

Using the same saturated-radix family recursively, a normalized uniform
all-cost upperf satisfies the real construction recurrence

    F(N) <= H F(ceil(N/H))
                 +C N[H+logH log(2N/H)],             SR8

with harmless adjustments for exact total runner lengths/padding. To
keep sharp allinteger normalization one should charge each runner its
actual length and sum those exact costs; the crude Hceil(N/H) version
is only a convenient upper. The recursion is finite and ends at fixed
smallN, and the word is determined fromN alone. Original comparisons,
root continuations and actual scans all remain accounted for.

Choosing H approximatelylogN gives the familiar O(Nlog²N) order, not a
claimed improvement. The precise remaining common-payment target is
now the special-seed cost across valuations. An O(NlogB) special TOTAL
bill would turn the SAME legal architecture into a stronger recurrence;
SR7 removes the previous quadratic-scan barrier so that such a proof
would benefit comparisons and scans as well as moves.

### SR8 correction: execute a real finishing suffix

The recurrence in SR8 must include a real final sorting word after the
nonzero portion has obtained DenseTail(H). The intermediate array is NOT
yet sorted whenH>1. One may execute the actual1-insertion pass: since
DenseTail(H) implies every inversion has physical separation<H, its
ordinary inversion count is at mostN(H-1), so this finishing pass costs
at mostN(H-1) moves, at mostN(H-1)+N-1 comparisons andN-1 scans. It is
input independent and literal, and its fee is absorbed by the existing
O(NH) term in SR8. Alternatively execute the true decreasing smooth
fine-tail gaps belowH, with costO(Nlog²H) and their real scans. The
recurrence is authorized ONLY with one such suffix explicitly present.

The root's universal-capacity implementation may choose the smooth
suffix to keep actual per-runner lengths/proportional costs sharp.
Either construction must retain its actual final passes. A hypothetical
special improvement sufficient for TOTAL must pay ALL its actual
comparisons/scans or reduce its actual support; proving moves alone
onlogHlogB seed passes does not remove their scans.
