# Scratch：rank-window contraction 与 arithmetic halver blocks

状态：未编号 theorem-finding note；其 scale-uniform 构造问题后来由
[第 73 篇](73-sparse-tail-obstruction-to-uniform-rank-halvers.md)的参数化
sparse-tail obstruction 否定。

本 note 重新打开的对象只有 multiscale arithmetic halvers。它不统计 closure holes，
不寻找 additive witnesses，也不按 crossing occupancy 给 swaps 分类。状态变量是

\[
D(x)
=
\max_{0\le v<N}
\left|\operatorname{pos}_x(v)-v\right|.
\]

本轮完成：

1. displacement-to-cost 引理；
2. 一个比预期更强的 stability theorem：\(D(F_hx)\le D(x)\)；
3. rank window 与全部 binary thresholds 的精确等价，包括反向 permutation lift；
4. multiscale rank-window 充分定理；
5. 常数大小 cyclic gap set 不可能具有 uniform spectral gap 的 Dirichlet bound；
6. exact finite binary halver-block search 与一个自然参数化假说的首次 falsification。

这些结果只建立了新构造问题的正确接口。在本 scratch 阶段尚无 scale-uniform
halver block；后续第 73 篇达到负结果成篇门槛并关闭 uniform rank-window 路线。

## 1. Displacement-to-cost 引理

令 \(x_i=a>x_j=b=x_{i+dh}\) 是一个 \(h\)-chain inversion，其中
\(d\ge1\)。由

\[
|i-a|\le D(x),
\qquad
|j-b|\le D(x),
\]

以及互异整数 \(a>b\)，有

\[
i+D(x)
\ge
a
>
b
\ge
j-D(x).
\]

因此

\[
\boxed{j-i<2D(x).}
\]

固定左端点 \(i\)，同一 \(h\)-chain 中可能成为 inversion 右端点的位置是

\[
i+h,i+2h,\ldots
\]

且都严格小于 \(i+2D(x)\)。其数量至多

\[
\left\lceil\frac{2D(x)}h\right\rceil.
\]

对全部 \(i\) 求和得到

\[
\boxed{
\kappa_h(x)
\le
N\left\lceil\frac{2D(x)}h\right\rceil.
}
\]

这个 bound 可以略微减去边界与 strict-inequality 余量，但当前形式已足够。若
\(D(x)\le Ah\)，则

\[
\kappa_h(x)
\le
N\lceil2A\rceil.
\]

标准 gapped insertion comparison bound 给出

\[
\chi_h(x)
\le
\kappa_h(x)+N-h
\le
\kappa_h(x)+N.
\]

所以 \(D(x)=O(h)\) 时，该 pass 的 successful moves 与元素 comparisons 都是
\(O(N)\)。

## 2. Gap-sort 对 rank displacement 精确单调

原建议只需要

\[
D(F_hx)\le D(x)+h.
\]

实际成立更强的结论。

### 定理 2.1

对任意 permutation \(x\) 与任意 gap \(h\)，

\[
\boxed{D(F_hx)\le D(x).}
\]

### 证明

固定 value \(v\)，令 \(D=D(x)\)，并考察当前包含 \(v\) 的 \(h\)-chain，
其 slots 依次为

\[
q_0<q_1<\cdots<q_{\ell-1}.
\]

若 \(q_s<v-D\)，则该位置的 value \(u=x_{q_s}\) 满足

\[
u\le q_s+D<v.
\]

所以所有位于 \(v-D\) 左侧的 chain slots 都含有小于 \(v\) 的 values。
同理，若 \(q_s>v+D\)，则

\[
u\ge q_s-D>v,
\]

所以所有位于 \(v+D\) 右侧的 chain slots 都含有大于 \(v\) 的 values。

令 \(R\) 是该 chain 中小于 \(v\) 的 values 数。chain sort 后，\(v\) 位于
slot \(q_R\)。第一组不等式说明 \(q_R\ge v-D\)。第二组不等式说明所有
\(R+1\) 个不大于 \(v\) 的 chain values 都原本位于不超过 \(v+D\) 的 slots，
所以这些 slots 至少有 \(R+1\) 个，进而 \(q_R\le v+D\)。因此

\[
|q_R-v|\le D.
\]

对每个 \(v\) 取最大值得证。\(\square\)

这意味着 block 内无需另付 \(+h\) stability loss。只要 block 开始时
\(D\le AH\)，此后任意数量的 gap sorts 都保持 \(D\le AH\)。

## 3. Binary clean windows 的精确定义

对 threshold \(t\in\{0,\ldots,N-2\}\)，定义

\[
\phi_t(x)_i
=
\begin{cases}
0,&x_i\le t,\\
1,&x_i>t.
\end{cases}
\]

该 binary word 有 \(m=t+1\) 个 zeros。对一般具有 \(m\) 个 zeros 的 binary
word \(b\)，定义

\[
\boxed{b\text{ 是 }H\text{-clean}}
\]

当且仅当

\[
b_i=0
\quad(i<m-H),
\]

且

\[
b_i=1
\quad(i\ge m+H),
\]

其中区间自动与 \([0,N)\) 截断。也就是说，所有 disorder 都位于
\([m-H,m+H)\) 内。

这里有一个需要明确修正的 off-by-one：右侧条件是 \(i\ge m+H\)，等价于原
threshold 记号中的 \(i>t+H\)；左侧是 \(i<m-H=t+1-H\)。

定义最小 clean radius

\[
R(b)
=
\max\left\{
\max_{\substack{i<m\\b_i=1}}(m-i),
\quad
\max_{\substack{i\ge m\\b_i=0}}(i-m+1),
\quad
0
\right\}.
\]

则 \(b\) 是 \(H\)-clean 当且仅当 \(R(b)\le H\)。

## 4. Rank displacement 与全部 thresholds 等价

### 定理 4.1

对 permutation \(x\)，

\[
\boxed{
D(x)\le H
\quad\Longleftrightarrow\quad
\phi_t(x)\text{ 对每个 }0\le t<N-1\text{ 都是 }H\text{-clean}.
}
\]

### 正向

若位置 \(i<m-H=t+1-H\) 上有 bit \(1\)，则该位置的 value
\(v\ge t+1=m\)，从而

\[
v-i>H,
\]

与 \(D(x)\le H\) 矛盾。

若位置 \(i\ge m+H=t+1+H\) 上有 bit \(0\)，则 \(v\le t=m-1\)，从而

\[
i-v>H,
\]

也矛盾。

### 反向

固定 value \(v\) 的当前位置 \(i\)。若 \(v\ge1\) 且 \(i<v-H\)，取
\(t=v-1\)。此时 \(\phi_t(x)_i=1\)，但

\[
i<t+1-H,
\]

违反 \(H\)-clean。对 \(v=0\)，\(i<v-H\) 本来不可能。

若 \(v\le N-2\) 且 \(i>v+H\)，取 \(t=v\)。此时
\(\phi_t(x)_i=0\)，但

\[
i\ge t+1+H,
\]

违反 \(H\)-clean。对 \(v=N-1\)，\(i>v+H\) 本来不可能。因此

\[
|i-v|\le H
\]

对所有 \(v\) 成立。\(\square\)

## 5. 每个非恒定 clean binary word 都能 lift 回合法 permutation

上一定理只说明 permutation thresholds 落入 clean words。为了把 binary block
counterexample 反向提升成 permutation counterexample，还需要证明没有扩大非平凡
输入类。

### 定理 5.1

设 \(b\) 有 \(m\) 个 zeros、\(0<m<N\)，且是 \(H\)-clean。令 zero
positions 为

\[
z_0<z_1<\cdots<z_{m-1},
\]

one positions 为

\[
o_0<o_1<\cdots<o_{N-m-1}.
\]

在位置 \(z_j\) 放 value \(j\)，在位置 \(o_j\) 放 value \(m+j\)。所得
permutation \(x_b\) 满足

\[
D(x_b)\le H,
\qquad
\phi_{m-1}(x_b)=b.
\]

### 证明

显然 \(z_j\ge j\)。由于全部 zeros 都位于 \(m+H\) 左侧，在 \(z_j\) 后还要
容纳 \(m-1-j\) 个 zeros，所以

\[
z_j
\le
(m+H-1)-(m-1-j)
=
j+H.
\]

故 \(|z_j-j|\le H\)。另一方面，前 \(m-H\) 个位置全是 zeros，因此第
\(j\) 个 one 不早于位置 \(m-H+j\)；而任意位置 \(o_j\) 以前至多已有全部
\(m\) 个 zeros，故 \(o_j\le m+j\)。于是

\[
m+j-H
\le
o_j
\le
m+j.
\]

所以 \(D(x_b)\le H\)，threshold identity 按构造显然成立。\(\square\)

全零与全一 words 被每个 gap sort 固定，永远不可能成为 contraction failure；因此
它们无需借用不存在的 thresholds \(t=N-1\) 或 \(t=-1\)。

## 6. Block contraction 的 binary 当且仅当

chain sorting 与 monotone thresholding 交换：

\[
\phi_t(F_hx)
=
F_h(\phi_t(x)).
\]

对任意 gap block \(\mathcal G\) 迭代后仍有

\[
\phi_t(T_{\mathcal G}x)
=
T_{\mathcal G}(\phi_t(x)).
\]

结合定理 4.1 与 5.1，并单独处理两个恒定 words，得到精确等价：

\[
\boxed{
\begin{aligned}
&D(x)\le H_{\rm in}
\Longrightarrow
D(T_{\mathcal G}x)\le H_{\rm out}
\quad\text{对全部 permutations }x\\
&\qquad\Longleftrightarrow\\
&b\text{ 是 }H_{\rm in}\text{-clean}
\Longrightarrow
T_{\mathcal G}b\text{ 是 }H_{\rm out}\text{-clean}
\quad\text{对全部 binary words }b.
\end{aligned}
}
\]

所以 exact binary failure witness 自动 lift 成合法 permutation failure witness；无需
额外 reachability 假设。

## 7. Multiscale rank-window 充分定理

### 定理 7.1

固定常数

\[
A,b,c,C,\rho_-,\rho_+>0,
\qquad
1<\rho_-\le\rho_+.
\]

假设对每个 \(N\) 存在 scales

\[
H_0>H_1>\cdots>H_K\ge1,
\qquad
K=O(\log N),
\qquad
H_K=O(1),
\]

以及 blocks \(\mathcal G_1,\ldots,\mathcal G_K\)，满足：

1. \(D(x)\le AH_0\) 对全部初始 permutations 自动成立；
2. 每个 block 至多含 \(b\) 个 gaps；
3. scales 满足
   \[
   \frac{H_{k-1}}{\rho_+}
   \le
   H_k
   \le
   \frac{H_{k-1}}{\rho_-};
   \]
4. 每个 \(g\in\mathcal G_k\) 满足
   \[
   cH_k\le g\le CH_k;
   \]
5. 每个 block 对全部 permutations 满足
   \[
   D(x)\le AH_{k-1}
   \Longrightarrow
   D(T_{\mathcal G_k}x)\le AH_k;
   \]
6. blocks 连接后形成合法严格递减 gap schedule，并以 gap \(1\) 结束。

则标准 Shellsort 的 worst-case moves 与 comparisons 都是 \(O(N\log N)\)。

### 证明

进入 block \(k\) 时 \(D\le AH_{k-1}\)。由定理 2.1，block 内每个中间状态仍
满足同一 bound。对其中任意 gap \(g\ge cH_k\)，

\[
\begin{aligned}
\kappa_g
&\le
N\left\lceil
\frac{2AH_{k-1}}{cH_k}
\right\rceil\\
&\le
N\left\lceil
\frac{2A\rho_+}{c}
\right\rceil
=
O(N).
\end{aligned}
\]

每 pass comparisons 至多 \(\kappa_g+N\)，故也是 \(O(N)\)。总 passes 数至多
\(bK+1=O(\log N)\)。由于 \(H_K=O(1)\)，最终 gap \(1\) 开始前
\(D=O(1)\)，所以它也只需 \(O(N)\) moves。求和得证。\(\square\)

## 8. Constant-size cyclic spectral gap 不可能 uniform

对 gap set \(G=\{g_1,\ldots,g_b\}\) 定义建议中的 cyclic profile

\[
\Lambda_N(G)
=
\min_{1\le r<N}
\frac1b
\sum_{j=1}^b
\sin^2\left(\frac{\pi rg_j}{N}\right).
\]

若 \(b\) 固定，则不可能有与 \(N\) 无关的正下界。

### 定理 8.1

对任意 \(b\) 元 gap set \(G\subset\{1,\ldots,N-1\}\)，

\[
\boxed{
\Lambda_N(G)
\le
\frac{\pi^2}{\lfloor(N-1)^{1/b}\rfloor^2}
=
O_b(N^{-2/b}).
}
\]

### 证明

令

\[
Q=\lfloor(N-1)^{1/b}\rfloor.
\]

考察 \(Q^b+1\) 个 torus points

\[
k\left(\frac{g_1}{N},\ldots,\frac{g_b}{N}\right)
\pmod1,
\qquad
k=0,1,\ldots,Q^b.
\]

把 \([0,1)^b\) 分成 \(Q^b\) 个边长 \(1/Q\) 的 boxes。两个 points 落入
同一 box；相减得到整数

\[
1\le r\le Q^b\le N-1
\]

使每个 \(j\) 满足

\[
\left\|\frac{rg_j}{N}\right\|
\le
\frac1Q.
\]

使用 \(\sin^2(\pi y)\le\pi^2\|y\|^2\) 即得。\(\square\)

因此，“每尺度常数个 gaps 在整个 \(\mathbb Z/N\mathbb Z\) 上满足
\(\Lambda_N(G)\ge\lambda_0>0\)”不能作为 halver proof 的目标。可能仍然有意义的
对象是：

- 随层增长的 cumulative gap set；
- 只针对 boundary window 的局部 expansion；
- 利用先前 blocks 已建立 order guards 的非线性 contraction；
- 不由全局 cyclic character gap 单独刻画的 binary compaction。

这个 Dirichlet obstruction 不否定 arithmetic halver；它只否定最直接的
constant-degree global-expander 解释。

## 9. Exact finite halver search

新增未编号 theorem-finding 工具：

[shell_sort_arithmetic_halver_search.py](../../tools/shell_sort_arithmetic_halver_search.py)

它不枚举 permutations。给定

\[
(N,H_{\rm in},H_{\rm out},g_{\min},g_{\max}),
\]

工具：

- 精确枚举全部 \(H_{\rm in}\)-clean binary words；
- 用 reverse-complement symmetry 约简；
- 搜索严格递减 gap blocks；
- 对每个 block 计算 worst output clean radius；
- 输出 exact binary failure witness；
- 按定理 5.1 lift 成合法 permutation，并检查 output threshold；
- 输出 pass-specific candidate 的 cyclic spectral profile；
- 明确标记 finite success 不是 scale-uniform theorem，finite failure box 也不是 no-go。

### 第一轮 exact results

搜索 block size 至多 \(3\)：

| \(N\) | \(H_{\rm in}\to H_{\rm out}\) | gap range | clean words | symmetry representatives | blocks | successful |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | \(4\to2\) | 2–4 | 462 | 239 | 7 | 2 |
| 16 | \(4\to2\) | 2–4 | 742 | 379 | 7 | 2 |
| 24 | \(6\to3\) | 3–5 | 13,596 | 6,830 | 7 | 2 |
| 32 | \(8\to4\) | 3–6 | 241,670 | 120,963 | 14 | 6 |

代表性 finite successes：

- \(4\to2\)：`(3,2)`，worst output radius 实际为 \(1\)；
- \(6\to3\)：`(4,3)`，worst output radius 为 \(3\)；
- \(8\to4\)：`(4,3)`、`(5,3)` 以及若干三-gap blocks；
- `(5,4,3)` 在 \(6\to3\) 与 \(8\to4\) 两个窗口中都把 worst radius 降到 \(2\)。

这些成功高度受小整数 arithmetic 影响。最诱人的拟合

\[
\mathcal G_g=(g+2,g+1,g)
\]

在 \(g=2,3,4\) 的小窗口成功，但已经失败于：

- \(N=16,H_{\rm in}=10,H_{\rm out}=5,\mathcal G=(7,6,5)\)，worst radius \(6\)；
- \(N=18,H_{\rm in}=12,H_{\rm out}=6,\mathcal G=(8,7,6)\)，worst radius \(9\)。

例如第一例的 exact binary witness 是

```text
zero_count = 6
input      = 0011011111100011
output     = 0011000111101111
```

input 是 \(10\)-clean，但 output 不是 \(5\)-clean。这两个 failure 位于
top/boundary regime，尚不能排除同一 normalized pattern 只在 \(H\ll N\) 的
interior scales 成立；它们足以否定“前三个尺度成功就直接外推”的简单参数化猜想。

### Reproduction

```powershell
python -B tools\shell_sort_arithmetic_halver_search.py `
  --max-block-size 3 `
  --case 12,4,2,2,4 `
  --case 16,4,2,2,4 `
  --case 24,6,3,3,5 `
  --case 32,8,4,3,6 `
  --candidate-block 3,2 `
  --candidate-block 4,3 `
  --candidate-block 5,4 `
  --candidate-block 5,3
```

边界 pattern falsification：

```powershell
python -B tools\shell_sort_arithmetic_halver_search.py `
  --case 16,10,5,5,5 `
  --max-block-size 1 `
  --candidate-block 7,6,5

python -B tools\shell_sort_arithmetic_halver_search.py `
  --case 18,12,6,6,6 `
  --max-block-size 1 `
  --candidate-block 8,7,6
```

当前扩展版工具 SHA-256：
`C7AA9C1BA7CB9067D07AAA8ADF3F20460188CC1EAFCFCC279844018AE40F9DFE`。

## 10. 校验范围

除 exact binary search 自身外，以下有限穷举仅作为实现回归，不作为一般证明：

- 对每个 \(N\le9\) 的全部 permutations 与全部合法 gaps，验证
  displacement-to-cost bound；
- 对同一范围验证 \(D(F_hx)\le D(x)\)；
- 检查工具的 clean-word generator、reverse-complement commutation、binary weight
  preservation、failure-witness lift 与 threshold commutation；
- 单独检查 \(H_{\rm out}=0\)、constant words 与包含 gap \(1\) 的 block。

## 11. 后续结论：负结果成篇门槛已经达到

本 scratch 当时严格完成的是以下接口：

- \(D/h\) 成本 bound；
- exact displacement monotonicity；
- threshold clean-window equivalence；
- clean binary-to-permutation lift；
- multiscale halver sufficient theorem；
- constant-size global cyclic expansion 的 Dirichlet obstruction；
- exact finite block checker。

当时的数据同时包含有限正信号与快速 falsification：小尺度确有便宜 blocks，但第一个
自然递推没有跨尺度存活。cyclic spectral minima 也随 \(N\) 下降，与定理 8.1
一致；不能把 finite spectral value 当作 expander proof。

随后第 73 篇证明：prefix composite 的像是 cumulative gaps 的共同固定点集，
该像中的最大 displacement 与最大 closure hole 在绝对常数内等价。若累计
\(k\) 个 gaps 全部至少为 \(cH\)，而 image radius 至多为 \(AH\)，则

\[
H
\le
\binom{
k+\lfloor(2A+1)/c\rfloor
}{
\lfloor(2A+1)/c\rfloor
}.
\]

当 \(k=O(\log N)\) 时，这只允许 polylogarithmic \(H\)，与 geometric flag
必须经过 \(H=\Theta(N^\alpha)\) 的内部层矛盾。因此第二类成篇门槛已经由
参数化 fixed-point obstruction 达到，uniform rank-window contraction 路线正式
停止；有限 block search 不再扩大。
