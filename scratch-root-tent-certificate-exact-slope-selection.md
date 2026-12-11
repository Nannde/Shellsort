# Exact slope selection for the full proved tent certificate

2026-10-14. Root works alone after section355. This removes arbitrary
slope trials from the nonlinear source test. It maximizes the explicit
protected-pair lower of354/355 over ALL positive integer tent slopes for
fixed period/target atom. It does not maximize actual whole-word cost,
close paid fibers or prove a universal optimum. No Lean verification.

Fix any actual word stage with q, a global period d, k=gcd(q,d), D=d/k>=2,
Q0=q/k and t=-Q0invmodD. Keep every genuine earlier gap and its one or
two shift set T_g from355. For a positive integer a define

    C(a)=min floor(c_g/s),
    c_g=floor((g-1)/d),

over all old(g,s),s in T_g, with s>0 and c_g<a(D-s). Empty minimum is
infinity. Admission of positive b is exactly b<=C(a). The set of active
constraints only grows with a, so C(a) is NONINCREASING. Protected finite
certificate requires aD>Q0 and N>=8k aD², and charges

    L(a,b)=floor(bD/(a+b)), lower=N L(L+1)/(4D).

Put a0=floor(Q0/D)+1. If 8k a0D²>N or C(a0)=0, there is no positive
integer slope pair satisfying these certificate prerequisites. Otherwise
ALL feasible a>=a0 obey b<=C(a)<=C(a0). Since b/(a+b) increases with b
and decreases with a, the largest possible L is achieved with a=a0 and
the largest allowed b (with the finite saturation convention below).
No search at a>a0 can increase this proved lower.

For a fixed a0 the exact saturation level is

    b_sat=a0(D-1), L=D-1.

Indeed bD/(a0+b)<D for every finite b, and it is at least D-1 precisely
when b>=a0(D-1). Hence choose

    b0=min(C(a0),a0(D-1)), treating infinity as no restriction,
    Lmax=floor(b0D/(a0+b0)).

This finite original source ATTAINS the maximum certificate over all
allowed positive integer a,b. The convention when the prefix gives no
b constraint must use b_sat, rather than arbitrarily truncating to b=a0
and losing a factor approaching four in the pair lower. The saturation
does not enlarge Vbar=k a0D², because F(u)<=a0D for every b.

For k=1 this establishes completeness of the single minimal-a search for
the354 PROVED pair certificate, once all periods and targets are included.
For every k it supplies the same exact selection with old cross-class
constraints retained. It does NOT establish that minimal a maximizes
actual target moves: other slopes may have extra inversion partners not
included in the protected subset. Neither the selected source nor the
whole source family represents arbitrary original inputs.

For example with empty old prefix and q=1, a0=1, any D>=2 and N>=8D²,
take b=D-1. All colors u0..D-1 enter the linear side and the source gives
the certificate N(D-1)/4. This is still within the ordinary quadratic
reverse-input maximum; it is a source lower, not a new unrestricted
Shellsort complexity theorem.
