# Joint interval products pay real motion without a doubly shrinking lineage

2026-10-14. Root works alone after section356. This connects actual paid
prefixes and remaining rank/physical inventory on arbitrary input arrays,
not only prefix-fixed periodic source tests. Interval-upset transport and
Monge rearrangement are classical tools; no priority or Lean claim. It gives
a valid joint-budget class and an explicit boundary of joint particle
matching. It does NOT prove a small all-input budget or final complexity.

## One actual inverted exchange, two interval coordinates

Let x be a permutation of0,...,N-1. Each inversion with physical sites
i<j and original keys A=x_i>B=x_j has two ordered intervals

    R=[B,A] (numerical ranks), P=[i,j] (physical slots).

Let U(R)>=0 and V(P)>=0 be nondecreasing under interval inclusion; they
need not be functions only of length or attached to one tree. Define

    Phi_(U,V)(x)=sum_(i<j,x_i>x_j) U([x_j,x_i]) V([i,j]).

For an ACTUAL inverted exchange of A>B at i<j producing y,

    Phi_(U,V)(x)-Phi_(U,V)(y)>=U([B,A]) V([i,j]).

The coordinates are evaluated on the same permutation, before and after
the same exchange. Swapping only numerical labels, changing sources,
or selecting independent endpoints is not this claim.

## Complete local proof, including the cross-corner term

The exchanged pair supplies the displayed product. For every third key C
at k, the other affected pairs can be checked by its rank and physical
location. If B<C<A and i<k<j, both old inversions disappear. If exactly
one coordinate lies inside the exchange interval and the other outside,
the nontrivial old inversion becomes one with a nested interval in that
coordinate and the SAME interval in the other, so inclusion monotonicity
pays it. If both coordinates are outside, most cases have zero change.
The two nontrivial opposing corners are C<B,k>j and C>A,k<i.

For C<B,k>j, the two old and two new pairs contribute EXACTLY

    [U([C,A])-U([C,B])] [V([i,k])-V([j,k])] >=0.

For C>A,k<i, they contribute

    [U([B,C])-U([A,C])] [V([k,j])-V([k,i])] >=0.

This is the essential2x2 Monge cancellation; it cannot be replaced by
two independent injections. All third-key contributions are nonnegative,
proving the inequality for every N and every inversion exchange.

Any nonnegative finite mixture w(R,P)=sum_l lambda_l U_l(R)V_l(P)
inherits the statement. Along a genuine standard insertion realization of
ANY finite positive gap word P, arbitrary order/repetitions/pass count,
one conceptual adjacent-chain exchange equals one successful insertion
shift. Hence, keeping the whole common input,

    sum_(actual exchanges e in P) w(R_e,P_e)
         +Phi_w(Px)<=Phi_w(x).

This is the PAID prefix plus real remaining joint reserve. No assumed
final identity is needed. It extends the one-coordinate inventories to
a coupled test class, without saying that the initial reserve is small.

## Rectangle atoms are actual products of prefix/suffix counts

For numericalu<v and physicals<t, take

    U([B,A])=1{B<=u<v<=A}, V([i,j])=1{i<=s<t<=j}.

Then Phi is exactly

    #{i<=s:x_i>=v} * #{j>=t:x_j<=u}.

All such pairs are inversions with the prescribed joint containment, so
the factorization loses no source coupling. Every real exchange spanning
B<=u<v<=A and i<=s<t<=j is paid by at least one unit of this reserve.
The two factors individually decrease or stay constant under inverted
exchanges; simultaneous changes give the cross product term explicitly.
The initial atom can nevertheless have Theta(N²) stock. Its monotonicity
alone is not a Carleson or complexity bound.

## Counterexample: no common injective lineage shrinking BOTH intervals

Take x=(3,0,2,1) and one complete gap2 pass. Only sites0,2 exchange keys
3>2; the other chain(0,1) is already ordered. Output y=(2,0,3,1), cost1.
Consider these two output inversions and their interval rectangles:

    (2,1): R1=[1,2], P1=[0,3],
    (3,1): R2=[1,3], P2=[2,3].

Both can be contained jointly in only ONE old inversion rectangle,
namely the old(3,1) with R=[1,3],P=[0,3]. The old(2,1) at sites2,3 has
too small a rank interval for R2 and too small a physical interval for P1;
the other old pairs fail rank or physical containment. Thus Hall fails
already for these two actual output inversions. No injective inheritance
scheme can make every output inversion inherit an old particle with BOTH
rank and physical intervals nested. This is a complete standard pass,
not an unrealizable elementary-exchange intermediate state.

The indicator of the joint upper set

    J(R,P)=1{(R contains R1 and P contains P1)
             OR (R contains R2 and P contains P2)}

is nondecreasing under joint interval inclusion. Yet its inversion stock
increases from1 to2 on this pass. Therefore ARBITRARY joint upper-set
weights are not monotone. In contrast each separated product rectangle,
and every nonnegative mixture of the proved products, is monotone. The
separated mixture may count an old inversion more than once; the Monge
term pays this honestly and is not an injection of unit particles.

## Changing joint potentials between actual blocks retains the real fee

Partition any input-independent fixed word into blocks P_1,...,P_T.
Choose a proved product-mixture potential Phi_h for block h, independent
of the actual input, with w_h(R_e,P_e)>=1 on EVERY actual exchange of
that block over every reachable input. Let x_h be the genuine checkpoint
after block h. Adding the actual paid inequalities gives

    W_word(x)+Phi_T(x_T)
       <=Phi_1(x_0)+sum_(h<T)[Phi_(h+1)(x_h)-Phi_h(x_h)].

An all-input comparison upper A+B+scans would follow if the initial
potential is bounded by A and the sum of positive repricing terms on
these SAME histories is bounded by B. These quantitative bounds have not
been proved for the balanced candidate. Taking different worst arrays at
each boundary forgets the paid temporal fibers and can overprice the bound.

If one insists on a SINGLE static atom-paid weight w>=1 on every possible
inversion rectangle, Phi_w>=ordinaryInv pointwise and its worst initial
value is at least N(N-1)/2. Thus the plain static atom coverage scheme
does not itself give a near-linear entry budget. This is a scoped limit
of that normalization, not a proof that all nonlinear or history-dependent
potentials fail. A useful joint potential needs actual-state restrictions,
controlled repricing, or a non-atomic payment inequality.

The original Shellsort optimum remains open. The next quantitative task
is to bound the repricing and retained joint occupation for a valid fixed
word on all input permutations, or produce a matching all-word lower.
