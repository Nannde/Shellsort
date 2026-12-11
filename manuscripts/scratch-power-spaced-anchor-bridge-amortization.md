# Scratch：power-spaced dense anchors、sparse bridges 与 suffix-aware amortization

状态：未编号 theorem-design note，不是第 76 篇。

第 75 篇证明：若 \(m=\min P\)、\(N\ge C_A m\)，且整个 cumulative common image
满足

\[
\mathcal F_N^*(P)\le ANm,
\]

则 prefix 必须在 local band \([m,Q_A m]\) 中投入

\[
\Omega_A(\log m)
\]

个 gaps。因而在 \(\Theta(\log N)\) 个 constant-ratio scales 上逐层建立 uniform
softness，必然需要 \(\Omega(\log^2N)\) passes。

这并不排除所有 \(O(N\log N)\) 证明形式。当前所有已建立 no-go 之外，唯一已经能
写出完整 pass-budget 蓝图的候选是

\[
\boxed{
\text{power-spaced dense anchors}
+
\text{sparse transport bridges}
+
\text{suffix-aware amortization}.
}
\]

本 note 只把这个 survivor 写成严格接口，并证明四个基础事实：

1. dense anchors 的总 pass budget 强迫其 log-scales 可求和；
2. 任意 prefix common image 都含一个 footrule 为 \(\Omega(Nm)\) 的显式 dirty
   fixed permutation；
3. 若从 scale \(M\) 直接跳到最大 gap \(O(m)\) 的 suffix，则物理 transport 本身
   强迫 \(\Omega(NM/m)\) moves；
4. 整个问题精确归约为 suffix rescue radius，且任何动态势 certificate 必须支付
   真实 moves 并满足可望远镜 inequality。

本 note 不构造 bridge，不搜索完整 schedules，也不预先选择 entropy、\(L^p\)、
electrical 或 Fourier potential。

## 1. Anchor pass budget

设若干 strong mixing anchors 在 scales

\[
M_0>M_1>\cdots>M_J
\]

建立 cumulative soft bounds

\[
\mathcal F_N^*(P^{(j)})
\le
ANM_j.
\tag{1.1}
\]

假设对应 local bands

\[
[M_j,Q_A M_j]
\]

两两不交。第 75 篇立即给出

\[
\#\bigl(
P^{(j)}\cap[M_j,Q_A M_j]
\bigr)
\ge
c_A\log M_j.
\]

所以仅 anchor gaps 已经需要

\[
\boxed{
\Omega_A\left(
\sum_{j=0}^J\log M_j
\right)
}
\tag{1.2}
\]

个 distinct passes。

因此总 pass budget \(O(\log N)\) 必要地要求

\[
\boxed{
\sum_j\log M_j=O(\log N).
}
\tag{1.3}
\]

式 (1.3) 本身不唯一强迫某个 exact scale law，但排除了
\(\Theta(\log N)\) 个 polynomial-size anchors。最简单的可行形状是

\[
\log M_{j+1}
=
\theta\log M_j+O(1),
\qquad
0<\theta<1,
\]

即

\[
M_{j+1}\asymp M_j^\theta.
\tag{1.4}
\]

此时

\[
\sum_j\log M_j
=
O(\log M_0)
=
O(\log N),
\]

而 anchor 数只有

\[
J=O(\log\log N).
\]

所以“power-spaced”是当前最自然的 budget-closing choice，而不是已经证明的唯一
数列形式。

## 2. 每个 prefix 都含显式 \(\Omega(Nm)\) dirty fixed state

令 \(P\) 是任意非空 gap set，

\[
m=\min P,
\qquad
N\ge2m,
\qquad
m\ge2.
\]

把 positions 写成

\[
i=\ell m+r,
\qquad
0\le r<m.
\]

按 key

\[
\boxed{
i
\longmapsto
(\ell,-r)
}
\tag{2.1}
\]

排序 positions，并按该顺序赋 ranks，得到 permutation \(x^{\mathrm{rev}}_{P,m}\)。
它在每个长度 \(m\) 的完整 physical block 中反转 residue order。

### Lemma 2.1（block-reversal fixed witness）

上述 permutation 满足

\[
x^{\mathrm{rev}}_{P,m}
\in
\operatorname{Fix}(P)
=
\operatorname{Im}(T_P),
\tag{2.2}
\]

并且

\[
\boxed{
\mathcal F\bigl(x^{\mathrm{rev}}_{P,m}\bigr)
\ge
\frac18Nm.
}
\tag{2.3}
\]

### Proof

每个 \(p\in P\) 都满足 \(p\ge m\)。所以任意 generating edge

\[
i\prec i+p
\]

的 target block index 至少比 source block index 大一。Key (2.1) 先按 block
index 排序，因此所有 poset edges 都正确定向；同 block 内的 reverse residue order
不违反任何 relation。故 (2.1) 是 position poset 的 linear extension，得到 (2.2)。

写

\[
L=\left\lfloor\frac Nm\right\rfloor.
\]

前 \(L\) 个完整 blocks 各自把 ranks

\[
\ell m,\ldots,\ell m+m-1
\]

反向赋给同一组 physical positions。每个 block 的 footrule 恰为

\[
\sum_{r=0}^{m-1}|m-1-2r|
=
\left\lfloor\frac{m^2}{2}\right\rfloor.
\tag{2.4}
\]

因此

\[
\mathcal F\bigl(x^{\mathrm{rev}}_{P,m}\bigr)
\ge
L\left\lfloor\frac{m^2}{2}\right\rfloor.
\]

由 \(N\ge2m\)，

\[
L\ge\frac{N}{2m},
\qquad
\left\lfloor\frac{m^2}{2}\right\rfloor
\ge
\frac{m^2}{4},
\]

得到 (2.3)。\(\square\)

这个 witness 说明，prefix common image 很脏不是 reachability artifact：直接把
\(x^{\mathrm{rev}}_{P,m}\) 作为初始输入，整个 prefix 都 no-op。

## 3. 直接 power jump 的物理 transport barrier

一次 chain-adjacent swap 跨越 physical distance \(h\)，交换 positions
\(i,i+h\) 上的两个 values。两个 values 各移动距离 \(h\)。

### Lemma 3.1（single-swap footrule Lipschitz）

任意这种 swap 前后都有

\[
\boxed{
|\Delta\mathcal F|
\le
2h.
}
\tag{3.1}
\]

### Proof

对任一被交换 value \(v\)，函数

\[
p\longmapsto|p-v|
\]

是 \(1\)-Lipschitz，所以 position 改变 \(h\) 时，该 value 的 footrule contribution
改变至多 \(h\)。两个 values 相加得到 (3.1)。\(\square\)

### Corollary 3.2（bounded-gap suffix transport lower bound）

若一个 suffix 的全部 gaps 至多为 \(G\)，并把输入 \(x\) 变成 \(y\)，则其
successful moves 数 \(C_{\rm move}\) 满足

\[
\boxed{
C_{\rm move}
\ge
\frac{|\mathcal F(x)-\mathcal F(y)|}{2G}.
}
\tag{3.2}
\]

特别地，若该 suffix 完成排序，则

\[
C_{\rm move}
\ge
\frac{\mathcal F(x)}{2G}.
\tag{3.3}
\]

### Proof

沿全部 actual swaps 对 (3.1) 求和并使用 triangle inequality。排序输出的
footrule 为零，得到 (3.3)。\(\square\)

将 Lemma 2.1 应用于当前累计 prefix \(P\)：若

\[
\min P=M
\]

且此后直接只执行最大 gap

\[
G\le C m,
\qquad
m\ll M,
\]

则存在一个合法 prefix output 使 suffix moves 至少为

\[
\boxed{
\Omega_C\left(
\frac{NM}{m}
\right).
}
\tag{3.4}
\]

当 \(m=M^{1/2}\) 时，这是

\[
\Omega(NM^{1/2}),
\]

不能由 \(O(N\log N)\) 统一吸收。

因此 power-spaced anchors 之间不能直接跳跃。必须有一条 intermediate transport
ladder

\[
M>g_1>g_2>\cdots>g_s>m
\]

逐步降低最大可用 physical move distance。

第 75 篇同时说明，这些 bridge scales 不能各自建立 uniform common-image softness；
否则每一层重新支付 \(\Omega(\log g_i)\) local gaps，又回到
\(\Omega(\log^2N)\) passes。

## 4. Suffix rescue radius 是准确的剩余 worst-case 对象

固定完整严格递减 schedule

\[
w=(h_1,\ldots,h_p),
\qquad
h_p=1,
\]

并令

\[
P_k=\{h_1,\ldots,h_k\},
\qquad
P_0=\varnothing.
\]

定义 suffix move cost

\[
C_{\rm suf}^{(k)}(x)
=
C_{\rm move}
\bigl(
x;h_{k+1},\ldots,h_p
\bigr)
\]

以及 suffix rescue radius

\[
\boxed{
\mathcal R_k(w)
:=
\max_{x\in\operatorname{Fix}(P_k)}
C_{\rm suf}^{(k)}(x).
}
\tag{4.1}
\]

### Proposition 4.1（rescue necessity）

若完整 schedule 的 worst-case moves 至多 \(B_N\)，则对每个 \(k\)

\[
\boxed{
\mathcal R_k(w)\le B_N.
}
\tag{4.2}
\]

而且

\[
\mathcal R_0(w)
=
\max_x C_{\rm move}(x;w),
\tag{4.3}
\]

所以 \(k=0\) 时是精确等式。

### Proof

任取

\[
x\in\operatorname{Fix}(P_k).
\]

直接用 \(x\) 作为完整 schedule 的初始输入。前 \(k\) 个 passes 全部 no-op，状态
仍为 \(x\)，successful moves 全为零；完整成本正好等于
\(C_{\rm suf}^{(k)}(x)\)。对 \(x\) 取最大得到 (4.2)。当 \(k=0\) 时 fixed set
是全部 permutations，得到 (4.3)。\(\square\)

所以 surviving mechanism 不能声称 dirty fixed points “不会实际到达”。准确逃逸
只能是：

\[
\boxed{
\text{每个 dirty fixed point 都确实可达，但指定 future suffix 能统一低成本 rescue。}
}
\]

## 5. Exact Bellman potential 与非循环 certificate

对固定 suffix，定义 exact remaining-cost function

\[
\Phi_k^{\rm exact}(x)
=
C_{\rm move}
\bigl(
x;h_{k+1},\ldots,h_p
\bigr).
\tag{5.1}
\]

若

\[
x_k=F_{h_k}(x_{k-1}),
\qquad
\kappa_k=\kappa_{h_k}(x_{k-1}),
\]

则它满足 Bellman equality

\[
\boxed{
\kappa_k
+
\Phi_k^{\rm exact}(x_k)
=
\Phi_{k-1}^{\rm exact}(x_{k-1}).
}
\tag{5.2}
\]

这不是一个证明，因为计算或 upper-bound \(\Phi^{\rm exact}\) 与原成本问题等价；
但它固定了任何 suffix-aware potential 必须近似的对象。

### Theorem 5.1（time-dependent potential certificate）

设有非负 functions

\[
\Phi_k:S_N\to\mathbb R_{\ge0},
\qquad
0\le k\le p,
\]

并有 constants \(C,C_0\)，使对全部 states 与 passes

\[
\boxed{
\kappa_{h_k}(x)
+
\Phi_k(F_{h_k}x)
\le
CN+\Phi_{k-1}(x),
}
\tag{5.3}
\]

且

\[
\sup_x\Phi_0(x)
\le
C_0N\log N.
\tag{5.4}
\]

若 \(p=O(\log N)\)，则

\[
\max_x C_{\rm move}(x;w)
=
O(N\log N).
\tag{5.5}
\]

标准 comparisons 同样为 \(O(N\log N)\)。

### Proof

沿真实轨道对 (5.3) 求和：

\[
\sum_{k=1}^p\kappa_k
+
\Phi_p(x_p)
\le
CNp+\Phi_0(x_0).
\]

使用 \(\Phi_p\ge0\)、(5.4) 与 \(p=O(\log N)\)，得到 (5.5)。每 pass 的 unsuccessful
termination/chain overhead 至多 \(N-h_k<N\)，所以 comparison overhead 为
\(O(Np)=O(N\log N)\)。\(\square\)

更自然的 block 版本允许

\[
\boxed{
\sum_{k=a}^b\kappa_k
+
\Phi_b(x_b)
\le
CN(b-a+1)
+
\Phi_{a-1}(x_{a-1}).
}
\tag{5.6}
\]

这允许 bridge 前几趟暂时昂贵，而在 block 末端才实现足够大的 suffix-difficulty
下降。

一个合法 certificate 必须同时通过：

1. \(\Phi_0\) 对全部输入只有 \(O(N\log N)\) 的统一上界，不能给 dirty fixed
   points 预装 \(\Theta(N^2)\) 信用；
2. 从 \(\Phi_{k-1}\) 切换到 \(\Phi_k\) 的全部 credit change 已包含在
   (5.3)/(5.6)；
3. inequality 左侧支付真实 \(\kappa_k\)，而不是只证明某个 static norm 下降；
4. \(\Phi_k\) 可以依赖 future suffix，但不能依赖尚未知的输入最坏情形选择。

## 6. Pass-budget 已闭合的 surviving architecture

记第 74 篇类型的 dense anchor block 为

\[
\mathcal A_M
\subset[M,2M),
\qquad
M\in\mathcal A_M,
\qquad
|\mathcal A_M|=\Theta(\log M).
\]

选择

\[
M_{j+1}\asymp M_j^\theta,
\qquad
0<\theta<1,
\tag{6.1}
\]

并在两个 anchors 之间插入 sparse bridge

\[
\mathcal B_{M_j\downarrow M_{j+1}}.
\]

要求：

- bridge gaps 严格位于两个 anchor bands 之间；
- 每个 constant-ratio scale 只使用 \(O(1)\) 个 gaps；
- bridge length 为
  \[
  O\left(
  \log\frac{M_j}{M_{j+1}}
  \right);
  \]
- bridge 中间不声称任何
  \(\mathcal F_N^*(P_k)=O(Nh_k)\) uniform bound。

Anchor passes 总数满足

\[
\sum_j|\mathcal A_{M_j}|
=
O\left(\sum_j\log M_j\right)
=
O(\log N).
\tag{6.2}
\]

Bridge passes 总数 telescopes：

\[
\sum_j
|\mathcal B_{M_j\downarrow M_{j+1}}|
=
O\left(
\sum_j\log\frac{M_j}{M_{j+1}}
\right)
=
O(\log N).
\tag{6.3}
\]

所以 pass budget 确实闭合。唯一未知量是 worst-case bridge rescue cost。

## 7. Bridge theorem 的统一验收接口

对 \(M>m\)，定义 strong bridge cost

\[
\boxed{
\mathscr B_N(M,m)
:=
\sup_{x\in\operatorname{Fix}(\mathcal A_M)}
C_{\rm move}
\left(
x;
\mathcal B_{M\downarrow m}
\Vert
\mathcal A_m
\right).
}
\tag{7.1}
\]

若实际 cumulative prefix fixed set 比
\(\operatorname{Fix}(\mathcal A_M)\) 更小，则 (7.1) 是更强、但安全的目标。

### 正向目标

对某个固定 \(0<\theta<1\)，构造明确 anchors 与 bridges，并证明

\[
\boxed{
\mathscr B_N(M,M^\theta)
\le
CN\log M
}
\tag{7.2}
\]

uniformly in all relevant \(N,M\)。

更精细、可望远镜的形式是

\[
\mathscr B_N(M,m)
\le
CN
\left(
\log\frac{M}{m}
+
\log m
\right).
\tag{7.3}
\]

对 power-spaced scales，(7.3) 对 \(j\) 求和为 \(O(N\log N)\)。再加 top anchor
seed cost 与每 pass \(O(N)\) comparison overhead，即得到完整 fixed-gap
Shellsort worst-case \(O(N\log N)\) construction。这里若
\(M_0=\Theta(N)\)，则 \(\mathcal A_{M_0}\) 中每条 residue chain 的长度为
\(O(1)\)，故每个 top-anchor pass 的 moves 为 \(O(N)\)，其
\(\Theta(\log M_0)\) 趟 seed cost 确为 \(O(N\log N)\)。

### 负向目标

必须覆盖一类真正一般的 sparse bridges，例如证明

\[
\inf_{\substack{
|\mathcal B|=O(\log(M/m))\\
m<g<M
}}
\;
\sup_{x\in\operatorname{Fix}(\mathcal A_M)}
C_{\rm move}
\bigl(
x;\mathcal B\Vert\mathcal A_m
\bigr)
=
\omega(N\log M).
\tag{7.4}
\]

仅击败 dyadic ladder、单个 residue directive 或 finite bridge box，不满足负结果
门槛。

## 8. Canonical bridge pressure states

第 75 篇的 height-extension interface 提供 bridge theorem 的第一批解析压力测试。
但必须区分：

- 第 75 篇在 local gaps 不足时构造的 large-amplitude character wave；
- dense anchor \(\mathcal A_M\) 的 fixed set 中实际允许的 character amplitudes。

对具体 anchor，应先验证 profile

\[
z_r
=
\left\lfloor
K\cos\left(
\frac{2\pi sr}{M}+\phi
\right)
\right\rfloor
\tag{8.1}
\]

满足全部 anchor quotient constraints。一个始终安全的初始 family 是 binary/clipped
waves

\[
z_r\in\{0,1\},
\tag{8.2}
\]

因为任意 residue difference 至多 \(1\)，而所有 gap quotients 至少为 \(1\)。

对应 linear extension 是合法

\[
x_{M,s,\phi}
\in
\operatorname{Fix}(\mathcal A_M).
\]

对一个明确 bridge，第一轮解析问题只能是：

1. character frequency 是否被某个 pass 消除、alias 或转移到新 modulus；
2. 单 pass actual moves 与该 mode 的 suffix difficulty drop 是否可比较；
3. 同一 mode 在全部 threshold ideals 上能否一次统一收费；
4. mode splitting 后的总 credit 是否守恒，而非凭空增加；
5. 同一 wave 是否能在多个 bridge passes 反复产生大量 moves；
6. block 末端 dense anchor 是否消除此前已经定向的 modes。

在给出具体 bridge gaps 以前，不建立 generic Fourier/electrical energy library。势函数
应从这些 actual gap-sort transitions 反推，而不是先枚举 norm families。

## 9. 成篇门槛与止损

暂不建立第 76 篇。只有以下两类结果之一可以升格。

### 正结果

构造明确的 power-spaced anchors 与 sparse bridges，并证明 (7.2) 或 (7.3)。这将
与本 note 的 pass budget、Theorem 5.1 和 comparison transfer 合成完整
worst-case \(O(N\log N)\) Shellsort schedule。

### 负结果

构造参数化 adversary，并证明覆盖真正一般 sparse bridge class 的下界，如 (7.4)。
它必须排除 cross-scale reuse，而不只是某个 bridge template。

以下结果不足以成篇：

- 另一批 single-scale small-bias anchors；
- 改进第 74 篇的 \(16\log m\) 常数；
- 若干层 finite nested simulations；
- 只对随机 inputs 有效的 bridge；
- 一个未支付 actual moves 的 static energy；
- 对 dyadic bridge 的单 family failure；
- 新的 \(L^p\)、entropy 或 Orlicz potential 名称。

## 10. 当前路线结论

\[
\boxed{
\begin{array}{c}
\text{局部高密度、全局稀疏、尺度高度非均匀；}\\
\text{dense anchors power-spaced，sparse bridges 负责运输；}\\
\text{成本由 future-suffix difficulty 作 block amortization。}
\end{array}
}
\]

这不是所有逻辑可能证明形式的唯一性定理；它是当前全部已证明 no-go 之外，唯一已经
有完整 pass-budget、明确 worst-case object 和可验收 block inequality 的候选机制。

第一个具有这种结构理由的 family 已在未编号
[aligned dyadic quotient bridge laboratory](scratch-aligned-dyadic-quotient-bridge.md)
中固定：

\[
M=2^Lm,
\qquad
\mathcal B^{\rm dyad}_{M\downarrow m}
=(M/2,M/4,\ldots,2m).
\]

该 note 已证明 threshold heights 的 exact subgroup balancing、character routing 与
two-list actual-move accounting。[第 76 篇](76-haar-fiber-obstruction-to-nested-divisor-bridges.md)
随后构造 pure \(0/1\) Haar height-key permutation，证明第 \(q\) 趟实际产生

\[
\frac N4(2^{q-1}-1)
\]

moves，并推广到全部 mixed-radix nested-divisor bridges。结合本 note 的 footrule
transport interface，最终得到

\[
\mathscr B_N(M,m)
\ge
cN(M/m)^{1/3}-O(N).
\]

因此 aligned dyadic 与全部 nested-divisor bridges 已关闭，不再研究其 weighted
square-function upper bound。若继续本 survivor，只剩真正 nonnested、sheared 的
cross-scale transport。

后续第 77 篇进一步检查了第一个 nonnested laboratory：bounded-quotient Euclidean
remainder shear。虽然 fresh current-modulus bits 在单 cell内只有 \(O_A(N)\) cost，
原 top-modulus reflected principal semigroup ideal会跨 prefix生存，并在 bridge首次
穿过 \(\sqrt M\) 时强迫 \(\Omega_A(N\sqrt M)\) actual moves。因此
continued-fraction quotient word的 periodic、aperiodic 与任意 bounded variants也已
关闭；若继续本 survivor，bridge必须同时破坏 nested fibers与 top-modulus principal
ideals。

第 78 篇随后用 \(B=M^{1/20}\) 的 quotient-size三分法去掉 bounded 假设：两个巨大
quotient regimes由本 note 的 block-reversal transport直接收费，balanced regime由第
77 篇 principal box收费。因此所有下降穿过 \(\sqrt M\) 的 Euclidean remainder
bridges统一有 \(\Omega(NM^{1/20})\) rescue lower bound。这个结论不覆盖
\(m=M^\theta\)、\(\theta>1/2\) 的单次 shallow transitions。第 79 篇已用
wide-and-short Apéry staircase给出 \(I_R=\Omega(M^2/V)\)，再以
\(B=(M/m)^{1/5}\) 平衡三个 transport ratios，关闭全部 fixed-power shallow
Euclidean transitions。因此 power-spaced blueprint若继续，bridge geometry必须真正
破坏 Euclidean remainder recurrence；当前 theorem强度另留下
\(M/m=O((\log M)^5)\) 的 near-anchor尺度窗口。

这个 near-anchor窗口不能独自维持当前 dense-anchor architecture。若每个 transition都
满足 \(M_j/M_{j+1}\le C(\log M_j)^5\)，写 \(u_j=\log M_j\)，则把 \(u_j\) 从
\(\Theta(\log N)\) 降低一个固定比例需要
\(\Omega(\log N/\log\log N)\) 个 anchors；而第 75 篇在这段中的每个 strong
anchor都要求 \(\Omega(\log N)\) 个 local gaps。故 anchor passes总数至少为

\[
\Omega\left(\frac{(\log N)^2}{\log\log N}\right),
\]

与 \(O(\log N)\) budget矛盾。完整架构仍必须包含 super-polylog transitions。

第一个 genuinely non-Euclidean exact laboratory是
[CRT/lcm-accelerating divisor bridge](scratch-crt-lcm-accelerating-divisor-bridge.md)。
其 one-component Haar lemma最初留下 \(e_j=1\) endpoint；随后
[第 80 篇](80-component-entropy-obstruction-to-scale-sparse-crt-divisor-bridges.md)
同时切割全部旧 components，证明任意 effective stage都有同一个 prefix-fixed input满足

\[
\kappa_{M/d_j}
\ge
\frac N8(d_j-e_j)
\ge
\frac{Nd_j}{16}.
\]

所以 bounded-jump Fermat filler family在 full-lcm stage已经支付
\(\Omega(N\sqrt M)\)，无需递归 ideal DP；每个 fixed multiplicative band仅含
\(O(1)\) 个 effective denominators的 fixed-power CRT bridges也由某个
\(d\ge\exp(\Omega(\sqrt{\log M}))\) 的单 pass统一关闭。

当前 CRT survivor被严格压缩为：全部 lcm growth必须在 \(d=O(\log M)\) 时完成，因而
需要 \(\Omega(\log M/\log\log M)\) 个小 effective denominators密集集中在 top
physical window，随后才接 redundant fillers。不同 stages的 component-cut maxima不能
相加；下一步是真正的 scale-dense early-saturation same-orbit amortization，而不是
Fermat recursion、random-band search或一般 ideal-cut DP。

这个 survivor现已在未编号
[Chebyshev--lcm dense-burst note](scratch-chebyshev-lcm-dense-burst-bridge.md)
中固定为唯一显式 laboratory：

\[
D_L=\operatorname{lcm}(1,\ldots,L),
\qquad
M_L=D_L^2,
\qquad
m_L=D_L.
\]

Bridge先执行 denominators \(2,3,\ldots,L\)，再用 ordered divisors的 deterministic
\([2,4)\)-ratio filler到 \(D_L\)。全部 physical gaps含公共 factor \(m_L\)，归一化后
得到 length-\(D_L\) schedule \(\omega_L\)。Block-order lift证明任意 normalized input
都可成为合法 top-anchor-fixed bridge input，且成本精确放大 \(N/D_L\) 倍。

Binary position moment已经对同一个 dense-burst orbit给出 \(D_LL/4\) moves上界，所以
停止累计 component ideals；该界本身不覆盖 filler。第 81 篇现已用 late uncovered
prime的长度-\(D_L/p\) protected suffix同时实现 local components：对任意至少逐次翻倍的
divisor filler，first containing denominator满足 \(f_i>\exp(\sqrt{(\log2)L/32})\)，
并有同一个 prefix-fixed input在真实 pass支付
\(D_Lf_i/(32p^2)=\omega(D_LL)\) moves。故当前 greedy filler及整个
multiplicatively sparse suffix class关闭；新的 CRT survivor必须在 filler后半段继续
scale-dense地覆盖大素数。

未编号 `scratch-chebyshev-prime-power-cover-bridge.md` 随后实例化 first survivor：在
\([L,3L)\) 中为每个 maximal prime power加入显式 carrier denominator，再接 sparse
ordered-divisor tail。Cover lcm与 pass budget闭合，binary dense-plus-cover block仍为
\(O(D_LL)\)。但 carrier gap只位于新的 protected suffix边界；若 tail在更小 scales没有
重复包含同一 prime，local fiber会复活。Exact ledger在 \(L=8,16\) 找到这种 relapse并
构造 finite same-input actual witnesses。尚无参数化 lower bound，故不建立第 82 篇；
one-time-cover family仍未被参数化关闭。若沿 prime-fiber extinction寻求正向 theorem，
下一修复必须改成 multiscale repeated prime coverage。

未编号 scratch-chebyshev-quadratic-prime-refresh-bridge.md 已给出比“每个几何尺度重复
全部 primes”更稀疏的精确修复。对每个 \(p\le L\)，restricted refresh denominators满足

\[
LF_{p,k}^2
\le
F_{p,k+1}
<
3LF_{p,k}^2.
\]

关键算术输入是删除完整 \(p\)-layer后 \(D_L/P_p\) 的 ordered divisors统一 3-dense。
每 prime只需 \(O(\log L)\) 次 refresh，结合
\(\pi(L)=O(L/\log L)\) 与 geometric backbone，完整 sorted union仍为 \(O(L)\)
passes且相邻 denominator ratio小于 \(4\)。对每个 current stage \(v\)，执行前的最近完整
\(P_p\)-cover满足

\[
\frac{v}{F_p(v)^2}<3L.
\]

任意长度 \(B=D_L/F_p(v)\) 的 protected suffix在 gap \(D_L/v\) chains中的全部
position-pair slots至多为 \(D_Lv/(2F_p(v)^2)<3D_LL/2\)，不要求
\(F_p(v)\mid v\)。因此 Report 81型 pure prime或 composite-local-gcd component
single-pass witness已被 uniform压回 \(O(D_LL)\)。这不是完整 bridge upper theorem：
gcd-one directed Apéry ideals、多个 individually \(O(D_LL)\) stages的 same-orbit
accumulation与 full permutation multilevel congestion仍开放。Finite refreshed ray
ledger仍大，不能被当作 actual lower bound；本轮仍不建立第 82 篇。

后续未编号 scratch-chebyshev-quadratic-refresh-binary-orbit.md 已冻结 denominator
schedule并建立最后一个 binary gate。若 \(A_j\) 是第 \(j\) 趟后的 global binary
inversion deficit，则

\[
A_{j-1}-A_j=h_j\kappa_j,
\qquad
C_{\rm move}^{01}
=
\frac1D\left[
d_1A_0+\sum_{j<s}(d_{j+1}-d_j)A_j
\right].
\]

累计 semigroup fixedness又给安全 checkpoint upper bound
\[
A_j
\le
\sum_{\substack{1\le t<D\\t\notin S_j}}(D-t).
\]
Checker现分别记录 canonical reflected-principal single-stage area与指定 input的完整 Abel
orbit。\(L\le16\) finite principal、nested-refresh staircase及 \(L\le4\) exact maximum均未
达到渐近成篇门槛；full hole-mass Abel certificate也尚未证明 \(O(D_LL)\)。所以下一步只
剩增强 actual checkpoint控制或构造长期 Abel plateau的显式 binary input，在此之前不进入
full-permutation multilevel potential。
