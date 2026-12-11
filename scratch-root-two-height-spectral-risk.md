# Two-height actual affine costs and a common Fourier fluctuation envelope

2026-10-17. Unregistered research calculation, not an asymptotic Shellsort
bound. No frozen artifact is changed. This is a calibration for the common
WORD risk problem, not an upper for all ordinary retained inputs or for
all spatial periods. It is not a stopping result for the active goal.

Let q be even, H>=q a multiple of q, and f in {-1,+1}^q with sum f=0.
The genuine integer affine bijection X(i)=i+H f_(i mod q) has period q
and zero charge. Choose s uniformly from 0,...,q-1 and execute the real
gap g=H+s. Write C_f(s)=sum_i f_i f_(i+s), with cyclic indices.

Only lag one of a g-chain can be inverted: at lag at least two the
physical distance is >=2H while the displacement difference is <=2H.
At lag one an inversion is exactly a (+,-) endpoint pair. These pairs
are disjoint, including in the infinite periodic chains. Thus the actual
successful-shift count PER PERIOD, not merely an energy proxy, is

    K_f(s)=(q-C_f(s))/4.                                      (1)

Every successful exchange has numeric span 2H-g, so its actual energy
drop is 2g(2H-g). Consequently

    Q(X)-Q(S_g X)=2g(2H-g)K_f(s).                            (2)

For the unnormalized DFT F_f(k)=sum_i f_i exp(-2 pi i k i/q),

    C_f(s)=(1/q)sum_k |F_f(k)|^2 exp(2 pi i k s/q),
    sum_k |F_f(k)|^2=q^2, F_f(0)=0.

Hence the SAME residue s used on any two balanced shapes f,h gives

    E K_f=q/4,
    Cov(K_f,K_h)=sum_(k!=0)|F_f(k)|^2|F_h(k)|^2/(16q^2),    (3)
    Var K_f=sum_(k!=0)|F_f(k)|^4/(16q^2).

In particular the covariance is always nonnegative. Equal power spectra
give exactly the same fee function for every s, even when the physical
sign words differ. With effective spectral rank

    r_eff=q^4/sum_(k!=0)|F_f(k)|^4,

the exact variance is q^2/(16 r_eff). This calculation retains the shared
random residue; independent per-shape extremizers are never summed.

There is also a useful simultaneous STATIC-source envelope. Put
p_f(k)=|F_f(k)|^2/q^2, a probability vector on nonzero frequencies. Then

    K_f(s)/q-1/4=-(1/4)sum_(k!=0)p_f(k)cos(2 pi k s/q).     (4)

For ANY fixed residue list s_1,...,s_L, all balanced shapes satisfy

    sup_f |sum_t(K_f(s_t)/q-1/4)|
      <=(1/4)max_(1<=k<q)|sum_t cos(2 pi k s_t/q)|.          (5)

The right side uses only q-1 common modes, rather than the exponentially
many sign words. For independent uniform residues, Hoeffding's bounded
MGF and a union bound therefore give, with probability at least 1-eta,

    sup_f |sum_t K_f(s_t)-Lq/4|
      <=(q/4)sqrt(2L log(2(q-1)/eta)).                      (6)

Equivalently some deterministic residue list has the same bound with
eta replaced by any fixed value in (0,1). This selects one list for all
STATIC shapes, with no union over their count.

Crucial boundary: (5)--(6) evaluate each single pass on the SAME original
shape. They are NOT the fees of the sequential actual word: after its
first pass the displacement is generally no longer two-height. Nor may
a different Fourier weight p_t be chosen after seeing its current s_t.
The growing-scale problem is to transport this common modal control
through the actual nonlinear history, pay spectral regeneration and
rank-direction variation, and cover critical spatial periods beyond q.
No such bridge is claimed here. The exact actual identities (1)--(3)
are useful calibrations for that bridge; (5) identifies a real reduction
of static risk entropy, rather than an input-specific good word.

The companion independent integer verifier checks every balanced sign
word for even q<=12, exact covariance via cyclic correlations, all
cross-shape pairs for q<=8, actual affine pass fees/energy and literal
protected finite-array cores. It never rewrites registered audits.
