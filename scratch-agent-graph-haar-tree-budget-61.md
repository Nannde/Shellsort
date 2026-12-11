# Graph energy bounds for a complete arrival-clock halving tree

2026-10-10. Independent proof and verification; shared manuscript unchanged.

The graph-energy condition gives an actual whole-tree inequality with no
extra factor for the number of levels in its principal term. It improves
the generic footrule payment by a fixed factor for a full tree, and much
more for a short dyadic tail. Nevertheless its order in h is unavoidable:
an actual common fixed-image family has d=0, complete residue graph, and
quadratic halving continuation. The obstruction already lives in the
single-partial-list allowance in the shared deficiency constraint.

## Scope and Haar notation

Use the physical scope of the reward-deficiency graph note: D=2kh,
k>=2; x is simultaneously sorted for gap kh and all selected kh+s,
with complementary offsets defining a connected simple residue graph G.
Write Delta for its maximum degree, gamma for its unnormalized Laplacian
gap, rho=gamma/Delta, R=kappa_h(x), R0=3h*binom(k,2), and d=R0-R.
At every actual global rank cut the old residue heights n=(n_c) satisfy

    E(n) = n^T L_G n <= B := 4 Delta (3d+2h).

Let 2^L divide h, and perform the consecutive continuation
h/2,h/4,...,h/2^L after the h-pass. Its cost is T_L. The memberships of
all tree nodes are invariant old-residue sets throughout this tail.

For leaf c, let u_l(c) be its ancestor at level l, of size s_l=2^l.
The parent node has two children of equal size; let q_{l,c} in R^h be +1
on the first child, -1 on the second child, and 0 elsewhere. Put
b_{l,c}(t)=q_{l,c}^T n(t). This q does not depend on which of the two
children contains c. Along a fixed ancestral path the vectors are
orthogonal: the smaller support lies in a constant-sign child of every
larger node and its own entries sum to zero. Therefore

    ||q_{l,c}||_2^2=2^l,
    ||sum_l eps_l q_{l,c}||_2^2 = S_L := 2^(L+1)-2

for arbitrary eps_l in {-1,+1}. Each such vector has mean zero.

## A graph-dependent whole-tree coefficient

Define the finite geometric coefficient

    C_L(G)^2 = max_{c, eps in {-1,+1}^L}
                    f_{c,eps}^T L_G^+ f_{c,eps},
    f_{c,eps} = sum_l eps_l q_{l,c}.

This depends only on the physical dyadic residue tree and G, not on the
input ranks or a conditional reward oracle. At a cut whose arriving
residue is c,

    sum_l |b_{l,c}(t)|
      = max_eps f_{c,eps}^T n(t)
      <= C_L(G) sqrt(E(n(t))).

The inequality follows by Cauchy in the Laplacian quadratic form;
mean-zero f is in the range of L_G. Orthogonality and Poincare give

    C_L(G)^2 <= S_L/gamma.

For a complete graph this is an equality, since L_G^+ is 1/h times
the identity on the mean-zero subspace: C_L(K_h)^2=S_L/h.

At each arrival, the exact local merge price is
|b_{l,c}-(M_{u_l(c)} mod 2)|/2. Bound this by
(|b_{l,c}|+(M_{u_l(c)} mod 2))/2. A node with s old leaves has exactly
2ks arrivals, and exactly ks of its prearrival clocks are odd. Thus
at each level the summed parity term is D/2, irrespective of routing.
The resulting whole-tree inequality is

    T_L <= (C_L(G)/2) sum_{t=0}^{D-1} sqrt(E(n(t))) + DL/4
        <= D C_L(G) sqrt(Delta(3d+2h)) + DL/4
        <= D sqrt(S_L(3d+2h)/rho) + DL/4.                (H1)

This is a conditional upper on an actual physical history, using the
same d at every cut. It neither adds independent level maxima nor charges
d afresh at successive tree levels. The intermediate sum in (H1) can be
strictly stronger than the uniform B bound for a specified input.

For a complete tree, h=2^L,

    T_tree <= D sqrt((2h-2)(3d+2h)/rho) + D log2(h)/4.   (H2)

The parent supplied the generic baseline T_tree<=Inv(F_h x)<=F(F_h x).
The old graph/coarea estimate for that payment is

    F <= D sqrt(h(12d+8h)/rho) + Dh/2.                  (H3)

The ratio of the energy coefficients in (H2) and (H3) is exactly
sqrt((h-1)/(2h))<1/sqrt(2). For L<log2(h) the ratio is
sqrt(S_L/(4h)). This strictly quantifies the improvement to the generic
F bound without claiming a new subquadratic or near-linear result.
For any individual input one can also take the minimum with its actual
Inv(F_h x) or F(F_h x) payment; (H1) need not beat that exact value.

## A compatible zero-deficiency quadratic family

Let h=2^L and k>=2. Label first tokens by physical positions r in
[0,kh), and their own second tokens by r+kh. Assign distinct ranks in
the following increasing order:

1. All first tokens with (k-1)h<=r<kh, first odd r in descending order,
   then even r in descending order.
2. For r=(k-1)h-1,...,0, append the second token at r+h+kh, followed
   immediately by the first token at r.
3. All second tokens r+kh with 0<=r<h, first odd r in descending order,
   then even r in descending order.

Each physical token appears exactly once. This x is sorted for every
selected gap kh+s, 0<=s<h. Such an arc is first r -> second r+s.
If r is in the initial batch its rank precedes every second token.
Otherwise, when r+s<h the target is in the final batch. When r+s>=h,
the target occurs in the middle pair indexed r+s-h<r, which is later
in the descending middle order than first r. This proves every literal
arc directly, including s=0.

Thus this is an actual common fixed image, for instance of the descending
legal prefix (kh+h-1,...,kh), whose passes are all no-ops on x. It is
compatible with the literal selected-gap comparison history. Taking
all offsets gives the complete graph, Delta=h-1, gamma=h, rho=h/(h-1).
No claim is made for arbitrary additional comparison histories.

Within each old h-chain, every later physical two-token list has both
ranks below both ranks of every earlier list. Each distinct list pair
therefore attains its inversion ceiling 3, and every own pair is sorted.
Consequently

    kappa_h(x)=R0=3h*binom(k,2),        d=0.

The old-residue allocation word of the first batch is

    (h-1,h-3,...,1, h-2,h-4,...,0).

The final batch has the same residue word. Each of the k-1 middle
blocks is descending residues, with each residue repeated twice.

For any level l<L the physical gap g=h/2^l is even, so a tree node's
leaves all have one parity. Restricted to that node, each boundary batch
is descending old residues and its child-label word is (BA)^(2^(l-1)).
A middle block gives (BBAA)^(2^(l-1)). Starting balanced, a BA pair has
merge price 1 and a BBAA block has price 3. Thus every nonroot level
costs exactly h(3k-1)/2.

At the root g=1 put H=h/2. Each boundary batch is B^H A^H, whose exact
alternating merge price is H(H+1)/2: in physical alternating order,
the j-th B token has j preceding A tokens, each larger in rank, for
j=1,...,H. Each middle block is (BBAA)^H and costs 3H.
The root therefore costs

    H(H+1)+3H(k-1) = h^2/4+(3k-2)h/2.

Adding every level proves the exact physical continuation formula

    T_tree = h^2/4 + (h/2)[(3k-1)log2(h)-1].           (H4)

For each fixed k, D=2kh, this gives

    lim_{h->infinity, h dyadic} T_tree/(Dh) = 1/(8k).

In particular k=2 yields a d=0, rho>=1 actual family with
T_tree=Omega(Dh)=Omega(D^2). A uniform o(Dh) bound at d=0 is false even
under all the literal complete-graph history constraints. This lower is
for the specified compatible family; it does not optimize over schedules.

## Why the shared d constraint permits this

At the cut immediately after the first H initial arrivals, all odd
residues have n_c=p_c=1 and all even residues have n_c=p_c=0. Therefore

    sum_c binom(p_c,2)=0,
    sum_c p_c^2=h/2,
    E_{K_h}(n)=h^2/4,
    b_root=-h/2.

No pair of partial lists shares an old residue, so this large root
imbalance is completely compatible with zero reward deficiency. Its
energy already has the order h^2 allowed by the additive h term in the
shared graph budget. For a single root arrival the spectral Cauchy
estimate |b_root|<=sqrt(h/gamma)*sqrt(E) is an equality here.
The Haar proof thus exposes a specific uncharged source, rather than
merely rewriting a conditional optimization identity.

## Verification

See verify_agent_graph_haar_tree_61.py. It independently runs insertion
passes, audits the actual arrival clocks, graph energies and Haar sums,
checks (H1) for both partial and complete tails on literal random
extensions, and verifies all selected gap arcs, exact R0, every level's
cost and (H4) on the explicit zero-deficiency witnesses. Audit totals
are printed by the verifier and recorded after a successful run.

Successful audit: 880 actual compatible tails, 164,280 arrival cuts,
1,980 actual halving passes, and 40 exact d=0 complete-graph witnesses.

