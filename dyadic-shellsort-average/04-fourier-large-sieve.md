# 4. Fourier 恒等式与受限大筛

## 引理 4.1：有限二元偏差的精确表示

设数组共有 $z$ 个 0。将位置平移到 $[-z,N-z-1]$，并将零指示函数向左延拓为 1、向右延拓为 0。以有序数组的零指示函数 $\mathbf{1}_{i<0}$ 为基准，定义偏差

\[
f_i=\mathbf{1}_{\text{位置 }i\text{ 为0}}-\mathbf{1}_{i<0}.
\]

$f$ 有有限支撑且 $\sum_i f_i=0$。负坐标上的非零值为 $-1$，非负坐标上的非零值为 1。记 $m=\#\{i:f_i=1\}=\#\{i:f_i=-1\}$，由 0 的位置矩公式得

\[
M(y)=\sum_i if_i=\sum_i|i||f_i|\ge m^2.\tag{4.1}
\]

最后一个不等式成立，是因为 $m$ 个互异非负位置之和至少为 $m(m-1)/2$，而 $m$ 个互异负位置的绝对值之和至少为 $m(m+1)/2$。

对 $0\le r<g$，令 $b_r=\sum_{i\equiv r\pmod g}f_i$。在基准状态下，同余链 $r+gt$ 的 0 占据 $t<0$ 的位置。由引理 3.1 中的延拓论证，$S_g$ 将该链变为阶跃，并保持链内相对基准的 0 个数差 $b_r$。排序后 0 恰占据 $t<b_r$ 的位置。

该剩余类相对基准状态的位置矩变化，可以写成有向整数和

\[
\sum_{t=0}^{b_r-1}(r+gt)
=rb_r+\frac g2b_r(b_r-1),\tag{4.2}
\]

当 $b_r<0$ 时，约定该和为 $-\sum_{t=b_r}^{-1}$，同一多项式依然成立。记 $A_g=\frac g2\sum_r b_r^2$，则

\[
M(S_gy)=A_g+\ell_g,
\quad \ell_g=\sum_r(r-g/2)b_r,
\quad |\ell_g|\le\frac g2\sum_r|b_r|\le\frac g{\sqrt2}\sqrt{A_g}.\tag{4.3}
\]

最后一步用 Cauchy–Schwarz 不等式：$\sum_r|b_r|\le\sqrt{g\sum_rb_r^2}=\sqrt{2A_g}$。对任意 $\zeta>0$，由 Young 不等式 $\frac g{\sqrt2}\sqrt{A_g}\le\zeta A_g+\frac{g^2}{8\zeta}$，得到双边估计

\[
(1-\zeta)A_g-\frac{g^2}{8\zeta}
\le M(S_gy)
\le(1+\zeta)A_g+\frac{g^2}{8\zeta}.\tag{4.3a}
\]

记 $e(t)=\exp(2\pi it)$，$F(\theta)=\sum_i f_i e(i\theta)$。由有限几何级数的正交性，

\[
\sum_{a=0}^{g-1}|F(a/g)|^2
=g\sum_r b_r^2.
\]

由于 $F(0)=0$，有 $A_g=\frac12\sum_{a=1}^{g-1}|F(a/g)|^2$，于是式 (4.3) 等价于

\[
M(S_gy)=\frac12\sum_{a=1}^{g-1}|F(a/g)|^2+\ell_g.\tag{4.4}
\]

令 $\Phi_d=\sum_{1\le a<d,(a,d)=1}|F(a/d)|^2\ge0$。每个 $a/g\in(0,1)$ 约分后唯一归入一个满足 $d\mid g$、$d>1$ 的分母 $d$。对任意有限支撑的奇数增量分布 $\mu$ 取期望，得到

\[
\mathbb{E}_\mu M(S_gy)
=\frac12\sum_{d\ge3\text{ 奇}}\mu(d\mid g)\Phi_d
+\mathbb{E}_\mu\ell_g.\tag{4.5}
\]

固定二元入口 $y$ 后，$\Phi_d$ 由该入口确定。分布 $\mu$ 对 Fourier 项的影响由整除概率 $\mu(d\mid g)$ 给出。

## 定理 4.2（Montgomery–Vaughan 大筛）

设有限频率集合 $\Theta\subset\mathbb{R}/\mathbb{Z}$ 中任意两点的圆周距离至少为 $1/L$，$I$ 是含 $s$ 个连续整数的位置区间，$a_i$ 为复系数。则

\[
\sum_{\theta\in\Theta}\left|\sum_{i\in I}a_i e(i\theta)\right|^2
\le(s+L)\sum_{i\in I}|a_i|^2.\tag{4.6}
\]

频率至少有两点时，记最小圆周距离为 $\delta$。[MV73, Theorem 1] 的系数为 $s+\delta^{-1}$，由 $\delta^{-1}\le L$ 即得 (4.6)。单个频率的情形直接用 Cauchy–Schwarz 不等式。

## 引理 4.3：二元偏差的受限大筛

设 $L\ge2^{42}$ 是 2 的幂，令 $z_L=\log_2(2L)$。对引理 4.1 中的同一个 $f$ 以及上述频率集合，有

\[
\sum_{\theta\in\Theta}|F(\theta)|^2
\le32z_L M+16Lm.\tag{4.7}
\]

**证明。** $M=0$ 时 $f=0$，(4.7) 成立。以下令 $s=\sqrt M\ge1$，按位置把 $f$ 分段，用 Minkowski 不等式合并各段的 $\ell^2(\Theta)$ 范数。

1. **核心段** $|i|\le L$：共 $2L+1$ 个位置，至多 $2m$ 个非零系数。由 (4.6)，核心段的范数平方至多为 $(3L+1)2m\le8Lm$。
2. **壳层**：其余位置分为 $R<|i|\le2R$，其中 $R=L2^j,j\ge0$。设该壳层中有 $a_R$ 个非零系数。分别对正、负两侧各含 $R$ 个整数的区间使用 (4.6)，再利用 $R+L\le2R$ 与 $\sqrt{a_+}+\sqrt{a_-}\le\sqrt{2a_R}$，得到该壳层的范数至多为 $2\sqrt{Ra_R}$。此外 $a_R\le2R$，且 $\sum_R Ra_R\le M$。
3. **近壳层** $R\le s$：由 $a_R\le2R$ 和二进半径的几何级数，范数之和至多为 $2\sqrt2\sum R\le4\sqrt{2M}$。
4. **中壳层** $s<R\le Ls$：半径按 2 倍增长，个数至多为 $\log_2L+1=z_L$。由 Cauchy–Schwarz 不等式，范数之和至多为 $2\sqrt{z_L M}$。
5. **远壳层** $R>Ls$（合并处理）：支撑满足 $|i|>Ls$，故 $\sum|f_i|\le M/(Ls)$。圆周间距保证 $|\Theta|\le L$，所以尾部范数至多为 $\sqrt L M/(Ls)=\sqrt{M/L}$。

非核心部分的范数总和不超过

\[
\left(4\sqrt2+2\sqrt{z_L}+L^{-1/2}\right)\sqrt M.
\]

由 $z_L\ge43$ 和 $L^{-1/2}\le2^{-21}$ 得 $4\sqrt2+L^{-1/2}<6<2\sqrt{z_L}$，故非核心部分的范数平方至多为 $16z_LM$。用 $(u+v)^2\le2u^2+2v^2$ 合并核心与非核心两部分，即得 (4.7)。□

## 引理 4.4：高分母部分的总预算

固定 $D=2^b$，$b\ge20$。设奇数增量分布 $\mu$ 支撑在 $[h,2h)$ 上，并且对所有奇数 $d<2h$ 有 $\mu(d\mid g)\le\lambda/d$。则

\[
\frac12\sum_{d>D\text{ 奇}}\mu(d\mid g)\Phi_d
\le aM+128\lambda hm,
\quad a=\frac{16\lambda(4b+10)}{2^b}.\tag{4.8}
\]

**证明。** 按 $d\in[R,2R)$ 分组，其中 $R=2^j,j\ge b$。两个不同的本原分数在圆周上的距离至少为 $1/(dd')>1/(4R^2)$：它们的差以及跨越 1 的补差都具有非零的整数分子，而约分保证没有重复。因此可以取 $L=4R^2\ge2^{42}$。由 (4.7)，该组乘以权重 $\lambda/(2R)$ 后至多为

\[
\frac{16\lambda(2j+3)}{2^j}M+32\lambda Rm.
\]

只有 $R<2h$ 的组具有非零权重，这些组的半径之和小于 $4h$。又因为

\[
\sum_{j=b}^{\infty}\frac{2j+3}{2^j}=\frac{4b+10}{2^b},
\]

分别对两项求和即得 (4.8)。首组从 $R=D$ 开始，因为 $D$ 为偶数，该组的奇分母均严格大于 $D$。□
