# Exact occupation-kernel decomposition

Write

\[
B_d(D)=\mathbf1_{d\mid D},\qquad
A_d(D)=\operatorname{sgn}(D)B_d(D),\qquad
\delta(D)=\mathbf1_{D=0}.
\]

Then

\[
F_d(D)=\mathbf1_{D>0,d\mid D}=\frac{B_d(D)+A_d(D)-\delta(D)}2.
\]

For

\[
\Gamma=2B_d-B_d(\cdot-q)-B_d(\cdot+q),\qquad
\Xi=2A_d-A_d(\cdot-q)-A_d(\cdot+q),
\]

the exact identity is

\[
\Psi_{q,d}(D)=
\frac{\Gamma(D)+\Xi(D)-\bigl(2\delta(D)-\delta(D-q)-\delta(D+q)\bigr)}2.
\]

For (|D|>q), the delta terms vanish and (Xi(D)=\operatorname{sgn}(D)\Gamma(D)). Hence

\[
\Psi(D)=\Gamma(D)\quad(D>q),
\qquad
\Psi(D)=0\quad(D<-q).
\]

The residue comb (Gamma) has zero charge over one residue period:

\[
\sum_{r\bmod d}\Gamma(r)=2-1-1=0.
\]

For (q\equiv1\pmod d), it is (2\delta_0-\delta_1-\delta_{-1}); if (d\mid q), it vanishes identically. The zero-mode part (Gamma/2) therefore cancels under residue averaging, leaving the oriented signed comb (Xi/2) plus the finite delta boundary correction. An orientation-free periodic correction cannot cancel both far signs when (Gamma\ne0), because the same residue occurs at positive and negative infinity while (Psi) equals (Gamma) on the positive side and zero on the negative side.

The verifier checks the decomposition, zero residue charge, periodic prefix primitive (G(t)=\sum_{u=1}^t\Gamma(u)), finite remainder support, and the orientation-free cancellation obstruction for (d=2,4,8,16,32) and several q residues. It makes no packing or asymptotic claim.
