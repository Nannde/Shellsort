# A same-entry periodic obstruction to deterministic sparse-band contraction

2026-10-27. This is a positive obstruction result for the main
derandomization route. It is not a lower bound for arbitrary complete
Shellsort words. It proves that a single deterministic odd band with
o(log h) selected gaps cannot have the uniform §518 constant contraction
on every ordinary Fix(H,H+1) entry.

## SB1. Simultaneous Dirichlet approximation

Let m gaps g_1,...,g_m lie in [h,2h), and choose a prime

    P in [h/32,h/16]

for sufficiently large h. Put Q=floor(P^(1/m))-1. Divide the m-torus
into Q^m equal boxes and consider the P points

    j (g_1/P,...,g_m/P) mod 1,   0<=j<P.

When Q^m<P, two points share a box. Their nonzero difference k<P then
satisfies

    ||k g_i/P|| <=1/Q,       i=1,...,m.                 (SB1)

If the selected band also has finitely many supplied entry parents,
include those gaps in the target list; replacing m by m+O(1) changes
none of the asymptotics. If gcd(k,P)>1, let L=P/gcd(k,P)>=2 be the
actual orbit length; all triangular variance formulas below remain
uniform for every L>=2. With P prime, every nonzero k is coprime.

## SB2. Periodic rank input holding every selected gap

For 0<=r<P define

    f_r=||kr/P||,
    A=floor(hQ/4),
    v_r=P floor(A f_r/P)-mu,
    mu=sum_r floor(A f_r/P).

Use a periodic source on length N multiple of P:

    X_{qP+r}=qP+r+v_r.                              (SB2)

The residues of X modulo P are r-mu, hence all X positions have
distinct integer ranks after the harmless common translation. For any
selected g_i, (SB1) gives

    |f_{r+g_i}-f_r|<=||kg_i/P||<=1/Q,
    |v_{r+g_i}-v_r|<=A/Q+P<=h/4+P<h.                  (SB3)

Therefore (X_{s+g_i}>X_s) at every physical site. The actual complete
g_i insertion pass is inert. The same holds for H and H+1 if those two
gaps are included in the Dirichlet target list, so this is a genuine
ordinary Fix(H,H+1) entry. Any preceding fixed word containing only the
same supplied gaps is also inert; the state is reachable without a free
order.

## SB3. Large actual displacement energy

The triangular grid variance is, for orbit length L>=2,

    Var_r(f_r)=(L^4+2L^2-3)/(48L^4),   L odd,
    Var_r(f_r)=1/48+1/(6L^2),            L even,

so Var(f)>=1/48. Centering and floor rounding give

    std(v)>=A/sqrt(48)-P/2.                            (SB4)

Since P<=h/16 and Q>=2, this is a positive constant times hQ. Thus

    Var_r(v_r)=Omega(h^2Q^2).                          (SB5)

Let D=max_r|v_r| and take a finite length N multiple of P with
N>=8D+4P and N>2max_i g_i. All selected passes are already inert, so
there is no dynamic propagation light cone. The zero mean displacement
and the distinct residue classes modulo P imply that the bi-infinite
raw rank of X_i is exactly X_i. At finite sites at distance at least2D
from both ends, all raw values that could affect that rank are still
present, so rank standardization has the same exact displacement v_r.
At least N/2 sites lie in complete central periods. The actual ordinary
displacement quadratic moment is therefore

    E_input energy >= c N h^2 Q^2                    (SB6)

for an absolute c>0. This is one actual numeric input, not an average
over independently chosen inputs.

## SB4. Consequence for a claimed deterministic row contraction

Suppose a deterministic selected band G_h of m gaps were claimed to obey,
on every ordinary entry holding H,H+1 and the supplied parent gaps,

    E_after <=(1-delta) E_before + C N h^2,            (SB7)

with fixed delta>0,C. On the periodic input SB2 every selected pass is
inert, so E_after=E_before. Equations SB5--SB6 contradict SB7 whenever

    c delta Q^2>C.                                   (SB8)

Hence Q is bounded by a constant depending only on delta,C. Since
Q=floor(P^(1/m))-1, this forces

    m >= log P / log(Q+2)=Omega(log h).                (SB9)

The conclusion is only about simultaneous one-row deterministic
contraction. It does not lower-bound a full schedule: later bands may
act on the periodic source, and a schedule may use a different nonlocal
potential. It does show that selecting o(log h) odd gaps per scale cannot
directly derandomize §518's constant drift, even on the real ordinary
Fix(H,H+1) entry class.

The construction also explains the high-denominator obstacle in the
low-denominator note: a sparse selected set leaves a high-frequency
periodic mode invisible to every selected pass.
