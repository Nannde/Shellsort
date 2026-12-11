Root typesetting copy, 2026-10-11. The independent original is frozen at SHA256 6d21517db27b2ca72b72e1f1f1defd7a9b660cae9edd61fecd840d9f04d8ad0c. One embedded carriage return in the odd-lag subscript was replaced by the literal TeX command \rm. Mathematical statements and verification are unchanged.

# A common-word risk-sensitive potential, an atom gate, and a nonlinear lag blindness lemma

2026-10-11. Independent global-interface audit against main §§247–253,
the rank–residue Haar note, the current roadmap, and the existing random
diagonal harmonic notes. No main manuscript, index, frozen source, Lean
source, or high-school guide was edited. This note supplies a rigorous
proof interface and two actual Shellsort obstructions. It does **not**
construct a matching asymptotic upper or lower bound.

The intended difference from a scalar defect telescope is substantive:
the proposed global state carries the *same word and every actual input*,
with a risk weight that increases on expensive trajectories. It neither
integrates rank-distance weighted swaps and calls them moves nor chooses a
different gap for each input. The elementary transfer and minimax facts
below are standard probability/convexity facts; the Shellsort specialization,
explicit atom gate, and finite actual-word counterexample are the contribution
of this audit. They should not be advertised as a new general probability theorem.

## 1. Exact setup and the common-history restriction

Let \(X=S_N\), let \(F_q\) be a complete gap-\(q\) insertion pass, and let
\(w_q(y)\) be its successful shift count. The pass cost is either

\[
c_q(y)=w_q(y)
\quad\hbox{or}\quad
c_q(y)=w_q(y)+(N-q).
\tag{1}
\]

The second cost upper-bounds key comparisons, because each insertion has
at most one failed key comparison. It pays the pass overhead explicitly.
Vacuous \(q\ge N\) passes can be removed; below \(1\le q<N\).

A word history \(h=(q_1,\ldots,q_j)\) has actual map \(T_h\), paid cost
\(C_h(x)\), and reachable image \(Y_h=T_h(X)\). Use a finite tree of word
histories. Every leaf must sort every input; appending gap 1 is sufficient.
Repetitions and either gap order are allowed. A probability kernel
\(p_h(q)\) may depend on \(h\), but **cannot depend on the current array
\(T_hx\) of the input being analyzed**. Thus it samples one common random
word. Independent temporal gap choices are a special case.

The potential \(\Phi_h:Y_h\to\mathbb R\) may depend on the entire common
history. No inequality below is required on arbitrary arrays outside
\(Y_h\). This distinction preserves the actual-prefix compatibility that
the later counterfamilies make essential.

## 2. A rigorous exponential drift to deterministic-word lemma

Fix \(\lambda>0\). Suppose nonnegative predictable allowances \(b_h\)
satisfy \(\sum_{h\text{ on a leaf}}b_h\le B\), and every supported
nonterminal history satisfies, for every \(y\in Y_h\),

\[
\boxed{
\sum_q p_h(q)
\exp\!\left\{\lambda\left[
c_q(y)+\Phi_{hq}(F_qy)-\Phi_h(y)-b_h
\right]\right\}\le1.
}
\tag{RSC}
\]

Assume terminal potentials are nonnegative. Set

\[
Z_0=\sum_{x\in S_N}\exp(\lambda\Phi_\varnothing(x)).
\tag{2}
\]

**Common-word lemma.** There exists one leaf word \(\omega\) such that

\[
\boxed{
\max_{x\in S_N}C_\omega(x)
\le B+\lambda^{-1}\log Z_0.
}
\tag{3}
\]

For the sampled word, simultaneously over all inputs,

\[
\Pr\!\left\{\max_x C_\omega(x)
\ge B+\lambda^{-1}(\log Z_0+u)\right\}\le e^{-u}
\qquad(u\ge0).
\tag{4}
\]

In particular, if \(\Phi_\varnothing(x)\le A\), the bound is

\[
\max_x C_\omega(x)\le A+B+\frac{\log(N!)}\lambda.
\tag{5}
\]

**Proof.** For one fixed original input \(x\),

\[
M_h(x)=\exp\!\left\{\lambda\left[
C_h(x)+\Phi_h(T_hx)-\sum_{g\prec h}b_g
\right]\right\}
\]

is a supermartingale by RSC. Common-history measurability is exactly what
makes its conditional next-gap law \(p_h\) correct for *every* fixed input.
Finite iteration, terminal nonnegativity, and the path budget give
\(\mathbb E e^{\lambda C_\omega(x)}\le
e^{\lambda B+\lambda\Phi_\varnothing(x)}\). Sum over the original inputs.
Markov gives (4). For existence at the exact bound (3), use
\(\mathbb E\sum_x e^{\lambda C_\omega(x)}\le e^{\lambda B}Z_0\): some
word has this sum at most its expectation, and its largest summand is
at most the sum. This avoids a strict-probability issue at \(u=0\).

There is also a constructive conditional-expectation selection: at each
history, select one supported child whose sum \(\sum_x M_{hq}(x)\) does
not exceed \(\sum_x M_h(x)\). Such a child exists by the averaged RSC.
This selects one offline word for the whole ensemble, not an online
input-dependent Shellsort algorithm. Computing the sums efficiently is
an additional, presently unresolved question.

## 3. The nonlinear ensemble form removes unnecessary pointwise drift

Define the exact accumulated risk mass on actual reachable arrays by

\[
\rho_h(y)=\sum_{x:T_hx=y}e^{\lambda C_h(x)}.
\tag{6}
\]

It has the exact complete-pass transport

\[
\boxed{
\rho_{hq}(z)=\sum_{y:F_qy=z}\rho_h(y)e^{\lambda c_q(y)}.
}
\tag{7}
\]

No information about internal masks, oriented transport, or repeated
rank-pair eligibility is thrown away: all of it is in the actual array
\(y\), while the weight retains the costs of its distinct preimages.
The nonlinear free energy is

\[
\mathcal F_h(\rho)=\lambda^{-1}\log
\sum_{y\in Y_h}\rho(y)e^{\lambda\Phi_h(y)}.
\tag{8}
\]

It is enough to prove the weaker *ensemble* gate

\[
\boxed{
\min_{q\in A_h}
\sum_y\rho_h(y)e^{\lambda[c_q(y)+\Phi_{hq}(F_qy)]}
\le e^{\lambda b_h}
\sum_y\rho_h(y)e^{\lambda\Phi_h(y)}.
}
\tag{EG}
\]

Here \(\rho_h\) is the risk mass produced by the same already selected
prefix, not a fresh uniform distribution or a distribution fitted
separately to each gap. Selecting a minimizing common gap and telescoping
(EG) proves (3). RSC implies EG, but EG need not supply a randomized
pointwise drift kernel for every reachable array.

There is a variational expression rather than an exact remaining-cost
Bellman definition. If \(R_h=\sum_y\rho_h(y)\) and
\(\bar\rho_h=\rho_h/R_h\), then

\[
\mathcal F_h(\rho_h)=\lambda^{-1}\log R_h+
\sup_{\nu\in\mathcal P(Y_h)}
\left[\sum_y\nu(y)\Phi_h(y)
-\lambda^{-1}D(\nu\Vert\bar\rho_h)\right].
\tag{9}
\]

The optimizer is the current Gibbs tilt
\(\nu_h(y)\propto\rho_h(y)e^{\lambda\Phi_h(y)}\). Consequently EG
tests the expensive *same-input histories* most strongly. A proof may
seek an analytic envelope or a compressed representation of (6)–(9);
merely defining the exact future-cost oracle would supply no asymptotic
progress. This is a concrete alternative to trying to make a small
rank-normalized scalar potential monotone on every pass.

For a fixed history and candidate \(\Phi\), define

\[
a_{yq}=e^{\lambda[c_q(y)+\Phi_{hq}(F_qy)-\Phi_h(y)-b_h]}.
\]

The finite minimax theorem gives the exact equivalence

\[
\exists p\in\mathcal P(A_h)\ \forall y:\sum_qp(q)a_{yq}\le1
\iff
\forall\mu\in\mathcal P(Y_h)\ \exists q:\sum_y\mu(y)a_{yq}\le1.
\tag{10}
\]

Thus an input-dependent choice of a good gap for each individual array
is weaker than the common-kernel criterion. The right side requires
every adversarial mixture, not merely every point mass. In contrast,
EG only requires the *one actual Gibbs mixture* at each selected prefix,
because it builds a deterministic offline word along that prefix.

## 4. The entropy reserve and the necessary positive-probability atom gate

Dropping all other summands from RSC yields, whenever \(p_h(q)>0\),

\[
\boxed{
c_q(y)\le b_h+\Phi_h(y)-\Phi_{hq}(F_qy)
+\lambda^{-1}\log\frac1{p_h(q)}.
}
\tag{AG}
\]

This is a useful hard gate on any proposed random-gap proof. An enormous
cost cannot be hidden in an ordinary inverse-polynomial probability.
The potential must pay it on the same actual reachable input, except for
the displayed logarithmic reserve. EG alone does not imply AG for every
array; AG belongs to the stronger pointwise RSC route.

Let \(\ell=\log N\), \(r=\log\log N\). To keep the union-entropy term
in (5) within a proposed target \(D_N\), one needs
\(\lambda\gtrsim N\ell/D_N\). Therefore:

| proposed target scale | necessary useful moment scale |
|---|---|
| Pratt scale \(N\ell^2\) | \(\lambda\gtrsim1/\ell\) |
| \(N\ell^2/r\) | \(\lambda\gtrsim r/\ell\) |
| Poonen scale \(N(\ell/r)^2\) | \(\lambda\gtrsim r^2/\ell\) |

This is a condition on this transfer method, not a new Shellsort lower
bound. At the Poonen scale, \(p_h(q)\asymp1/m\) gives only
\(O(\ell\log m/r^2)\) extra payment. For a polylogarithmic-size choice
set it is only polylogarithmic, while an actual pass can cost vastly more.

Changing the initial input prior does not improve this particular
worst-input certificate. For any positive prior \(\pi\), its crude
uniform bound involves

\[
\frac{\sum_x\pi(x)e^{\lambda\Phi_\varnothing(x)}}{\min_x\pi(x)}
\ \ge\ \sum_xe^{\lambda\Phi_\varnothing(x)}=Z_0.
\tag{11}
\]

Uniform \(\pi\) attains equality. Reducing the \(N!\) entropy requires
a proven smaller input class, a different terminal argument, or stronger
structure; a nonuniform prior alone does not do it.

## 5. A real complete-word counterexample to mean-only derandomization

Use \(N=4\) and choose the two complete standard schedules

\[
\omega_A=(2,3,1),\qquad\omega_B=(3,2,1)
\tag{12}
\]

with probability \(1/2\) each. Exact enumeration of all 24 inputs gives

\[
\boxed{
\max_x\frac{W(x;\omega_A)+W(x;\omega_B)}2=3,
\quad
\max_xW(x;\omega_A)=5,
\quad
\max_xW(x;\omega_B)=4.
}
\tag{13}
\]

Thus every fixed input has expected cost at most 3, while **no word in
the support** has worst-input cost at most 3. Two witnesses are

| input | moves under \(\omega_A\) | moves under \(\omega_B\) |
|---|---:|---:|
| \((3,1,2,0)\) | 5 | 1 |
| \((2,3,0,1)\) | 2 | 4 |

For the first row, the gap-2 pass uses one swap; gap 3 then swaps the
outer pair and produces \((2,0,3,1)\), whose gap-1 cost is 3. Reversing
the two larger gaps swaps the original outer pair first and leaves the
entire array sorted, for total 1. The second row has the complementary
effect. Every leaf has the same pass overhead
\((4-2)+(4-3)+(4-1)=6\); the counterexample is about actual moves,
not an overhead omission.

For the six words that permute \((3,4,5)\) and then append 1 on \(N=6\),
the verifier also finds

\[
\max_x\mathbb E W=22/3,
\qquad\min_\omega\max_xW=9.
\tag{14}
\]

These are finite counterexamples to a logical transfer, not asymptotic
no-go results. They complement the existing harmonic random-diagonal
lemma: that lemma has correct fixed-input expectation quantifiers, and
the exponential/common-word step is genuinely additional work.

## 6. Nonlinear functions of the missing-gap span vector can be completely blind

Let \(N=2m\) and initialize the distinct permutation

\[
x_{2i}=m+i,\qquad x_{2i+1}=i\quad(0\le i<m).
\tag{15}
\]

It is 2-sorted. Its complete vector of positive even-lag numerical spans

\[
\mathbf F_2(x)=(F_2(x),F_4(x),\ldots,F_{2m-2}(x))
\]

is zero. By the established universal lag contraction, it remains zero
after *every* complete pass. In particular, for every odd \(q<N\),

\[
\boxed{
\mathbf F_2(F_qx)=\mathbf F_2(x)=0,
\qquad
w_q(x)=\sum_{\substack{t\ge1\ {\rm odd}\\tq<N}}
\frac{N-tq+1}{2}.
}
\tag{16}
\]

**Proof of the count.** The only inversions are a high rank at an even
position followed by a low rank at an odd position. Same-gap-chain
inversions therefore have physical difference \(tq\) odd, hence \(t\)
odd. For fixed \(tq<N\), exactly \((N-tq+1)/2\) even starting sites are
available. Entry chain inversions equal successful insertion shifts.
All high–high and low–low pairs are ordered. This proves (16).

For \(q=1\), the exact cost is \(m(m+1)/2\), quadratic. Any time-independent
nonlinear function \(G(\mathbf F_2)\), however irregular or nonseparable,
has **zero** drop on this pass. This is not limited to the convex
endpoint-kernel classification of §250: the *entire vector* seen by the
nonlinear function is identical.

The example is also reachable after any prefix consisting of even gaps,
because that prefix is actually inert on (15). For a history-dependent
potential whose only array state is this vector,
\(\Phi_h(y)=G_h(\mathbf F_2(y))\), AG becomes

\[
G_h(0)-G_{hq}(0)+b_h
\ge w_q(x)-\lambda^{-1}\log(1/p_h(q)).
\tag{17}
\]

So a changing kernel must encode the large reserve in its history-only
offset; it is not extracting numerical defect dissipation. In a single
finite \(N=64,q=1\) audit the span vector is unchanged and the real cost
is 528 shifts.

The scope is narrow and useful: this rules out a global proof based
*only* on nonlinear compression of one missing-gap span vector plus
small allowances at unrestricted prefixes. It does not rule out the
fitting retained \(p,h\) class, where a 2-sorted array can have only a
small fine-pass cost. It also does not rule out changing physical scales,
additional rank/position state, or the full actual ensemble (6). The
example is not a new obstruction to the already proved d-sorted mixed-word
upper; that upper supplies the required extra retained gaps and tail.

## 7. A quantitative gate for converting first-moment drift

One possible sufficient strengthening of ordinary conditional drift is
to control its **amortized residual**, not the raw pass cost. Put

\[
Y_j=c_{q_j}(y_j)+\Phi_{h q_j}(F_{q_j}y_j)
-\Phi_h(y_j)-b_h.
\]

Suppose uniformly on the actual reachable histories, for each fixed
input, \(\mathbb E[Y_j\mid h]\le0\), \(Y_j\le R\), and
\(\mathbb E[Y_j^2\mid h]\le v_h\), with pathwise \(\sum_hv_h\le V\).
The standard one-sided exponential/Bernstein inequality gives

\[
\mathbb E[e^{\lambda Y_j}\mid h]
\le\exp\!\left(\frac{\lambda^2v_h}{2(1-\lambda R/3)}\right)
\quad(0<\lambda<3/R).
\tag{18}
\]

This follows from the scalar inequality
\(e^{\lambda y}\le1+\lambda y+
\lambda^2y^2/[2(1-\lambda R/3)]\) for \(y\le R\), then taking expectation.
It supplies RSC with an additional predictable allowance
\(\lambda v_h/[2(1-\lambda R/3)]\). A valid conservative simultaneous
tail consequence, with \(s=\log(N!)+u\), is

\[
\max_xC_\omega(x)
\le A+B+\sqrt{2Vs}+\frac{2Rs}{3}
\tag{19}
\]

with failure probability at most \(e^{-u}\). For a target order \(D_N\)
this interface needs approximately

\[
R=O(D_N/(N\log N)),\qquad
V=O(D_N^2/(N\log N)).
\tag{20}
\]

At the Poonen scale, these are
\(R=O(\ell/r^2)\) and \(V=O(N\ell^3/r^4)\); at
\(N\ell^2/r\), they are \(R=O(\ell/r)\) and
\(V=O(N\ell^3/r^2)\). No such residual bound has been proved here.
This quantifies what an independent temporal random-gap proof would
have to add to a mean drift. Large raw complete-pass costs are compatible
with (18) only when the potential cancels them to a much smaller residual.

## 8. Verification and the remaining theorem obligation

Independent verifier: `verify_agent_global_potential_61.py`.
Audit: `scratch-agent-global-potential-audit-61.json`.

The audit exhausts all 24 and 720 inputs of (13) and (14), including
actual final sorted outputs and comparisons. It verifies 406 exact
conditional exponential identities on reachable five-element states,
1,218 atom gates, 39 coalesced risk-mass transports, 336 exact prior
inequalities, and 528 actual odd-gap cases of (16). Its common-word
conditional-expectation example selects \((4,3,2,1)\) on five elements,
reducing the exact exponential partition from \(6071/3\) to 1341.
The actual worst cost of that example is 6 moves.

The five-element test uses an *exact suffix moment oracle solely to audit
the transfer algebra*. It is not offered as a compressed potential or an
asymptotic construction. The infinite-family result in §6 is analytic;
finite checks validate its implementation and endpoints.

The surviving positive task is now explicit: construct an analytic
history-sensitive potential or risk-mass envelope proving RSC or EG at
a useful \(\lambda\), with small initial free energy and total allowances,
while preserving the actual oriented rank transport. Merely showing
conditional expected numerical span contraction does not fulfill that
task. Neither comparison matching in the Poonen–Pratt gap nor arbitrary-
schedule move-only optimality is resolved by this note.
