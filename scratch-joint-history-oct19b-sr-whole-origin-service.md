# Whole SR service against one original-origin stock

2026-10-19. Continuing ALL-input positive construction. The light-cone
capacity below is proved. The decisive service inequality is explicitly
open; it is not inferred from finite probes, nor claimed for arbitrary
matching gapwords. No registered artifacts or old verifiers were run.

## OS1. One persistent support system and a direct ALL-length capacity

At the true entry of the SR(d,R) word assign to every actual physical
site i the singleton original support O_i={i}. At an ACTUAL successful
matching comparator (i,i+g), replace BOTH supports by their union. At
every failed comparator leave them alone. Never reset at a node, helper,
scale, color, or change of current inverse component. Supports overlap;
the update is not an assertion that original keys have independent laws.

Put

    Phi_t=sum_i log2|O_i(t)|.

It starts at0, is nondecreasing, and its exact gain at a successful gate
with incoming sets A,B is

    log2(|A union B|²/(|A||B|)).

For a whole finite matching word of total gap length T=sum g, every
original support at a current site i lies in[i-T,i+T] intersected with
the original finite array. This follows inductively: each pass adds at
most its real gap to the backward dependency radius, and matching means
a causal path traverses a pass at most once. Therefore, on EVERY length,

    Phi_final <= N log2(2T+1).                             (OS1)

For SR(d,R), UC gives each normalized node odd-phase gap <=7R. At
physical depth j the node has modulus d/2^j, at most d/2^(j+1) odd turns,
and physical gaps at most7*2^j R. Summing the genuine passes at that
node contributes at most(7/2)dR to T. There are J=log2d nodes, so

    T <=(7/2)dR log2d,
    Phi_final <= N log2(7dR log2d+1).                      (OS2)

The d2 base and skipped/vacuous passes only decrease the sums. For
R=d+1 this is O(Nlogd), directly for ALLN. No finite-period reduction,
choice of a special input, or independently optimized endpoint is used
in this capacity. The actual Fix(d,R) entry is still required for the
word's matching certificates and UC bounds.

## OS2. A sufficient actual service theorem

A uniform bound of the form

    W_SR(x) <= C Phi_final(x) + C N log2d                  (OS3)

on every genuine ordinary Fix(d,d+1) entry would give O(Nlogd) moves for
the full one-sweep constructor. A factor loglogd on the right would
still be a genuine improvement over the previous log² conditional
budget and could enter the root's paid compression bootstrap.

OS3 is OPEN. A per-gate constant lower bound on the gain is false in
observed actual histories, and even incoming-origin disjointness is
false. If two supports are almost identical their gain can be small;
completely identical supports give zero. These echoes must be paid by
the same earlier stock or by a separately proved startup term.

The statement is also FALSE as a generic theorem for arbitrary matching
gapwords: the already proved smooth-only AW family has W=Omega(Nlog²d)
while total dependency length is polynomial in d, giving only O(Nlogd)
for this stock. Any SR proof must use its actual dense reflected Gray
acquisition and the rich retained child orders to suppress those echoes.
This is the precise extra service obligation, not a formal independent
origin model or a claim based only on short arithmetic relations.

## OS3. Same-history diagnostics and their limits

New `scratch_joint_history_oct19b_sweep_origin_service.py` implements this
one persistent ORIGINAL-site support system through literal ordinary SR
histories. For the runner-reverse entry on N=d² it reports:

| d | actual W | overlapping incoming supports | Phi_final | 2W/Phi |
|---:|---:|---:|---:|---:|
| 16 | 520 | 55 | 1078.7414 | .96409 |
| 32 | 3342 | 816 | 6793.3711 | .98390 |
| 64 | 16153 | 4568 | 34257.8247 | .94303 |
| 128 | 87485 | 34028 | 180016.0495 | .97197 |

This near equality is a useful whole-word target, but the stronger
coefficient-one-half inequality is not universal even at small size:
a brief valid adjacent-numeric-label hill at d8,N64 found W97,
Phi186.3937, hence2W>Phi. OS3 deliberately allows a constant and startup.
There is no need to strengthen this small counter or repeat the probe.

Some individual phases have2W>their own Phi gain even on the displayed
sources. Thus the intended stock is genuinely WHOLE-word: replacing it
by independently restarted node stocks discards the possible sharing.
No incoming equal ORIGINAL-site supports were observed in those few
sources, but there is no theorem forbidding them in SR. General successful
comparison histories easily permit such events.

Replacing original sites by just their original d-runner COLOR loses
real longitudinal context. On d128,N=d² the same displayed history has
21,250 successful gates with equal incoming color supports. A zero-color-
entropy event is therefore not a failed comparator, even on this source.
Original-site supports already have the direct OS2 capacity, so there is
no justification for throwing that context away to obtain an O(logd)
bound. Proving OS3 or a comparable actual shared service theorem remains
the active constructive target.

## OS4. A weaker admission target which still saves a log power

Let L=max(1,log2d) and fix eta=L^(-1/2). The number of actual successes
whose exact Phi gain is at least eta is, without any additional
hypothesis, at most Phi_final/eta. By OS2 this part of the whole word is
O(NL^(3/2)) for R=d+1. It is therefore sufficient to pay only the
remaining low-gain successes with a strict subquadratic logarithmic
budget; a constant-gain service theorem is stronger than necessary.

For a low-gain gate write a=|A|<=b=|B| and u=|A union B|. Its gain
gamma=log2(u²/(ab)) obeys gamma>=log2(b/a), so b/a<2^eta. Also
u/b<2^(eta/2). Therefore

    |A intersect B|/a
       =1-(u-b)/a >1-(2^(eta/2)-1)2^eta.

Thus these are near-identical incoming supports, not merely supports
with one old common origin. When A!=B, u>=a+1 and u>=b, hence
u²/(ab)>=u/a>=1+1/a. Consequently gamma>=log2(1+1/a), and low gain
forces a>1/(2^eta-1)=Omega(sqrt L). If A=B, gamma=0 and this cardinality
conclusion does NOT follow; exact-equality echoes must be treated
separately. The precise set inequalities require no random-input law.

The root's newly closed ceiling-three-cell bootstrap makes a conditional
O(NL^(3/2)) or similar strict log-power SR fee directly useful for a full
MOVE improvement. It does not discharge this remaining low-gain class.
The original large-local-rank-span payment UC8 is compatible with this
split; one can require an unpaid event to be BOTH locally rank-thin and
origin-low-gain, with the two paid complements each O(NL^(3/2)) after
choosing tau=L^(-1/2). This joint restriction is the current precise
wholeword service class. No ALL-input upper on its count is asserted.

The fresh support probe now records this class using the fixed ORIGINAL
packet rank map for the node, not the keys' current physical order. On
the displayed d32/64/128 source the low-gain counts are10/62/564 and the
joint low-gain, local-rank-thin counts10/62/546. They are nonempty, so
neither actual parenthood nor exact Gray order rules out low-gain events
one by one. Their aggregate service is still the mathematical task.

An additional known example clarifies why simply excluding exact equal
supports would be insufficient. On the old full-descending-support
closed atom A_h=(odd ranks, then even ranks), every pass is genuinely
2g,3g-parented, yet the fresh original-support replay has ZERO equal-
support successes for N8/16/32/64. Its W is10/36/136/528 while Phi is
17.1699/46.5984/120.5003/299.3265. Proper-inclusion chains alone can
therefore carry the superlinear echo debt. The SR proof must use the
actual nonmonotone Gray acquisition to interrupt such chains, rather
than treating any matching history with unequal supports as paid.
