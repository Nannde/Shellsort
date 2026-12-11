# Vertical-held triangular banks contain arbitrary smaller banks

2026-10-19. A constructive equivalence of input classes up to a
constant population factor. It gives no superlinear random-word
lower bound and does not resolve the ordinary fixed-word objective.

Take ANY ordinary two-row input (L_i,R_i), 0<=i<m, for the standard
triangular bank with gates (L_i,R_j) for i<=j. Its colors are
d=j-i in {0,...,m-1}, each processed once. Values and the color
priority may be arbitrary.

Set q=2m and construct an ordinary two-row q-column input. At even
column 2i, put original L_i on the source and a distinct HIGH dummy
on the sink. At odd column 2j+1, put a distinct LOW dummy on the
source and original R_j on the sink. All LOW dummies are below all
original values, and all HIGH dummies above them. Normalize the
resulting 4m values to ordinary distinct ranks if desired.

Every vertical source/sink pair is ordered, so this constructed
input is genuinely q-held. During the whole triangular bank, a
dummy source can never swap and a dummy sink can never swap.
Original values therefore remain confined to the even sources
and odd sinks. Their only possible successful gates have offset

    a=(2j+1)-2i=2(j-i)+1.

Thus a is positive if and only if j>=i. At the odd color a=2d+1,
the complete actual matching on original values is EXACTLY the old
color d. Every even color and every other gate is permanently inert.
No lower-triangle inversion of the original bank has been silently
added as an executable gate.

Consequently, for every fixed color order, the actual successful
comparison sequence on original keys, its numerical states, and
its total fee agree with those of the original bank after restricting
the new order to its odd colors. In particular a uniform permutation
of all q-1 positive colors restricts to a uniform permutation of the
m old colors. The q-pass, if explicitly executed first, is inert.
Therefore

    E_COLOR W_new(q-held input) = E_COLOR W_old(arbitrary input).

The population cost is exactly a factor two: old 2m sites become
4m real ordinary sites. This is a same-input literal embedding,
not a maximum over separate threshold shapes.

A universal linear random-color bound for all q-held triangular
banks would therefore imply a universal linear bound for arbitrary
triangular banks. For example the conjectural sharp q-held bound
E W<=q-1 would imply E W_old<=2m-1, which is fully compatible with
the existing small ordinary maxima. The embedding does NOT refute
that sharp conjecture. It shows that the vertical-held condition
alone cannot avoid the general missing-edge geometry; proving it
would simultaneously solve that broader linear-mean obligation.

Any such result is still a random-WORD expectation uniform over the
input, not one fixed word with improved ordinary worst-case moves.
