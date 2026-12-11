# Directed cyclic toll envelopes for joint word selection

2026-10-17. Unregistered research lemma and concrete conductor-compression
potential. This is not a proven growing-q Shellsort bound.

Use the exact <q,q+1> chip representation, z_i>=0, sum z_i=q+1.
A rank edge moves one chip i->i+1 cyclically. Let a cyclic integer toll phi
satisfy

    phi(j+1)-phi(j)>=-L

at every cyclic edge. Define

    H_phi(z)=max_t sum_i z_i phi((i-t) mod q).

It is rotation invariant. For a chip step z->z', take ANY maximizing phase
t of the old state. The same phase in the new state proves

    H_phi(z')-H_phi(z)
      >=phi(i+1-t)-phi(i-t)>=-L.                (CT1)

This directed lower bound allows large positive potential releases. It is
not the additive symmetric pile statistic sum F(z_i), which generally has
large decreases as well as increases.

For every q>=2 choose phi(j)=-popcount(j), 0<=j<q. At ordinary increments
the change is trailingOnes(j)-1; at cyclic wrap it is popcount(q-1).
Thus L=1 for EVERY q, including non-powers of two. This gives the concrete
potential

    H_digit(z)=-min_t sum_i z_i popcount((i-t) mod q).          (CT2)

For q=2^k its positive jumps are precisely binary carries. If T(z) denotes
the maximizing phases and c(i,t) the number of trailing ones in i-t
(with the full wrap counted k+1), then

    Delta H_digit >= max_{t in T(z)} c(i,t)-1.                (CT3)

Consequently a sufficient whole-batch marked-edge lemma is

    f_w(z,i)<=2+max_{t in T(z)} c(i,t).                       (CT4)

It would imply the all-edge dual f<=3+Delta H_digit and therefore intrinsic
whole-input move density at most 3. The same fixed input-independent word
must satisfy CT4 for every state and legal edge; phases are a POTENTIAL
maximization, not per-input or per-state word selection. The deterministic
scans of that word remain charged separately.

For a half-conductor Apéry batch with median-preorder basis, exact complete
quotient checks through q=10 gave price max_e(f+H(u)-H(v))<=3 for the first
halfband and for the tested stronger entries holding all gaps >=4q. These
finite data do not establish CT4, a uniform price, multiple-band control,
or the main asymptotic bound. The purpose of CT1--CT3 is to expose a fully
explicit candidate whose negative drift is already rigorously bounded.

A related parking baseline has an exact closed form. For normalized counts a,
let M=max a and ell be its last maximizing residue. Then

    P(a)=qM+ell-sum a-q+1

is the minimum total clockwise transport needed to assign q of the q+1
chips to q sites of capacity one, discarding one chip for free. Equivalently
it counts HIGH holes before the last LOW in the finite rank ideal. Writing
p_r=r+qa_r and pmax=max_s(s+qa_s), its exact rank-edge drift is

    Delta P=max(0,p_r+q-pmax)-1>=-1.                         (CT5)

The minimum transport formula follows by choosing the discarded chip site j:
minimal nonnegative edge flows are K-a_r-1_(r>=j), with K their maximum
required offset. The best j is immediately after the last maximal a, or
site0 if the last maximum is q-1. CT5 also follows directly by inserting
one new LOW at the frontier p_r.

P alone does not give uniform price2: literal q10 first-half and compressed
examples require prices3 and4 respectively. Its failure motivates retaining
multiple directed scales through H_digit or a toll tailored to the actual
median interval tree. It is not a counterexample to conductor compression.

If a uniform O(1) batch density were established until conductor q^a for
some a<sqrt(2), O(log q) actual batches would give a paid prefix with
per-key moves O(log q). The separate paid-compression bootstrap then yields
a genuine original ALL-N sub-Pratt move upper bound. That remaining
whole-q batch lemma is the current mathematical obligation.
