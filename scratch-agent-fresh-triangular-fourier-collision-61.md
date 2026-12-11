# Fresh triangular Fourier collision floor

For a fresh affine triangular profile, write beta=m/q in [1,2],
 z_a=a+v_a/q (mod d), and let b_a=a+t_a mod d be the q-pass destination
permutation. The normalized first character of z converges to

  F_beta = 2 beta |cos(pi beta/2)| / (pi (beta^2-1)).

Its limits are 1/2 at beta=1 and 4/(3 pi) at beta=2; direct concavity gives
|F_beta|>=1/pi on [1,2]. The discrete profile differs by O(1/d+d/m), so for
large d,m its amplitude is at least 1/(2 pi).

Because b is a permutation, sum_b exp(2 pi i b/d)=0. Also

 |F_1| <= (2 pi)/(d^2 q) sum_b |v'_b|
       <= (2 pi)/(d^(3/2) q) sqrt(Epost).

Therefore Epost >= q^2 d^3 |F_1|^2/(4 pi^2) >= q^2 d^3/(16 pi^4).
The d^3 factor uses the normalized Fourier average twice; a one-mode L1 bound
without the second 1/d would lose two powers of d.

This is a fresh-profile collision certificate only. An intervening mandatory
m-1 (-1 mod d) anchor can change the residue multiset for the next q, so a
multiband theorem needs either an anchor-transition charge or a proof that the
first character remains bounded below.
