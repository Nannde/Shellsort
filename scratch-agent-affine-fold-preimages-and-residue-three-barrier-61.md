# Exact affine fold preimages and a retained-cap barrier

Independent anchor_61 continuation, 2026-10-11. This studies one fixed-input backward construction through the exact affine folds. It gives a complete preimage parameterization, an injective fine-mesh domain, and an actual finite-input semigroup obstruction. It does not prove an upper over all permutations or resolve the final optimum.

## 1. Every affine preimage is a phase permutation plus zero-sum lifts

Let `gcd(q,d)=1`, `s=q mod d`, and `a_j=js mod d`. Let `w` be an integer affine output with zero mean that is already `q` sorted. Put

\[
Y_j=w_{a_j}+qj,\qquad P=dq.
\]

The `Y_j mod P` are distinct. Every zero-mean integer affine preimage of this exact canonical fold, and only such a preimage, has the form

\[
v_{a_j}=Y_{\sigma(j)}-qj+Pk_j,
\qquad \sigma\in S_d,\quad k_j\in\mathbb Z,\quad\sum_jk_j=0.
\tag{IP1}
\]

Indeed the fold preserves the torus phase multiset and conserved mean, and these two data uniquely determine the canonical sorted output. Conversely, (IP1) preserves both. It also preserves the numerical affine bijection automatically: modulo `d`,

\[
a_j+v_{a_j}=a_{\sigma(j)}+w_{a_{\sigma(j)}}.
\]

Thus the numerical residue classes remain a permutation.

For a retained sorted gap `h`, let `j'=j+h s^{-1} mod d`. Strict sortedness is exactly

\[
k_j-k_{j'}\le
\left\lfloor\frac{h-1-Y_{\sigma(j)}+Y_{\sigma(j')}+q(j-j')}{P}\right\rfloor.
\tag{IP2}
\]

For fixed phase permutation these are integer difference constraints, together with the essential global condition `sum k=0` and any error-cap box. Absence of a negative cycle alone does **not** dispose of the zero-sum integrality condition; that extra condition must be retained in a feasibility algorithm. This is an explicit exact preimage representation, not a claim that the permutation optimization has been solved.

If an old gap `p=q mod d` is sorted, summing its directed residue-cycle inequalities and using zero mean gives

\[
|v_a|\le\frac{(d-1)(p-1)}2.
\tag{IP3}
\]

For a fine mesh `p=q+d` and `q>(d-1)^2`, this box has width below `P`; every phase permutation then has at most one permitted integer lift at each position. This makes small exact enumeration complete without a guessed raw-error cutoff.

## 2. A terminal phase gap can make the backward step unique

Suppose `p>q`, `p=q mod d`, and `v` is `p` sorted with exact `q` fold `w`. Let `G_min` be the least circular sorted terminal phase gap, in raw units:

\[
G_j=q+w_{a_{j+1}}-w_{a_j},\qquad
G_{d-1}=q+w_{a_0}-w_{a_{d-1}}.
\]

Then

\[
\boxed{G_{\min}\ge p-q\quad\Longrightarrow\quad v=w.}
\tag{IP4}
\]

Any old adjacent `q` inversion has positive key span
`z=v_a-v_(a+s)-q<=p-q-1`. The old torus phase multiset is the terminal one. A positive span below `P` between distinct phase vertices must include at least one terminal circular gap, so it is at least `G_min`. Condition (IP4) makes this impossible. Hence the old vector was already `q` sorted and the pass was inert. The condition itself implies `p-q<=q<P`, so the below-`P` comparison needs no additional assumption.

This is a structural backward obstruction. Starting with a smooth terminal triangle whose slope has a macroscopic margin below the smallest fine positive gap cannot create any earlier fine-mesh cost by choosing nontrivial canonical preimages.

## 3. High energy compatible with both residue-one and residue-three caps

Let `p=q+d`, `h=q+2`, `q=1 mod d`, so `h=3 mod d`. Take a multiple of `d`

\[
A=d\left\lfloor\frac{h-1}{3d}\right\rfloor,
\qquad w_a=A\left(\min(a,d-1-a)-(d-2)/4\right).
\]

This is an integer affine bijection of zero mean: all displacement coordinates have the same residue modulo `d`. It is `p` sorted and `h` sorted, since adjacent negative drop is at most `A<p` and every three-step drop is at most `3A<h`. Its energy is exactly

\[
E(w)=A^2\frac{d(d^2-4)}{48}
=\Theta(q^2d^3).
\tag{IP5}
\]

Nevertheless `G_min=q-A` is much larger than `p-q=d`, and (IP4) makes `w` its only `p`-sorted `q` preimage. Each finer positive pass with numerical gap above `A` is inert. High energy therefore does not imply a fine-band reserve.

The complete small audit takes `q=100d+1` and `d=4,8`. It enumerates all 24 and 40,320 phase permutations, uses the exact box (IP3) to determine all possible lifts, and imposes the zero-sum lift condition. In both cases the only `p`-sorted preimage is `w` itself, also satisfying the residue-three cap. Its actual periodic inversion cost is zero. This is complete finite enumeration supporting (IP4), not extrapolation to a long word.

## 4. The saturated-core target is infeasible after a residue-three mixer

For any vector already `h` sorted with `h=k mod d`, take `k` consecutive falling edges on the physical residue-one cycle, at positive normalization `p`. Their block slack is

\[
C_{block}=kp-(v_a-v_{a+k}).
\]

Retained `h` sortedness gives

\[
C_{block}\ge kp-h+1.
\tag{IP6}
\]

For `k=3`, `p approximately M`, and `h approximately M`, the right side is approximately `2M`, contradicting a small core slack `O(Md/r)` when `r/d` grows. No inverse selection can restore the old saturated-core gate while respecting that retained cap. Even the previous band's `h approximately 2M` prevents a saturated three-edge block at the next scale unless it has slack of order `M`. This obstruction concerns every input satisfying the caps, rather than only the displayed source.

## 5. A finite semigroup certificate bounds all fine positive passes

Let a finite numerical input be sorted at gaps `d,p,h`, where `p=q=1 mod d`, `h=3 mod d`, and `p>q`. Sorted gaps imply sortedness at every nonnegative sum of them. Write a possible `q`-chain inversion index as `n=3t+u`, `u in {0,1,2}`. Then

\[
nq=t h+u p+\alpha d,\qquad
\alpha=\frac{t(3q-h)-u(p-q)}d.
\tag{IP7}
\]

The numerator is divisible by `d`. If `3q-h>=2(p-q)>0`, every `t>=1` gives `alpha>=0`, and all inversion indices `n>=3` are forbidden. Consequently

\[
\boxed{L_q\le2N}
\tag{IP8}
\]

on **every finite input sorted at those three gaps**. No affine approximation, protected interior, or raw-error cap is used.

The proposed band conditions `p,h<=17M/16`, `q>=M/2`, and `p-q<=2M/r`, `r>=10`, imply `3q-h>=7M/16>=2(p-q)`. Thus after one residue-three mixer near the top of a band, every subsequent regular pass has at most two inversion shifts per position. All affine period-`d` preimages are automatically `d` sorted; retained-gap preservation makes (IP8) a universal obstruction to paying `Omega(Nrd)` by backward affine construction in that band, regardless of preimage energy.

With only the coarse bounds on `p,h,q`, the same representation excludes all but chain indices `{1,2,4,5,8}`: for `t>=3`, `t(3q-h)>=21M/16>2(p-q)`; indices `3,6,7` are also excluded. Hence the coarse bound is `5N`, not a chain-radius claim of five.

## 6. The mixer and mandatory negative anchor are themselves cheap in this class

Before a mixer `q_3>=M/2`, `q_3=3 mod d`, suppose `d,p` are sorted and `p<=17M/16`, `p=1 mod d`. For any chain index `k>=3d`, put `j=3k mod d`, `0<=j<d`. Then

\[
kq_3=j p+\alpha d,\qquad\alpha=(kq_3-jp)/d\ge0.
\]

Thus the mixer has at most `(3d-1)N` inversion shifts. The same calculation with `j=-k mod d` bounds the mandatory `M-1` anchor by `(3d-1)N`. Divisible anchors are inert on finite `d`-sorted inputs. An aligned band with `r>=d` therefore costs at most

\[
2Nr+6Nd\le8Nr
\tag{IP9}
\]

on the entire finite `d`-sorted class. The top scale can use the vacuously sorted virtual gap `p=N+1` when `d|N`; sorting later gaps preserves all retained sortedness.

Summing (IP9) proves `O(N sum r)` over a consecutive **aligned region**, including all its actual mixers and anchors, on one initial `d`-sorted input. It does not automatically bound a later unaligned tail of the original nested-modulus word.

For a separately designed fixed-`d` aligned word continuing down to `M_stop=d^3`, a final gap-one cleanup is cheap on this class. Its last positive gap `p_stop=1 mod d` and `d` are coprime; their sortedness bounds every numerical rank displacement by the Frobenius number `dp_stop-d-p_stop=O(d^4)`. The final pass costs `O(Nd^4)` shifts. Even if `r<d` in the lowest aligned bands, the total anchor/mixer contribution is at most `O(Nd log N)`, because there are `O(log N)` bands. Thus a concrete complete-word class bound is

\[
W_{d\text{-sorted class}}
\le 2N\sum_Mr_M+O(Nd\log N)+O(Nd^4).
\tag{IP10}
\]

For slow `d=exp(O(sqrt(loglog N)))`, the latter two terms are `o(B)` and the first is `O(B)`. This gives an `O(B)` full-word upper **on the d-sorted class**, which contains every affine period-`d` preimage, but not on all permutations. A bounded polynomial-size tail can replace final gap one with the same class order. That separately designed low-scale word is not claimed to retain all the original weighted sampling conditions.

The final optimum remains unresolved. A general lower must leave this affine/sorted class or use a different temporal structure; a source-specific collapse alone would not have established this barrier.
