# The fine-rank part of the complete sparse-anchor cooling word is paid

2026-10-28. Root integration of MP's actual multicolor packet theorem
with ALL production stages, including changes in the radix exponent.
This proves a global subleading fine-event bill and pays all anchor
passes and scans. The actual coarse-event bill below remains unbounded
at the required scale. SC7's false per-stage estimate is not reused.

Dependencies: the concrete fixed word SC, actual output MDR, and MP1--9
in `scratch-agent-oct27-algebra-global-multicolor-packet-entropy.md`.
Root checked the multicolor support argument and the physical-parent
identities. This note supplies the radix-transition parent and sums the
actual cost terms over the complete original-input history.

## GF1. Production parameters and the output genuinely supplied earlier

Write h_0=ceil(log_2(max(2,N))). At exponent h use

    H=2^h, t=floor((log_2 h)/4), B=2^t, m=ceil(h/t),
    block=(H,H+2^((m-1)t),...,H+1).

Above one fixed sufficiently large threshold, the next exponent is
h_next=h-r(h), with

    r(h)=floor(log_2(sqrt(m)/(8B))).

The top block is vacuous and all further blocks are physically executed,
omitting only gaps>=N. Finish the fixed small-exponent range and gap1
with the actual constant-size tail as in SC. All statements below concern
this one deterministic word and each original ordinary input separately.

For a current stage let the preceding exponent/radix be k,T,A=2^T,
its digit count M=ceil(k/T), and let R=2^(k-h). The actual previous
orders include RH and RH+2^(lT) for every lT<k. Its MDR certificate is

    sigma_prev <= RH*A*sqrt((M+2)/12).

Since R<=sqrt(M)/(8A), the actual current H-pass costs

    W_H<=2N sigma_prev/H=O(NM)=O(Nm).              (GF1)

Its cost is separate from the subsequent row's packet ledger. Scans
and comparisons of the H-pass are included by C<=W+scans. The argument
uses the actual preceding acquired orders, including vacuous ones, and
requires no uniform input law or independently selected current state.

For all sufficiently large k, r(k)<=log_2 k and h>=k/2. Thus

    T-1<=t<=T,  B<=A<=2B,  M=Theta(m),
    t=Theta(log h), m=Theta(h/log h).             (GF2)

The finite exceptional range has a fixed total word and may be absorbed
in constants. Exact formulas below remain valid whenever t,T>=1.

## GF2. A true old parent survives a radix transition

For a current digit d=2^(jt)<H, write

    jt=lT+u,    0<=u<T.

The already acquired old generator RH+2^(lT), multiplied positively by
2^u, supplies

    O_d=R_d H+d,    R_d=2^u R <=A R.             (GF3)

This is a real held order even when the new digit d was absent from the
old table. No table is obtained for free at a radix transition.

After the current H-pass, process its anchors in decreasing j. For
g=H+d, the current higher gap F_d=H+Bd has already completed when Bd<H;
when Bd>=H it is a positive H multiple. For z=Bq+s, 0<=s<B,

    z g=s O_d+q F_d+[(B-1)q-(R_d-1)s]H.          (GF4)

All coefficients are nonnegative when (B-1)q>=(R_d-1)s. Hence all
possible missing runner distances lie among MP's exact finite list,
giving the genuine degree cap

    U_d<=B R_d-1-gcd(R_d-1,B-1) < B A R.

In particular one common row cap can be taken as U=B A R. By the actual
cooling choice,

    U<= B sqrt(M)/8=O(h^(3/4)/sqrt(log h)).        (GF5)

For unchanged radix t=T, u=0 at every digit and the stronger U=BR is
available. GF5 deliberately permits EVERY radix transition without
dropping an old-parent obligation.

Also Bg=F_d+(B-1)H is genuinely held. All earlier nonanchor row passes
are divisible by Bd, and g/d=H/d+1 is odd, hence a unit modulo B.
These are precisely MP's multicolor hypotheses; the initial H-pass was
already paid before starting its supports, handling a partial top digit.

## GF3. Actual fine and coarse events of each row

Choose packet width p_h=ceil(h^2). Partition the ORIGINAL numeric ranks
into width-p_h intervals with an analytical offset uniformly selected
from0,...,p_h-1. For any fixed offset MP pays every actual internal
swap in that row by

    W_fine<= (U/2) N log_2 p_h.

For a true successful swap of original numeric span delta, its chance
of lying across a packet boundary is min(1,delta/p_h). Therefore the
same row's actual moves satisfy

    W_row <= (U/2)N log_2 p_h
                  + sum_(actual row swaps e) min(1,delta_e/p_h)
           <= (U/2)N log_2 p_h + DeltaQ_row/(2H p_h).   (GF6)

Here Q=sum_i(position_i-rank_i)^2 and DeltaQ_row is that row's actual
decrease, on the same input AFTER its H-pass. The exact offset-average
coarse sum is available before the looser energy upper. Offset choice
is analytical, not a randomized gap or a new input distribution.

For each original input one may choose an offset with its total fine
plus coarse bound no larger than the average; that choice does not
alter the fixed word. The fine inequality holds for every offset, so
the displayed common-input bound needs no separately optimal packets.

## GF4. Global summation, with its unresolved term explicit

On an exponent band h in[X/2,X], the step r(h)=Theta(log X) allows
O(X/log X) stages. GF5 and log p_h=O(log X) make each row's fine fee
O(N X^(3/4) sqrt(log X)). Summing this band and then the geometric
exponent bands proves

    sum_rows W_fine
       =O(N h_0^(7/4)/sqrt(log(h_0+2))).           (GF7)

The actually executed H-passes and scans satisfy

    sum_stages W_H=O(N h_0^2/(log(h_0+2))^2),
    scans=O(N h_0^2/(log(h_0+2))^2).              (GF8)

Indeed GF1 gives O(Nm) per anchor and the existing SC counting of
sum m proves both statements. The fixed tail contributes O(N).
GF7 is of smaller order than GF8. Including actual comparisons yields
the valid WHOLE-WORD inequality

    TOTAL(w_N,x)
       <= O(N[1+h_0^2/(log(h_0+2))^2])
          + sum_rows DeltaQ_row/(H p_h).          (GF9)

Alternatively retain twice the exact common coarse sum from GF6 in
place of the last energy expression. All successful moves, failed
comparisons, scans, initial anchors, radix changes and final sorting
have places in this account. No per-stage O(Nm) claim is used for the
anchor row itself; the costly DR tensor is consistent with its coarse
term and its subsequent actual release.

The last sum is NOT shown to have the leading scale. In particular,
one may not telescope it as a constant-weight Q-drop: H and p_h vary,
and replacing each entry by a fresh MDR extremum also overpays. GF9
is a global decomposition with a paid subleading fine bill, not the
main requested upper. A genuine whole-history bound for the remaining
coarse events, or an alternative exact accounting that pays their
release across scales, remains necessary.

Fresh exact verification
`verify_root_oct28_sparse_row_transition_parents.py/.json` checks282
stage/radix configurations, including141 changed-radix cases;1086
positive old-parent lifts and exact missing-distance counts;25452
nonnegative multiplier representations;282 partial top digits; and
four production-parameter steps with encoded exponents as large as
2^128. No array of size2^h is allocated for those symbolic steps.
Actual multicolor component and ordinary insertion costs are independently
covered by MP's fresh literal audit. These checks calibrate the exact
parent arithmetic, not an unproved coarse-fee estimate.
