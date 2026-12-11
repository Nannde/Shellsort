# Ascending matching banks pay periods of individual real rank edges

2026-10-19. Unregistered positive service theorem. This strengthens the
whole-input additional-period rule AP to adjacent ACTUAL rank cuts.
It neither deletes outside keys nor asserts that two arbitrary held
orders imply their difference. A final growing-q fee is not yet proved.

## LP-R1. A local period certificate is permanent

Fix one ordinary distinct key of numeric rank t in the SAME original
execution. Its two adjacent binary LOW sets are B_t (keys smaller than
t) and B_(t+1) (keys at most t). Suppose both binary arrays hold a
positive gap r at one paid entry checkpoint. The rest of the ordinary
array need not hold r. The two LOW sets differ by exactly this key's
physical site.

Every complete gap sort preserves every old binary held order. Thus
these two particular binary arrays remain r-held at all subsequent
complete-pass checkpoints, regardless of what all outside keys do.
Threshold commutation and the one-marker difference are exact along
the actual entire ordinary execution. No new binary background is
inserted after an intermediate comparison.

## LP-R2. One actual marker move per residue in an ascending matching bank

Consider one bank of complete passes, all genuinely MATCHING at their
actual ordinary entries, with numeric gaps increasing. Repetitions
are allowed. For a residue a modulo r, let g be its FIRST requested
gap. After that complete pass, both adjacent binary arrays hold g
and retain r. Every later gap h in the same residue satisfies

    h=g+k*r,  k>=0,

so BOTH adjacent binary arrays genuinely hold h by positive addition.
Consequently their complete h-pass endpoint arrays are unchanged.
Their unique difference site, the real marked key's final position,
is unchanged as well.

Since this actual h-pass is matching, the marked key can participate
in at most ONE successful exchange during it. An unchanged endpoint
therefore means it participates in NO exchange at all. This last step
uses genuine matching: endpoint equality would not rule out repeated
motion in an arbitrary full insertion pass.

It follows that the fixed key has at most r successful endpoint
participations over the entire ascending bank, even if the ordinary
input as a whole never holds r. It is legitimate to use a DIFFERENT
certified r_t for each numeric key, because each statement concerns
that key's two true adjacent threshold orbits in the same execution.

## LP-R3. Several banks and a pointwise all-input fee

Suppose the phase is divided into K ascending banks, with arbitrary
intervening complete passes. All passes whose service is counted must
still be genuine matching. If rank t has a common adjacent-cut period
r_t at phase entry, it keeps that certificate throughout the phase.
There are at most K*r_t counted endpoint participations by this key.
Summing keys and using two endpoints per success gives

    W_counted <= (K/2) * sum_(t=0)^(N-1) r_t.

One may replace K*r_t for a given rank by the number of counted passes
or the sum of the numbers of distinct requested residues in its banks.
The r_t and the relevant first requests are analysis certificates of
the actual input, not input-dependent choices of the fixed word.

The frozen-candidate NC constructor has at most five ascending odd
banks per node (seed,7,5,1,3). Therefore its whole odd-node fee is at
most (5/2)*sum_t r_t for ANY available actual adjacent-cut certificates.
For a two-held whole input r_t=2 for all t, this gives O(N) without
requiring any assumption on internal numerical key order. More
strongly, it applies when each pair of cuts has period2 even if the
ordinary array has failures at other cuts; each rank is paid on its
own genuine threshold history.

## LP-R4. What remains to obtain a growing-parameter consequence

The phase's old modulus d supplies r_t=d for all ranks, giving only
the old O(Nd) worst fee. This theorem does NOT show that most r_t are
small, or that a repeated near-wall event automatically implies a small
period at BOTH adjacent cuts. A single threshold's additional held gap
does not itself imply the marker is inert; both adjacent cuts are
essential. Rich-child constraints or an actual rank-path dual must pay
the distribution of the needed local periods, or bound service on the
remaining ranks by another shared stock. This is the continuing task.

The helper AP already records the whole-input version and the fixed-
helper generalization. The new step here is localization to each
adjacent pair of real thresholds and the explicit use of actual
matching to turn equal endpoints into zero gross marker service.
No frozen verifier was run or registered output changed.

A fresh bounded literal check used 400 actual matching banks at
N6/8/12/18. It found each rank's minimum common period directly from
its two real binary arrays, followed every key through all successful
microexchanges, and checked 4,400 endpoint-service inequalities.
In 2,306 certificates the chosen period did NOT hold for the ordinary
array as a whole, so the check exercised the strictly local scope.
All inequalities passed. The proof is LP-R1--3, not those finite cases.

## LP-R5. A fixed minimum-prefix sieve works before ANY bank priority

There is a stronger constructive scheduling consequence than partitioning
the whole bank into ascending pieces. Let G be the frozen finite support
of a bank whose 2g and3g parents are genuinely held already at bank entry.
Choose an integer a>=1 independently of the realized input. For each
nonempty residue of G modulo a, execute its NUMERIC MINIMUM gap first,
in any fixed order. There are at most a such passes. Next execute all
remaining G gaps in any prescribed priority, for example restricted Gray.
All passes remain matching because their real parents were held before
the first prefix pass and all old orders persist.

Fix a numeric rank whose two actual adjacent cuts were r-held at this
bank entry, with r dividing a. For any remaining gap h, the prefix
already executed a minimum g<=h congruent to h modulo a. Both cuts now
hold g and retain r, and h-g is a nonnegative MULTIPLE of r. Thus both
cuts hold h before its actual complete pass. The marker endpoint is
unchanged, and true matching forces zero gross marker service. Hence
this rank can move only during the at most a prefix passes; the suffix
priority has NO bearing on that certificate.

This is a fixed, legal, input-independent schedule. One may take a to be
a small power of two to cover all its dyadic divisor periods, or take
a=lcm(1,...,s) to cover EVERY period at most s. The latter a can be
large; its actual startup bound N*a/2 must be included and cannot be
replaced by N*s/2. These are real passes, not a zero-move oracle.

For a node containing a fixed number K of frozen matching banks, the
total startup cost is at most K*N*a/2. All ranks whose two true cuts
hold some divisor of a at their respective bank entrances have no
remaining suffix service in those banks. Other ranks, and all service
in later nodes whose reference population changes, still require real
payment. In particular one cannot infer that the modified Gray suffix
has smaller cost than the original Gray word on the same input: the
startup has changed its actual entry. The purpose is an exact local-
period sieve which can be combined with a separate shared bound on
the genuinely rough remaining rank histories.

## LP-R6. A genuinely acquired smaller anchor can be shared across nodes

For powers of two d=a*m and R=1 mod d, an actual Fix(d,R) array gives
EVERY physical a-runner the normalized held pair (m,R): the first order
is the original d, and the second follows from the truly held multiple
a*R. Thus scaling ANY genuinely sorting word for Fix(m,R) by a obtains
an actual a-sort of the whole array. Its keys are those same original
a-packets; neither R/a nor an independently chosen source is inserted.
The actual per-key child price, if proved uniformly for that word,
is paid on those runners and then can be reused by all later banks.

After this prefix, a global ascending bank has at most a nonzero passes,
or the LP-R5 minimum-prefix sieve makes its entire remaining support
inert after at most a real matching passes. This follows from the
actual a order, not a hypothetical output image. Such a prefix can
therefore amortize its acquisition over many later node banks.

This is an exact two-parameter compilation interface, NOT a recurrence
bound: sorting Fix(m,R) still needs a paid word, and its new ratio
R/m=a*(R/d) is larger. In particular a conductor O(aR) after a scaled
NC COMPRESSION word does not itself imply the a order. The macro must
really finish its normalized gap1 or have an equally strong verified
endpoint. A proof of sufficiently cheap high-ratio child sorting, or
another paid way to acquire a, is the unresolved mathematical step.

## LP-R7. Raised arithmetic banks cover ALL small local periods at linear cost

The raised-bank RB constructor is stronger than an arbitrary frozen
support for this purpose. Each full class support consists of all
integers in a length-d interval having one specified residue modulo8.
For d a power of two at least8 it is exactly an arithmetic progression

    G=(g_0,g_0+8,...,g_0+8*(d/8-1)).

Include candidates already held as literal zero-move passes if needed;
this does not change the pointwise move count. For any fixed k, first
execute the min(k,|G|) numerically smallest members, then all remaining
members in restricted Gray or any other fixed priority. The prefix has
at most k genuinely matching passes, so startup is at most N*k/2.

For an arbitrary local period r, this arithmetic progression uses
exactly r/gcd(r,8) residue classes before repeating modulo r, unless
the finite list ends earlier. The first such cycle contains the
NUMERIC minimum of every residue the list will ever use. Therefore
whenever r/gcd(r,8)<=k, the prefix supplies the needed minimum for
every later gap. LP-R5's proof applies verbatim to that marked rank:
if BOTH actual adjacent cuts hold r at bank entry, it has ZERO marker
service in the remaining bank. In particular this one prefix covers
EVERY positive r<=k, not only divisors of a chosen common multiple.

This avoids the exponential lcm startup for the actual raised RB
arithmetic banks. It would be false to use it for arbitrary least-
qualifying NC candidates, whose physical gaps need not be one full
arithmetic progression. It also does not pay ranks with no such
small two-cut period, or justify charging the modified suffix against
the original Gray suffix's cost. It is a rigorous fixed-priority sieve
available before tackling that remaining shared rough-rank service.

## LP-R8. Closed-component extension removes irrelevant remote defects

This is a genuinely local replacement for requiring the two complete
binary arrays to hold r. Work at the entry of ONE raised RB class bank.
Let G be its frozen support and let S be any finite collection of true
entry held orders which includes every pair sum g+h and triple sum
g+h+k of members of G. Orders beyond the finite array are vacuous.
Let C be a connected component of the actual ORDINARY entry inverse
graph on all G edges. RB4 makes the physical site set C a closed key
packet throughout this same bank: an actual success never uses a
cross-component edge, and all original cross-component G edges remain
ordered forever.

Define a forward directed graph P on ALL actual sites. Include every
physical order edge of every s in S, and include every G edge which
is ORDERED in the actual ordinary entry. For a proposed r add all
forward r-edges, and take reachability, denoted P_r. All these edges
point physically right; this is a finite partial order. For a binary
cut restricted to C, call r extendible when there is NO P_r path from
a prescribed HIGH site of C to a prescribed LOW site of C.

This condition has an exact constructive interpretation. It is
equivalent to the existence of a binary coloring of ALL sites which
agrees with this cut on C and is ordered on every P_r edge. Necessity
is transitivity. For sufficiency color LOW exactly the predecessor
closure, in P_r, of the prescribed LOW sites of C; color the rest
HIGH. The forbidden-path condition keeps every prescribed HIGH site
outside that closure. This proves the equivalence without deleting
or independently resetting the actual background.

Run the SAME literal complete bank word on this extended binary
array. It truly holds S and r at its entry. Its entry inverse G graph
is a SUBGRAPH of the actual ordinary entry inverse graph, because P
included all ordinary ordered G edges. RB4's weak-inequality proof
applies also to a binary array: the pair/triple parents prohibit every
new inverse G edge. Consequently there is never a cross-component
success in this extended execution either. Its entire restricted
binary history on C is IDENTICAL to the true cut history on C: the
same comparisons internal to C act on the same initial bits, while
all outside comparisons leave those bits alone. Outside components
may have different histories and need not be inert.

For a real key in C require this extension condition for BOTH of its
adjacent cuts, allowing different exterior extensions. Each extended
cut genuinely retains r under the complete passes. After a first
request g, every later request h>=g congruent to g mod r is held in
each extended binary array by positive addition. Its h-pass is thus
inert on C in both true cut histories. The actual marker endpoint is
unchanged; matching again turns this into zero gross marker service.
All LP-R2/5/7 first-request service conclusions therefore remain true
with this CLOSED-COMPONENT extension certificate in place of global
two-cut r-heldness. In particular the same fixed word can use a
different extendible period for every rank and every entry component.

This is stronger than checking a period on the visible component's
own r-chain pairs: a path through genuine background order constraints
can obstruct extension even when those visible pairs are ordered.
Those paths are retained explicitly, so no unsupported local
preservation theorem is being invoked. It is also strictly weaker
than requiring global r-heldness: arbitrary remote r defects are
irrelevant unless they force a HIGH-to-LOW P_r path between the
component's prescribed sites. The next quantitative task remains to
pay the ranks without cheap extendible periods, or prove that a
near-wall/low-origin event supplies such a certificate. This extension
lemma alone does not assert a new worst-case fee.
