# Actual mixing gates and a surviving common-period obstruction

Independent continuation, 2026-10-11. New files only: the registered max-cone,
same-input reserve, and their verifiers are unchanged. The results below are
local affine-class statements. They do not establish an all-input upper bound
or a full-word upper bound with mixing passes.

## 1. Conserved-selector sorting is nonexpansive in the incoming keys

Let `S_q(v)` denote the conserved-sum periodic canonical fold, allowing real
periodic keys and equal values in a reference vector. The applications below
have `gcd(q,d)=1`. For a nonunit gap the same argument applies cycle by cycle,
with each cycle's own conserved sum. If `v,u` are two vectors on the same period,
then

\[
\|S_q(v)-S_q(u)\|_\infty\le\|v-u\|_\infty.
\tag{MG1}
\]

This is a statement about the actual conserved-selector outputs, not an
assumption that sorting residues at a fixed torus cut is nonexpansive.

To prove it, use the whole-line numerical inputs `X_i=i+v_(i mod d)` and
`Y_i=i+u_(i mod d)`. Let both raw numerical error caps be at most `V`. An
inversion partner is at physical distance at most `2V`. In a stable complete
q-chain sort a token's displacement is q times its outgoing-minus-incoming
inversion count, hence is also at most `2V`. The output value at position `i`
therefore depends only on inputs within `4V` of `i`.

Restrict both arrays to the same sufficiently long finite interval and execute
the same complete q-pass. In its protected interior both outputs coincide with
their periodic stable sorts. Each finite chain's sorted order statistics are
nonexpansive for the sup norm, proving MG1 there, and hence on a whole protected
period. Equal reference keys cause no issue: stable ties make no inversion
exchanges, and output values are independent of the labeling of equal keys.

The periodic output preserves the torus multiset and the period sum. These
conditions select the unique nondecreasing bi-infinite q-chain sequence: moving
the output index by one changes the period sum by `dq`, including when some
consecutive values coincide. Thus the periodic stable output in this argument
is exactly the conserved-sum canonical fold. Crossings of a torus cut change its
residue ordering and conserved selector together; the finite protected-interior
argument already handles those changes.

## 2. Exact unit-residue folding of a symmetric triangle

For dyadic `d>=4`, put

\[
f_a=\min(a,d-1-a)-(d-2)/4,\qquad v^*_a=q f_a.
\]

The reference keys can be real and can have ties. They have mean displacement
zero. For odd `s=q mod d`, define

\[
g=\max\{\gcd(s-1,d),\gcd(s+1,d)\}.
\]

Then the exact fold has energies

\[
E(v^*)=q^2d(d^2-4)/48,\qquad
E(S_q(v^*))=q^2d(g^2-4)/48.
\tag{MG2}
\]

Proof. In q-chain coordinates, write `t=s^(-1) mod d`. The two half-arms have
phase progressions with coefficients `t+1` and `t-1`. One coefficient has gcd
two with d; the other has gcd g. A half-arm has d/2 vertices. Thus the first
progression visits every point of a two-grid once, while the other visits every
point of a g-grid g/2 times. Their offsets differ by one modulo d.

The sorted phase multiset repeats every g, with g entries per repeat: g/2
two-grid entries and g/2 coincident entries at the intervening g-grid point.
Its gaps give a mean-zero triangular displacement profile of period g in the
q-chain index, with slopes `+q,-q` and the same two flat-height connecting edges
as f. Rotation or reversal does not change energy. Its g-period squared norm is
`q^2 g(g^2-4)/48`; multiply by d/g to obtain MG2.

For `s` different from `+1,-1`, one has `g<=d/2`, and the exact reference energy
ratio is strictly below one quarter. The residue `s=3` or `s=5` has g=4 and
ratio `12/(d^2-4)`. The largest remaining conductor is g=d/2, attained by
`s=d/2 +/-1`; its ratio tends to one quarter, rather than to zero.

## 3. A uniform actual triangle-cone contraction

Let v be an actual integer affine vector, of mean zero, with

\[
\|v-v^*\|_\infty\le qd/128.
\tag{MG3}
\]

No unimodality or reflection of the perturbation is required. Since
`E(v*)>=q^2d^3/64`, its Euclidean perturbation norm is at most
`sqrt(E(v*))/16`. MG1 and the Euclidean triangle inequality give

\[
\frac{E(S_q(v))}{E(v)}
\le\left(\frac{16g/d+1}{15}\right)^2.
\tag{MG4}
\]

In particular:

- every odd unit residue different from `+1,-1` gives `E_out<=9E_in/25`;
- `g<=d/4` gives `E_out<=E_in/9`;
- `g=4,d>=64` gives `E_out<=4E_in/225`.

These are actual canonical-fold energy contractions on the stated cone, uniform
as d grows. They are not contractions for arbitrary affine vectors.

For the reflected source at scale M and a gap `q=M-d+s`, its distance from
`qf` is at most `d^2/4-1`. Hence `q>=32d` suffices for MG3. This includes the
fitting high-scale source regime. Rotating the triangle's residue origin gives
the same result by translation equivariance.

## 4. A broader gap-three bound with retained positive and negative gaps

Suppose `q=3 mod d`, an incoming affine vector has retained `P=1 mod d`
sortedness and `H=-1 mod d` sortedness, and w is its complete q-output. Gap-order
preservation and q-sortedness give

\[
-P\le w_{a+1}-w_a\le H,\qquad w_{a+3}-w_a\ge-q.
\]

Set `z_a=(w_a+w_(a+1)+w_(a+2))/3`. Then

\[
-q/3\le z_{a+1}-z_a\le H,
\qquad \|w-z\|_\infty\le K:=\max(P,H).
\tag{MG5}
\]

For any mean-zero periodic polygon with derivative in `[-B,A]`,

\[
\int_0^d z(x)^2\,dx\le
\frac{d^3}{12}\left(\frac{AB}{A+B}\right)^2.
\tag{MG6}
\]

Here is a proof rather than a shape assumption. If its range is R, every
interior value interval is traversed upwards and downwards. Its occupation
measure therefore dominates `(1/A+1/B)` times Lebesgue measure on the range.
With `t=1/A+1/B`, the range satisfies R<=d/t. About its range midpoint the
second moment is at most `dR^2/4-tR^3/6`; the zero mean can only reduce it. This
expression increases up to R=d/t, where it equals `d^3/(12t^2)`. Equality is the
asymmetric triangle with slopes A and -B.

The polygon interpolating the discrete z has integral squared norm
`E(z)-sum(delta z)^2/6`. Consequently MG5–MG6 give the actual output bound

\[
\sqrt{E(w)}\le
\frac{Hq}{3H+q}\frac{d^{3/2}}{\sqrt{12}}
+\max(H,q/3)\sqrt{d/6}+K\sqrt d.
\tag{MG7}
\]

This bound does not assume that the output remains a triangle or remains
unimodal.

For example, if `d>=512`, `P,H,q<=17M/16`, and the incoming energy is at least
`M^2d^3/128`, then

\[
E(w)\le(7/8)E(v).
\tag{MG8}
\]

One exact conservative check uses `sqrt(12)>=24/7`, `sqrt(128)<=23/2`, and
`1+1/sqrt(6)<=3/2`. The norm ratio in MG7 is at most
`2737/3072+1173/(64d)<=91103/98304<93/100`, whose square is below 7/8.

The input-energy premise is substantive. A pointwise-close asymmetric triangle
with falling slope M, rising slope between M/2 and M, and falling length at
least d/3 supplies it with suitable perturbation margin. The weaker arm floor
alone in the previous same-input reserve does not automatically supply this
specific numerical energy threshold. No such stronger actual-orbit tracking
premise is assumed here.

## 5. A nontrivial residue can preserve a growing true period

The condition `s != +/-1 mod d` is insufficient for a mixing assertion over all
inputs. Set `g=d/2` and `s=g+1`. Use the reflected source of period g, represented
as two repeated periods in a d-window. For `q=M-g+1`, the gap has residue s
modulo d but residue one modulo g. Its output remains g-periodic.

As M/g grows, `E_out/E_in` tends to one. For instance, old positive
normalization `M+1` gives decrement g and bounds inversion spans by g squared.
For M sufficiently larger than g squared, chain inversions have distance less
than g. Using at most g squared inversions per g-period gives energy loss at
most `2M g^4`, while incoming energy is at least `M^2g^3/64`. Thus the relative
loss is at most `128g/M`, which tends to zero. This is an actual affine input,
but it is outside the d-scale triangle cone MG3.

More strongly, inserting one such apparent mixing gap per band into a positive
central mesh leaves every regular gap congruent to one modulo g. It merely
refines that positive mesh; maximum decrements do not increase. The established
same-input core/cone/tent proof at true period g therefore still gives a
growing-period reserve. Alternatively replace a regular gap in its central
window by this residue and keep the exact phase cardinality: the same proof at
period g applies.

This is a statement about legal mixed-residue words and their actual coherent
period, not a new certification of every static selection property after an
arbitrary modification of a word. It shows what a temporal hypothesis must at
least address: destruction of growing common conductors, rather than naming
one residue different from `+1,-1` at a larger advertised modulus.

## Independent exact audit

`verify_agent_affine_mixing_gate_61.py` passed:

- 254 ideal folds with ties and the exact MG2 identity;
- 338 integer affine cone folds, including reflected sources and perturbed
  inputs, with MG1 and MG4 checked exactly;
- 14 finite-array protected-interior checks against both periodic selectors,
  including real reference keys with ties and torus-cut crossings;
- 10 asymmetric gap-three inputs at d=512 and d=1024, checking MG5–MG8;
- four hidden-period examples, with exact output equal to two repeats of the
  true-period fold.

The asymmetric diagnostic energy ratios range from about 0.00012 to 0.0402.
The hidden-period decimal ratios round to one; their exact fractions, which are
strictly below one, are retained in the audit. These finite values illustrate
the proved local formulas and are not full-word upper bounds. Seed:
`2026101121`. Audit: `scratch-agent-affine-mixing-gate-audit-61.json`.
