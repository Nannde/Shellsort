# Paid rough-gap collapse of the actual Apéry obstruction

2026-10-27 solo continuation. Unregistered, not Lean verified. This is a
positive construction for ONE explicit ordinary input family. It is NOT
an all-input Shellsort upper or a completion of the long-term goal.

## RC1. The fixed PR9 word has an expensive prefix that must be replaced

At the next-dyadic top, its initial multiples-of-H prefix completes
every H-chain before any other residue is processed. After dividing gaps
by H its support is2,3-smooth. The existing AW7--11/MR theorem therefore
provides a common ordinary chain input with Omega(m log^2m) moves for
this prefix, for m=N/H on the equal-chain subsequence.

More explicitly, let a_j be the rank-standardized finite AW input, and
set x_(jH+r)=H a_j+r, 0<=r<H. These are exactly the ranks0,...,N-1.
Every prefix exchange is within one chain and its global numeric span
is a positive multiple of H. For H>=2 ALL prefix moves belong to M.
The prefix ends at the globally sorted array, so the entire later suffix
is inert. For the PR9 choice H=Theta(logN), logm=Theta(logN); the fixed
word has M=Omega(Nlog^2N). Thus seeking M=O(NlogN) for THAT unchanged
word is not a valid next goal. PR9's conditional transfer remains true.

This uses the existing project lower, not a new unrestricted lower.
Finite source lifting and exact prefix substitutions are implemented in
scratch_root_oct27_gray_prefix_module.py. That module pays all W/C/scans.
Its prefix replacement is an application of existing completed-barrier
independence (section271), not a claim of a new independence theorem.

## RC2. Collapse the higher bits first using rough gaps

Use the infinite integer bijection X_k and inverse input R_k from AW1--2.
The k original degree-k matching passes

    2^j3^(k-j), j=0,...,k-1

turn R_k into H_k=X_k^(-1). Positions of original numeric keys now have
the exact form

    P(m)=t2^k+C+sum_(j<k) e_j w_j,
    C=0, w_j=2^j3^(k-j).

Process j=k-1,k-2,...,0, with d=k-j. Request

    a=2^j, q_d=(3^d+(-1)^d)/2, g=a q_d.            RC2a

The integer q_d is odd. If d is even, follow this request by a itself.
At entry to this bit operation all higher weights already equal2^i.
After fixing lower numeric bits and dividing physical coordinates by a,
the actual position map is, up to one translation,

    position(2n)=2n, position(2n+1)=2n+3^d.

Its even and odd physical chains are sorted. For an odd q>0 a forward
inversion of distance q exists precisely when q<3^d-1; it then starts
at an even position. All other such gates are ordered. For q=q_d,
this inequality holds for every d>=1, and3q_d>=3^d-1, while2q_d is
even. Thus the pass is genuinely matching, with positions updated by
adding g for bit0 and subtracting g for bit1. It changes only

    C -> C+g, w_j -> w_j-2g = -(-1)^d a.

For odd d this is already+a. For even d it is-a; one matching a-pass
flips that inverted adjacent bit pair and makes it+a, with C->C-a.
The other weights remain unchanged. Lower-bit residues are distinct
modulo a because each still has its original exact2-adic valuation.
Therefore this is one simultaneous genuine operation on all classes,
not separately optimized child inputs.

At the end every weight equals2^j, so the actual infinite output is
an increasing translation. All p=2k+floor(k/2) passes are matching and
have one exchange per two sites. In particular p<=5k/2. For d>=2,
q_d can lie outside the old2,3-smooth support (already q_2=5).
This is how the construction interrupts the AW quadratic-log orbit.

## RC3. Finite boundaries are paid, not assumed matching

Restrict R_k to [0,N) and rank-standardize its distinct keys. Analyze
the same comparisons using the UNSTANDARDIZED integer values. Initially
|R_k(i)-i|<=D=3^(k+1). Any inverted transposition preserves this bound:
the smaller key moving left remains between i-D and i+D, and the larger
key moving right remains between j-D and j+D. This argument applies
to arbitrary full insertion, including nonmatching boundary chains.

In any state satisfying that bound, an inverted pair has physical
distance<2D. Moreover a sorted g-chain output at position i depends only
on its input at chain sites within distance2D: earlier sites have values
below i-D and later sites above i+D, while the output lies in[i-D,i+D].
Consequently after t complete passes, finite and infinite histories agree
at every site at distance at least2Dt from both boundaries.

At the entrance to pass t+1, every inversion with both endpoints in the
agreement region is one of the infinite matching inversions. They number
at mostN/2. Every other inversion lies within the two boundary strips
of width2Dt+2D and has physical length<2D. A conservative count gives
at most8D^2(t+1) additional chain inversions, hence real successful shifts.
Summing through p passes yields

    W_prefix <= Np/2+4D^2 p(p+1).                  RC3a

The infinite final state is increasing. Thus all remaining finite
inversions have an endpoint within distance2Dp of a boundary and length
<2D. Counting at most4D partners per boundary site gives
Inv_final<=16D^2p<=4D^2(p+1)^2. Append one actual gap1 insertion pass:

    W_complete <= Np/2+8D^2(p+1)^2.                RC3b

This is a genuine finite complete sorting statement on the specified
source, with real boundary work and scans paid. Finite prefix passes
need NOT be matching; direct tests do find failures of that property.
They are precisely why RC3a includes a boundary term.

For N_k=100(k+1)^2 9^k, the second term in RC3b is at most(9/2)N_k.
There are p+1<=5k/2+1 passes, scans<=N_k(p+1), and C<=W+scans.
Therefore this completely specified rough-gap word has

    W+C+scans = O(N_k k)=O(N_k logN_k)               RC3c

on the ONE ordinary AW source family. The same source has the existing
Omega(N_k log^2N_k) moves lower for EVERY smooth-only sorting word.
No step uses random WORD, random INPUT, or free prefix acquisition.

Scaling this word by H independently repairs the Kronecker source in
RC1 with the same paid per-key order. By completed-barrier independence
its endpoint is exactly the H-sort, so the original subsequent Gray
suffix is unchanged and inert on that source. On OTHER inputs this
rough prefix may be expensive; no uniform bound is inferred.

## Verification and next obligation

scratch_root_oct27_apery_rough_collapse.py checks exact integer periodic
states through k12, all actual held2g/3g orders, and the translated final
output. It executes actual full finite insertion through N1,166,400,
including the terminal gap1, and four additional smaller-boundary cases.
The latter explicitly show why finite matching cannot be assumed.
Results are in the corresponding audit JSON. No registered verifier runs.

The expanded finite checker additionally retains unstandardized integer
keys, verifies |x_i-i|<=D after EVERY complete pass, and independently
compares the actual finite values with the periodic output at every
claimed interior site. It checked8,527,880 such raw-site equalities;
cases whose proved interior is empty are reported as zero checks and
are not treated as evidence for interior agreement.

The constructive lesson is now concrete: rough gaps near half of the
current affine bit displacement collapse one entire digit directly when
the higher digits have actually been normalized. The all-input extension
must replace those source-specific affine digits with a paid actual-state
invariant, or arrange comparable normalization without knowing the input.
RC3c alone is not that extension and does not settle the final goal.

## RC4. The short finite source really has a quadratic boundary bill

The long-array hypothesis in RC3 cannot simply be removed from THIS
construction. Fix odd k>=3, D=3^k, any N>=10D, and the same once-ranked
restriction of R_k. Execute the unchanged RC2 word and its final gap1.
Then that final cleanup alone has at least

    W_cleanup >= (D-3)(D+1)/32.                    RC4a

In particular, at the smooth lower theorem's short size N=100*3^k,
this source-specific repair has Omega(N^2) moves along odd k. This
does not contradict the proved O(N_k log N_k) result at the DIFFERENT
long sizes N_k=100(k+1)^2 9^k. It rules out transferring that long-size
upper to the short source without changing the repair or boundary.

Proof, keeping the actual finite prefix: write q=(D-1)/2, which is odd,
and r=(q-1)/2=(D-3)/4. The first request is D. Every subsequent request
before the final rough q is even, and the last of those even requests
is2 (because the j=1 correction has even degree k-1). Complete passes
preserve each parity's key multiset, so the ACTUAL entry to q is exactly

    y = sort_each_parity(T_D(R_k restricted to [0,N))).   RC4b

This endpoint identity does not delete or discount the intervening
passes' fees. It is used only to calculate the actual final entry.

On the original raw lift, every even i satisfies R_k(i+D)=R_k(i)-1.
The complete D-pass consists precisely of the disjoint swaps (i,i+D)
for even i with i+D<N. This follows from the binary digit position map
and its true2D/3D orders, which remain true upon restriction. Originally
R_k(i) is odd at every even physical i. After the D-pass, the unmatched
odd sites below D contribute exactly q low keys to the odd-position
multiset. The unmatched even sites at or above N-D are high keys.

Choose the raw threshold T=4D+1 (odd). The retained displacement bound
|R_k(i)-i|<=3D implies all q unmatched left keys are <=T and all
unmatched right keys are >T, since N>=10D. Every matched pair contributes
R_k(i)-1 at the even position and R_k(i) at the odd position. These two
values lie on the SAME side of T: R_k(i) is odd whereas T+1 is even.
Consequently, exactly on the ordinary ranked input at this raw cut,

    # {even-position keys <=T} - # {odd-position keys <=T} = -q.  RC4c

Read y's keys in increasing order and track this count difference.
It starts at0, changes by one at each key, and reaches -q, so it has
an earlier threshold with difference -r. At that threshold, suppose
there are u small even-position keys and u+r small odd-position keys.
Because y is2-sorted, the binary threshold mask has zeros on precisely
those initial segments of its two parity chains. All its inversions
have physical distance at most2r-1=q-2<q. The mask is therefore already
q-sorted. A complete q-pass cannot exchange keys across that threshold:
sorting runner values preserves their threshold mask when it is sorted.
Thus the actual output after q still has the SAME cut difference -r.

The output remains2-sorted by order preservation. Its r excess small
odd-position keys at indices 2(u+s)+1, 0<=s<r, each have at least s+1
larger even-position predecessors. These are distinct ordinary inversions,
numbering r(r+1)/2=(D-3)(D+1)/32. The real final1-pass must execute all
of them. This proves RC4a without an infinite-boundary approximation.
All previous successful shifts, actual key comparisons and scans add
nonnegative costs to this lower.

This is an obstruction to ONE specified source-repair word. It is not
a lower for arbitrary rough schedules, nor a claim that the RC3 upper's
additional k^2 factor in its boundary allowance is necessary.

## RC5. Independent ordinary boundary audit

`python verify_root_apery_collapse_boundary.py` constructs and counts the
raw finite source independently, with no old checker imported. It executes
the complete original word by literal insertion, checks the exact first-D
swap map, the endpoint identity RC4b, the -q threshold imbalance, actual
2-order and the post-q retained -r cut, and the cleanup lower RC4a.
An additional diagnostic checks the old two-sorted fold at EVERY rank cut;
the proof above only needs the single mask preserved by the q-pass.

All13 cases pass, including unequal/odd lengths N=10D+1 and N=10D+7.
The four short-size cases N=100D have the following literal cleanup fees:

| k | N | actual cleanup moves | RC4 lower |
|---:|---:|---:|---:|
|1|300|0|0|
|3|2700|75|21|
|5|24300|6457|1830|
|7|218700|522080|149331|

The k1 case is the degenerate calibration r=0. The asymptotic obstruction
comes from the analytic argument for every odd k>=3, not extrapolation
from these four counts. Full per-pass W/C/B/R are saved in the verifier's
JSON. The unrestricted deterministic minimax objective remains open.

## RC6. Arbitrary fixed suffixes still have to pay the boundary rank path

Keep the entire actual RC prefix through its last rough q-pass, but replace
the terminal1 by ANY fixed sorting suffix V, allowing arbitrary order,
repetitions and pass count. The resulting entry y is the SAME ordinary
2-sorted array proved in RC4. Its rank path reaches -r, where
r=(3^k-3)/4. This is a concrete source-specific application of the OLD
two-sorted fold action, signed-ball code, and first-fold area lower; these
general mechanisms are not new here.

Normalize V's successful moves on Fix(2) to its strictly decreasing odd
record gaps, ending1. Original comparisons and scans are retained. For
each negative edge -e,1<=e<=r, the original rank path must cross it down
and back up, since it starts0, reaches-r, and ends0 or1. The OLD paired-edge
formula therefore gives, on this one actual entry,

    W_V(y) >= sum_(e=1)^r A_V(e).                       RC6a

No maximizing rank path is installed at this checkpoint. These crossings
are already present in the original finite RC trajectory. Gaps>=2r+1
are inert on all these test edges throughout, since folds never increase
edge magnitude. Let p be the number of remaining normalized gaps below
2r+1; p>=1. All p requests really occur in V and each costs at least N-2r
scans on the original full-length array, including its increasing regions.

The signed quotient vectors of the r+1 starts0,...,r are distinct vectors
in Z^p, with l1 norms A_V(e). The OLD exact ball size is

    D_p(K)=sum_(j=0)^min(p,K) 2^j binom(p,j)binom(K,j).

Thus the explicit finite same-input correction lower is

    W_V(y) >= sum_(K>=0) [r+1-D_p(K)]_+.                RC6b

For every FIXED p this is Omega_p(r^(1+1/p)): the simple bound
D_p(K)<=(2K+1)^p leaves at least r/2 starts above cost c_p r^(1/p).
Consequently a bounded number of corrective odd record gaps cannot give
O(N log N) moves on the short source N=100*3^k, even if those gaps are
chosen afresh as functions of N. This conclusion only concerns a suffix
after the retained RC prefix; changing its earlier finite orbit remains
outside the statement.

Even without any bound on p, the OLD all-word first-fold area theorem
(section481) transfers through RC6a and yields

    W_V(y) >= Lambda(r)=Omega(r log r/loglog r).         RC6c

There is also a source-specific comparisons lower, with no worst-input
substitution. The weights 2^(-||d||_1)/3^p form a probability law on Z^p.
Apply its entropy bound to the uniform law on the r+1 DISTINCT code
vectors (only a counting device, not a random original input). It gives

    (r+1) ln(r+1) <= ln2 sum_(e=1)^r A_V(e)
                       +(r+1)p ln3.

On this same y, C_V>=W_V and C_V>=B_V>=p(N-2r). Hence

    C_V(y) >= (r+1) ln(r+1)
               / [ln2 + ((r+1)/(N-2r)) ln3].           RC6d

For N>=10*3^k this is Omega(3^k k); at N=100*3^k it is Omega(N log N).
All earlier prefix fees add to these actual suffix costs. We have not
proved an O(NlogN) WHOLE-word repair: replacing a final cleanup does not
remove the expensive earlier small-gap corrections noted by RC4's audit.
Nor does RC6c close the loglog gap of unrestricted two-sorted move merging.

A growing-p necessary scan bill follows from the same codes. If the actual
suffix moves are at most U, at least (r+1)/2 codewords have cost at most
2U/(r+1). A p-dimensional l1 ball is contained in the coordinate box, so

    (r+1)/2 <= [1+4U/(r+1)]^p,
    B_V >= (N-2r) ln((r+1)/2) / ln(1+4U/(r+1)).       RC6e

At N=100*3^k and U=O(Nlog N), this requires
p=Omega(log N/loglog N) and B_V=Omega(Nlog N/loglog N).
This is a lower on the actual suffix scan bill, not a statement that
this many passes suffice, or that increasing p pays the retained prefix.

For each FIXED positive pass budget p, the exponent in RC6b is sharp for
this actual suffix problem. Let t be the least positive odd integer with
t^p>=r and choose the input-independent suffix

    V_p=(t^(p-1),t^(p-2),...,t,1).

After the retained q-pass, the two-sorted vertex fold lies in[-r,r+1],
so every original rank edge with nonzero occupation has absolute index
at most r. The first V_p quotient has magnitude at most t; thereafter
each remainder is at most half the preceding gap, so each next quotient
also has magnitude at most t. Thus A_Vp(e)<=pt for every occupied edge;
the looser p(t+1) bound also covers all degenerate t=1 cases. There are
at most floor(N/2) paired edge traversals with nonzero action, giving

    W_Vp(y)<=floor(N/2) p(t+1)=O_p(N r^(1/p)),
    B_Vp<=pN, C_Vp<=W_Vp+B_Vp.                       RC6f

For N=100*3^k, r=Theta(N), RC6b and RC6f therefore match:
the minimum actual suffix moves with at most p effective odd requests is
Theta_p(N^(1+1/p)). Comparisons and TOTAL have that same source-specific
order for fixed p, while the scans of this upper construction are O_p(N).
This matches a constrained correction problem on ONE specified entry;
it does not optimize all-input Shellsort or remove the retained prefix.

The same independent boundary verifier now executes72 alternative complete
suffix histories on the saved actual entries, including two-pass tails,
descending ternary tails, the four fixed-budget radix constructions, and
nonmonotone/even/repeated requests. It checks
the literal paired-edge fee, exact signed-code injection and ball-area
lower, original full-array scans, C>=max(B,W), and the integer entropy
inequality 2^(sum A)*3^(p(r+1))>=(r+1)^(r+1). All checks pass. The infinite
claims use the analytic code and existing fold theorem, not these samples.
