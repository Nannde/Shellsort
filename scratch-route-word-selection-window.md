# A real finite rank-window embedding and factor-two whole-optimum regularity

2026-10-17. New unregistered result; all frozen modules are imported read-only.
This strengthens the earlier factor-eight regularity note. It supplies an
actual complete all-N fixed word from each source certificate, but does not
choose the final optimum's asymptotic order.

## 1. Finite realization of every rank window

Let S be cofinite, q in S, and use the normalized q-count graph of the actual
whole-word move fees for any fixed word U. Let every state a have min a=0
and max a<=H. Put K=2qH. For any directed path of ell edges in this graph
there is an ordinary S-sorted input x with

    ell <= |x| <= ell+K,
    W_U(x) >= sum of the ell actual edge fees.                 (F1)

This includes arbitrary path starts, not only paths from the empty state.

Construct x explicitly as a linear extension of the position order generated
by S. At start state a, first list the ideal

    I_a={r+qj:0<=r<q, 0<=j<a_r}

in increasing physical position. This takes sum a_r<=qH ranks. Follow the
requested path's residues, always listing r+q count_r. These are valid ideal
extensions by the graph's definition. At the final absolute counts b, fill
all still missing positions below q max b in increasing position. Since
b-min b has height at most H, this takes

    q max b - sum b_r <= qH

additional ranks. Assign increasing distinct keys to the listed positions.
The last flat counts mean these positions are exactly an ordinary contiguous
array. Every S predecessor was listed earlier, so it holds the actual S
orders. Prefix and suffix are real keys; neither is an uncharged warm start.

For each key in the selected window its binary smaller-key set and its
marker position are precisely the graph state, up to common q-translation.
The actual whole-word marker move fee is invariant under this translation.
The finite flat ending permits the usual infinite increasing larger tail to
be deleted without altering any smaller-key motion. Thus its literal fee is
exactly the edge fee. All other real keys have nonnegative move fees. This
proves F1. The companion implementation returns the actual input, not a
formal walk alone.

Let rho be the graph's maximum cycle mean, equivalently the intrinsic
whole-word move density from the established rank-copy theorem. For every
integer ell>=1, some ell-window of a repeated maximum-mean cycle has fee at
least ell*rho, by averaging its cyclic starting positions. Padding the F1
input to any length n>=ell+K by increasing largest keys preserves held S and
adds no successful move. Hence

    max_{x in Fix(S), |x|=n} W_U(x) >= (n-K)*rho,  n>K.         (F2)

The cycle need not fit into n, and no claim about its period is required.
Only one finite window is used. This is a multiplicative finite-window
estimate, rather than an additive conductor-area error.

## 2. The same input pays comparisons and scans

Let c be the conductor of S. Every nontrivial canonical retained suffix gap
g is a hole, so g<c. Let L=|U|. For ANY actual S-sorted entry to a g-pass,
every strict new minimum along a g-chain must lie within distance <c of
that chain's first position. At distance >=c the difference belongs to S,
so the first chain entry is already smaller. Consequently its record count
R_g is at most c (indeed <=c-1). Held S survives every real pass, so

    C_U = W_U + B_U - R_U,
    R_U <= c L,
    B_U(n)=nL-sum g >=(n-c)L.                                (F3)

This does not maximize W,C independently. On the single ordinary input in
F1/F2, for any nonnegative alpha,beta,gamma,

 J=alpha W+beta C+gamma B
  >=(alpha+beta)(n-K)rho
       +[(beta+gamma)n-(2beta+gamma)c]L.

For this joint-cost conclusion put K_J=max(2qH,2c), rather than inferring
a conductor bound from an arbitrary normalized-state height bound H. Thus

    max_{Fix(S),n} J >=(n-K_J)*pi,
    pi=(alpha+beta)rho+(beta+gamma)L.                         (F4)

The established homogeneous rank-copy upper gives, simultaneously at all
physical lengths m,

    J_U(x)<=m*pi,    x in Fix(S), |x|=m.                      (F5)

F4 is asserted for n>K_J. The move-only F2 still uses K=2qH. In the
standard graph implementation H=ceil(max Apéry/q), so c<=qH follows
directly from that chosen definition; the separate K_J also covers any
other valid state-height estimate without an implicit Apéry convention.
F4/F5 retain all comparisons and deterministic scans. Moves-only (beta=gamma=0)
is included. No positivity of beta or gamma is assumed.

## 3. From an original finite certificate to an actual all-N word

Take S=<q,q+1>; its normalized graph has H=q and conductor c=q(q-1).
Let w be ANY input-independent original n-input sorting word with

    max_{x in S_n} J_w(x)<=D,       n>2q^2.

Restrict to Fix(S), delete inert held gaps, repeats and the suffix after the
first 1, producing the same canonical U as in the earlier regularity note.
Every deletion is pointwise cost-nonincreasing. Thus F4 yields

    pi_U <= D/(n-2q^2).                                      (F6)

No retained-input source optimum is substituted for the stated original
ALL-input certificate.

For every target N, enumerate H0=q^a(q+1)^b<N in decreasing numeric order.
At each H0 execute H0*U, retaining U's internal order and omitting gaps>=N.
The earlier grid construction gives actual paid entrances: qH0,(q+1)H0
were held by their earlier parent macros or are vacuous. All H0 residue
chains hold S, so F5 and exact local chain additivity charge this macro
at most N*pi_U. The resulting complete word ends in 1, with no dependence
on the original input. Thus

 max J_target(N) <= N * D/(n-2q^2) * T_q(N),
 T_q(N)<= ln(N)^2/[2 ln q ln(q+1)]
          +ln(N)/ln q+ln(N)/ln(q+1)+1.                       (F7)

The target N and fixed offline source n remain separate quantities.

## 4. Consequence for the ALL-word optimum

Write T_J(n) for the optimum worst-input J over ALL legal fixed words, and
f_J(n)=T_J(n)/(n ln^2 n). Choose, for example,

    q=floor(sqrt(n)/ceil(log_2 n)),

with finitely many small n omitted. Then 2q^2/n tends to zero and
ln q/ln n tends to 1/2. Apply F7 first with a FIXED source n and let the
target N tend to infinity. Then take source n along its liminf sequence.
This proves the improved unconditional theorem

    limsup_{N->infinity} f_J(N)
          <= 2 liminf_{n->infinity} f_J(n).                   (F8)

The proof applies separately to W,C,TOTAL=W+C+B, and every fixed
nonnegative joint weight. The source optimizer and source worst input are
joint for the stated weight throughout. As before, either T_J=Theta(Nln²N)
or T_J=o(Nln²N); F8 does not choose the branch.

The target construction is finite and explicit given the finite certificate.
Using the same slowly expanding, exactly enumerated seed archive as the
prior note makes a single computable family that inherits the infimum of
F7's leading coefficients. Its offline synthesis time is separate from
execution. This theorem improves transfer and regularity, not the final
matching result.
