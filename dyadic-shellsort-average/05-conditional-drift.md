# 5. 条件抽样、动态好趟与加权势函数

组内按降序揭示增量。每趟先用已揭示的历史计算条件分布，再按剩余候选数判断能否应用参考漂移。组末用加权势函数汇总这些条件估计。

## 引理 5.1：单调概率质量的整除界

设奇数集合是一段有限的连续奇数 $g_i=g_0+2i$，其概率 $p_i$ 关于 $i$ 非降。对每个奇数 $d$，满足 $d\mid g_i$ 的下标构成公差为 $d$ 的等差数列。对其中每个下标，若从它开始向右、长度为 $d$ 的区段完整，则 $p_i\le d^{-1}\sum_{j=i}^{i+d-1}p_j$。这些区段两两不交；至多最后一个区段不完整，该项单独用 $p_{\max}$ 界住。因此

\[
\mu(d\mid g)\le\frac1d+p_{\max}.\tag{5.1}
\]

特别地，在参考均匀区间 $G_T$ 的 $n=T/2$ 个奇数中，模 $d$ 的每个剩余类至少出现 $n/d-1$ 次，所以

\[
w_T(d)\ge\frac1d-\frac2T.\tag{5.2}
\]

## 引理 5.2：降序抽样的精确条件分布

从 $n$ 个有序元素中均匀抽取 $k$ 个。已知最大的 $j$ 个之后，其余 $m=k-j$ 个元素是其下方 $n_j$ 个总体元素中的均匀 $m$ 元子集，因为每个可能的剩余子集都唯一地补全为一个与已知历史一致的原始样本。下一个最大元素下标 $i\in\{0,\ldots,n_j-1\}$ 的条件概率恰为

\[
\frac{\binom{i}{m-1}}{\binom{n_j}{m}},\tag{5.3}
\]

该概率随 $i$ 非降，最大点质量为 $m/n_j$。在固定原始输入的模型下，当前状态由此前执行的增量唯一确定，因此也可用 (5.3) 处理当前状态上的下一趟。

## 引理 5.3：可测的好趟及坏事件的概率

考虑尺度 $h\ge H$ 上完整的 $k$ 元样本组，其总体大小精确为 $n=\lceil h/2\rceil\ge h/2$。固定整数 $L_0\ge2$，记 $A_0=L_0k$，$P=2A_0+1$，并假设 $h>2A_0(2A_0+1)$。对第 $j+1$ 趟（此时剩余 $m=k-j$ 个样本），若

\[
n_j\ge\left\lfloor\frac{mn}{A_0}\right\rfloor,\tag{5.4}
\]

则称这一趟为**好趟**，其余为坏趟。这个分类由已揭示的增量决定。门槛在上述尺度条件下为正，因此好趟的最大点质量满足

\[
\frac m{n_j}
\le\frac{A_0}{n-A_0/m}
\le\frac{A_0}{n-A_0}
\le\frac{2A_0}{h-2A_0}
\le\frac{2A_0+1}{h}=\frac Ph.\tag{5.5}
\]

第三个不等号使用 $n=\lceil h/2\rceil\ge h/2$，最后一步使用 $h\ge2A_0(2A_0+1)$。

第 1 趟总是好趟。对 $j\ge1$，最后揭示的下标 $n_j$ 是整个样本中第 $m+1$ 小的元素。若 $n_j<B_m=\lfloor mn/A_0\rfloor$，总体最前面的 $B_m$ 个位置中至少有 $m+1$ 个样本。将标签均匀随机地分配给样本，固定的 $r=m+1$ 个标签全落在该初始段内的概率为

\[
\frac{(B_m)_r}{(n)_r}\le(B_m/n)^r.
\]

当 $B_m<r$ 时该概率为零。对标签子集取并，得到

\[
\Pr(\text{第 }j+1\text{ 趟为坏趟})
\le\binom{k}{m+1}\left(\frac m{L_0k}\right)^{m+1}.
\]

令 $E$ 为全组 $k$ 趟都是好趟的事件，则

\[
\Pr(E^c)\le p_{\rm bad}:=
\sum_{m=1}^{k-1}\binom{k}{m+1}\left(\frac m{L_0k}\right)^{m+1}.\tag{5.6}
\]

当 $m=1$ 时，坏趟仍要求至少两个样本落在初始段内。$E$ 由本组的随机子集决定，独立于入组状态。逐趟使用 (5.3) 时，条件是当时已经揭示的增量历史。

## 引理 5.4：每个好趟历史上的二元漂移

设 $D=2^b$，$b\ge20$，偶数 $T\ge D$，且 $h\ge H\ge T$。取 $\epsilon\in(0,1/2)$、$\zeta\in(0,1)$ 与 $\eta>0$，使得

\[
\frac{DP}{H}+2(1+\epsilon)\frac DT\le\epsilon.\tag{5.7}
\]

在好趟上，由 (5.1) 与 (5.5)，对奇数 $d$ 有 $\mu(d\mid g)\le1/d+P/h$。对 $3\le d\le D$，条件 (5.7) 逐项保证

\[
\mu(d\mid g)\le(1+\epsilon)(1/d-2/T)
\le(1+\epsilon)w_T(d).\tag{5.8}
\]

对 $d<2h$，则有 $\mu(d\mid g)\le\lambda/d$，其中 $\lambda=1+2P$。

对同一个二元入口 $y$，由 (4.3a) 的上界以及 $g<2h$，

\[
\mathbb{E}_\mu M(S_gy)\le(1+\zeta)\,\mathbb{E}_\mu A_g+\frac{h^2}{2\zeta},
\qquad
\mathbb{E}_\mu A_g=\frac12\sum_{d\ge3\text{ 奇}}\mu(d\mid g)\Phi_d .
\]

对低分母部分使用 (5.8)，并利用 $\Phi_d\ge0$ 扩展到参考分布的全部分母，得到上界 $(1+\epsilon)\,\mathbb{E}_{q\sim\mathrm{Unif}(G_T)}A_q$。对参考趟联用 (4.3a) 的下界、$q<2T$ 和 (3.4)，得到

\[
\mathbb{E}_{q}A_q
\le\frac{1}{1-\zeta}\Big[(1-\delta)M+4\delta T^4+\frac{T^2}{2\zeta}\Big].
\]

高分母部分由 (4.8) 控制在 $aM+128\lambda hm$ 以内。合并两部分和线性项误差，记 $c=(1+\zeta)(1+\epsilon)/(1-\zeta)$、$\kappa=128\lambda(1+\zeta)$，有

\[
\mathbb{E}_\mu M(S_gy)
\le c\Big[(1-\delta)M+4\delta T^4+\frac{T^2}{2\zeta}\Big]
+(1+\zeta)aM+\kappa hm+\frac{h^2}{2\zeta}.
\]

由 $m\le\sqrt M$ 和 Young 不等式，$\kappa hm\le\eta M+\kappa^2h^2/(4\eta)$。再由 $h\ge H$ 将参考尺度的常数项写成 $h^2$ 的倍数，得到

\[
\mathbb{E}[M(S_gy)\mid\text{past}]
\le rM(y)+\beta h^2,\tag{5.9}
\]

其中

\[
\begin{aligned}
r&=c(1-\delta)+(1+\zeta)a+\eta,\\
a&=16\lambda(4b+10)/2^b,\\
\beta&=c\big(4\delta T^4+T^2/(2\zeta)\big)/H^2+1/(2\zeta)+\kappa^2/(4\eta),\\
c&=(1+\zeta)(1+\epsilon)/(1-\zeta),\qquad\kappa=128\lambda(1+\zeta),\\
\delta&=1/2-1/T.
\end{aligned}
\]

数组长度满足 $N\ge2h\ge2T$，可在各入口阈值上应用参考漂移。令 $\mathcal F_j$ 为入组前的历史及组内前 $j$ 趟揭示的历史，$Q_j$ 为此时的排列能量。所有阈值共用 $\mathcal F_j$ 下的条件增量分布。取 $r\le\rho<1$、$2\beta\le K$，由 (3.5) 对阈值求和得到

\[
\mathbb{E}[Q_{j+1}\mid\mathcal F_j]
\le\rho Q_j+K N h^2\quad\text{（好趟上）},\tag{5.10}
\]

在坏趟上使用逐点单调性 $Q_{j+1}\le Q_j$。

## 引理 5.5：带噪声的加权势函数

固定入组状态及此前的历史，记 $Q_0$ 为入口能量。令 $\nu_j$ 为前 $j$ 趟中好趟的个数，取 $V_j=\rho^{-\nu_j}Q_j\ge0$。下一趟的类型由 $\mathcal F_j$ 决定。好趟上权重乘以 $\rho^{-1}$，由 (5.10) 控制加性项。坏趟上权重固定，且 $V_{j+1}\le V_j$。两种情形都满足

\[
\mathbb{E}[V_{j+1}\mid\mathcal F_j]
\le V_j+\rho^{-k}KNh^2.
\]

迭代条件期望，得到

\[
\mathbb{E}V_k\le Q_0+k\rho^{-k}KNh^2.\tag{5.11}
\]

在事件 $E$ 上有 $\nu_k=k$，从而 $Q_k=\rho^kV_k$；在 $E^c$ 上有 $Q_k\le Q_0$。于是直接按事件拆分，并利用 $V_k\ge0$，得到

\[
\begin{aligned}
\mathbb{E}[Q_k\mid\text{entry}]&\le
\rho^k\mathbb{E}[V_k\mathbf{1}_E\mid\text{entry}]
+Q_0\Pr(E^c\mid\text{entry})\\
&\le(\rho^k+p_{\rm bad})Q_0+kKNh^2.\tag{5.12}
\end{aligned}
\]

各组独立抽样，所以 $\Pr(E^c\mid\text{entry})$ 仍由 (5.6) 控制。
