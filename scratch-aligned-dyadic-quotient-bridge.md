# Scratch：aligned dyadic quotient bridge laboratory

状态：未编号 bridge-analysis precursor；其 pure Haar actual-cost obstruction 已升格为
[第 76 篇](76-haar-fiber-obstruction-to-nested-divisor-bridges.md)。

本 note 只研究

\[
M=2^Lm,
\qquad
\mathcal B^{\rm dyad}_{M\downarrow m}
=
(M/2,M/4,\ldots,2m),
\]

并把它作为第一个具有精确 cross-scale residue transport 结构的 bridge
laboratory。它不是传统 powers-of-two Shellsort 的重新包装：预期输入类是
scale-\(M\) dense anchor 的共同固定像，而非任意 permutations。

本篇完成两个基础任务：

1. 证明每个 binary threshold height vector 在 dyadic divisor pass 下的精确
   subgroup balancing dynamics；
2. 求出每个 dyadic stage 的 two-list alternating merge moves，并把它写成一个
   exact prefix-walk formula 与一个真实 quadratic-detail drop bound。

第二项同时暴露一个关键尺度因子：实际 merge accounting 自然产生的是

\[
2^{q-1}\|\Delta_q\ell\|_2^2,
\]

而不是未加权的 \(\|\Delta_q\ell\|_2^2/M\)。因此普通 anchor Poincaré bound
尚未给出 bridge theorem；下一关是 weighted dyadic square function，而不是先发明
generic Fourier potential。

## 1. Binary \(M\)-height coordinates

固定 binary word

\[
b\in\{0,1\}^N,
\]

并把 \(0\) 称为 low bit。假设 \(b\) 已被 gap \(M\) 排序。对
\(0\le r<M\)，令

\[
c_r
=
\#\{k\ge0:r+kM<N\}
\]

为 residue \(r\) 的 physical capacity，并定义 low height

\[
\ell_r
=
\#\{k\ge0:r+kM<N,\ b_{r+kM}=0\}.
\tag{1.1}
\]

由于每条 \(M\)-chain 已排序，word 在该 residue 上精确为

\[
\underbrace{0\cdots0}_{\ell_r}
\underbrace{1\cdots1}_{c_r-\ell_r}.
\tag{1.2}
\]

所以 binary threshold state 完全由

\[
\ell=(\ell_0,\ldots,\ell_{M-1})
\]

描述。这里不假设 \(M\mid N\)；各 \(c_r\) 只可能相差一。

## 2. 任意 cutoff 下的精确 subgroup balancing

令

\[
d\mid M,
\qquad
h=M/d.
\]

对每个 \(0\le a<h\)，定义 residue coset

\[
C_{a,d}
=
\{a,a+h,\ldots,a+(d-1)h\}
\tag{2.1}
\]

以及其中的 low mass

\[
S_{a,d}
=
\sum_{j=0}^{d-1}\ell_{a+jh}.
\tag{2.2}
\]

### Theorem 2.1（exact binary height transition）

令

\[
b'=F_hb
\]

并以 \(\ell'\) 表示其 \(M\)-residue low heights。写

\[
S_{a,d}=dQ_{a,d}+u_{a,d},
\qquad
0\le u_{a,d}<d.
\]

则对全部 \(a,j\)，有精确公式

\[
\boxed{
\ell'_{a+jh}
=
Q_{a,d}
+
\mathbf 1_{\{j<u_{a,d}\}}.
}
\tag{2.3}
\]

因此：

1. 每个 coset \(C_{a,d}\) 的 total low mass 精确保持；
2. 同一 coset 内的全部输出 heights 两两相差至多一；
3. 输出是 coset average 的 floor/ceiling balancing；
4. 全局 threshold weight 精确保持；
5. 输出仍被 gap \(M\) 排序；
6. 这些结论对任意 \(N\) 成立，不需要 \(M\mid N\) 或 boundary error term。

### Proof

gap-\(h\) chain 的 positions 可唯一写成

\[
a+kh,
\qquad
k\ge0,
\]

其中 \(0\le a<h\)。再写

\[
k=j+dq,
\qquad
0\le j<d,
\]

便得到

\[
a+kh
=
a+jh+qM.
\tag{2.4}
\]

所以该 \(h\)-chain 按顺序循环访问

\[
a,a+h,\ldots,a+(d-1)h
\]

这 \(d\) 个 \(M\)-residues，然后进入下一 \(M\)-level。输入在 residue
\(a+jh\) 中有 \(\ell_{a+jh}\) 个 low bits，故整条 \(h\)-chain 的 low bits
总数正是 \(S_{a,d}\)。

binary \(h\)-sort 把这些 low bits 放入 chain 的前 \(S_{a,d}\) 个 slots。前
\(S_{a,d}=dQ_{a,d}+u_{a,d}\) 个 nonnegative integers 中，residue class
\(j\bmod d\) 出现 \(Q_{a,d}+1\) 次当且仅当 \(j<u_{a,d}\)，否则出现
\(Q_{a,d}\) 次。这正是 (2.3)。

由于前 \(S_{a,d}\) 个 slots 本来就在 finite \(h\)-chain 中，公式自动尊重所有
finite capacities；不存在额外 top-boundary correction。每个固定 \(M\)-residue
取得的 low slots 仍是其 subsequence 的前缀，所以输出继续 \(M\)-sorted。
\(\square\)

### Remark 2.2（alignment 的准确边界）

dyadic bridge 仍需要 \(m\mid M\) 与 \(M/m=2^L\)，因为这是 nested divisor
structure 本身。但 Theorem 2.1 说明 binary height dynamics 不需要 \(M\mid N\)。
以后若出现 cutoff loss，它只能来自 anchor construction、permutation-level cost
comparison 或最终 schedule rounding，而不能归因于这一步 subgroup compaction。

## 3. Dyadic conditional expectations 与 character routing

令

\[
h_q=M/2^q,
\qquad
0\le q\le L,
\]

并令 \(\mathbb E_q\) 是在每个 size-\(2^q\) coset 上取平均的正交投影：

\[
(\mathbb E_qf)_{a+jh_q}
=
\frac1{2^q}
\sum_{v=0}^{2^q-1}f_{a+vh_q}.
\tag{3.1}
\]

这些 projections 嵌套：

\[
\mathbb E_q\mathbb E_{q-1}
=
\mathbb E_q.
\]

定义 martingale detail

\[
\Delta_q
=
\mathbb E_{q-1}-\mathbb E_q.
\tag{3.2}
\]

由 Theorem 2.1，第 \(q\) 个 dyadic pass 后的 height vector 满足

\[
\boxed{
\ell^{(q)}
=
\mathbb E_q\ell^{(0)}+\rho_q,
}
\tag{3.3}
\]

其中每个 size-\(2^q\) coset 上

\[
\sum_{r\in C}\rho_{q,r}=0,
\qquad
|\rho_{q,r}|<1.
\tag{3.4}
\]

更精确地，若该 coset 的 remainder 为 \(u\)，则

\[
\sum_{r\in C}\rho_{q,r}^2
=
u-\frac{u^2}{2^q}
\le
\frac{2^q}{4}.
\]

所以

\[
\boxed{
\|\rho_q\|_2^2\le\frac M4.
}
\tag{3.5}
\]

这里 (3.3) 直接依赖原始 coset masses，而不依赖之前 rounding 的具体 orientation：
前 \(q-1\) 个 passes 都在 size-\(2^q\) parent coset 内部搬运 bits，故 parent total
始终保持。

对 character

\[
e_s(r)
=
\exp(2\pi isr/M)
\]

有

\[
\boxed{
\mathbb E_qe_s
=
\begin{cases}
e_s,&2^q\mid s,\\
0,&2^q\nmid s.
\end{cases}
}
\tag{3.6}
\]

因此 frequency \(s\ne0\) 的 linear component 在第一个满足 \(2^q\nmid s\) 的
stage 被消除。能穿过全部 bridge 的 frequencies 必须满足

\[
2^L=M/m\mid s;
\]

这些 characters 已经是 modulus \(m\) 上的 modes。Actual integer balancing 与
linear projection 的差只有 (3.4)–(3.5) 的 rounding profile；它可能产生新的低振幅
harmonics，但不能保留被 annihilate 的原 large-amplitude component。

## 4. Two-list alternating merge 的 exact move count

第 \(q\) 个 pass 前，状态已被 gap

\[
h_{q-1}=2h_q
\]

排序。因此每条 gap-\(h_q\) chain 是两条 sorted \(h_{q-1}\)-chains 的交错：

\[
A_0,B_0,A_1,B_1,\ldots.
\tag{4.1}
\]

由于 finite cutoff，\(A\) 的长度等于 \(B\) 的长度或多一。下面的公式允许这两种
情况。

设 \(u=|A|\)、\(v=|B|\)、\(u-v\in\{0,1\}\)，并按 value 递增扫描
\(A\cup B\)。在前 \(n\) 个 smallest values 中，记

\[
a_n
=
\#\{A\text{-values among the first }n\},
\]

\[
\delta_n
=
a_n-(n-a_n)
=
2a_n-n,
\qquad
\varepsilon_n
=
n\bmod2.
\tag{4.2}
\]

### Theorem 4.1（exact alternating-merge accounting）

把 (4.1) 排序所需的 successful gap-\(h_q\) moves 数为

\[
\boxed{
\kappa(A,B)
=
\sum_{n=1}^{u+v-1}
\left|
a_n-\left\lceil\frac n2\right\rceil
\right|
=
\frac12
\sum_{n=1}^{u+v-1}
|\delta_n-\varepsilon_n|.
}
\tag{4.3}
\]

等价地，若

\[
b_i
=
\#\{j:B_j<A_i\},
\]

则

\[
\boxed{
\kappa(A,B)
=
\sum_{i=0}^{u-1}|b_i-i|.
}
\tag{4.4}
\]

### Proof

忽略 values，只记录 increasing merged order 中每个元素来自 \(A\) 还是 \(B\)，
得到一个 binary label word。初始 label word 是 alternating word

\[
ABAB\cdots.
\]

两条原 lists 内部都已排序，所以全部 inversions 都是 cross-list inversions；一次
successful adjacent chain swap 正好交换一对相邻的异类 labels。因此 move count 是
merged label word 与 alternating label word 之间的 binary adjacent-transposition
distance。

两个相同重量 binary words 的 adjacent-transposition distance 等于全部 prefix count
差的 \(L^1\) area。Merged word 的前 \(n\) 项含 \(a_n\) 个 \(A\)，alternating
word 的前 \(n\) 项含 \(\lceil n/2\rceil\) 个 \(A\)，得到 (4.3)。

另一种收费方式是逐个考察 \(A_i\)。初始时它前面恰有 \(i\) 个 \(B\)-elements，
最终时恰有 \(b_i\) 个；它必须跨越 \(|b_i-i|\) 个 \(B\)-elements。每个 cross
swap 被唯一一个 \(A_i\) 计数，得到 (4.4)。\(\square\)

## 5. Merge cost 与真实 quadratic-detail drop

对固定 threshold \(t\)，令

\[
A_t=\#\{i:A_i\le t\},
\qquad
B_t=\#\{j:B_j\le t\},
\]

\[
\delta_t=A_t-B_t,
\qquad
\varepsilon_t=(A_t+B_t)\bmod2.
\tag{5.1}
\]

alternating merge 后，两条 child subsequences 取得

\[
\left\lceil\frac{A_t+B_t}{2}\right\rceil,
\qquad
\left\lfloor\frac{A_t+B_t}{2}\right\rfloor
\]

个 low values，所以其输出 difference 正是 \(\varepsilon_t\)。定义该 threshold 的
pair-detail drop

\[
\mathscr D_t(A,B)
=
\frac12
\left(
\delta_t^2-\varepsilon_t^2
\right)
\ge0.
\tag{5.2}
\]

对与 \(n\) 同 parity 的整数 \(\delta_n\)，逐点有

\[
\frac12|\delta_n-\varepsilon_n|
\le
\mathbf1_{\{\delta_n=-1\}}
+
\frac12(\delta_n^2-\varepsilon_n^2).
\tag{5.3}
\]

在每个 local union value 后的状态都对应某个 global threshold；其间的其他
thresholds 只会重复一个非负 detail drop。由 (4.3) 与 (5.3) 得到：

### Corollary 5.1（two-list merge inequality）

\[
\boxed{
\kappa(A,B)
\le
u+v
+
\sum_{t=0}^{N-2}\mathscr D_t(A,B).
}
\tag{5.4}
\]

对整个完整 gap pass 的所有 chains 求和，additive term 至多为 \(N\)。

## 6. Dyadic stage 的 exact weighted square function

令 \(x_0\) 已被 gap \(M\) 排序，并递归定义

\[
x_q=F_{h_q}x_{q-1}.
\]

回到 \(M\)-residue height vector。第 \(q\) 个 stage 的每个 size-\(2^q\)
parent coset 分裂为两个 size-\(2^{q-1}\) child cosets。对一个 threshold height
vector \(\ell\)，记两个 child totals 为 \(A_C(\ell),B_C(\ell)\)，并定义

\[
\mathsf V_q(\ell)
=
\frac12
\sum_C
\left(
A_C(\ell)-B_C(\ell)
\right)^2.
\tag{6.1}
\]

Corollary 5.1 立即给出实际 permutation pass cost：若 \(x_{q-1}\) 已被
gap \(h_{q-1}\) 排序，\(x_q=F_{h_q}x_{q-1}\)，则

\[
\boxed{
\kappa_{h_q}(x_{q-1})
\le
N
+
\sum_{t=0}^{N-2}
\left[
\mathsf V_q(\ell^{(t)}(x_{q-1}))
-
\mathsf V_q(\ell^{(t)}(x_q))
\right].
}
\tag{6.2}
\]

这已经支付真实 permutation moves；没有先对全部 binary moves 作带 value-gap 的
过计数。

另一方面，由 (3.2) 的定义直接计算得

\[
\boxed{
\mathsf V_q(\ell)
=
2^{q-1}\|\Delta_q\ell\|_2^2.
}
\tag{6.3}
\]

确实，若一个 child 含 \(d_0=2^{q-1}\) 个 residues、两个 child totals 的差为
\(\delta\)，则该 parent 对
\(\|\Delta_q\ell\|_2^2\) 的贡献为

\[
\frac{\delta^2}{2d_0},
\]

乘以 \(d_0\) 后正是 \(\delta^2/2\)。

前 \(q-1\) 个 stages 都在 size-\(2^{q-1}\) child cosets 内部搬运，因此

\[
\mathsf V_q(\ell^{(t)}(x_{q-1}))
=
\mathsf V_q(\ell^{(t)}(x_0)).
\tag{6.4}
\]

丢掉 (6.2) 中非负的 output residual 后，对整个 bridge 求和得到

\[
\boxed{
\sum_{q=1}^{L-1}
\kappa_{M/2^q}(x_{q-1})
\le
N(L-1)
+
\sum_{t=0}^{N-2}
\sum_{q=1}^{L-1}
2^{q-1}
\|\Delta_q\ell^{(t)}(x_0)\|_2^2.
}
\tag{6.5}
\]

式 (6.5) 是 aligned dyadic bridge 的第一个真实 suffix-aware accounting。它同时
说明最初候选的未加权 martingale budget

\[
\frac1M
\sum_t\sum_q
\|\Delta_q\ell^{(t)}\|_2^2
\tag{6.6}
\]

尚不是 cost certificate。实际 merge identity 带有 scale weight \(2^{q-1}\)。普通
Poincaré orthogonality 只给出

\[
\sum_q\|\Delta_q\ell\|_2^2
\le
\|\ell-\bar\ell\|_2^2,
\]

不能直接控制 (6.5) 的 weighted square function。

这不是 dyadic bridge 的负定理。它精确规定了还需证明的额外结构：要么 dense
anchor 的 order-ideal geometry 强迫

\[
\sum_t\sum_q
2^{q-1}\|\Delta_q\ell^{(t)}\|_2^2
=
O(N\log(M/m)),
\tag{6.7}
\]

则 bridge cost 已闭合。但 (6.7) 只是充分条件，不是必要条件：(5.4) 把 exact
\(L^1\) prefix-walk area 用 global-threshold quadratic drop 上界，可能同时因
threshold repetition 与 squaring 产生松弛。若 (6.7) 失败，必须先回到 (4.3) 的
exact merge functional；只有同一个合法 family 也使 exact moves 超过目标预算时，
才能把它称为 multiscale Haar refusal packet。

## 7. Character actual orbit 的已闭合部分

对任何合法 threshold height profile，Theorem 2.1 已经完全决定其 dyadic actual
orbit：第 \(q\) 个输出只依赖原始 size-\(2^q\) coset totals，并按 (2.3) balancing。
因此对 Report 75 型 character profile：

1. 第一个 \(2^q\nmid s\) 的 stage 消除其 linear character component；
2. floor/ceiling rounding 留下 pointwise amplitude 小于一的 residue profile；
3. 后续 stage 不会从旧 subcoset orientation 恢复已消除的大振幅 component，因为它
   重新由更大 parent coset 的 conserved total 决定；
4. \(2^L\mid s\) 的 modes 穿过 bridge，并精确 alias 到 modulus \(m\)。

尚未闭合的是将不同 thresholds 的 character profiles 组合成一个 permutation 时，
(6.5) 的 weighted details 能否被 anchor constraints 统一控制。单 character
annihilation 本身不足以推出便宜 bridge。

## 8. Pure Haar 诊断的后续结果

第 76 篇已经对由 (4.3) 定义的 exact dyadic merge area 完成审计。一个单层
\(0/1\) Haar height-key permutation被 top anchor 与此前所有 dyadic passes 固定，
并在第 \(q\) 趟精确产生

\[
\kappa_{M/2^q}
=
\frac N4\left(2^{q-1}-1\right).
\]

所以 (6.5) 暴露的 scale weight 不是纯 quadratic-majorant artifact。第 76 篇进一步
把 witness 推广到任意 mixed-radix nested-divisor bridge，并与 bounded-gap footrule
transport 组合得到

\[
\mathscr B_N(M,m)
\ge
cN(M/m)^{1/3}-O(N).
\]

因此不再尝试 (6.7) 或其他 weighted dyadic upper bound；aligned dyadic 与全部
nested-divisor generalizations 均已关闭。

因此 aligned dyadic bridge 的当前结论是：

\[
\boxed{
\begin{array}{c}
\text{threshold dynamics 完全闭合，character routing 完全显式；}\\
\text{two-list actual moves 具有 exact merge accounting；}\\
\text{scale weight 已由 pure Haar permutation实现为真实 actual-move obstruction。}
\end{array}
}
\]

第 77 篇随后证明，改成 bounded-quotient Euclidean remainder shear也不能救活该
anchor--bridge blueprint：reflected top-modulus principal semigroup ideal在首次
\(\sqrt M\)-crossing cell产生 \(\Omega_A(N\sqrt M)\) actual moves。两项结果分别关闭
nested fibers 与 bounded-quotient nonnested shears；arbitrary irregular sparse
bridges仍未覆盖。第 78 篇再以两次 quotient transport与 principal box三分法去掉
quotient bound，故所有穿过 \(\sqrt M\) 的 Euclidean remainder ladders均关闭；
第 79 篇又用 Apéry staircase关闭全部 fixed-power shallow Euclidean transitions。
真正 non-Euclidean bridges与 \(M/m=O((\log M)^5)\) near-anchor窗口仍未覆盖。
