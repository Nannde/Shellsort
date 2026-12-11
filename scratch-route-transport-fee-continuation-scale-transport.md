# Conditional spatial-entropy atoms have a wholeword lifetime transport

2026-10-17. Unregistered positive continuation. This is a genuine
same-ordinary-history bank and temporal-pricing theorem. It does not assert
the still missing ordinary successful-move domination.

Fix q=2^J and an actual input retaining q and q+1. Keep the definitions
H_L and B of the integrated-bank note. At each actual checkpoint set

    E_j=(1/q) sum_(u mod N) H_(2^j)(z(u)),  0<=j<=J,
    C_j=E_j-E_(j+1),                       0<=j<J.

Every retained matching actual pass decreases every E_j by simultaneous
sliding-profile diffusion. E_J=0 exactly. The ordinary threshold sums
are all from the same current array; there is no independent maximizing
rank cut or scale.

## Positive atoms of uniformly bounded capacity

For every cyclic chip vector of total M=q+1,

    0<=H_L-H_(2L)<=M log2,                  2L<=q.          (SC1)

To prove this, put W_r=W^L_r and T_r=W^L_(r-L). Then W^(2L)_r=W_r+T_r.
The raw convex entropy obeys

    0<=phi(W+T)-phi(W)-phi(T)<=(W+T)log2.

Sum over r; both W and T have total LM. Divide by2L. After subtracting
the centering Mlog(2LM/q) versus Mlog(LM/q), the displayed inequality
becomes SC1 (with its orientation as written). It follows that

    0<=C_j<=K:=NM log2/q,       sum_j C_j=E_0<=KJ.         (SC2)

Each atom has O(N) capacity. In particular a large coarse-scale credit
cannot be purchased without occupying one of only J such actual atoms.

## One lifetime transport for arbitrary fixed words

For every actual pass the atom vectors C and C' satisfy

    sum_(j>=a) C'_j=E'_a<=E_a=sum_(j>=a) C_j.              (SC3)

Hence there exists a nonnegative coupling sending old mass at level j
only to some i<=j, or to a cemetery. Its target marginals are exactly C',
and total death is E_0-E'_0. A descending fill proves existence: fill
coarsest target levels first from old levels no finer than the target;
SC3 guarantees sufficient supply. Unused mass dies.

Glue these finite couplings through the ONE actual word. Each divisible
initial mass unit has one nonincreasing level path and at most one death.
Although the conditional atom C_j may grow during a pass, the common
transport never creates mass or moves it toward a coarser level. This
is the appropriate replacement for falsely declaring the conditional
entropies themselves monotone.

## Signed arbitrary-time repricing with no repeated scale purchases

Let p_t(j)>=0 be any prices assigned to every actual pass and level. Set

    D_t=sum_j p_t(j)[C_j(X_t)-C_j(X_(t+1))],
    b_0=sup_t p_t(0),
    b_a=sup_t[p_t(a)-p_t(a-1)]_+,            a>=1,
    G_j=sum_(a<=j)b_a.

Then on the same complete actual input history,

    sum_t D_t<=sum_j G_j C_j(X_0)<=K sum_j G_j.             (SC4)

For a surviving mass step j->i<=j its signed price is p_t(j)-p_t(i),
bounded by sum_(a=i+1..j)b_a. On death at j the charge is p_t(j), bounded
by sum_(a<=j)b_a. Each spatial boundary is crossed at most once over the
whole lifetime. This proves SC4, regardless of pass count, gap order,
repetitions, or how often a price schedule revisits a scale. All negative
time-switch refunds remain present in D_t.

In particular selecting scale a_t uses p_t(j)=1_(j>=a_t), and
D_t=E_(a_t)(X_t)-E_(a_t)(X_(t+1)). If A is the set of distinct selected
scale indices, then

    sum_t Delta_t E_(a_t)
       <=sum_j #{a in A:a<=j} C_j(X_0).                    (SC5)

The bound depends on used scale boundaries, never on the number of times
they are revisited. For k selected scales this is at most k E_0, but the
right side retains actual initial conditional entropies and is often
smaller. Arbitrarily many passes using ONE scale cost at most its one
actual initial tail E_a.

A sharper exact support for a specified time order follows by a Bellman
recurrence. Given signed coefficients lambda_(t,j) at checkpoints, use
V_T(j)=lambda_(T,j), and

    V_t(j)=lambda_(t,j)+max(0,max_(0<=i<=j)V_(t+1)(i)).      (SC6)

Then sum_(t,j)lambda_(t,j)C_j(X_t)<=sum_j V_0(j)C_j(X_0).
The zero alternative is a death. This is exact for the enlarged abstract
monotone-transport class, not a claim of ordinary Shellsort sharpness.
It can be computed in O(TJ) arithmetic operations using prefix maxima.

## Positive use and the remaining bridge

The neutral-dilation examples show why a uniform average over all window
lengths loses scale. SC1--6 instead give a scale-covariant occupation
family with an O(N) capacity at each dyadic resolution and one actual
wholeword lifetime coupling. A future ordinary fee inequality can choose
which E_a pays at a pass and keep signed repricing costs exactly; the
initial fund is not repurchased at every temporal change.

For example, if a genuine whole-prefix fee domination can be written as

    sum_t (W_t/N)^2 <= O(logq) +(1/N)sum_t D_t

with sum_jG_j=O(logq), SC4 supplies the desired O(logq) square-fee budget.
Cauchy over O(log²q) actual smooth-prefix passes then gives the sought
O(Nlog^(3/2)q) paid prefix. No such domination is yet proved. The all-size
new content is the nonnegative conditional-atom representation, its
coupled lifetime transport, and no-repurchase temporal pricing. Work must
continue on the actual gross rank-edge fee that fits those prices.

New independent literal-periodic implementation checks in scale-check.py:
50 actual smooth-prefix histories at q4..64, 1020 complete matching passes,
and50 signed temporal price histories verify SC2--4. All passed. These
checks validate indexing and normalization, not the missing fee bridge.
