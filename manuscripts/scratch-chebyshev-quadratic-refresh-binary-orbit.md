# Scratch: quadratic-refresh binary same-orbit gate

状态：未编号 binary-orbit laboratory，不是第 82 篇。本文冻结
scratch-chebyshev-quadratic-prime-refresh-bridge.md 的 denominator schedule，不增加
coverage、不搜索 gaps，也不启动 generic ideal optimizer。目标是精确区分 canonical
single-stage directed cuts与同一个 binary orbit上的 Abel-weighted accumulation。

此前尚未证明完整 binary worst-case为 \(O(D_LL)\)。第 30--36 节现在给出一个
formulaic cyclic prime-fan family，并证明它在同一个 actual orbit上达到
\(\Omega(D_LL^2)\)。因此 frozen quadratic-refresh schedule的 binary gate已经负向
关闭；前面的 upper-renewal问题不再是该 schedule的必要下一步。

## 1. Frozen schedule and binary rescue quantity

继续固定

\[
D=D_L=\operatorname{lcm}(1,\ldots,L).
\tag{1.1}
\]

把 quadratic-refresh schedule的全部 denominators递增写成

\[
2=d_1<d_2<\cdots<d_s=D,
\qquad
h_j=\frac D{d_j}.
\tag{1.2}
\]

这里已经包含 dense saturation、initial carriers、全部 quadratic refreshes、geometric
backbone与 terminal denominator。本文不再修改这组 \(d_j\)。

对任意 \(b^{(0)}\in\{0,1\}^D\)，递归定义

\[
b^{(j)}=F_{h_j}b^{(j-1)}.
\tag{1.3}
\]

完整 binary rescue quantity为

\[
\boxed{
\mathcal C_L^{01}
:=
\max_{b^{(0)}\in\{0,1\}^D}
\sum_{j=1}^s
\kappa_{h_j}^{01}(b^{(j-1)}).
}
\tag{1.4}
\]

准确的正向目标是

\[
\boxed{
\mathcal C_L^{01}=O(DL).
}
\tag{1.5}
\]

这个 maximum只沿一个真实动态 orbit计费，不相加逐 stage ideals。

## 2. Exact binary inversion-drop equality

定义全局 binary inversion deficit

\[
A(b)
=
\#\{i<k:b_i=1,\ b_k=0\}.
\tag{2.1}
\]

一次 successful distance-\(h\) binary swap把 endpoints \((1,0)\) 交换。对每个
intermediate position：

- bit为 \(0\) 时，左 endpoint与它之间的一次 inversion消失；
- bit为 \(1\) 时，它与右 endpoint之间的一次 inversion消失；
- endpoints本身的一次 inversion也消失。

区间外任意 position只看见同一对 endpoint bits，交换前后与这两个 endpoints的 inversion
总数不变。

所以每次 successful swap使 \(A\) 精确下降

\[
\boxed{h.}
\tag{2.2}
\]

Gap-\(h_j\) stable chain sort的 moves就是该 pass执行的 successful adjacent-chain
swaps数。令

\[
A_j=A(b^{(j)}).
\tag{2.3}
\]

逐趟得到 exact Bellman equality

\[
\boxed{
A_{j-1}-A_j
=
h_j\kappa_{h_j}^{01}(b^{(j-1)}),
}
\tag{2.4}
\]

也就是

\[
\boxed{
\kappa_{h_j}^{01}
=
\frac{A_{j-1}-A_j}{h_j}
=
\frac{d_j}{D}(A_{j-1}-A_j).
}
\tag{2.5}
\]

这不是估计，也不依赖 semigroup relaxation。

## 3. Exact Abel identity

Terminal gap为 \(1\)，所以 \(A_s=0\)。对 (2.5) 做离散 Abel summation：

\[
\begin{aligned}
C_{\rm move}^{01}(b^{(0)})
&=
\frac1D
\sum_{j=1}^s
d_j(A_{j-1}-A_j)
\\
&=
\frac1D
\left[
d_1A_0
+
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)A_j
\right].
\end{aligned}
\tag{3.1}
\]

因此

\[
\boxed{
C_{\rm move}^{01}
=
\frac{d_1A_0}{D}
+
\frac1D
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)A_j.
}
\tag{3.2}
\]

初始项满足

\[
A_0\le\frac{D^2}{4},
\qquad
d_1=2,
\qquad
\frac{d_1A_0}{D}\le\frac D2.
\tag{3.3}
\]

所以全部困难集中在 actual checkpoint profile的 Abel--Carleson sum

\[
\boxed{
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)A_j.
}
\tag{3.4}
\]

式 (3.2) 同时解释了两个误导性坐标：

1. 单趟 ray-hole mass不记录该 pass结束后真正留下的 \(A_j\)；
2. direct value-pair multiplicity不记录 denominator increments怎样对 residual deficit收费。

## 4. Pointwise checkpoint condition and its boundary

一个足够条件是对所有 inputs与 checkpoints证明

\[
\boxed{
A_j\le C\frac{D^2}{d_j}=CDh_j.
}
\tag{4.1}
\]

代入 (3.2) 得

\[
C_{\rm move}^{01}
\le
\frac D2
+
CD
\sum_{j=1}^{s-1}
\frac{d_{j+1}-d_j}{d_j}.
\tag{4.2}
\]

Quadratic-refresh schedule有 \(s=O(L)\) 且 \(d_{j+1}/d_j<4\)，故右侧为
\(O(DL)\)。也可把 bounded ratios的相对 increments按
\(\log(d_{j+1}/d_j)\) 分组。

但 (4.1) 不是一般 \(h_j\)-sorted word的自动结论。不同 residue chains可以分别全为
\(1\) 与全为 \(0\)，仍然 \(h_j\)-sorted，却保留 \(\Theta(D^2)\) global inversions。
所以必须利用完整 prefix，而不能只利用最后一个 gap。

违反 (4.1) 也不自动判负。必要且充分的 binary upper目标仍是

\[
\boxed{
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)A_j
=
O(D^2L).
}
\tag{4.3}
\]

## 5. A uniform semigroup-hole checkpoint certificate

第 \(j\) 趟结束后，preservation/retraction interface保证实际 word同时 fixed by

\[
S_j=\langle h_1,\ldots,h_j\rangle.
\tag{5.1}
\]

若 distance \(t\in S_j\)，则所有合法 endpoints满足

\[
b_x^{(j)}\le b_{x+t}^{(j)}.
\tag{5.2}
\]

所以任意 inversion distance必须是 \(S_j\cap[1,D)\) 的 hole。定义 full checkpoint
hole mass

\[
\mathsf H_j
=
\sum_{\substack{1\le t<D\\t\notin S_j}}
(D-t).
\tag{5.3}
\]

于是对同一个实际 orbit统一有

\[
\boxed{
A_j\le\mathsf H_j.
}
\tag{5.4}
\]

结合 binary weight bound \(A_j\le D^2/4\)，令

\[
U_j=\min\left\{\frac{D^2}{4},\mathsf H_j\right\}.
\tag{5.5}
\]

Abel identity给一个真正 uniform 的完整 binary upper certificate：

\[
\boxed{
\mathcal C_L^{01}
\le
\frac D2
+
\frac1D
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)U_j.
}
\tag{5.6}
\]

它与此前 cumulative ray certificate不同：

- ray certificate在 stage \(j+1\) 只看 \(h_{j+1}\)-ray上的 holes；
- (5.6) 直接 upper-bound actual checkpoint inversion deficit \(A_j\)；
- 对不同 stages求和是安全的，因为每个 \(U_j\) uniform控制同一 orbit的对应 checkpoint。

但 \(\mathsf H_j\) 仍可能远大于可同时实现的 ideal inversion mass。若 (5.6) 大，只说明这个
upper certificate不够强，不能推出 binary lower bound。

## 6. Gate A: canonical reflected-principal diagnostic

对 target stage \(j\)，令此前 semigroup为 \(S_{j-1}\)，并定义

\[
z_x^{\rm prin}
=
\mathbf 1_{\{D-1-x\in S_{j-1}\}}.
\tag{6.1}
\]

若 \(v-u\in S_{j-1}\) 且 \(z_v^{\rm prin}=1\)，则

\[
D-1-u
=
(D-1-v)+(v-u)
\in S_{j-1},
\tag{6.2}
\]

故

\[
\boxed{
z^{\rm prin}\in\operatorname{Id}(S_{j-1}).
}
\tag{6.3}
\]

把它转成普通 ascending binary word时取

\[
b_x^{\rm prin}=1-z_x^{\rm prin}.
\tag{6.4}
\]

于是 earlier gaps全部 no-op，而 target pass的真实 binary moves精确为

\[
\boxed{
\kappa_{h_j}^{01}(b^{\rm prin})
=
I_{h_j}(z^{\rm prin}).
}
\tag{6.5}
\]

Checker对每个 stage只计算这个唯一 principal，不优化 translated principals、unions、
thresholds或 generic max cuts。Gate A记录

\[
\frac{I_{h_j}(z^{\rm prin})}{DL},
\tag{6.6}
\]

并可选择一个指定 target，把同一个 prefix-fixed word继续跑完整 suffix。Single-stage
area与 full-orbit total必须分开报告。

## 7. Gate B: exact orbit ledger and specified inputs

对任何指定 binary input，exact ledger逐 stage输出

\[
d_j,\quad
h_j,\quad
A_{j-1},\quad
A_j,\quad
\kappa_j,\quad
(d_{j+1}-d_j)A_j.
\tag{7.1}
\]

工具独立核对

\[
A_{j-1}-A_j=h_j\kappa_j
\tag{7.2}
\]

以及

\[
\sum_j\kappa_j
=
\frac1D
\left[
d_1A_0
+
\sum_{j<s}(d_{j+1}-d_j)A_j
\right].
\tag{7.3}
\]

当前只固定两类非搜索 inputs。

### 7.1 Reflected-principal full suffix

指定一个 denominator \(d_j\)，构造 (6.4)，从 schedule开头运行。Checker要求
target以前全部 moves为零，target moves等于 (6.5)，然后记录完整 suffix。

### 7.2 Formulaic nested refresh staircase

固定 prime \(p\) 及其 prescribed chain

\[
F_{p,0}<F_{p,1}<\cdots<F_{p,K}.
\tag{7.4}
\]

初始化全部 bits为 \(1\)。按 \(k=0,\ldots,K\) 依次覆盖 nested suffix

\[
J_{p,k}
=
\left[D-\frac D{F_{p,k}},D\right)
\tag{7.5}
\]

并在该 suffix上使用固定 cyclic half-residue rule

\[
b_x
=
\mathbf 1_{
\left\{
((x\bmod p)+k)\bmod p
\ge
\left\lceil\frac p2\right\rceil
\right\}
}.
\tag{7.6}
\]

Later nested layers覆盖 earlier layers。这个 staircase只由 refresh chain与 prime决定，
不搜索 component assignments。它不是先验 prefix-fixed witness；目的正是直接观察完整
same-orbit accumulation。

## 8. Exact finite audit

指定 family checker新增以下 modes：

- `--exhaustive-refresh-binary`：只在 `D <= 20` 穷举完整 binary maximum；
- `--refresh-principal-ledger`：计算全部 canonical principal areas与 semigroup-hole Abel
  certificate；
- `--refresh-binary-principal-denominator d`：运行指定 principal input的完整真实 orbit；
- `--refresh-binary-staircase-prime p`：运行公式化 nested refresh staircase；
- `--refresh-binary-word bits`：核对一个显式 comma-separated binary word的 Abel ledger。
- `--refresh-binary-include-heights`：在上述指定 orbit ledger中额外输出完整 zero-height
  vectors；默认只输出 energy、covariance与 CRT transition摘要，避免 JSON体积失控。

当前工具 SHA-256 为
`80B9466BEA62B66D19651AEB4FF7D5AC5ADD39E0F0B2266021728BF7E1B54985`。

Exhaustive binary maximum只在 \(D\le20\) 执行。得到

\[
\begin{array}{c|r|r|c}
L&D&\mathcal C_L^{01}&\mathcal C_L^{01}/(DL)\\
\hline
2&2&1&1/4\\
3&6&4&2/9\\
4&12&8&1/6
\end{array}
\tag{8.1}
\]

\(L=4\) 的一个 maximizing word为

\[
(1,0,1,1,1,0,1,0,0,0,1,0),
\tag{8.2}
\]

其 denominators \(2,3,4,6,12\) 上 moves依次为

\[
(2,0,3,2,1).
\tag{8.3}
\]

逐趟 inversion drops为 \((12,0,9,4,1)\)，分别等于
\(h_j\kappa_j\)，而 Abel numerator为 \(96=D\cdot8\)。

Canonical principal diagnostics为

\[
\begin{array}{c|r|r|r|c|c}
L&D&d_{\rm target}&I_h(z^{\rm prin})&
C_{\rm full}^{01}&C_{\rm full}^{01}/(DL)\\
\hline
4&12&4&5&6&1/8\\
8&840&84&700&1195&239/1344\\
12&27720&924&276000&348323&348323/332640\\
16&720720&1092&9929700&18489678&3081613/1921920
\end{array}
\tag{8.4}
\]

其中 target按本文 finite ledger中 principal area最大者选取；这不是 ideals上的搜索。
截至 \(L=16\)，canonical principal没有给出 super-\(DL\) single pass，full suffix也只给
有限常数倍 \(DL\)。这些值不能证明 asymptotic \(O(DL)\)。

\(L=16\) principal orbit还显示 pointwise与Abel角色不同。最大
\(A_j/(Dh_j)\) 出现在

\[
d_j=4368,\qquad h_j=165,
\qquad
\frac{A_j}{Dh_j}
=
\frac{822037}{100100}
\approx8.212.
\tag{8.5}
\]

最大的 Abel checkpoint weight则出现在 earlier denominator \(528\)：该 pass自身 moves为
零，但留下

\[
A_j=7671071331,
\tag{8.6}
\]

随后 denominator increment对这段 plateau收费。这正是不能只观察 stage moves的具体
例子。

Specified nested staircases在 \(L=16\) 的最大 finite total出现在 \(p=5\)：

\[
C_{\rm stair}^{01}=328616
=
\frac{41077}{1441440}DL.
\tag{8.7}
\]

它没有显示 accumulation obstruction。

Full semigroup-hole Abel certificate仍很宽：

\[
\begin{array}{c|c}
L&\text{bound (5.6)}/(DL)\\
\hline
4&133/288\\
8&1450091/282240\\
12&766824871/27442800\\
16&21343934681177/346291545600
\end{array}
\tag{8.8}
\]

最后一列约为 \(0.462,5.138,27.943,61.636\)。所以 (5.6) 尚未证明
\(O(DL)\)，但它仍比把 ray opportunities误作同轨道 cost更接近正确 checkpoint对象。

所有 finite值只作 identity regression与 theorem design，不是渐近证据。

## 9. Stable rank and physical lifts

若未来构造 binary words \(b_L\) 满足

\[
C_{\rm move}^{01}(b_L;\omega_L^{\rm refresh})
=
\omega(DL),
\tag{9.1}
\]

则把 bit \(0\) positions赋较小 ranks、bit \(1\) positions赋较大 ranks，并在每类内部按
position稳定排序。每次 binary \(1\)-before-\(0\) swap都由真实 permutation inversion
crossing支付，所以得到 normalized permutation lower witness。

再用已有 block-order lift，对 \(N=KD^2\) 放大 \(N/D\) 倍，得到

\[
\mathscr B_N(D^2,D)
=
\omega(NL)
=
\omega(N\log D^2).
\tag{9.2}
\]

当前 finite diagnostics没有触发这个负向门槛。

若未来证明 \(\mathcal C_L^{01}=O(DL)\)，它仍只解决全部 binary thresholds各自的
same-orbit gate。不能把不同 rank thresholds的 binary bounds机械相加；full permutation
剩余问题才是 multilevel rank congestion。

## 10. Exact remaining theorem

当前 schedule已经冻结，prime/component coverage也不再是主变量。下一 theorem只有两种
合格结果：

### Positive binary threshold

\[
\boxed{
\mathcal C_L^{01}=O(D_LL).
}
\tag{10.1}
\]

可通过 pointwise checkpoint theorem，或直接证明必要且充分的 Abel-weighted estimate
(4.3)。仅证明 principal与指定 staircases便宜不够。

### Negative binary threshold

\[
\boxed{
\exists b_L:
\quad
C_{\rm move}^{01}(b_L;\omega_L^{\rm refresh})
=
\omega(D_LL).
}
\tag{10.2}
\]

必须是一个公式化 same-input family，并完成第 9 节的 stable-rank与 physical lifts。

在二者之一成立前不建立 Report 82，也不进入 full-permutation generic potential。最准确的
下一数学对象是 refreshed prefix fixedness对 actual inversion checkpoint \(A_j\) 的约束：
需要增强 full hole-mass upper certificate，或构造一个能长期维持大
Abel-weighted plateau的显式 binary staircase。

## 11. Exact zero-height decomposition of an actual checkpoint

本节把第 10 节最后留下的 $A_j$ 再展开，但仍只研究同一个 actual binary orbit。固定
checkpoint $j$，简写

\[
h=h_j=\frac D{d_j}.
\tag{11.1}
\]

令 $w$ 为 input中 zeros总数。由于 $b^{(j)}$ 已被 gap $h$ 排序，每条 residue
chain上的 zeros构成 initial segment。定义

\[
\ell_r
=
\#\{q\ge0:r+qh<D,\ b^{(j)}_{r+qh}=0\},
\qquad 0\le r<h,
\tag{11.2}
\]

以及

\[
\bar\ell=\frac wh,
\qquad
\mathsf E_j
=
\sum_{r=0}^{h-1}(\ell_r-\bar\ell)^2.
\tag{11.3}
\]

实际 zero positions的坐标和为

\[
\sum_{r=0}^{h-1}
\left[
r\ell_r+h\binom{\ell_r}{2}
\right].
\tag{11.4}
\]

全局 sorted word的 zeros坐标和为 \(\binom w2\)。Binary inversion count正是二者之
差。展开 (11.4)，使用 \(\sum_r\ell_r=w\)，得到 exact identity

\[
\boxed{
A_j
=
\frac h2\mathsf E_j+\mathsf R_j,
}
\tag{11.5}
\]

其中

\[
\boxed{
\mathsf R_j
=
\sum_{r=0}^{h-1}
\left(r-\frac{h-1}{2}\right)
(\ell_r-\bar\ell).
}
\tag{11.6}
\]

这里 \(\mathsf E_j\) 衡量不同 chains的 zero totals是否平衡，\(\mathsf R_j\) 则记录同一
组 totals相对 residue order的方向性 covariance。两者均来自 actual checkpoint，不对
\(\operatorname{Fix}(S_j)\) 取 maximum。

Checker用纯整数形式独立核对

\[
2A_j
=
\left(h\sum_r\ell_r^2-w^2\right)
+
\sum_r(2r-h+1)\ell_r.
\tag{11.7}
\]

因此 ledger中的 rational values不依赖 floating-point arithmetic。

## 12. Explicit Young reduction and the forced Carleson weight

由 Cauchy--Schwarz与

\[
\sum_{r=0}^{h-1}
\left(r-\frac{h-1}{2}\right)^2
=
\frac{h(h^2-1)}{12}
\tag{12.1}
\]

得到

\[
|\mathsf R_j|
\le
\sqrt{\frac{h(h^2-1)}{12}}\,\mathsf E_j^{1/2}.
\tag{12.2}
\]

对右侧使用 $2\sqrt{xy}\le x+y$，可取显式常数

\[
\boxed{
A_j
\le
h\mathsf E_j+\frac{h^2-1}{24}.
}
\tag{12.3}
\]

把 (12.3) 代入 exact Abel identity (3.2)：

\[
\begin{aligned}
C_{\rm move}^{01}
&\le
\frac D2
+
\sum_{j=1}^{s-1}
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
\\
&\quad+
\frac1{24D}
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)(h_j^2-1).
\end{aligned}
\tag{12.4}
\]

Frozen schedule满足 $d_{j+1}<4d_j$，所以

\[
\frac{d_{j+1}-d_j}{d_j^2}
<
4\left(\frac1{d_j}-\frac1{d_{j+1}}\right).
\tag{12.5}
\]

由 $d_1=2$ telescoping可得

\[
\sum_{j<s}\frac{d_{j+1}-d_j}{d_j^2}<2.
\tag{12.6}
\]

于是 exact remainder in (12.4)严格小于 $D/12$，最终得到

\[
\boxed{
C_{\rm move}^{01}
\le
\frac{7D}{12}
+
\sum_{j=1}^{s-1}
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j.
}
\tag{12.7}
\]

所以 schedule-specific正向 theorem已被压缩成

\[
\boxed{
\sup_{b^{(0)}}
\sum_{j=1}^{s-1}
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
=
O(DL).
}
\tag{12.8}
\]

权重 $(d_{j+1}-d_j)/d_j$ 不是另选的 potential coefficient；它由 binary
inversion-drop equality、Abel summation以及 $h_j=D/d_j$ 强制产生。

同一个 covariance estimate还给出反向控制。由

\[
|\mathsf R_j|
\le
\frac{h_j}{4}\mathsf E_j
+
\frac{h_j^2-1}{12}
\tag{12.9}
\]

与 (11.5) 得

\[
\boxed{
h_j\mathsf E_j
\le
4A_j+\frac{h_j^2-1}{3}.
}
\tag{12.10}
\]

记实际 initial Abel term为

\[
\mathsf I_0=\frac{d_1A_0}{D}.
\tag{12.11}
\]

将 (12.10) 按同样 weights求和，并再次使用 (12.6)，得到 two-sided comparison

\[
\boxed{
\mathsf I_0
+
\frac14
\left[
\sum_{j<s}
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
-\frac{2D}{3}
\right]
<
C_{\rm move}^{01}
\le
\mathsf I_0
+
\sum_{j<s}
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
+\frac D{12}.
}
\tag{12.12}
\]

这里显示的是由 (12.6) 得到的 coarse additive constants；checker同时记录使用
$h_j^2-1$ 的 exact two-sided remainders。

因此 weighted height energy与 actual binary cost在乘性常数和加性 $O(D)$ 意义下等价。
这比单向 sufficient certificate更强：若对一个 explicit same-input family直接算出
weighted energy为 $\omega(DL)$，则 (12.12) 已经强迫其 actual cost为
$\omega(DL)$，无需再担心 covariance做渐近级别的抵消。仍然不能相加不同 inputs实现的
stagewise energy maxima。

Pointwise bound

\[
\mathsf E_j=O(D)
\tag{12.13}
\]

会结合 bounded-ratio bands推出 (12.8)，但它只是充分条件。单个 checkpoint违反
(12.13) 既不否定 weighted bound，也不是 actual lower witness。

## 13. Exact adjacent CRT height transition

现在固定相邻 gaps

\[
h=\frac Dd,
\qquad
h'=\frac D{d'},
\qquad
g=\gcd(h,h').
\tag{13.1}
\]

写成

\[
H=\frac hg=\frac{d'}{\gcd(d,d')},
\qquad
H'=\frac{h'}g=\frac d{\gcd(d,d')},
\qquad
\gcd(H,H')=1.
\tag{13.2}
\]

给定旧 $h$-sorted checkpoint的 heights $(\ell_r)_{0\le r<h}$。对新 residue
$r'\bmod h'$ 与同一 $g$-component中的旧 residue $r\equiv r'\pmod g$，令
$q_0(r,r')\in\{0,\ldots,H'-1\}$ 是唯一解

\[
q_0H
\equiv
\frac{r'-r}{g}
\pmod{H'}.
\tag{13.3}
\]

旧 chain的 zero slots为 $q=0,\ldots,\ell_r-1$。其中落入新 $r'$-chain者恰好满足
$q\equiv q_0\pmod{H'}$。所以执行 gap $h'$ pass之后的新 zero height精确为

\[
\boxed{
\ell'_{r'}
=
\sum_{\substack{0\le r<h\\r\equiv r'\ ({\rm mod}\ g)}}
\left\lfloor
\frac{\ell_r+H'-1-q_0(r,r')}{H'}
\right\rfloor.
}
\tag{13.4}
\]

这个 formula既处理空 initial segment，也没有 boundary rounding遗漏。

它还有一个 exact orthogonal energy decomposition。对每个 component
$c\in\{0,\ldots,g-1\}$，令

\[
L_c
=
\sum_{\substack{0\le r<h\\r\equiv c\ ({\rm mod}\ g)}}\ell_r,
\qquad
\mu_c=\frac{L_c}{H'}.
\tag{13.5}
\]

若 $r'\equiv c\pmod g$，写

\[
\ell'_{r'}=\mu_c+\varepsilon_{r'}.
\tag{13.6}
\]

在每个 component内，所有旧 zero slots被新的 $H'$ 条 chains精确分割，因而

\[
\sum_{\substack{0\le r'<h'\\r'\equiv c\ ({\rm mod}\ g)}}
\varepsilon_{r'}=0.
\tag{13.7}
\]

令

\[
\bar\ell'=\frac w{h'}.
\tag{13.8}
\]

则 conditional vector在每个 component内为常数，rounding vector在同一 component内均值
为零，所以 cross term逐 component消失：

\[
\boxed{
\mathsf E(\ell')
=
\underbrace{
H'\sum_{c=0}^{g-1}(\mu_c-\bar\ell')^2
}_{\mathsf E_{\rm cond}}
+
\underbrace{
\sum_{r'=0}^{h'-1}\varepsilon_{r'}^2
}_{\mathsf E_{\rm rnd}}.
}
\tag{13.9}
\]

因此 transition不是模糊的“conditional part加某个 error upper bound”，而是 exact
Pythagorean identity。

这里必须修正一个过强的 rounding直觉：单个

\[
\varepsilon_{r'}
=
\sum_{r\equiv r'\ ({\rm mod}\ g)}
\left(
\left\lfloor
\frac{\ell_r+H'-1-q_0}{H'}
\right\rfloor
-\frac{\ell_r}{H'}
\right)
\tag{13.10}
\]

是 $H$ 个 floor discrepancies之和，不自动是 $O(1)$。所以目前不能断言
$\mathsf E_{\rm rnd}=O(D)$。任何 Carleson证明必须利用 frozen refresh schedule在多个
transitions间的结构，不能只逐 chain套 rounding bound。

## 14. Band ledger and finite diagnostics

Checker现对每个 actual checkpoint输出

\[
h_j, d_j, A_j, \kappa_j, \mathsf E_j, \mathsf R_j,
\quad
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j,
\tag{14.1}
\]

并核对 (11.7)、(12.3)、exact Abel total与 (13.4)。相邻 transition另输出
$\mathsf E_{\rm cond}$、$\mathsf E_{\rm rnd}$ 与最大
$|\varepsilon_{r'}|$，且逐趟核对 (13.9)。

Denominator bands固定为

\[
[2\cdot4^k,\,8\cdot4^k),
\tag{14.2}
\]

并记录

\[
\mathfrak E_L(X)
=
\sum_{X\le d_j<4X}
\frac{d_{j+1}-d_j}{d_j}\mathsf E_j.
\tag{14.3}
\]

这些 bands形成 partition；它们不是 overlapping sliding windows。

### 14.1 Exhaustive $L=4$ witness

对全部 $2^{12}$ 个 words穷举后，weighted energy的 exact maximum为

\[
\max_b
\sum_{j<s}\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
=
\frac{20}{3},
\tag{14.4}
\]

Move-maximizing word (8.2) 也达到这个 energy maximum；对该 word，exact lower、actual
cost与 exact upper依次为

\[
\frac{65}{12}
\le
8
\le
\frac{271}{24}.
\tag{14.5}
\]

其中 Young remainder为 $7/24$，reverse remainder为 $7/3$。这同时回归了 exact
height identity、two-sided comparison与其 finite constant slack。另一个按
lexicographic order首先出现的 energy maximizer只有 $3$ moves，说明 finite equality of
energy maxima不等于 equality of move maxima；(12.12) 只主张 constant-factor、
additive-$O(D)$ equivalence。

### 14.2 $L=16$ principal orbit

对 (8.4) 中 target $d=1092$ 的 principal input，

\[
C_{\rm actual}^{01}
=18489678
=\frac{3081613}{1921920}DL,
\tag{14.6}
\]

而

\[
\sum_{j<s}\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
=
\frac{43308218297}{1170}
=
\frac{43308218297}{13491878400}DL
\approx3.210\,DL.
\tag{14.7}
\]

Exact Young remainder只有

\[
\frac{351952204691}{17297280}
\approx0.02824D.
\tag{14.8}
\]

所以这个 finite orbit中主要 slack不是 telescoping remainder，而是 covariance与 Young
absorption。

$d=528,h=1365$ 的 Abel plateau满足

\[
A_j=7671071331,
\qquad
\mathsf E_j=\frac{2191719662}{195},
\qquad
\mathsf R_j=52514.
\tag{14.9}
\]

在这里

\[
\frac{|\mathsf R_j|}{A_j}
=
\frac{682}{99624303}
<7\times10^{-6}.
\tag{14.10}
\]

因此这个特定 plateau几乎全由 chain-height imbalance产生，而不是 residue covariance。
这只是对 specified input的机制诊断，不是 worst-case theorem。

紧接着的 $528\to1092$ transition最清楚地显示 rounding边界：

\[
g=15,
\qquad
H=91,
\qquad
H'=44,
\tag{14.11}
\]

\[
\mathsf E_{\rm cond}
=
\frac{483607796}{165},
\qquad
\mathsf E_{\rm rnd}
=
\frac{5000685}{11},
\tag{14.12}
\]

且

\[
\max_{r'}|\varepsilon_{r'}|
=
\frac{494}{11}
\approx44.91.
\tag{14.13}
\]

两项之和精确等于新 checkpoint energy

\[
\mathsf E_{1092}
=
\frac{50783461}{15}.
\tag{14.14}
\]

所以 bounded adjacent denominator ratio本身并不控制 per-chain rounding discrepancy。

按 (14.2) 聚合后，该 principal orbit最大的 finite band mass出现在
$[512,2048)$，约为 $21.36D$；下一 band $[2048,8192)$ 约为
$14.36D$。这些是有限常数，不证明 uniform $O(D)$ band theorem，也没有显示
super-$DL$ actual cost。

### 14.3 $L=16,p=5$ nested staircase

同一 ledger对 formulaic staircase得到

\[
C_{\rm stair}^{01}=328616,
\qquad
\sum_{j<s}\frac{d_{j+1}-d_j}{d_j}\mathsf E_j
=
\frac{4708333319}{8190}
\approx0.04985DL.
\tag{14.15}
\]

其最大 finite band mass约为 $0.4743D$，没有出现跨 bands的 height-energy累计。仍然只
能说明这个指定 staircase不是当前 obstruction。

## 15. Exact remaining Carleson problem and claim boundary

一个按 bands组织的充分 theorem是：对所有 actual binary inputs及每个 (14.2) band，

\[
\boxed{
\mathfrak E_L(X)\le CD.
}
\tag{15.1}
\]

由于 band数为 $O(\log D)=O(L)$，它推出 (12.8)，再由 (12.7) 得到
$\mathcal C_L^{01}=O(DL)$。更一般地，只需证明全部 bands的总和为 $O(DL)$；
(15.1) 不是必要条件。

目前 exact CRT map (13.4) 已把问题压缩成两个 schedule-specific任务：

1. conditional component means如何被 geometric backbone与 prime refresh directions衰减；
2. integer rounding energies能否跨 transitions按 Abel weights统一支付。

现有 finite data尚未证明以下任何断言：

- pointwise $\mathsf E_j=O(D)$；
- per-band $\mathfrak E_L(X)=O(D)$；
- rounding energy总计为 $O(DL)$；
- 完整 binary cost为 $O(DL)$。

由 (12.12)，对同一个 explicit actual orbit计算出的 weighted energy若为
$\omega(DL)$，已经足以推出 actual negative theorem；covariance只能造成 constant-factor与
additive-$O(D)$ slack。但 stagewise energy maxima、不同 inputs的 energies之和或单个 finite
大常数仍不能判负。合格负结果必须来自一个 explicit same-input family，并由 (12.12) 或 exact
Abel ledger证明

\[
C_{\rm move}^{01}(b_L;\omega_L^{\rm refresh})
=
\omega(DL).
\tag{15.2}
\]

因此当前未编号 scratch的准确结论是：height-energy坐标、forced Abel weights、two-sided
actual-cost equivalence与 exact CRT transition已经建立；schedule-specific Carleson theorem
仍开放。在 (12.8) 或 (15.2) 之一
真正成立前，仍不建立 Report 82，也不进入 full-permutation multilevel potential。

## 16. Exact normalized birth--death balance

第 13 节把 destination energy拆成 conditional inheritance与 integer rounding。继续考虑
transition $d=d_j\to d'=d_{j+1}$，并保留 (13.1)--(13.2) 的记号

\[
e=\gcd(d,d'),
\qquad
g=\gcd(h,h'),
\qquad
H=\frac{d'}e,
\qquad
H'=\frac de.
\tag{16.1}
\]

对每个 $g$-component令

\[
L_c
=
\sum_{\substack{0\le r<h\\r\equiv c\ ({\rm mod}\ g)}}
\ell_{j,r}.
\tag{16.2}
\]

定义旧 energy的 component-within部分

\[
\boxed{
\mathsf E_j^{\rm wit}
=
\sum_{c=0}^{g-1}
\sum_{\substack{0\le r<h\\r\equiv c\ ({\rm mod}\ g)}}
\left(
\ell_{j,r}-\frac{L_c}{H}
\right)^2.
}
\tag{16.3}
\]

对旧 heights做 exact ANOVA decomposition：

\[
\boxed{
\mathsf E_j
=
\mathsf E_j^{\rm wit}
+
\frac1H
\sum_{c=0}^{g-1}
\left(L_c-\frac wg\right)^2.
}
\tag{16.4}
\]

而 (13.9) 的 conditional term可以改写为

\[
\mathsf E_{j\to j+1}^{\rm cond}
=
\frac1{H'}
\sum_{c=0}^{g-1}
\left(L_c-\frac wg\right)^2.
\tag{16.5}
\]

因为 $H/H'=d'/d$，所以

\[
\boxed{
\mathsf E_{j\to j+1}^{\rm cond}
=
\frac{d'}d
\left(
\mathsf E_j-\mathsf E_j^{\rm wit}
\right).
}
\tag{16.6}
\]

结合 rounding energy得到

\[
\boxed{
\mathsf E_{j+1}
=
\frac{d'}d
\left(
\mathsf E_j-\mathsf E_j^{\rm wit}
\right)
+
\mathsf E_{j\to j+1}^{\rm rnd}.
}
\tag{16.7}
\]

定义 normalized energy、death与birth：

\[
\mathsf Q_j=\frac{\mathsf E_j}{d_j},
\qquad
\mathsf D_j=\frac{\mathsf E_j^{\rm wit}}{d_j},
\qquad
\mathsf N_j
=
\frac{\mathsf E_{j\to j+1}^{\rm rnd}}{d_{j+1}}.
\tag{16.8}
\]

则 (16.7) 精确化为

\[
\boxed{
\mathsf Q_{j+1}-\mathsf Q_j
=
-\mathsf D_j+\mathsf N_j.
}
\tag{16.9}
\]

因此 conditional energy只是旧 between-component packet按 denominator normalization后的
继承；真正的 normalized death是 within energy，真正的 birth才是 rounding。Checker现在
逐 transition用 exact rationals核对 (16.4)、(16.6) 与 (16.9)。

## 17. Second Abel identity

定义 signed net dissipation

\[
\boxed{
\mathsf G_j
:=
\frac{d_{j+1}}{d_j}\mathsf E_j^{\rm wit}
-
\mathsf E_{j\to j+1}^{\rm rnd}.
}
\tag{17.1}
\]

由 (16.9)，

\[
\boxed{
\mathsf G_j
=
d_{j+1}
\left(
\mathsf Q_j-\mathsf Q_{j+1}
\right).
}
\tag{17.2}
\]

另一方面，第一层 Carleson quantity为

\[
\mathsf W(b)
=
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)\mathsf Q_j.
\tag{17.3}
\]

对 (17.2)求和并离散分部求和。Terminal gap为 $1$，只有一条 chain，故
$\mathsf E_s=\mathsf Q_s=0$。于是

\[
\begin{aligned}
\sum_{j=1}^{s-1}\mathsf G_j
&=
\sum_{j=1}^{s-1}
d_{j+1}(\mathsf Q_j-\mathsf Q_{j+1})
\\
&=
d_1\mathsf Q_1
+
\sum_{j=1}^{s-1}
(d_{j+1}-d_j)\mathsf Q_j.
\end{aligned}
\tag{17.4}
\]

由于 $d_1\mathsf Q_1=\mathsf E_1$，得到第二个 exact Abel identity：

\[
\boxed{
\sum_{j=1}^{s-1}\mathsf G_j
=
\mathsf W(b)+\mathsf E_1.
}
\tag{17.5}
\]

这解释了为什么不能把 conditional与rounding当作两个独立非负账本累计。同一 packet的
长期 conditional persistence在 (17.5) 中不重复收费；rounding以 rebate符号进入。只有
packet被打破、由 lattice rounding重新生成、再被打破的 renewal过程才产生净质量。

初始项没有隐藏问题。因为 $d_1=2$，第一 checkpoint的每条 chain只有两个 slots，故
$0\le\ell_{1,r}\le2$。对区间 $[0,2]$ 上的 heights使用 variance range bound：

\[
\boxed{
\mathsf E_1\le\frac D2.
}
\tag{17.6}
\]

Checker同时核对 (17.6) 与 exact identity (17.5)。

## 18. Quartic-band renewal target

把 transition按 destination denominator分配到 disjoint quartic bands

\[
\mathcal B_k
=
[2\cdot4^k,\,2\cdot4^{k+1}).
\tag{18.1}
\]

定义 signed band total

\[
\boxed{
\mathsf G_k(b)
:=
\sum_{\substack{j<s\\d_{j+1}\in\mathcal B_k}}
\left[
\frac{d_{j+1}}{d_j}\mathsf E_j^{\rm wit}
-
\mathsf E_{j\to j+1}^{\rm rnd}
\right].
}
\tag{18.2}
\]

真正的 schedule-specific正向目标现在是

\[
\boxed{
\sup_b\mathsf G_k(b)\le CD
\qquad
\text{uniformly in }k,L.
}
\tag{18.3}
\]

必须保留 band内的 signed sum；当前不要求也不主张更强的

\[
\sum_{j:\,d_{j+1}\in\mathcal B_k}[\mathsf G_j]_+
\le CD.
\tag{18.4}
\]

由 (17.5)、(17.6)以及 $O(\log D)=O(L)$ 个 bands，(18.3)将推出

\[
\mathsf W(b)=O(DL),
\tag{18.5}
\]

再由 (12.7)得到完整 binary theorem

\[
\mathcal C_L^{01}=O(DL).
\tag{18.6}
\]

截至本文当前版本，(18.3)仍是 open renewal theorem，不是已经证明的结论。

## 19. Cyclic-interval form of rounding

固定一个 $g$-component，用

\[
r=c+ag,
\qquad
0\le a<H,
\tag{19.1}
\]

标记旧 chains，并把旧 height写成

\[
\ell_a=H'k_a+s_a,
\qquad
0\le s_a<H'.
\tag{19.2}
\]

新 chain coordinate记为 $b\in\mathbb Z/H'\mathbb Z$。定义沿 step $H$ 的 cyclic
interval

\[
I_a
=
\{a+qH\pmod{H'}:0\le q<s_a\}.
\tag{19.3}
\]

因为 $H$ 在 modulo $H'$ 下可逆，(13.3)中的条件 $q_0<s_a$ 精确等价于
$b\in I_a$。因此 old chain $a$ 对 new height $b$ 的贡献为

\[
k_a+\mathbf1_{b\in I_a},
\tag{19.4}
\]

而 rounding discrepancy精确为

\[
\boxed{
\varepsilon_b
=
\sum_{a=0}^{H-1}
\left(
\mathbf1_{b\in I_a}-\frac{|I_a|}{H'}
\right).
}
\tag{19.5}
\]

所以 component rounding energy为

\[
\boxed{
\mathsf E_c^{\rm rnd}
=
\sum_{b\in\mathbb Z/H'\mathbb Z}
\left|
\sum_{a=0}^{H-1}
\left(
\mathbf1_{b\in I_a}-\frac{|I_a|}{H'}
\right)
\right|^2.
}
\tag{19.6}
\]

Checker不枚举 alternative intervals；它直接从 actual old heights取 residues $s_a$，并逐
new chain核对 (19.5) 与 CRT floor discrepancy完全一致。

一个值得尝试但尚未证明的 local certificate是

\[
\mathsf E_c^{\rm rnd}
\le
C_1\frac H{H'}\mathsf E_c^{\rm wit}
+C_2H'.
\tag{19.7}
\]

这里最关键的是 $C_1$，但即使得到理想常数，它也只控制 instantaneous birth；长期
occupation仍需 quadratic refresh lifetime来证明 (18.3)。若 (19.7)失败，也只是否定这个
local certificate，不构成 actual binary obstruction。

## 20. Exact finite renewal ledger

### 20.1 Exhaustive $L=4$

对 (8.2) 的 move-maximizing word，

\[
\mathsf E_1=4,
\qquad
\mathsf W=\frac{20}{3},
\qquad
\sum_j\mathsf G_j=\frac{32}{3},
\tag{20.1}
\]

精确满足 (17.5)。对全部 $2^{12}$ 个 words分别最大化 signed band sums得到

\[
\sup_b\mathsf G_{[2,8)}(b)=12,
\qquad
\sup_b\mathsf G_{[8,32)}(b)=4.
\tag{20.2}
\]

前一个 band maximizer有 $5$ actual moves、$\mathsf W=6$；后一个只有 $1$ actual
move、$\mathsf W=10/3$。它们都不同于 lexicographically first move maximizer与 energy
maximizer。这再次确认不能把不同 band maximizers拼成同一 input。

### 20.2 $L=16,d=1092$ principal orbit

该 orbit满足

\[
\mathsf E_1=\frac{120083083}{1170},
\qquad
\mathsf W=\frac{43308218297}{1170},
\tag{20.3}
\]

以及

\[
\sum_j\mathsf G_j
=
\frac{482536682}{13}
=
\mathsf W+\mathsf E_1.
\tag{20.4}
\]

最大 signed band total位于 destination band $[512,2048)$：

\[
\frac{\mathsf G_{[512,2048)}}D
=
\frac{39721259}{1441440}
\approx27.557.
\tag{20.5}
\]

下一 band $[2048,8192)$ 约为 $23.751D$。这些仍是一个 finite specified orbit上的
常数，不是 uniform renewal theorem。

在关键 transition $528\to1092$ 上，

\[
\mathsf E^{\rm wit}
=
\frac{127691490}{13},
\qquad
\frac{1092}{528}\mathsf E^{\rm wit}
=
\frac{446920215}{22},
\tag{20.6}
\]

而

\[
\mathsf E^{\rm rnd}=\frac{5000685}{11}.
\tag{20.7}
\]

所以这一 transition属于 genuine death而非 near-rebate：

\[
\boxed{
\mathsf G_{528\to1092}
=
\frac{39719895}{2}
\approx27.556D.
}
\tag{20.8}
\]

它几乎承担了整个 $[512,2048)$ band total。

### 20.3 $L=16,p=5$ nested staircase

该 orbit的最大 signed band total位于 $[2048,8192)$，为

\[
\frac{\mathsf G_{[2048,8192)}}D
=
\frac{47107189}{65585520}
\approx0.7183.
\tag{20.9}
\]

它确实出现 transition-level negative dissipation，例如

\[
\mathsf G_{7\to8}
=
-\frac{86486}{7},
\tag{20.10}
\]

其中 scaled within death为 $111290/7$，rounding rebate为 $197776/7$。另一个负
transition是 $7920\to9009$，其 $\mathsf G=-21/10$。这直接说明 finite actual orbit中
positive-part accounting会丢失真实 cancellation，必须保留 signed band sum。

## 21. Remaining renewal theorem and claim boundary

本轮已经完成的是：

1. exact ANOVA relation (16.4)；
2. normalized birth--death balance (16.9)；
3. second Abel identity (17.5)；
4. destination-band signed ledger (18.2)；
5. cyclic-interval rounding identity (19.5)--(19.6)。

尚未证明的是 quartic-band renewal theorem (18.3)。特别是当前 finite principal orbit中
单个 band可达到约 $27.557D$，只说明任何 eventual universal constant不会很小，不构成
渐近反例。

正向 Report 82门槛仍是证明 (18.3)，或任何可直接求和推出
$\sup_b\mathsf W(b)=O(DL)$ 的同强度 theorem。负向门槛仍是一个 explicit actual family
$b_L$ 满足 $\mathsf W(b_L)=\omega(DL)$；由 (12.12) 它会自动给
$C_{\rm move}^{01}(b_L)=\omega(DL)$。

单独的大 rounding energy、未证明 prefix-reachable 的 local height pattern、有限 band常数或
不同 inputs的 band maxima都不达到成篇门槛。因此仍不建立 Report 82，也不进入
full-permutation multilevel potential。

## 22. Common-space height vectors and commuting projections

Second Abel ledger只能看见 packet的总 birth与death，不能区分同一 packet是否跨多个
checkpoints原样存活。为此把每个 height vector嵌入公共 Hilbert space

\[
\mathcal H_D
=
\ell^2(\mathbb Z/D\mathbb Z).
\tag{22.1}
\]

定义

\[
\boxed{
U_j(x)
:=
\frac{
\ell_{j,x\bmod h_j}-w/h_j
}{d_j}.
}
\tag{22.2}
\]

每个 residue modulo $h_j=D/d_j$ 在 $[0,D)$ 中出现恰好 $d_j$ 次，所以

\[
\boxed{
\|U_j\|_2^2
=
\frac{\mathsf E_j}{d_j}
=
\mathsf Q_j.
}
\tag{22.3}
\]

特别地，所有 coordinates都有统一 denominator $D$：

\[
U_j(x)
=
\frac{
h_j\ell_{j,x\bmod h_j}-w
}{D}.
\tag{22.4}
\]

对每个 divisor $d\mid D$，定义 residue subspace

\[
\mathcal V_d
:=
\left\{
f\in\mathcal H_D:
f\left(x+\frac Dd\right)=f(x)
\right\}.
\tag{22.5}
\]

于是 $U_j\in\mathcal V_{d_j}$。若 $P_d$ 是到 $\mathcal V_d$ 的正交投影，则直接按
physical residue classes取平均可证

\[
\boxed{
\mathcal V_d\cap\mathcal V_{d'}
=
\mathcal V_{\operatorname{lcm}(d,d')},
}
\tag{22.6}
\]

以及 commuting law

\[
\boxed{
P_dP_{d'}
=
P_{d'}P_d
=
P_{\operatorname{lcm}(d,d')}.
}
\tag{22.7}
\]

对 transition $d_j=d\to d_{j+1}=d'$，记
$\lambda=\operatorname{lcm}(d,d')$。把 (13.6) 的 rounding discrepancy提升为

\[
\rho_j(x)
:=
\frac{\varepsilon_{x\bmod h_{j+1}}}{d_{j+1}}.
\tag{22.8}
\]

Componentwise zero mean给

\[
\rho_j
\perp
\mathcal V_\lambda.
\tag{22.9}
\]

Conditional vector正是公共空间中的 projection，故 exact transition为

\[
\boxed{
U_{j+1}
=
P_\lambda U_j+\rho_j,
\qquad
\rho_j\in
\mathcal V_{d_{j+1}}\ominus\mathcal V_\lambda.
}
\tag{22.10}
\]

同时

\[
\boxed{
\|(I-P_\lambda)U_j\|_2^2
=
\frac{\mathsf E_j^{\rm wit}}{d_j}
=
\mathsf D_j,
}
\tag{22.11}
\]

\[
\boxed{
\|\rho_j\|_2^2
=
\frac{\mathsf E_{j\to j+1}^{\rm rnd}}{d_{j+1}}
=
\mathsf N_j.
}
\tag{22.12}
\]

所以 (16.9) 是 orthogonal vector replacement law的 scalar Pythagorean corollary。

## 23. Divisor atoms without numerical Fourier transforms

证明中可用 characters $\chi_n(x)=e^{2\pi inx/D}$，但 checker不计算 complex DFT。对每个
$r\mid D$ 定义 real divisor atom

\[
\mathcal A_r
:=
\operatorname{span}_{\mathbb R}
\{\Re\chi_n,\Im\chi_n:\gcd(n,D)=r\}.
\tag{23.1}
\]

常数 atom对应 $r=D$。Divisor residue subspace有正交分解

\[
\boxed{
\mathcal V_d
=
\bigoplus_{\substack{r\mid D\\d\mid r}}
\mathcal A_r.
}
\tag{23.2}
\]

因此

\[
\mathcal A_r\text{ 在 checkpoint }j\text{ 可出现}
\iff
d_j\mid r.
\tag{23.3}
\]

Atom projection由 divisor lattice上的 Möbius inversion给出：

\[
\boxed{
P_{\mathcal A_r}
=
\sum_{\substack{q\mid D\\r\mid q}}
\mu\left(\frac qr\right)P_q.
}
\tag{23.4}
\]

从而

\[
\boxed{
\|P_{\mathcal A_r}U\|_2^2
=
\sum_{\substack{q\mid D\\r\mid q}}
\mu\left(\frac qr\right)
\|P_qU\|_2^2.
}
\tag{23.5}
\]

实现完全使用 integers与 `Fraction`。若 $U\in\mathcal V_d$，令其一个 period上的统一
integer numerators为 $v_0,\ldots,v_{h-1}$，即 $U(x)=v_{x\bmod h}/D$。对
$q\mid D$ 且 $d\mid q$，写

\[
R=\frac qd,
\qquad
t=\frac hR,
\qquad
S_a=\sum_{k=0}^{R-1}v_{a+kt}.
\tag{23.6}
\]

则 residue averaging直接给

\[
\boxed{
\|P_qU\|_2^2
=
\frac d{R D^2}
\sum_{a=0}^{t-1}S_a^2.
}
\tag{23.7}
\]

所以所有 projection norms与 atom energies均为 exact rationals。Checker逐 vector断言：

\[
\|P_{\mathcal A_r}U\|_2^2\ge0,
\qquad
\sum_{r\mid D}\|P_{\mathcal A_r}U\|_2^2=\|U\|_2^2,
\tag{23.8}
\]

且 centered vector的 constant atom $r=D$ energy为零。

## 24. Exact atom overwrite theorem

把 (22.10) 投影到 $\mathcal A_r$。由 (23.2) 与
$\rho_j\perp\mathcal V_\lambda$，得到四种完备情形。

若 $d_j\mid r$ 且 $d_{j+1}\mid r$，则

\[
\boxed{
P_{\mathcal A_r}U_{j+1}
=
P_{\mathcal A_r}U_j.
}
\tag{24.1}
\]

Atom vector连 coefficient都不改变。若 $d_j\mid r$ 但 $d_{j+1}\nmid r$，则旧 atom被
完全删除：

\[
P_{\mathcal A_r}U_{j+1}=0.
\tag{24.2}
\]

若 $d_j\nmid r$ 但 $d_{j+1}\mid r$，则该 atom是 pure rounding birth：

\[
P_{\mathcal A_r}U_{j+1}
=
P_{\mathcal A_r}\rho_j.
\tag{24.3}
\]

若两个 denominators都不整除 $r$，则该 atom在两端均为零。因此每个 atom只有

\[
\boxed{
\text{preserve exactly},
\qquad
\text{die},
\qquad
\text{be reborn from rounding}
}
\tag{24.4}
\]

三种非平凡动作，没有逐趟缓慢变形。

## 25. Nonnegative atom episode identity

固定 proper divisor $r<D$，把

\[
\{j:d_j\mid r\}
\tag{25.1}
\]

分解为 maximal contiguous runs $[a,b]$。由于 $d_s=D\nmid r$，每个 run都有
$d_{b+1}\nmid r$。由 overwrite theorem，atom vector在整个 run中原样不变。定义其 birth
energy

\[
\mathsf B_{a,r}
:=
\begin{cases}
\|P_{\mathcal A_r}U_1\|_2^2,
&a=1,\\[1mm]
\|P_{\mathcal A_r}\rho_{a-1}\|_2^2,
&a>1.
\end{cases}
\tag{25.2}
\]

该 episode在所有 checkpoints $a,\ldots,b$ 上具有相同 energy。定义 arithmetic lifetime

\[
\tau_{a,r}=d_{b+1}-d_a.
\tag{25.3}
\]

其对 $\mathsf W$ 的贡献精确为

\[
\sum_{j=a}^{b}
(d_{j+1}-d_j)\mathsf B_{a,r}
=
\boxed{
\tau_{a,r}\mathsf B_{a,r}.
}
\tag{25.4}
\]

对所有 proper atoms与全部 episodes求和，得到逐项非负的 exact identity：

\[
\boxed{
\mathsf W(b)
=
\sum_{\substack{r\mid D\\r<D}}
\sum_{\text{episodes }[a,b]\text{ of }r}
\tau_{a,r}\mathsf B_{a,r}.
}
\tag{25.5}
\]

Second Abel中的 negative $\mathsf G_j$ 是新 episodes的 birth rebate，later positive
$\mathsf G_j$ 是旧 episodes的 death。完整配对后，每个 episode自动成为非负的
birth-energy times lifetime。

每个 proper $r$ 至少遗漏一个 maximal prime power $P_p\mid D$。令
$F_p^+(d_a)$ 是 schedule中 birth后第一个含完整 $P_p$ 的 executed denominator。因为
$P_p\nmid r$，该 denominator不可能整除 $r$，所以

\[
\boxed{
d_{b+1}\le F_p^+(d_a),
}
\tag{25.6}
\]

并且

\[
\boxed{
\tau_{a,r}
\le
\min_{P_p\nmid r}
\left(F_p^+(d_a)-d_a\right).
}
\tag{25.7}
\]

Checker对每个输出 episode核对这个 missing-prime-power lifetime deadline。

## 26. Tiny full-episode regression

完整 episode ledger只对 $D\le20$ 启用，不对 exhaustive words逐个输出。对 (8.2) 的
$L=4$ move-maximizing word，checker得到六个 nonzero episodes，并精确核对

\[
\boxed{
\sum_{a,r}\tau_{a,r}\mathsf B_{a,r}
=
\frac{20}{3}
=
\mathsf W.
}
\tag{26.1}
\]

同一个 divisor atom可以有多个 separated episodes。例如 $r=4$ 先在 denominator $2$
的 initial packet中出现、在 $3$ 死亡，随后于 denominator $4$ rounding-reborn；$r=6$
也分别有 initial episode与 denominator $6$ 的 rebirth episode。这是 checker中的 exact
actual example，说明 atom type不等于 episode identity，rebirth必须单独编号。

## 27. Exact genealogy of the $528\to1092$ death

对 $L=16,d_{\rm target}=1092$ principal orbit，只在 source/destination checkpoints计算
atom projections。Target ledger得到 12 个 nonzero death atoms与 20 个 nonzero birth
atoms，并精确核对

\[
1092
\sum_{\substack{r:\,528\mid r\\1092\nmid r}}
\|P_{\mathcal A_r}U_{528}\|_2^2
=
\frac{446920215}{22}
=
\frac{1092}{528}\mathsf E_{528}^{\rm wit},
\tag{27.1}
\]

\[
1092
\sum_{\substack{r:\,1092\mid r\\528\nmid r}}
\|P_{\mathcal A_r}\rho_{528\to1092}\|_2^2
=
\frac{5000685}{11}
=
\mathsf E_{528\to1092}^{\rm rnd}.
\tag{27.2}
\]

二者之差重新得到

\[
\mathsf G_{528\to1092}
=
\frac{39719895}{2}.
\tag{27.3}
\]

### 27.1 Dominant death atom $r=55440$

其 common-space atom energy为

\[
\mathsf B_{28,55440}
=
\frac{768390481}{51480}.
\tag{27.4}
\]

它在 transition $26\to28$ rounding-born，随后所有 denominators $28,33,\ldots,528$
都整除 $55440$，故 vector原样存活。该 atom遗漏 maximal prime power $13$；birth前最近的
完整 $13$-cover是 $26$，birth后的下一个是 $1092$。因此

\[
\tau_{28,55440}=1092-28=1064,
\tag{27.5}
\]

并在 $1092$ 精确死亡。其 episode contribution为

\[
\boxed{
1064\mathsf B_{28,55440}
=
\frac{102195933973}{6435}
\approx1.3772\,DL.
}
\tag{27.6}
\]

它占该 transition全部 death atom energy约 $80.2341\%$。

### 27.2 Dominant death atom $r=102960$

其 energy为

\[
\mathsf B_{33,102960}
=
\frac{94642303}{25740}.
\tag{27.7}
\]

它在 transition $28\to33$ rounding-born，遗漏 maximal prime power $7$，birth前最近的
完整 $7$-cover是 $28$，下一 cover同样为 $1092$。所以

\[
\tau_{33,102960}=1092-33=1059,
\tag{27.8}
\]

episode contribution为

\[
\boxed{
1059\mathsf B_{33,102960}
=
\frac{33408732959}{8580}
\approx0.3377\,DL.
}
\tag{27.9}
\]

它占 death energy约 $19.7648\%$。两个 dominant atoms合计占

\[
\boxed{99.9988\%}
\tag{27.10}
\]

以上；其余十个 death atoms合计低于 $0.0012\%$。

因此 $27.556D$ 的来源已被明确判定：不是大量短寿命 atoms偶然同时死亡，也不是单一
prime atom，而是两个 early rounding-born composite atoms。它们各遗漏一个 maximal prime
power，分别等待 $13$-refresh与 $7$-refresh；两个 refresh方向恰好都在 denominator
$1092$ 首次重新出现。

### 27.3 Rounding births at $1092$

新 birth energy集中在另一组 composite atoms。前五个为

\[
r=16380,32760,65520,180180,360360,
\tag{27.11}
\]

分别占 rounding birth energy约

\[
74.4096\%,
18.6024\%,
6.2008\%,
0.6201\%,
0.1550\%.
\tag{27.12}
\]

它们合计超过 $99.987\%$，并在 denominators $2184,4368$ 或 $5544$ 死亡。也就是说
$1092$ 的 rounding没有重建刚死去的两个 atoms，而是把较小 rebate重分配到一组新的、寿命
明显更短的 episodes。

## 28. Birth genealogy of the negative $7\to8$ transition

对 $L=16,p=5$ staircase的 negative transition，target ledger得到 72 个 death atoms与
48 个 birth atoms，并核对

\[
8\sum_{\rm death}\mathsf B_r
=
\frac{111290}{7},
\qquad
8\sum_{\rm birth}\mathsf B_r
=
\frac{197776}{7}.
\tag{28.1}
\]

所以

\[
\mathsf G_{7\to8}
=
-\frac{86486}{7}.
\tag{28.2}
\]

与 principal death相反，这里是 broad short-lived rebirth。最大的 birth atoms为
$r=8,16,24,80,120,40$；大多在 denominator $9$ 死亡，少数活到 $10$。例如

\[
\|P_{\mathcal A_8}U_8\|_2^2
=
\frac{217733953}{120120},
\tag{28.3}
\]

但其 lifetime只有 $9-8=1$。因此 negative $\mathsf G$ 的确对应新 episodes出生，而非
旧 packet mysteriously gaining energy。

## 29. Exact remaining refresh-lifetime theorem

Atom episode identity把完整 binary upper problem等价改写为

\[
\boxed{
\sum_{r}
\sum_{\text{episodes born at }a}
\tau_{a,r}\mathsf B_{a,r}
=
O(DL).
}
\tag{29.1}
\]

分成 initial packets与 rounding-born packets：

\[
\mathsf W
=
\sum_r
\tau_{1,r}\|P_{\mathcal A_r}U_1\|_2^2
+
\sum_{a>1}
\sum_{\substack{r:\,d_a\mid r\\d_{a-1}\nmid r}}
\tau_{a,r}
\|P_{\mathcal A_r}\rho_{a-1}\|_2^2.
\tag{29.2}
\]

真正的新正向 theorem是 rounding spectrum与 refresh lifetime的联合 Carleson bound：

\[
\boxed{
\sup_b
\sum_{a>1}
\sum_{\substack{r:\,d_a\mid r\\d_{a-1}\nmid r}}
\tau_{a,r}
\|P_{\mathcal A_r}\rho_{a-1}\|_2^2
=
O(DL).
}
\tag{29.3}
\]

第 27 节表明，必须特别控制 early transitions $26\to28$ 与 $28\to33$ 怎样把 rounding
energy集中到分别遗漏 $13$-layer与 $7$-layer的两个 composite atoms；单独控制 death
transition $528\to1092$ 已经瞄错时间方向。

截至第 29 节尚未证明 (29.3)，所以当时仍不建立 Report 82。合格负结果也必须来自
explicit actual inputs，使 (25.5) 的 episode sum达到 $\omega(DL)$；单独的长
arithmetic lifetime或某个未实现 height pattern不够。第 30--36 节随后正是按此门槛
闭合负结果。

## 30. Codimension-one prime atom and the cyclic fan

本节以后只取

\[
\frac L2<p<L,
\qquad p\text{ prime}.
\tag{30.1}
\]

于是 $v_p(D)=1$、$P_p=p$，而 frozen construction的 initial carrier精确为

\[
F_{p,0}=2p.
\tag{30.2}
\]

记

\[
h=\frac D{2p}.
\tag{30.3}
\]

因为 $p\nmid h$，residues

\[
c_k=kh\pmod p,
\qquad 0\le k<p,
\tag{30.4}
\]

排列 $\mathbb Z/p\mathbb Z$。定义 thresholds与 binary word

\[
T_{c_k}=kh,
\qquad
b_x^{(p)}=\mathbf 1_{\{x\ge T_{x\bmod p}\}}.
\tag{30.5}
\]

这里

\[
0\le T_c\le(p-1)h<ph=\frac D2,
\tag{30.6}
\]

所以 (30.5) 在 $[0,D)$ 上没有截断边界歧义。这是完全由 $(L,p)$ 给出的 input，不搜索
component assignments、ideals或 thresholds。

对 proper divisor $r_p=D/p$，codimension-one atom满足

\[
P_{\mathcal A_{D/p}}=P_{D/p}-P_D.
\tag{30.7}
\]

若 $U$ centered，则 $P_DU=0$。设某个不含 $p$ 的 checkpoint denominator为 $d$，并令

\[
Z_c=\#\{x:b_x=0,\ x\equiv c\pmod p\},
\qquad
w=\sum_cZ_c.
\tag{30.8}
\]

因为 $p\mid D/d$，把 common-space height vector沿 modulo-$p$ fibers平均，直接得到

\[
(P_{D/p}U)(x)
=
\frac pD\left(Z_{x\bmod p}-\frac wp\right).
\tag{30.9}
\]

每个 residue fiber有 $D/p$ 个 positions，故

\[
\boxed{
\|P_{\mathcal A_{D/p}}U\|_2^2
=
\frac pD
\sum_{c=0}^{p-1}
\left(Z_c-\frac wp\right)^2.
}
\tag{30.10}
\]

这就是 prime-atom identity；它不需要完整 Möbius ledger。

## 31. Prefix fixedness of the fan

先看任意 $p$-divisible gap $t$。同一 residue modulo $p$ 中，(30.5) 的 bits随 physical
position单调不减，所以

\[
b_x^{(p)}\le b_{x+t}^{(p)}.
\tag{31.1}
\]

故全部这种 passes为 no-op。

再看 carrier gap $h$。若 $x\bmod p=c_k$ 且 $k<p-1$，则

\[
(x+h)\bmod p=c_{k+1},
\qquad
T_{c_{k+1}}=T_{c_k}+h.
\tag{31.2}
\]

所以 $x\ge T_{c_k}$ 蕴含 $x+h\ge T_{c_{k+1}}$。在 wrap
$c_{p-1}\to c_0$ 时，$T_{c_0}=0$，结论仍成立。因此

\[
b_x^{(p)}\le b_{x+h}^{(p)}.
\tag{31.3}
\]

迭代 (31.3) 又说明 fan被 $h$ 的每个整数倍固定。

令 $V_p$ 是 carrier $2p$ 以后第一个 executed denominator且 $p\mid V_p$。在 $V_p$
以前：

- 若 $p\nmid d$，则 $v_p(D)=1$ 给出 $p\mid D/d$；
- 若 $p\mid d$ 且 $d\le L$，由 $p>L/2$ 只能有 $d=p$，其 gap为 $2h$；
- initial carriers中，别的 odd prime carrier只含该 prime与 $2$-power，$p=2$ 的 carrier
  只另用 $3$-power；所以含 $p$ 的只有本身的 $2p$，其 gap为 $h$。

故每个 pre-$V_p$ gap不是被 $p$ 整除，就是 $h$ 的整数倍。由上面的两个 fixedness
结论，

\[
\boxed{
b^{(p)}\in
\operatorname{Fix}(h_j:\ d_j<V_p).
}
\tag{31.4}
\]

特别地，这是一个 prefix-fixed actual input；没有 reachability假设。令 $a_p$ 为 $2p$
之后第一个 executed denominator。则 $p\nmid a_p$，atom $D/p$ 在 checkpoint $a_p$
rounding-born，此前没有经历任何 input变化。

## 32. Exact Beatty energy and a uniform lower bound

由 $T_{c_k}=kh\equiv c_k\pmod p$，residue $c_k$ 中严格位于 threshold之前的 positions
精确为

\[
Z_{c_k}
=
\frac{kh-c_k}{p}
=
\left\lfloor\frac{kh}{p}\right\rfloor.
\tag{32.1}
\]

所以 (30.10) 给出 exact Beatty formula

\[
\boxed{
\mathsf B_p
=
\frac pD
\sum_{k=0}^{p-1}
\left(
\left\lfloor\frac{kh}{p}\right\rfloor
-
\frac1p\sum_{u=0}^{p-1}
\left\lfloor\frac{uh}{p}\right\rfloor
\right)^2.
}
\tag{32.2}
\]

为给出 uniform下界，写

\[
h=mp+s,
\qquad 0\le s<p.
\tag{32.3}
\]

令 centered vectors

\[
u_k=k-\frac{p-1}{2},
\qquad
e_k=
\left\lfloor\frac{ks}{p}\right\rfloor
-
\frac1p\sum_{v=0}^{p-1}
\left\lfloor\frac{vs}{p}\right\rfloor.
\tag{32.4}
\]

则 (32.2) 中的 centered Beatty vector为 $mu+e$，并且

\[
\|mu\|_2^2
=
m^2\frac{p(p^2-1)}{12}.
\tag{32.5}
\]

$\lfloor ks/p\rfloor$ 的 range小于 $p$。由有限序列的 variance-range bound，

\[
\|e\|_2\le\frac{p^{3/2}}2.
\tag{32.6}
\]

又因 $\log D_L=\Theta(L)$ 且 $p\le L$，

\[
m=\left\lfloor\frac{D}{2p^2}\right\rfloor\longrightarrow\infty
\tag{32.7}
\]

uniformly over (30.1)。对充分大 $L$，(32.6)至多为 (32.5) square-root的一半。
Reverse triangle inequality于是给出

\[
\sum_k
\left(
Z_{c_k}-\frac wp
\right)^2
\ge
m^2\frac{p(p^2-1)}{48}.
\tag{32.8}
\]

同样对充分大 $L$，$m\ge h/(2p)$。代回 (32.2)：

\[
\boxed{
\mathsf B_p
\ge
\frac{D(p^2-1)}{768p^2}
\ge
\frac D{1024}.
}
\tag{32.9}
\]

更精确地，$\|e\|_2/\|mu\|_2=O(1/m)$，所以

\[
\mathsf B_p
=
\left(\frac1{48}+o(1)\right)D.
\tag{32.10}
\]

## 33. Large-prime long-cover-gap counting

记 geometric backbone denominators为 $(V_j)$。在 $[L,L^2)$ 内，它们逐项至少翻倍，
所以总数至多

\[
1+\lceil\log_2L\rceil.
\tag{33.1}
\]

当 $L$充分大时，任意 $v<L^2$ 至多含有两个不同的 $(L/2,L)$ primes；否则

\[
v>\left(\frac L2\right)^3>L^2.
\tag{33.2}
\]

故所有 $L^2$ 以下的 backbone denominators合计至多碰到
$2(1+\lceil\log_2L\rceil)$ 个大素数。

另一方面，PNT的固定比例区间推论给出，对充分大 $L$，

\[
\#\{p:L/2<p<L\}
\ge
\frac{L}{4\log L}.
\tag{33.3}
\]

右侧最终严格大于 (33.1) 的两倍。因此可选一个 $p$，使 carrier $2p$ 以后、$L^2$
以前没有 backbone denominator含 $p$。

还需审计另外三类 denominators：

- dense block中含 $p$ 的只有 $p$；
- initial carrier burst中含 $p$ 的只有自身 carrier $2p$；
- 每个 prime chain的第一次真正 quadratic refresh满足
  \[
  F_{q,1}\ge LF_{q,0}^2\ge L^3,
  \tag{33.4}
  \]
  所以 $L^2$ 以下没有 quadratic refresh。

由此所选 prime满足

\[
\boxed{V_p\ge L^2.}
\tag{33.5}
\]

Frozen union的相邻 denominator ratio小于 $4$。因为 carrier为 $2p$，其 immediate
successor满足

\[
a_p<8p<8L.
\tag{33.6}
\]

所以对充分大 $L$，prime-atom episode lifetime满足

\[
\boxed{
\tau_p=V_p-a_p
\ge L^2-8L
\ge\frac{L^2}{2}.
}
\tag{33.7}
\]

注意这个 counting只排除固定 schedule中很少的 early backbone covers；没有搜索或修改
schedule。

## 34. One actual atom episode closes the binary gate

在 checkpoint $a_p$，atom $D/p$ 的 birth energy由 (32.9) 至少为 $D/1024$。从
$a_p$ 到 $V_p$ 前，每个 denominator都不含 $p$，故都整除 $D/p$。Exact atom overwrite
theorem说明该 atom vector及其 energy逐 checkpoint原样 preserve；在 $V_p$，由于
$V_p\nmid D/p$，它被完全删除。

因此 atom episode identity中的这一个非负 summand已经给出

\[
\boxed{
\mathsf W(b^{(p)})
\ge
(V_p-a_p)\mathsf B_p
\ge
\frac{DL^2}{2048}.
}
\tag{34.1}
\]

这里没有相加不同 primes、不同 inputs或不同 stage maxima。它是一个 formulaic input的
一个真实 atom episode。

由 two-sided height theorem (12.12)，

\[
C_{\rm move}^{01}(b^{(p)})
>
\mathsf I_0
+
\frac14
\left(\mathsf W(b^{(p)})-\frac{2D}{3}\right).
\tag{34.2}
\]

$\mathsf I_0\ge0$，所以 (34.1) 强迫

\[
\boxed{
C_{\rm move}^{01}(b^{(p)};\omega_L^{\rm refresh})
=
\Omega(DL^2).
}
\tag{34.3}
\]

例如再增大 asymptotic threshold后可从上述 coarse constants取
$C_{\rm move}^{01}\ge DL^2/16384$。特别地，

\[
\frac{C_{\rm move}^{01}}{DL}=\Omega(L)\longrightarrow\infty.
\tag{34.4}
\]

这正式否定 frozen quadratic-refresh schedule的完整 binary same-orbit
$O(DL)$ gate。General refresh-lifetime upper packing、quartic signed renewal或 multilevel
potential都不再能挽救这个 schedule。

## 35. Correct binary-to-permutation and physical lifts

这里必须修正一个容易写得过强的说法。把 zero positions与 one positions分别按 initial
position赋递增 ranks，并不保证每一趟 permutation moves与 binary moves相等：非相邻
cross-bit swap可以越过同 bit元素，稍后产生额外的 same-bit rank inversion。

所需且始终正确的是逐趟 domination。任取一个 distinct-rank refinement $x$，使较小的
$w$ 个 ranks恰好位于 zero positions。记该 threshold projection为 $\phi(x)=b$。Stable
chain sorting与 monotone threshold projection交换：

\[
\phi(F_hx)=F_h\phi(x).
\tag{35.1}
\]

在任意一趟的每条 $h$-chain上，permutation inversion数至少包含全部
one-before-zero cross-threshold pairs；后者精确等于 binary chain moves。因此逐 stage有

\[
\kappa_h(x)\ge\kappa_h^{01}(\phi(x)).
\tag{35.2}
\]

结合 (35.1) 归纳整个 orbit，得到

\[
\boxed{
C_{\rm move}(x;\omega_L^{\rm refresh})
\ge
C_{\rm move}^{01}(b^{(p)};\omega_L^{\rm refresh})
=
\Omega(DL^2).
}
\tag{35.3}
\]

额外 same-bit swaps只加强 lower bound；不需要错误的逐趟 equality。

对 $N=KD^2$ 应用已有 exact block-order lift (6.4)，成本放大 $N/D$ 倍：

\[
\boxed{
\mathscr B_N(D^2,D)
\ge
\Omega(NL^2)
=
\Omega\!\left(N(\log M)^2\right),
\qquad M=D^2.
}
\tag{35.4}
\]

这里使用 $\log D=\Theta(L)$。所以该 family不仅没有达到 $O(N\log M)$，还被一个
formulaic actual permutation family击穿一个 $\Theta(\log M)$ 因子。

## 36. Exact finite regression and status

Checker新增

```powershell
python -B tools/shell_sort_chebyshev_lcm_bridge.py `
  --limit 16 `
  --refresh-binary-prime-fan 13
```

公式模式。实现使用 frozen chain中的 actual $F_{p,0}$，所以也允许

```powershell
python -B tools/shell_sort_chebyshev_lcm_bridge.py `
  --limit 16 `
  --refresh-binary-prime-fan 7
```

作为 generalized-carrier identity regression；此时 carrier是 $28=4p$，不是渐近 theorem
中的 $2p$。

对 $L=16,p=13$，exact output为

\[
F_{p,0}=26,
\quad a_p=28,
\quad V_p=1092,
\quad \tau_p=1064,
\tag{36.1}
\]

\[
\mathsf B_p
=
\frac{768390481}{51480},
\qquad
\tau_p\mathsf B_p
=
\frac{102195933973}{6435}.
\tag{36.2}
\]

这与第 27 节 principal genealogy中的 $r=D/13=55440$ dominant atom完全相同，不只是
近似同阶。

对 $L=16,p=7$，exact generalized-carrier regression为

\[
F_{p,0}=28,
\quad a_p=33,
\quad V_p=1092,
\quad \tau_p=1059,
\tag{36.3}
\]

\[
\mathsf B_p
=
\frac{94642303}{25740},
\qquad
\tau_p\mathsf B_p
=
\frac{33408732959}{8580}.
\tag{36.4}
\]

它同样精确等于第 27 节的 $r=D/7=102960$ dominant atom。两项 finite数据只核对
formula、fixedness、atom identity、episode contribution与 actual orbit；参数化 lower
bound来自第 30--35 节，不由 $L=16$ 外推。

至此，先前 (29.3) 的 positive refresh-lifetime Carleson target已被 explicit counterexample
否定。合格的负向门槛已经闭合：存在 formulaic actual binary inputs满足

\[
\boxed{
\mathsf W(b_L)=\Omega(D_LL^2),
\qquad
C_{\rm move}^{01}(b_L)=\Omega(D_LL^2).
}
\tag{36.5}
\]

这些定理现已抽取为负向 Report 82。一般 composite-atom upper packing不再是 frozen
schedule的开放主线；本 scratch继续保留 Bellman、CRT、atom genealogy与 finite
theorem-finding细节。
