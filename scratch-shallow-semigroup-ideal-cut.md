# Shallow truncated semigroup ideal cuts

状态：未编号 theorem-finding note。局部 shallow ideal-cut theorem 与完整
terminal-anchor三分法均已升格为第 79 篇；本 note保留较展开的 construction discovery。

## 1. 问题与本 note 的结论

考虑 Euclidean cell

\[
U=aV+R,
\qquad
a\ge1,
\qquad
0<R<V,
\qquad
\gcd(U,V)=1,
\tag{1.1}
\]

以及 top cutoff \([0,M)\)。令

\[
S=\langle U,V\rangle
\]

并记 \(\operatorname{Id}_M(S)\) 为所有满足

\[
z_{r+g}\le z_r
\qquad
(g\in S,\ r+g<M)
\tag{1.2}
\]

的 \(0/1\) profiles。对 next remainder gap \(R\)，定义

\[
I_R(z)
=
\sum_{b=0}^{R-1}
\#\left\{
r<s<M:
r\equiv s\equiv b\pmod R,
\ z_r=0,
\ z_s=1
\right\}
\tag{1.3}
\]

与极值

\[
\boxed{
\mathcal J_M(U,V;R)
:=
\max_{z\in\operatorname{Id}_M(S)} I_R(z).
}
\tag{1.4}
\]

第 77 篇的 reflected principal ideal 在 \(M\ll V^2\) 时只直接给出
\(\Omega((M/V)^3)\) 级 area。本 note 构造另一类显式 ideal，并证明：

\[
\boxed{
\mathcal J_M(U,V;R)
\ge
\frac{M^2}{131072(A+1)^2V}
}
\tag{1.5}
\]

只要

\[
1\le a\le A,
\qquad
48(A+1)
\le
\left\lfloor\frac MV\right\rfloor
\le V.
\tag{1.6}
\]

所以对 aligned cutoff \(N=KM\)，第 77 篇的 exact identity立刻给出

\[
\boxed{
\kappa_R(x_z^{(M)})
\ge
\frac{1}{131072(A+1)^2}
N\frac MV.
}
\tag{1.7}
\]

这正是 fixed balanced quotients 下所需的 shallow lower bound。

证明不使用 antichain apices 的 union。更直接的 witness 是一个分块常数的
Apéry staircase boundary；它在每个 strip 中自动保留 private zeros，因而完全绕开
union pollution。

## 2. 唯一 Apéry 坐标

因为

\[
\gcd(V,R)=\gcd(U,V)=1,
\]

每个整数 \(r\) 都有唯一表示

\[
\boxed{
r=bV+cR,
\qquad
b\in\mathbb Z,
\qquad
0\le c<V.
}
\tag{2.1}
\]

确实，\(c\) 由

\[
cR\equiv r\pmod V
\]

唯一决定，随后

\[
b=\frac{r-cR}{V}.
\]

令

\[
\mathcal D_M
=
\left\{
(b,c):
0\le c<V,
\ 0\le bV+cR<M
\right\}.
\tag{2.2}
\]

则 (2.1) 给出 \(\mathcal D_M\) 与 cutoff residues \(\{0,\ldots,M-1\}\)
之间的双射。

在不发生 \(c\)-wrap 时，三个方向精确写成

\[
\begin{array}{rcl}
+V&:&(b,c)\longmapsto(b+1,c),\\
+U&:&(b,c)\longmapsto(b+a,c+1),\\
+R&:&(b,c)\longmapsto(b,c+1).
\end{array}
\tag{2.3}
\]

当 \(c=V-1\) 时，canonical reduction给出

\[
\begin{array}{rcl}
+U&:&(b,V-1)\longmapsto(b+a+R,0),\\
+R&:&(b,V-1)\longmapsto(b+R,0).
\end{array}
\tag{2.4}
\]

定义 shear coordinate

\[
f(b,c)=b-ac.
\tag{2.5}
\]

非 wrap 的 \(+V,+U,+R\) 分别使 \(f\) 变为

\[
f+1,
\qquad
f,
\qquad
f-a.
\tag{2.6}
\]

这把 prefix legality 与 next-gap crossing分离成一维 threshold问题。

## 3. Exact staircase-legality lemma

### Lemma 3.1

设整数序列

\[
\tau_0\ge\tau_1\ge\cdots\ge\tau_{V-1}
\tag{3.1}
\]

并满足 cyclic drop bound

\[
\tau_0-\tau_{V-1}\le U.
\tag{3.2}
\]

对 \((b,c)\in\mathcal D_M\) 定义

\[
\boxed{
z_{bV+cR}
=
\mathbf1_{\{b-ac\le\tau_c\}}.
}
\tag{3.3}
\]

则

\[
z\in\operatorname{Id}_M(\langle U,V\rangle).
\tag{3.4}
\]

### Proof

沿 \(+V\)，target shear coordinate为 \(f+1\)。若 target bit为一，则

\[
f+1\le\tau_c
\Longrightarrow
f\le\tau_c,
\]

所以 source bit也为一。

沿非 wrap 的 \(+U\)，shear coordinate不变。若 target bit为一，则

\[
f\le\tau_{c+1}\le\tau_c,
\]

故 source bit为一。

在 \(c=V-1\) 的 wrap edge上，由 (2.4) 可知 target shear coordinate为

\[
f+U.
\]

若 target bit为一，则

\[
f+U\le\tau_0
\Longrightarrow
f\le\tau_0-U\le\tau_{V-1},
\]

其中最后一步正是 (3.2)。所以 wrap source也为一。生成元 \(U,V\) 的
relations均合法，transitive closure遂给出 (3.4)。\(\square\)

这个 lemma 是 private-zero audit 的关键。只要选择一个合法的全局 \(\tau_c\)，
所有 zero endpoints 都相对于最终 witness定义；不会发生另一个 principal component
后来把它们改成一的现象。

## 4. 分块常数 Apéry staircase

记

\[
L=\left\lfloor\frac MV\right\rfloor
\tag{4.1}
\]

并取

\[
\boxed{
p
=
\left\lfloor
\frac{L}{8(a+1)}
\right\rfloor.
}
\tag{4.2}
\]

在 (1.6) 下，\(p\ge6\)。又因 \(L\le V\)，有 \(2p\le V\)。

把 \(c\)-axis切成 full strips

\[
kp\le c<(k+1)p,
\qquad
0\le k<q,
\qquad
q=\left\lfloor\frac Vp\right\rfloor,
\tag{4.3}
\]

以及一个可能不足 \(p\) 的 terminal strip。若

\[
c_0=p\left\lfloor\frac cp\right\rfloor
\tag{4.4}
\]

是当前 strip的左端，定义

\[
\boxed{
\tau_c
=
-\left\lfloor\frac{c_0U}{V}\right\rfloor.
}
\tag{4.5}
\]

这是分块常数、整体非增的整数序列。最后一个 strip的起点 \(c_*<V\)，所以

\[
\tau_0-\tau_{V-1}
=
\left\lfloor\frac{c_*U}{V}\right\rfloor
<U.
\tag{4.6}
\]

Lemma 3.1 因而证明 (3.3)、(4.5) 定义了一个合法
\(\langle U,V\rangle\)-ideal。

固定 full strip起点 \(c_0=kp\)。令

\[
\ell_0
=
-\left\lfloor\frac{c_0R}{V}\right\rfloor.
\tag{4.7}
\]

因为 \(U=aV+R\)，对 \(c=c_0+t\)、\(0\le t<p\)，有

\[
\tau_c+ac
=
-\leftlfloor\frac{c_0U}{V}\right\rfloor
+a(c_0+t)
=
\ell_0+at.
\tag{4.8}
\]

所以在该 strip内，固定 \(b\) 的 next-\(R\) chain bits精确为

\[
\boxed{
z_{bV+(c_0+t)R}
=
\mathbf1_{\{b\le\ell_0+at\}}.
}
\tag{4.9}
\]

也就是说，它们不是 approximate mechanical words，而是 exact single-crossing words。

## 5. 每个 strip 的 private pairing rectangle

定义

\[
n_-=left\lceil\frac p3\right\rceil,
\qquad
n_+=\left\lfloor\frac{2p}{3}\right\rfloor.
\tag{5.1}
\]

在 strip \(c_0\le c<c_0+p\) 中选择所有整数 \(b\) 满足

\[
\boxed{
\ell_0+a(n_--1)+1
\le b\le
\ell_0+an_+.
}
\tag{5.2}
\]

对每个这样的 \(b\)，令

\[
n(b)=left\lceil\frac{b-\ell_0}{a}\right\rceil.
\tag{5.3}
\]

则

\[
n_-\le n(b)\le n_+.
\tag{5.4}
\]

由 (4.9)，该固定 \(b\)-chain 在 strip内精确具有

\[
\underbrace{0,\ldots,0}_{n(b)}
\underbrace{1,\ldots,1}_{p-n(b)}.
\tag{5.5}
\]

在计数这些 pairs之前，必须核对所有 rectangle points确实位于 cutoff domain。
对任意 \(c\)，允许的最小 \(b\) 是

\[
\ell_c
=
\left\lceil-\frac{cR}{V}\right\rceil
=
-\left\lfloor\frac{cR}{V}\right\rfloor.
\tag{5.6}
\]

该 column含至少 \(L\) 个整数点。因此其最大允许 \(b\) 至少为

\[
\ell_c+L-1.
\tag{5.7}
\]

当 \(c=c_0+t\)、\(0\le t<p\) 时，

\[
\ell_c\le\ell_0,
\qquad
\ell_c\ge\ell_0-t.
\tag{5.8}
\]

式 (5.2) 的下端严格大于 \(\ell_0\)，故高于所有 column lower boundaries。
另一方面，其上端至多为

\[
\ell_0+\frac{2ap}{3}.
\]

由 \(p\le L/(8(a+1))\)，

\[
\frac{2ap}{3}+p
<L.
\tag{5.9}
\]

结合 (5.7)--(5.8)，所有选中 \(b\) 在整个 strip内都低于 column upper
boundaries。因此 (5.5) 中的每个位置都是合法 cutoff residue。

同一 \(b\) 与两个 indices \(t<t'\) 对应的位置差为

\[
\bigl(bV+(c_0+t')R\bigr)
-
\bigl(bV+(c_0+t)R\bigr)
=(t'-t)R>0.
\tag{5.10}
\]

所以每个 zero--one choice都是 (1.3) 中真正的 same-\(R\) pair。

式 (5.2) 中的 \(b\) 数量为

\[
a(n_+-n_-+1)
\ge
\frac p4
\tag{5.11}
\]

（\(p\ge6\)）。每条选中 chain又至少有 \(p/3\) 个 zeros与 \(p/3\)
个 ones。保守地说，每个 full strip贡献至少

\[
\boxed{
\frac{p^3}{64}
}
\tag{5.12}
\]

个 pairs。

不同 strips使用不相交的 canonical \(c\)-intervals；不同 \(b\) 又由 (2.1) 唯一。
因此上述 pairs两两不同。这里没有对不同 ideals 取 union，也没有重复收费。

## 6. Shallow ideal-cut theorem

### Theorem 6.1（Apéry-staircase shallow cut）

在 (1.1) 与 (1.6) 下，存在显式

\[
z\in\operatorname{Id}_M(\langle U,V\rangle)
\]

满足

\[
\boxed{
I_R(z)
\ge
\frac{VL^2}{32768(A+1)^2}
\ge
\frac{M^2}{131072(A+1)^2V}.
}
\tag{6.1}
\]

### Proof

取 (4.5) 的 staircase witness。由 Lemma 3.1，它是合法 ideal。因为 \(2p\le V\)，

\[
q=\left\lfloor\frac Vp\right\rfloor
\ge
\frac{V}{2p}.
\tag{6.2}
\]

由 Section 5 的 disjoint private rectangles，

\[
I_R(z)
\ge
q\frac{p^3}{64}
\ge
\frac{Vp^2}{128}.
\tag{6.3}
\]

又因

\[
\frac{L}{8(a+1)}\ge6,
\]

有

\[
p
=
\left\lfloor\frac{L}{8(a+1)}\right\rfloor
\ge
\frac{L}{16(a+1)}
\ge
\frac{L}{16(A+1)}.
\tag{6.4}
\]

代入 (6.3) 得第一个 lower bound。最后，\(L\ge1\) 时

\[
\frac MV<L+1\le2L,
\]

所以

\[
VL^2\ge\frac{M^2}{4V},
\]

得到第二个 lower bound。\(\square\)

这个 theorem证明了原先猜测的

\[
\mathcal J_M(U,V;R)
\gtrsim_A
\frac{M^2}{V}
\tag{6.5}
\]

而且不需要额外的 \(V/R\) lower bound；\(R\) 只需满足 Euclidean cell 的
\(0<R<V\) 与 coprimality。

## 7. Exact actual-move consequence

令 \(N=KM\)。第 77 篇已经证明，对任意 legal height-bit profile，

\[
\kappa_R(x_z^{(M)})
=
K I_R(z)
=
\frac NM I_R(z).
\tag{7.1}
\]

因此 Theorem 6.1 给出

\[
\boxed{
\kappa_R(x_z^{(M)})
\ge
\frac{1}{131072(A+1)^2}
N\frac MV.
}
\tag{7.2}
\]

若

\[
V\asymp M^\theta,
\qquad
\frac12<\theta<1,
\]

且 \(a\le A\) 固定，则

\[
\kappa_R(x_z^{(M)})
=
\Omega_A\left(NM^{1-\theta}\right)
=
\omega(N\log M).
\tag{7.3}
\]

这已经关闭 balanced fixed-quotient shallow cell本身。Witness由同一个合法
height-key permutation给出；top anchor与此前 Euclidean prefix均为 no-op，当前
真实 \(R\)-pass单独支付 (7.2)。

## 8. 与 large-quotient transport 的局部组合

Theorem 6.1 的常数只以 \((a+1)^{-2}\) 退化。因此可以不固定 quotient bound。
令

\[
B=L^{1/3}.
\tag{8.1}
\]

- 若 \(a\ge B\)，第 78 篇 scale-\(U\) block-reversal transport给出
  \(\Omega(NB)-O_{A_0}(N)\)；
- 若 \(a<B\)，且 \(L\) 足够大，则 staircase box满足其 nonempty条件，并由
  (7.2) 给出
  \[
  \kappa_R
  \ge
  cN\frac{L}{B^2}
  =
  cNL^{1/3}.
  \]

所以任何满足

\[
L=\frac MV=M^\varepsilon
\tag{8.2}
\]

的 internal shallow cell，无论当前 quotient是否 bounded，都有

\[
\boxed{
\mathscr B_N(M,m)
\ge
cN M^{\varepsilon/3}-O_{A_0}(N).
}
\tag{8.3}
\]

这里甚至没有使用 \(V/R\) boundedness；unit remainder与其他小 \(R\) cells也由同一
staircase witness处理。

## 9. 完整 bridge theorem 的 terminal interface

局部 ideal-cut theorem 需要放进完整

\[
\mathcal A_M
\Vert
g_1,\ldots,g_s
\Vert
\mathcal A_m
\tag{9.1}
\]

量词中。需要显式固定 terminal matching condition，例如

\[
g_s\le C_0m
\tag{9.2}
\]

或使用第 74 篇实际 anchor band

\[
\mathcal A_m\subset[m,Q_0m)
\tag{9.3}
\]

并把 \(g_s/m\) 很大的情形交给最后一次 block-reversal transport。

在 (9.2) 下，可以取 bridge最后一个 internal cell

\[
U=g_{s-2},
\qquad
V=g_{s-1},
\qquad
R=g_s.
\]

设 \(D=M/m\) 且取 \(B=D^{1/4}\)。则：

1. \(a\ge B\) 时，\(U\to V\) transport给出 \(\Omega(NB)\)；
2. \(V/R\ge B\) 时，\(V\to R\) transport给出 \(\Omega(NB)\)；
3. 两者都小于 \(B\) 时，
   \[
   V<BR\le BC_0m,
   \qquad
   L=\frac MV\ge\frac{D}{BC_0},
   \]
   而 \((a+1)^2=O(B^2)\)，故 staircase给出
   \[
   \kappa_R
   \ge
   cN\frac{D}{B^3}
   =
   cND^{1/4}.
   \]

因此在 terminal comparability (9.2) 下，固定 power jump \(D=M^{1-\theta}\)
已得到

\[
\boxed{
\mathscr B_N(M,m)
=
\Omega\left(ND^{1/4}\right)
=
\omega(N\log M).
}
\tag{9.4}
\]

第 79 篇使用第 74 篇的 exact band \(\mathcal A_m\subset[m,2m)\)，增加
\(g_s/m\) terminal transport case，并取 \(B=D^{1/5}\)。它逐项处理了 suffix最大
gap、terminal softness subtraction、\(s=0,1,2\) endpoints与严格递减 anchor band，
最终对全部 fixed-power shallow Euclidean transitions给出
\(\Omega(ND^{1/5})\) lower bound。

## 10. Exact diagnostics

工具
[shell_sort_euclidean_shear_bridge.py](../../tools/shell_sort_euclidean_shear_bridge.py)
新增

```text
--shallow-cell M,U,V
```

接口。它直接构造 (4.5) 的 bits，检查 \(U,V\)-legality，计算 exact
\(I_R\)，并核对其不低于 Section 5 的 printed private-box count。它不搜索 gaps、
不枚举 adversaries，也不把有限数据用于证明 asymptotic theorem。

回归包含 \(a=1,2,3\) 的三个 shallow cells。一个可复现实例是

```text
python -B tools/shell_sort_euclidean_shear_bridge.py \
  --shallow-cell 13100,212,131 --blocks 2
```

其输出包括

```text
legal_for_cell=true
strip_width=6
staircase_area=795
proof_area_lower_bound=252
moves=1590
```

当前工具 SHA-256 为
`6194C915ADF6A32E91E819A0E2194F03808F9E8D1393023D26674666CDDDBD61`。

## 11. 当前路线决定

本轮已经判定最初的局部二分：

\[
\boxed{
\text{shallow truncated semigroup poset 确实保留 }
\Omega_A(M^2/V)
\text{ next-remainder ideal cut。}
}
\tag{11.1}
\]

因此不应转向 shallow rescue upper bound。第 79 篇已经把 Section 9 的 terminal
interface全部量词化；power-spaced anchors 的 Euclidean remainder survivor现已关闭。

概念上，正确机制不是

\[
\text{antichain-packed principal ideals},
\]

而是

\[
\boxed{
\text{one global Apéry staircase}
+
\text{many disjoint private crossing rectangles}.
}
\tag{11.2}
\]

它正是“矮而宽”的 truncated poset geometry：每个 strip只高 \(\Theta(L)\)，但有
\(\Theta(V/L)\) 个 strips；每个贡献 \(\Theta(L^3)\)，总计
\(\Theta(VL^2)=\Theta(M^2/V)\)。
