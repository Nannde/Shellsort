# 突破二十四：三趟 Shellsort 的加权线性扩张与精确计数 DP

第 28 篇完成了两趟 `(h,1)` 的全局渐近最优定理。本篇按既定退出条件立即转入三趟

$$(h,k,1), \qquad 1<k<h<n.$$

真正的新困难是：`XF_h` 在全部 `h`-ordered permutations 上均匀，但 `XF_hF_k` 通常不在其 support 上均匀。不同最终输出拥有不同的 fiber weights，所以不能把第 26 篇的均匀两链公式机械使用第二次。这里沿用第 00 篇的右作用约定，word `(h,k,1)` 从左到右执行。

本篇给出两个彼此等价的精确表示。第一个是带成本的 fiber／线性扩张枚举器，直接连接概率分布商；第二个把它化成按值增长的 chain-counter 动态规划。后者对固定 `h` 使用

$$\prod_{r=0}^{h-1}(\ell_r+1)$$

个状态，不枚举 `n!` 个输入，并已经与 `n<=8` 全排列逐实例核验。

## 1. 三趟 comparison 目标

令 `X` 是均匀随机排列，定义

$$\boxed{ C(n;h,k) =\mathbb E\left[ \chi_h(X) +\chi_k(XF_h) +\chi_1(XF_hF_k) \right]. }$$

这里仍采用标准 gapped insertion 的元素比较数。对任意一条互异元素链 `z`，

$$\mathrm{cmp}(z) =\mathrm{inv}(z)+|z|-R(z),$$

所以三趟模型不仅需要 Yao、Janson–Knuth 主要研究的 inversion/exchange moments，还需要每一趟输入链上的 record moments。

## 2. 均匀线性扩张与非均匀第二推前

令 `P_h` 是位置集合 `{0,...,n-1}` 上由

$$i\prec i+h$$

生成的偏序，即 `h` 条不交链。其线性扩张集合与 `h`-ordered permutations 一一对应，大小为

$$|\mathcal H_h| =\frac{n!}{\prod_r\ell_r!}.$$

Yao 1980 Lemma 0 已证明：

$$Y=XF_h$$

在 `H_h` 上均匀。对一个 `k`-ordered 输出 `y`，定义受限线性扩张纤维

$$N_{h,k}(y) =\left| \{z\in\mathcal H_h:zF_k=y\} \right|.$$

则

$$\Pr(XF_hF_k=y) =\frac{N_{h,k}(y)}{|\mathcal H_h|}.$$

原始排列层面的 fiber size 则是

$$\lambda_{h,k}(y) =\left(\prod_r\ell_r!\right)N_{h,k}(y).$$

这精确说明了为什么第二推前一般不均匀：变化的不是第一次 `h`-sort 的纤维，而是每个 `y` 接收了多少个 `h`-ordered 中间状态。

## 3. 带成本 fiber 枚举器

只知道 `N_{h,k}(y)` 仍不足以计算第二趟 comparisons，因为不同前像 `z` 可能以不同成本被 `k`-sort 到同一个 `y`。定义

$$G_{h,k,y}(u) =\sum_{\substack{z\in\mathcal H_h\\ zF_k=y}} u^{\chi_k(z)}.$$

于是

$$G_{h,k,y}(1)=N_{h,k}(y), \qquad G'_{h,k,y}(1) =\sum_{\substack{z\in\mathcal H_h\\ zF_k=y}} \chi_k(z).$$

三趟成本具有精确分组式

$$\boxed{ \begin{aligned} C(n;h,k)={}&A(n,h)\\ &+\frac1{|\mathcal H_h|} \sum_y \left( G'_{h,k,y}(1) +G_{h,k,y}(1)\chi_1(y) \right). \end{aligned} }$$

其中 `A(n,h)` 是第 26 篇的第一趟精确期望。这是“概率商 + 输入依赖边成本”的三趟版本：`G(1)` 保存推前质量，`G'(1)` 保存到达同一概率状态前已经付出的边成本。

## 4. 用 chain word 编码每个 `h`-ordered 状态

上述枚举器仍以输出 `y` 为索引。更适合精确计算的编码是按值从小到大生成线性扩张。

设第 `r` 条 `h`-链容量为 `ell_r`。依次处理值

$$1,2,\ldots,n.$$

每次选择一条尚未填满的 `h`-链，把当前值放入该链最左侧空槽。这样得到一个字母计数固定为 `(ell_0,...,ell_{h-1})` 的 chain word。反过来，每个 `h`-ordered permutation 都唯一产生这样一个 word。因此终点路径数为

$$\binom{n}{\ell_0,\ldots,\ell_{h-1}} =|\mathcal H_h|.$$

动态规划状态只需记录计数向量

$$\mathbf c=(c_0,\ldots,c_{h-1}), \qquad 0\le c_r\le\ell_r.$$

若下一步选择链 `r`，当前值在中间数组 `z` 中的物理位置是

$$p=r+c_rh.$$

它属于第二趟的 `k`-链

$$b=p\bmod k.$$

设当前已经填值的中间位置集合为

$$S(\mathbf c) =\{r+jh:0\le j<c_r\}.$$

这个集合完全由 `c` 决定，与到达 `c` 的 chain word 历史无关。

## 5. 第二趟成本的局部增量

当前值比此前所有值都大。它在位置 `p` 上给 gap-`k` 链新增的 inversions 数为

$$\Delta\mathrm{inv}_k(\mathbf c,r) =\mathrm{card}\,\{q\in S(\mathbf c):q\equiv p\pmod k,\;q>p\}.$$

它成为该 `k`-链 left-to-right minimum，当且仅当该链此前填入的所有更小值都位于 `p` 右边：

$$\Delta R_k(\mathbf c,r) =\mathbf 1\!\left[ p<\min\{q\in S(\mathbf c):q\equiv p\pmod k\} \right],$$

空集的最小值约定为正无穷。

因此沿完整路径累加即可得到

$$\chi_k(z) =\sum\Delta\mathrm{inv}_k+n-\sum\Delta R_k.$$

这里没有丢失 path-dependent 信息：虽然 `z` 本身依赖完整路径，但下一步新增成本只依赖当前已占位置集合，而该集合由计数状态唯一决定。

## 6. 最终输出成本也在同一状态上闭合

令

$$d_b(\mathbf c) =\mathrm{card}\,\{q\in S(\mathbf c):q\equiv b\pmod k\}.$$

执行 `k`-sort 后，当前值会成为第 `d_b(c)+1` 个进入输出 `k`-链 `b` 的值，所以它在最终 `k`-ordered 输出中的位置为

$$p'=b+d_b(\mathbf c)k.$$

当前已经确定的输出位置集合是

$$Y(\mathbf c) =\bigcup_{a=0}^{k-1} \{a+jk:0\le j<d_a(\mathbf c)\}.$$

同理，当前值对最终全局 inversion 和 record 的增量分别为

$$\Delta\mathrm{inv}_1(\mathbf c,r) =\mathrm{card}\,\{q\in Y(\mathbf c):q>p'\},$$

$$\Delta R_1(\mathbf c,r) =\mathbf 1[p'<\min Y(\mathbf c)].$$

于是最终 gap-1 comparisons 也成为同一个有限状态图上的加性路径泛函。

## 7. 精确 DP 递推

令 `W(c)` 是到达状态 `c` 的路径数，`Z(c)` 是这些路径的

$$\sum( \Delta\mathrm{inv}_k +\Delta\mathrm{inv}_1 -\Delta R_k -\Delta R_1)$$

之和。初值为

$$W(\mathbf0)=1, \qquad Z(\mathbf0)=0.$$

对每个未满的链 `r`，令 `c'=c+e_r`，并记四个局部量的组合为 `delta(c,r)`，则

$$W(\mathbf c')\mathrel{+}=W(\mathbf c),$$

$$Z(\mathbf c') \mathrel{+}= Z(\mathbf c)+W(\mathbf c)\delta(\mathbf c,r).$$

终点 `ell=(ell_0,...,ell_{h-1})` 给出

$$\boxed{ C(n;h,k) =A(n,h)+2n+\frac{Z(\boldsymbol\ell)}{W(\boldsymbol\ell)}. }$$

全部量都是整数或有理数，不需要 Monte Carlo，也不需要枚举原始 `n!` 个排列。

## 8. 复杂度与适用范围

状态数为

$$\boxed{ N_{\mathrm{state}} =\prod_{r=0}^{h-1}(\ell_r+1). }$$

更明确地，若

$$n=qh+s, \qquad 0\le s<h,$$

则前 `s` 条链长度为 `q+1`，其余链长度为 `q`，所以

$$\boxed{ N_{\mathrm{state}} =(q+2)^s(q+1)^{h-s}. }$$

每个状态最多有 `h` 条出边。当前透明实现为每条边直接重建已填位置集合，因此时间上界还带一个 `O(n)` 因子；这些集合计数可以预计算或增量维护。

对固定 `h`，状态数关于 `n` 是次数为 `h` 的多项式，因此这是一个固定首 gap 的精确三趟算法；参数化地说，它表现为近似 `(n/h+1)^h=n^{O(h)}` 的 XP 型算法，而不是 `f(h) poly(n)` 形式的 FPT 算法。若采用 Janson–Knuth 的候选尺度 `h=Theta(n^(7/15))`，则

$$\log N_{\mathrm{state}} =\Theta\!\left(h\log\frac nh\right),$$

仍为超多项式增长。它尚未解决最优三趟尺度中 `h` 随 `n` 增长时的状态爆炸，也不能被表述成一般 `(n,h,k)` 的多项式算法。因此后续把本 DP 固定为精确小规模 oracle，不以直接扩大可运行 `n` 为主线。

## 9. 与 Yao、Janson–Knuth 的关系

Yao 1980 已对固定 `(h,k,1)` 的 average exchanges 做了精细分析。他以 residue 类型、shape 和计数变量组织第三趟 inversions；论文结尾明确说明一般渐近把 `h,k` 视为固定参数。Janson–Knuth 1997 用近均匀 residue variables、coupling 和 perturbation 把误差统一化，并在 §11 用两组模计数器描述更多 increments。

本篇 counter DP 与那条经典路线不是无关的新机制：

- “按递增值选择一条 `h`-链”对应经典分析中逐元素增长的随机过程；
- `p mod k` 是当前值进入的第二层 residue list；
- 计数状态是一个有限、未做近均匀化的精确版本；
- 本篇额外保留标准 comparisons 所需的 record observations；
- fiber polynomial 与项目此前的 distributional quotient、加权 Cayley 图和成本 Myhill–Nerode 语言直接兼容。

因此最稳妥的定位是：这是对经典三趟随机计数过程的精确有限状态／带成本线性扩张重述与实现，而不是声称首次分析 `(h,k,1)`。

## 10. 独立验证

工具

`tools/shell_sort_three_pass_dp.py`

对每个 DP 实例还可以直接枚举原始排列，实际运行三次 gapped insertion passes。完整核验覆盖

$$4\le n\le8, \qquad 1<k<h<n,$$

共 35 个 `(n,h,k)` 实例，全部有理期望逐项相等。例如：

$$C(10;5,3)=\frac{11897}{420} \approx28.326190476190,$$

该值由 DP 得到，没有枚举 `10!` 个输入。

复现：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_three_pass_dp.py --verify-through 8
python tools\shell_sort_three_pass_dp.py --n 10 --h 5 --k 3
```

## 11. 下一步问题

现在三趟主线已经从“定义问题”进入“有精确但参数化的算法”阶段。本篇最初列出的状态压缩方向仍然成立，但第 30 篇已经调整优先级：本 DP 固定为小规模精确 oracle，主后端改为 Yao／Janson–Knuth 的解析公式，不再以扩大 count-vector DP 的可运行 `n` 为目标。后续候选问题是：

1. 用解析后端研究 `gcd(h,k)`、`h mod k` 与 common-factor cross-inversions；
2. 分离 Yao/Janson–Knuth 的 exchange 主项与标准 comparisons 的 `O(n)` record 修正；
3. 只在有助于 oracle 验证时，按 residue-grid 轨道压缩 chain-counter 状态；
4. 把 `G_{h,k,y}(u)` 写成转移矩阵或多变量 `P`-partition 系数；
5. 在无需排列枚举的后端上精确寻找

$$(h_3^*(n),k_3^*(n)) =\mathrm{arg}\,\min_{1<k<h<n}C(n;h,k),$$

   再由数据提出尺度，而不是预先假设幂次；
6. 研究 counter DP 的成本行为最小化是否重新得到此前的 Myhill–Nerode 商或更小的线性 realization。

两趟的均匀线性扩张公式现在成为三趟的初始分布；概率商、fiber weights 和成本自动机则从辅助结构变成了处理第二次推前非均匀性的核心工具。
