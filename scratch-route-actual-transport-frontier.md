# Coherent discrete q-frontier transport for actual ordinary moves

2026-10-17. Unregistered positive interface. This is not a paid-prefix
estimate, a small exponential-moment theorem, or a stopping result. No
frozen registration artifact is changed.

The preceding interpolation transport has an especially useful entropy
bank, but its Doob path refreshes the local rank coordinate. The following
different coupling keeps one integer rank throughout the complete actual
word. It is not claimed to have the same joint law as that Markov path.
It does retain the true ordinary successful-move observable exactly.

## 1. A finite uniform space of nq frontier atoms

Let X be the genuine rank-separated extension of an ordinary permutation
of 0,...,n-1, with X(i+n)=X(i)+n. Assume q-order. For every integer rank
r in [0,n), put

    I_r(X)={i in Z : X(i-q)<r<=X(i)}.

Each residue class modulo q has exactly one element of I_r: its increasing
q-chain crosses r once. In particular |I_r|=q. The distinguished element
k_r(X)=X^{-1}(r) belongs to I_r. Work on the finite nq-atom space

    Omega_X={(r,i):0<=r<n, i in I_r(X)}.

The physical i is kept, rather than identifying sites prematurely modulo
n. Distinct frontier atoms can have the same site modulo n. For ordinary
input and 1<=q<n, all these representatives lie in [0,n+q).

## 2. Every actual pass admits endpoint-preserving frontier bijections

Let Y=Q_g X be the actual complete insertion g-pass. For each rank r and
g-chain residue c, the numbers of members of I_r(X) and I_r(Y) in that
chain agree. To see this, write b_i=1[X(i)>=r]. The frontier indicator is
b_i-b_(i-q). Sorting changes b on only finitely many sites and preserves
its total change zero on EACH g-chain. Thus the change of the frontier
count in chain c is the change of sum b in c minus that in c-q, both zero.

The genuine rank-r key stays in the same g-chain. Therefore one may choose
a bijection

    T_(g,r): I_r(X) -> I_r(Y)

inside g-chains, forcing T_(g,r)(k_r(X))=k_r(Y), and matching the remaining
atoms arbitrarily. This choice can be computed from the actual current
history. It is a proof coupling, not an input-dependent selection of gaps.
For example, match the remaining source and target sites in increasing
physical order separately in each chain.

Choose such bijections at every pass of ONE actual fixed word. Their
composition gives a coherent path for each initial atom: r is fixed for
the entire word, and every checkpoint map is a bijection of the nq atoms.

## 3. Exact ordinary action and one shared log q selector cost

Let m_t(i) be the actual source-site smaller-endpoint inversion count in
pass t, lifted periodically in i. This is the same ordinary observable as
ST14; sum_(i mod n) m_t(i)=W_t.

Let V be uniform on the nq initial atoms and transport it by the chosen
bijections. Let U be uniform on the n distinguished endpoint atoms
(r,k_r(X_0)). Endpoint preservation means that under U every checkpoint
site modulo n is uniform. For the ONE additive path action

    A(path)=sum_t m_t(i_(t-1)),

one consequently has

    E_U A=W_word/n,                  KL(U||V)=log q.       (CF1)

These are identities on this coherent finite space; no independent input,
pass maximum, or rank-window maximum is selected. Endpoint atoms are an
invariant marked subset. The second identity is simply the density q of
U on its n atoms inside the nq equally weighted V atoms. Thus, for every
lambda>0,

    W_word <= n[log q + log E_V exp(lambda A)]/lambda.      (CF2)

The one-time site marginal under V is also explicit:

    Prob_V(i_t=i mod n)
       =[X_t(i)-X_t(i-q)]/(nq).                           (CF3)

Consequently its first action moment is the actual backward-spacing-
weighted sum. The uniform wholeword V law has NO conditional refresh.
Its joint law depends on the freely chosen nonendpoint bijections.
Equation CF2 is valid for every such choice, allowing a future proof to
choose them to balance or geometrically control the wholeword moment.

There is a genuine tradeoff with ST17. CF2 spends log q even when the
spacing entropy drop is smaller or zero; it buys coherent fixed-rank
paths. ST17 keeps the smaller exact reverse-entropy price but has its
specified Markov transitions. One may not substitute a moment from one
law into the inequality for the other.

## 4. Matching passes can force every charged frontier to move literally

Assume the actual entry holds BOTH 2g and 3g (or every gap at least 2g).
Then every inverted pair in a g-chain is adjacent in that chain and the
pairs are disjoint. Thus m_t(i) is 0 or 1; whenever it is 1, the genuine
key moves from i to i-g.

For any frontier atom i in I_r(X) with m_t(i)=1, its genuine destination
i-g belongs to I_r(Y). Indeed Y(i-g)=X(i)>=r. Also a complete matching
pass has Y(k-g)<=X(k) for every k: a key can move at most one g-step, and
the retained 2g-order excludes an output at k-g above X(k). Applying this
at k=i-q gives

    Y(i-g-q)<=X(i-q)<r.

The charged mapping i->i-g is injective because it is part of the genuine
sorting permutation. It is compatible with the required endpoint map,
which is the same genuine key map if the endpoint is charged. Therefore
all charged frontiers AND the endpoint can simultaneously be forced to
follow their genuine destinations, and the rest can be matched freely in
their g-chains. In this stronger coherent coupling, every positive action
increment is a literal physical left jump of exactly g. Any unmatched
rewiring has zero action. Both 2g and 3g are necessary hypotheses for the
matching claim; 2g alone does not imply it.

This geometric interpretation is potentially useful for median halfbands
and dynamic rank-direction control. It is not an asserted bound on the
number of left jumps: zero-action rewiring can regenerate a charged path,
and no uniform small wholeword moment has been proved here.

## 5. Exact finite implementation checks

`scratch-route-actual-transport-frontier.py` implements the frontier atoms,
the actual endpoint maps, and the charged forced maps. It checks CF1,
CF3, endpoint preservation, every chain matching, and CF2 on 1,286 entire
descending-gap ordinary histories of q-sorted permutations through n=7.
It additionally checks 5,695 matching actual passes with BOTH retained
2g and 3g. These are finite implementation checks of the proved interface,
not evidence for an asymptotic moment estimate.

The remaining paid-prefix obligation is unchanged: choose a fixed actual
gap word and PROVE its ordinary total action/moment small enough while
reducing the retained conductor to q^a, a<sqrt(2). The coupling supplies a
coherent alternative path space for that task; it does not settle it.
