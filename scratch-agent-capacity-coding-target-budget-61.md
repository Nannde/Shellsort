# Capacity coding at the B-log-B target: exact certificates and an interface ceiling

2026-10-10. Independent supplement to PE1--PE12. Main manuscript unchanged.
Natural logarithms throughout. The intended target is L=C B log B with
p<=c log B. The earlier PE10/11 concern only the stronger assumption L=O(B).
No new universal lower, and no new nonclassical schedule exclusion, is claimed.

## 1. Entirely static finite certificates

For each semigroup birth band K_t use its proved protected prefix word,
size m_t, insertion capacities u_(t,a), and polynomial

    Z_t(z)=product_a (1+z+...+z^u_(t,a)).

Let Rhat_t be any proved upper bound on its restricted output image.
The directly computable choice is

    Rhat_t=min_(j<=tau_t) m_t!/product_r ell_(t,j,r)!,
    Nhat_t=m_t!/Rhat_t,
    J_t=log Nhat_t.

This follows from the output set at each checkpoint and monotonicity of
image cardinality under later deterministic maps. No old-chain-order
preservation is assumed. This choice makes Nhat_t an integer. An exact
image or a proved smaller poset bound can improve it.

Define cumulative code counts

    C_t(s)=sum_(v<=s) [z^v] Z_t(z).

**Proposition CT1 (separable worst-input counting certificate).** Put

    h_t=min{s>=0:C_t(s)>=Nhat_t}.

Then, for a genuine common birth-compatible input,

    max M >= G + sum_t h_t,   G=sum_j Gamma_j.          (CT1)

Proof. If the band's worst restricted cost were <=h_t-1, its m_t! inputs
would inject into at most Rhat_t*C_t(h_t-1)<m_t! output/code pairs. Thus
max W_t>=h_t. MB3 allows all these maximizers to be placed simultaneously
inside their disjoint rank bands. QED.

The exact finite test G+sum h_t>L disproves the proposed worst bound L.
Only static band chains and a proved output bound are needed. Large
polynomial products may be computationally expensive; this is a finite
certificate, not a claimed polynomial-time optimizer.

One may instead use the product polynomial and Nhat=product_t Nhat_t:

    C_total(floor(L-G))<Nhat                            (CT2)

also disproves L. CT1 is at least as strong as this product test: if
T>=sum h_t, selecting one code of sum <=h_t in each band gives at least
product_t C_t(h_t)>=Nhat code combinations of total sum <=T.

For expectations the static certificate is

    b_t=sup_(lambda>0)
        [J_t-log Z_t(exp(-lambda))]/lambda,
    max M >= G+sum_t b_t.                              (CT3)

Finite tail-count expectations or PE3's uniform first-touch checkpoint
can replace or strengthen b_t. Keeping per-band constraints can improve
on a single global PE8 optimization. None of these is an exact optimizer.

The strictly finite statement of PE8 for a proposed L is: if there are
positive numbers lambda_t with

    sum_t [J_t-log Z_t(exp(-lambda_t))]/lambda_t > L-G,

then L is impossible. This avoids any numerical claim about locating a
supremum. All inequalities can be certified with explicit finite choices.

## 2. Few effective coordinates really do force a larger scale

Set A=sum_(t,a)1 and J=sum_t J_t. The existing entropy proof gives

    max M >= G + A*g^(-1)(J/A).

**Proposition CT4 (effective-coordinate exclusion).** For a family with
p<=c log B, suppose its independently computed birth statistics satisfy

    J>=theta B log B,   A=o(B log B),   theta>0.

Then its protected expectation is omega(B log B), so it cannot have
worst cost C B log B for any fixed C.

Proof. Put n=B log B and x=A/n. By concavity the aggregated geometric
bound is n*x*g^(-1)(theta/x). As x tends to zero, y=theta/x tends to
infinity. Since g(z)<=log(1+z)+1, g^(-1)(y)>=exp(y-1)-1. Thus the
ratio to n diverges. QED.

At a fixed finite size, the exact geometric exclusion criterion is

    J > A*g((L-G)/A).                                  (CT4f)

A convenient stronger-scale sufficient condition is A<=K B,
J>=theta B log B. Since A*g^(-1)(J/A) decreases with A at fixed J,

    max M-G >= K B*(exp((theta/K)log B-1)-1)
             =Omega(B^(1+theta/K)).

These are actual implications of static band statistics. They are not a
claim that the Section 148 conductor product supplies those statistics.
In particular, a large last-birth band together with a small pass budget
recovers classical encoding behavior; calling that a new schedule-class
obstruction would misstate the contribution.

The entropy threshold need not be theta B log B: for A=O(B), the target
C B log B permits only J=O(B log log B). Thus a computed
J=omega(B log log B) already suffices in that effective-coordinate regime.

## 3. A finite upper ceiling for this particular coding interface

For one band write N=m!/R, where R is its actual output cardinality.
The strongest possible whole-word coding bound uses this N. For each
coordinate choose an integer b_a with 0<=b_a<=u_a. Define

    V=product_a(b_a+1),   S=sum_a b_a.

**Proposition CT5 (truncated-volume ceiling).** If V>=N, then:

* the whole-word Gibbs expectation lower is at most S/2;
* the PE2 cumulative-count expectation lower is at most S/2;
* the CT1 counting threshold, even with exact R, is at most S.

Proof. Let Z_b(z)=product_a(1+...+z^b_a). For 0<z<=1,
Z(z)>=Z_b(z). Under the uniform distribution on all V truncated vectors,
E sum d_a=S/2. Jensen gives

    log Z_b(exp(-lambda))>=log V-lambda S/2.

Since log N<=log V, every original Gibbs integrand is <=S/2.
For counting, coefficientwise C(s)>=C_b(s), while N<=V, hence

    max(0,1-C(s)/N)<=1-C_b(s)/V.

Summing tails gives the uniform truncated-code mean S/2. Finally,
C(S)>=C_b(S)=V>=N, so the counting threshold is <=S. QED.

This is an upper on the lower certificate, not an upper on the actual
sorting cost. The truncated code vectors need not encode real histories.
They are used to demonstrate that the enlarged formal code space already
has enough low-cost vectors, so that injection alone cannot eliminate them.

For a safe Nhat<=N, V>=Nhat proves the same ceiling for the corresponding
static certificate. It does not bound a hypothetical improvement using
an exact smaller output image unless V>=N is also proved.

The easy choice b_a=u_a always satisfies V>=N by injection, and gives
S=U, the total code capacity. Thus all whole-word expectation coding
bounds are <=U/2. If U=O(B log B), these bounds cannot yield a universal
super-B-log-B result. Moreover every restricted input has cost <=U, so
MB3's exact protected optimizer itself is then O(B log B).

A more useful interface boundary is V>=Nhat with S=O(B log B), even when
U is quadratic. This is independently computable from capacities and
output bounds. If it holds bandwise and G=O(B log B), CT1/PE2/whole-word
Gibbs cannot exceed the B-log-B scale. Checkpoint bounds require their
own tail volume check and the known prefix cost; the analogous statement
holds with N replaced by the checkpoint input/output ratio.

If a different proved reversible code has coordinates bounded by a
constant H, with O(pB) coordinates, then S<=HpB=O(B log B) immediately.
One cannot impose such caps on arbitrary sparse histories without proof.

## 4. Explicit halving family: exact image but still only B-log-B coding

Take B=2^k and the complete descending word

    Q=(B/2,B/4,...,2,1).

The reflected band born at q=B/2^t has m=2^(t-1) ranks. Its physical
positions form an arithmetic progression of step 2q. Earlier protected
passes on it reduce to the ordinary m-point halving word

    (m/2,m/4,...,1),

and the birth q-pass sorts that same complete chain once more. Hence
R=1 exactly. Write a=log_2 m. For m>=2 the PE2 code through birth has

    A=a*m,
    #{coordinates of capacity 1}=m,
    #{coordinates of capacity >=2}=A-m.

Proof. The a earlier active passes have reduced gaps h=m/2,...,1 and
A=sum_h(m-h)+(m-1)=a*m; each nontrivial chain supplies one capacity-1
coordinate, totaling sum_h h+1=m. Earlier inactive passes supply none.

Truncate all coordinates to b=min(u,2). Then

    V=2^m*3^(A-m),
    log V>=a*m*log 2=m log m>=log(m!),
    S/2=A-m/2.

Thus CT5 proves, with the exact image R=1,

    whole-word Gibbs and mean-count lower <=A-m/2,
    separable worst-count threshold <=2A-m.

Summing over m=1,2,4,...,B/2 gives

    sum_t A_t=(k-2)B+2=O(B log B).

The first-touch refinement has the same ceiling. Its first pass has
m/2 disjoint pairs, prefix mean c_e=m/4, and uniform checkpoint size
N_e=m!/2^(m/2). The tail truncation has capacity sum
S_tail=2A-3m/2 and volume V_tail=2^(m/2)*3^(A-m), which is >=N_e by
the same factorial comparison. Therefore PE3's Gibbs and mean-count
bounds are <=c_e+S_tail/2=A-m/2.

The redundant birth pass can be deleted from the code, since its input
is already sorted on that same complete chain. The smaller coordinate
count is

    A'=(a-1)m+1,
    #{capacity 1}=m-1.

For a>=4, truncation at 2 still has sufficient volume because

    (m-1)log2+(A'-m+1)log3 >=a*m*log2>=log(m!).

Indeed the difference from a*m*log2 is
m[(a-2)log3-(a-1)log2]+2log3-log2, nonnegative for a>=4.
The cases m=2,4,8 are checked exactly. Thus removing the known redundant
pass does not change the O(B log B) coding ceiling. The first-touch tail
can likewise use the same truncated factors after dividing the volume
by 2^(m/2).

This family is already known to have bad inputs. The point is the exact
scope boundary: neither an exact restricted image nor finite insertion
capacities alone forces the encoding certificate above B log B, even
on this structured descending short word. It does not identify the
halving word as an unresolved optimal candidate, and makes no claim that
the actual MB3 optimizer is bounded by B log B.

## 5. What remains for an arbitrary short schedule

The arithmetic-to-coding question is now explicit. A conductor argument
would have to force, for example:

    sum_t J_t > A*g((C B log B-G)/A),

or the corresponding finite polynomial threshold failure in CT1/CT2,
or a first-touch/checkpoint sum above the target. Large total unweighted
capacity U does not suffice: CT5 can still cap the certificate at the
B-log-B scale. Conversely, a bound on conductors that genuinely bounds
all code displacements can itself place the interface inside that scale.

No general implication from the Section 148 conductor product to one
of these threshold failures is proved here. No new nonclassical
schedule class is claimed excluded. The output of this step is a sharp
finite certificate, a verifiable effective-coordinate sufficient
condition, and a concrete limit of that certificate on a complete
short-word family.


## 6. Small audit checkpoint

Run `python verify_agent_capacity_coding_target_budget_61.py`.
The audit verifies CT5 on 72 truncated coordinate vectors and 421 target
volumes, checks 28 actual halving birth bands across B=2,...,256, and
checks a real birth-word quantile at B=7, Q=(6,4,1):

    G=7, band thresholds=(0,0,3), max M>=10.

The halving audit computes chain coordinates from physical semigroup
birth sets and compares them with the analytic formulas; it does not
optimize inputs or infer a growth rate from ratios. The JSON checkpoint is
`scratch-agent-capacity-coding-target-budget-audit-61.json`.
