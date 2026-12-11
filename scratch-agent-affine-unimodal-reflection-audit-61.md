# Audit of reflected unimodal domain and conditional fullword coupling

The z_a=a+v_a/q circle proof is valid at the endpoint level. On the falling arm,
q=1 mod d and v-increments >=-2q imply z-steps in [-1,1]. Its lifted image
has length <d and no mesh gap larger than one. The rising arm has z-steps >=1;
its total span is d minus the falling net displacement, hence lies in [d-L,d+L].
Any wrap excess or missing arc is confined to the projected falling image. Thus
sorted circular gaps have one nonnegative arc and one nonpositive arc, proving
weak cyclic unimodality. For q=-1, reversing residue orientation gives the
same argument. The boundary gaps do not create an extra sign change.

The proposed fullword coupling is only conditional. Start one affine source at
m0 approximately N/(d log^3 N), rank-compress a single length-N restriction,
and assume total high-band pass count T=O(log^2 N/log log N). Since
V0<=m0 d/4, the common interior loss 4 T V0=o(N). If the same evolved
periodic orbit satisfies a lower sum L_band >= c r_m d^2 in every high band,
the finite restriction inherits (1-o(1)) of the sum and gives W=Omega(B d).
The premise is a same-orbit periodic lower; it cannot be obtained by adding
independent fresh affine sources for different bands. Lower gaps below m0 occur
later in descending order and do not affect the inert high prefix.
