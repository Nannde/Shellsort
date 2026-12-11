# Changing-endpoint, exact-positive-parent acquisition with a uniform output

Date: 2026-10-27. A concrete fixed-word positive construction extending
IGA and OP. It changes actual endpoints, uses the entire true positive
closure to select odd parents, and retains a proved all-size conductor.
Its desired smaller whole-prefix fee is not proved. It is not root's
SELECTIVE policy, which retains OP's original macro endpoints.

## EP1. Parameters and true entry

Take H=2^h, 3<=t<=h, B=2^t,p=B-3,ell=B+3,
J=min{j:p^j>=H}. Choose an integer cap power 1<=r<=t and define

    A_v=2^v 2^ceil(r(h-v)/t), 0<=v<h.

The original actual entry is Fix(H,H+1), at ANY ordinary finite length
n. Its acquisition belongs to the outer full sorter and is not erased.
The initial lifts 2^v(H+1) are true positive multiples of H+1; no near-H
coefficient table is supplied for free. Initialize the exact semigroup
S=<H,H+1> and its Apéry vector w modulo H.

## EP2. Actual deterministic request rule

For j=1,...,J use coefficient c_j=(3-B)^(-j) modulo H. Process v from
h-1 down to 0 and request residue s=c_j2^v mod H. For each odd
L in {3,5,...,ell} compute

    b_L=max(1,ceil(w_(2s modH)/2),ceil(w_(Ls modH)/L)),
    g_L=s+H max(0,ceil((b_L-s)/H)).

Retain candidates with floor(g_L/H)<=A_v. Choose the candidate with
smallest a_L=ceil(log_3 L), breaking ties by smaller g_L and then L.
Other input-independent arithmetic selection rules, such as smallest
g_L first, are also valid. Every gap and decision depends only on h,t,r
and the accumulated true semigroup, not on numeric input values.

For selected g,L execute the literal ternary kernel

    3^(a_L-1)g,...,3g,g.

Omit a helper only if it is already in the CURRENT positive semigroup;
otherwise execute its actual complete-insertion pass and update S.
All helpers and scans are charged. Selection changes actual endpoints
from those in OP; no identity with the old OP macro word is assumed.

## EP3. Every step has actual paid parents

By exact Apéry membership, 2g and Lg are genuinely retained before the
kernel. Since L and 3^a are odd and 3^a>=L,

    3^a g = Lg + [(3^a-L)/2](2g)

is truly retained. Each surviving ternary helper has its true double
from 2g and its true triple from the preceding helper or that identity.
Thus every executed pass is matching, and its TOTAL is at most 3n.
Skipping a positive-held helper is pointwise inert on the ACTUAL state.
The full module consists of multiples of g and ends at g, so its endpoint
is exactly the ordinary F_g on that state, even with uneven runners.

If K helpers really execute, the COMPLETE conditional prefix price is

    W<=nK/2, scans<=nK, C<=W+scans, TOTAL<=3nK,
    K<=sum_(j,v) ceil(log_3 L_(j,v))
      <=hJ ceil(log_3 ell).                         (EP1)

No comparison/scan saving is inferred from the direct endpoint's move
domination over its kernel. The actual executed word is the kernel word.

## EP4. The cap is feasible at EVERY actual checkpoint

The crucial nonempty-candidate proof uses OP's positive identity, not a
finite fit of the exact Apéry selector. The current higher endpoint
G_(j,v+1), old endpoint G_(j-1,v), and current far endpoint G_(j,v+t)
have REALLY been obtained and have their respective quotient bounds A.
Use zero for out-of-range higher terms. Then

    2s=s_next+k2 H, k2>=0,
    ell s=s_old+2s_far+kell H, kell>=-1.

The cap satisfies A_v>=2^v, A_(v+1)<=2A_v, and

    2A_(v+t)=2^(t-r+1)A_v<=B A_v

when the far index is present. Hence the original positive witness lift

    q=max(1,ceil((q_next-k2)/2),
              ceil((q_old+2q_far-kell)/ell))

is at most A_v. It has both true 2parent and ellparent. The exact minimum
g_ell from EP2 is no larger than this witness, so an ell candidate always
exists. Every selected endpoint respects the cap. This induction begins
from the genuine initial lifts, which also respect it.

## EP5. Uniform output, including larger cap powers

The output truly retains H and every odd endpoint g_(j,0) in residue
c_j. Including initial g_(0,0)=H+1, every one is at most

    G_root=H[2^ceil(rh/t)+1].

GC's positive negative-base digit cover gives

    C_out <= G_root(p-1)(J+1)-H+1.                  (EP2)

All gaps at least C_out are actual positive consequences of the paid
word. Every ordinary output has displacement at most C_out-1. For a
growing t of order log h, r/t may be ANY fixed constant delta in
(0,sqrt(2)-1), rounding to a suitable integer with a strict margin.
Then C_out=H^(1+delta+o(1)). This remains a uniform PST-strength output,
not an empirical exponent. Taking r near delta t is much more permissive
than OP's r=1 cap and can admit smaller odd-parent multipliers.

The price EP1 is still only proved O(nh^2). To obtain the requested
PST improvement one must prove a bound such as

    sum ceil(log_3 L_(j,v))=O(h^2/(log h)^epsilon)

or the corresponding smaller actual K after legitimate helper skips.
No such all-size inequality is asserted. In particular small-h cases
where L=3 wins most requests do not establish that it continues so for
all h; EP4 guarantees feasibility, not a cheap choice frequency.

## EP6. Finite diagnostics and continuing constructive task

The standalone exact-AP driver checks every actual helper's true 2/3
parents and cap. With r=1, smallest-depth selection gives h=16,t=4
100 actual passes and conductor4923832; h=16,t=5 gives86 and6811685.
Smallest-gap selection instead gives169/88166 and152/117832, showing
a real fee/output tradeoff on those finite parameters. For t=6,r=2,
h=12/14/16 smallest-depth support is36/47/58. These are finite arithmetic
observations, not a proof of the missing fee sum.

The companion independent literal check executes the original entry
acquisition, all selected modules, and verifies each exact module
endpoint against direct F_g on the same pre-module input. That audit
checks a physical word, not merely the Apéry calculations. The entry
acquisition price is recorded separately from the conditional prefix.

The completed fresh literal audit contains90 actual histories,4,698
true parent checks,1,062 exact module endpoints and1,287 executed
matching passes. It records40,369moves,1,085,979key comparisons and
1,046,724scans for the conditional prefix; the original H,H+1 entry
acquisition separately costs TOTAL1,926,125. Every output obeys its
actual exact conductor (with conductor0 interpreted as already sorted).
No frozen or old verifier is imported.

The next active options are a joint row budget for choosing the L's,
allowing aggregate root lift expenditure rather than uniform node caps,
and a non-greedy selection that uses early strong parents to lower many
later requests. The construction here makes those options concrete and
fully priced; it is not an optimal finished schedule.

## EP7. A paid row-lookahead implementation, without a new rate claim

The companion odd-parent-row-lookahead probe explores a small concrete
non-greedy family. At each coefficient row it builds actual full-row
candidate words with several stronger-parent depth allowances. It then
builds the next two or three actual rows on each candidate's own true
updated semigroup, and chooses the current row with the smallest total
executed helper count over that fixed horizon. No numeric input enters
the arithmetic, no helper is unpaid, and every candidate retains the
EP4 cap and EP5 output proof. These policies can therefore be used as
actual fixed schedules, not just as state scores.

At the sampled h10..14/t3,4,6 parameters this small lookahead family
always selected the original smallest-depth row. It did not reveal an
early-strong-bridge pattern or a new fee saving. This is not a proof of
greedy optimality; no larger horizon or uniform fee theorem is claimed.
The probe is retained to make that attempted positive family reviewable,
and the active construction task moves to broader shared-parent or
aggregate-root-output mechanisms rather than fitting these values.

## EP8. Ternary-power parent dominance at fixed actual kernel depth

The all-odd search has an exact stronger reduction. Fix a depth a>=1.
If a candidate g has genuine parents 2g and Lg for any odd L<=3^a,
then 3^a g is genuinely held by the positive identity in EP3. Conversely
3^a itself is an odd parent at the same kernel depth. Thus among ALL
odd-parent certificates whose ternary compilation costs at most a
passes, the smallest possible lift in a requested residue is exactly
the one obtained from

    b_a=max(1,ceil(w_(2s modH)/2),
                ceil(w_(3^a s modH)/3^a)),
    g_a=s+H max(0,ceil((b_a-s)/H)).

It suffices to search a=1,...,ceil(log_3 ell), rather than every odd L.
The final 3^a may exceed ell; that is legal because its exact positive
membership is checked and the entire a-pass kernel is still paid.
The original ell-parent fallback implies a feasible candidate in this
family, so the complete uniform cap/conductor proof is unchanged.

This is more than a search-speed observation: truncating all odd
parents at ell had discarded potentially smaller endpoints at the SAME
actual kernel-depth price. The ternary-power family dominates every
certificate in that truncated family, while preserving its paid word
model. It does not assert that choosing the smallest endpoint is
globally optimal after future semigroup changes, or that any depth
sum is small for all h.

The updated standalone driver exposes parent_family='powers3'. Its
finite h16,t5,r1 case gives85 actual passes and conductor6156323,
compared with86/6811685 for the truncated all-odd choice. Other sampled
parameters often coincide. These diagnostic improvements are not an
asymptotic fee proof; the useful all-size result is the exact fixed-price
dominance and the reduced fully legal choice family.

The actual-array audit has been rerun with the ternary-power policy as
an additional genuine word. Its final totals are135actual histories,
6,822true parent checks,1,593exact module endpoints,1,818executed
matching passes,53,823moves,1,511,826key comparisons and1,459,644scans.
The separately executed original entry acquisition costs TOTAL2,898,063.
These replace the earlier EP6 two-policy counts for the expanded audit;
the earlier count remains an accurately described subset.
