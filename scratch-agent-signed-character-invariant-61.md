# Generic signed character invariant for affine periodic passes

For q with s=q mod d in {+1,-1}, the periodic q-pass recurrence is

  b = a+s t_a (mod d),   v'_b = v_a-q t_a.

Therefore

  b+s v'_b/q = a+s v_a/q (mod d),

and every character

  chi_t^(s,q)(v)=(1/d) sum_a exp(2 pi i t(a+s v_a/q)/d)

is exactly invariant through the complete pass. Same-sign close q changes can
be compared by a phase Lipschitz bound proportional to
|1/q-1/q'| sum|v_a|. A switch from the mandatory -1 anchor to regular +1
requires a separate relation; the two signed characters are not generically
linked for an arbitrary profile. Fresh affine triangular profiles have both
large by the Fourier collision calculation, but this does not yet prove
persistence through multiple bands.
