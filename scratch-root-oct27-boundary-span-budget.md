# Distinct large-span successors pay every spatial-run boundary

2026-10-27. Solo continuation of OP and BT. Unregistered; not Lean verified.
The theorem pays run counts in one actual history and identifies the exact
remaining shared-successor class. It is not a final asymptotic bound.

## BS1. The unblocked boundary is quantitatively stronger

Retain OP's real premises: the input x is D-sorted, actual complete g and h
passes are both matchings, and s=g-h=mD>0. Let E be the g-successes, indexed
by their left sites. A spatial run is a maximal sequence of source starts
i,i+s,...,i+ks, without testing their numerical interval overlaps.

Take the first event of a run, with keys A>B at(i,i+g). There is no actual
g-success starting at i-s. At p=i+h=i+g-mD, entry D-order gives

    x_p <= B-m.

During the matching g-pass, p cannot receive a larger value from its left
partner: that would be the missing source at i-s. It may stay unchanged
or receive a smaller value from the right. Thus in the actual output y,

    y_p<=B-m, y_i=B.

The following complete matching h-pass therefore has the true success
(i,p) of numerical span at least m. The absence of a finite left partner
is included: then import from the left is simply impossible.

Symmetrically the last source of the run, at(j-g,j) with high key A,
has no source beginning at(j-g)+s. The h-edge(j-h,j) actually exchanges
a key >=A+m with A, and so also has span at least m.

## BS2. Every boundary successor is globally distinct

There are precisely two boundary ports per spatial run. Two low ports
have different left endpoints, and two high ports different right endpoints.
A low and a high port could name the same h-edge only if the corresponding
source starts differed by s. Then those two sources are adjacent in ONE
spatial run, contradicting their designation as missing-neighbor boundaries.
Hence all2*rho boundary successors are distinct.

For the actual Gray record transitions each next request has only one
designated predecessor. Thus this distinctness remains valid over the ONE
complete history, even when summed across residues and bands: each paid
success is identified by its original actual pass and event id.

Let B_t denote the selected boundary-successor set for one transition.
Then

    |B_t|=2*rho_t,
    delta(e)>=m_t for every e in B_t,
    2m_t*rho_t <=sum_(e in B_t) delta(e).             BS2

This is an actual large-span bill, unlike merely bounding the number of
endpoints by N. It makes no claim that all source events have large span.

## BS3. One real energy budget, without per-band source resets

For the usual squared rank-displacement Q, an actual h-success of span
delta drops Q by2h*delta. These drops telescope over ANY real insertion
history. By BS2 and disjointness of the selected successes,

    sum_t 4h_t*m_t*rho_t
       <=sum_(all selected boundary events e) 2gap(e)*delta(e)
       <=Q(original input)-Q(final output).           BS3a

A stronger history-sensitive form keeps the actual coefficients:

    sum_t rho_t
       <=sum_t [Q(entry of h_t)-Q(output of h_t)]/(4h_t*m_t).
                                                         BS3b

Only distinct actual successor passes appear on the RHS. A finite prefix
retains its real terminal energy; a completed sorter has Q(final)=0.
Do not replace every pass drop by a fresh full input or band-entry Q.

In the Gray setting g=qH+r,h=(q/2)H+r, m=q/2. Thus if q>=2K, the two
boundary successors each have numerical span>=K. This plugs the boundary
class directly into an EXISTING paid thick-event estimate at scale K.
For example q>=2H places them among rank-span>=H events of that band.
The original paid acquisition of H-order remains necessary and included.

These energy stocks may still be large. BS3 is not itself a proof of a
sub-Pratt or O(NlogN) global move bound.

## BS4. Exact separation of the remaining shared events

For adjacent source events at i-s and i in one spatial run, write their
intervals as[B_-,A_-] and[B_+,A_+], with both endpoints increasing.

* If B_+<A_-, they form an OP blocking edge; no h-success at(i,i+h)
  serves those two ports. BT assigns m distinct triple tokens to it.
* If A_-<B_+, there is exactly one actual h-success with endpoints
  (B_+,A_-), shared by those two ports. Its numerical interval is the
  gap BETWEEN the two disjoint source numerical intervals.

These shared internal successors are all distinct and cannot be boundary
successors. Writing I_t for this set, F_t for genuinely fresh h-successes
outside the assigned ports, and c_t for OP's overlap-component count,

    |I_t|=c_t-rho_t,
    W_(h_t)=2rho_t+|I_t|+|F_t|,
    W_(g_t)=b_t+rho_t+|I_t|.                         BS4

Every h-success with span<m_t therefore belongs to I_t or F_t. This is
not a claim that all small-span successor traffic is inherited: F_t is
retained and can be substantial in a real execution.

The two non-fresh classes now have distinct actual payers: large-span
boundary events for rho, and BT's actual triple cancellation tokens for b.
The shared intermediate population I and the fresh population F still
need joint control through the real fixed word. Summing their independent
maxima would lose the original-input compatibility.

## Reproducibility and continuing obligation

Fresh `scratch_root_oct27_boundary_span_budget.py` independently replays
complete ordinary inputs, checks every claimed boundary rank span, proves
distinctness by event ids, partitions all successors, and checks actual
per-pass and whole-history energy drops. Pure constructors and the fresh
literal runner are imported; no registered verifier/audit is rerun.

1498 arbitrary small D-sorted matching transitions through N7 passed.
128 full Gray histories through N512 contain90926 real moves;1394 runs
yield2788 distinct boundary events, with total numerical span26815.
Their actual energy drop is2491076. The remaining assigned successors
number1032, while10115 successes are fresh. These counts are finite
calibration, not global upper bounds or maximizers.

All original comparisons1406266 and scans1333483 are retained. The new
theorems do not delete any actual gap acquisition. Work must next either
control the shared/fresh mixed traffic and its terminal population on
one full input, or change the legal word so that such a control is possible.
No final optimal-complexity result, all-N improved order or Lean verification
is claimed. The long-term goal remains active.

## BS5. Actual prior orders eliminate all remote births in these records

First consider a general OP transition with the additional REAL entry
order g+h. In the first matching pass an endpoint can decrease (receive
a low key), increase (receive a high key), or remain untouched. A next
h-success is already assigned to a productive source port if its left
endpoint decreased or its right endpoint increased.

For an unassigned success at(u,v=u+h), the only remaining possibilities
are therefore left increased/untouched and right decreased/untouched.
If only the left increased, its new key A came from u-g. Entry g+h-order
forces A<x_v, contradicting the next success against untouched x_v.
If only the right decreased, the symmetric entry g+h-order contradicts
the next success against untouched x_u. Thus every unassigned success is
either unchanged at both sites, or has BOTH endpoints imported inward.

In the second case its source events start at u-g and v. They have ranks

    B=x_u < c=x_(v+g) < A=x_(u-g) < C=x_v,

and the next success exchanges A>c at(u,v). The same original key pair
was already inverted at(u-g,v+g), distance2g+h, with the SAME midpoint.
This is the inward-transport case of the existing physical-inversion
inventory lemma (see the October19 synchronized midpoint note). It is
not a new independently chosen source.

If entry additionally holds2g+h, this second case is impossible. Then
ALL unassigned next successes are literally old h-inversions whose two
sites are untouched by the first pass. There is no remote-birth fee.

These two additional orders are genuinely held BEFORE every Gray
consecutive-record transition under consideration. Write

    g=qH+r, h=(q/2)H+r, q>=2, 0<r<H,

with even popcount(r), and band upper endpoint C0=BH. Because r has at
least two nonzero bits, v2(r)<=log2(H)-2. Thus

    g+h=(3q/2)H+2r,
    a=(q/2)H+2r

both have valuation v2(r)+1 and are>=H. They are already held from the
earlier higher-valuation block or the old tail. For2g+h there are two cases:

* If q=B/2 is the first record,2g+h=(5B/4)H+3r>C0, so the true old tail
  already holds it, including when it is vacuous at the finite top.
* Otherwise the earlier actual record g_prev=2qH+r has finished (or was
  vacuous), and2g+h=g_prev+a. Positive transitivity of the two already
  held orders supplies2g+h. No subtraction of a held order is used.

Hence in THIS actual full Gray history the exact successor classification
is:2rho large-span boundary events, I shared intermediate events, and F
untouched old h-inversions. The conditional remote-import branch is zero.
The earlier lower bound q>=2 is all that is needed; there is no assumption
that a fine rank span or a source rectangle is small.

The independent checker now verifies both extra entry orders on every
real transition, classifies every fresh event by actual source identities,
and confirms all10115 fresh successes in its128 histories are untouched
old inversions. It also checks the general conditional classification on
small arbitrary transitions when g+h is genuinely held.

This removes the remote-import part of the unpaid F mechanism for these
records. It does NOT pay the total population of old untouched inversions:
their inventory may be large and must be packed on the original input.
Nor does it remove cross-residue interactions outside each contiguous
record block, or pay the zero-residue acquisition and scans for free.
