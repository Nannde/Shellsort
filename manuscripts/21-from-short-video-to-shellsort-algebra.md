# 希尔排序的代数与成本动力学

本文含有 ChatGPT 辅助推导，包括但不限于提供思路、编写程序验证等。

## 研究缘起

我在抖音上刷到一个介绍希尔排序的视频，顺手问了下 GPT。它提到，也许可以把希尔排序看成一个动力系统，或者用离散群作用的语言分析 gap 的演化：对固定长度 `n`，每一轮都是一个映射

$$F_h:S_n\longrightarrow S_n,$$

其中 `S_n` 是全部 `n` 元排列，`F_h` 表示一次完整的 `h-sort`。于是一个 gap 序列对应复合

$$F_1\circ F_{h_2}\circ F_{h_3}\circ\cdots\circ F_{h_k}.$$

也就是在最近，Zhenghan Zang 在 2026 年的预印本 *Improved lower bounds of the time complexity of shellsort* 中提出了另一种分析框架：把排列编码成参数化多项式

$$[\sigma(1),\ldots,\sigma(n)] \longmapsto \sum_{i=1}^{n}\sigma(i)z^i,$$

再用解析方法研究 gap 序列的复杂度下界。该文证明 Tokuda 序列的最坏情况至少为

$$\Omega(N^{1.26}),$$

并把结论推广到一类与有理几何序列保持有界偏差的严格递减 gap 序列。这项工作不属于本项目，但它强化了一个直觉：gap 序列并不只是经验参数，而可能存在可被独立数学结构捕获的演化规律。

这让我最初尝试证明：若两个 gap words 的复合映射属于同一个 `J`-类，它们是否代表相同等级的状态空间收缩；若进一步属于同一个 `L`-类，它们是否到达完全相同的 `h`-sorted 状态集合。哇哦，真有趣。沿着这个问题继续追下去，我们得到的结构比最初设想更具体，也在若干地方更严格。下面给出目前已经证明的主要结果。

## 摘要

本文研究固定 `n` 时由全部 Shell `h-sort` 生成的变换幺半群。首先说明它不是群，而是有限左正则带；随后完整刻画其 Green 关系、像格和截断正加法闭包，并给出可执行的 gap 冗余删除公式。为了研究实际最优 gap，又在变换上附加路径依赖的 insertion-move、comparison、scan 和 pass 成本，构造带权 Cayley 图、概率分布商及成本 Myhill–Nerode 最小商。计算上，我们得到 `n=9` 的精确 Pareto 相图，并在 `n=10` 找到一步 cost profile 不构成一般右同余的最小规模反例。全文明确区分经典理论、本文的 Shellsort 特化结论，以及仅在有限规模上得到的计算机辅助结果。

## 1. 模型：不是群作用，而是变换幺半群作用

对 `1<=h<n`，`F_h` 分别排序下标模 `h` 的各条链。令

$$M_n=\langle F_1,\ldots,F_{n-1}\rangle \subseteq\mathrm{End}(S_n).$$

本文约定乘积 `TU` 表示先执行 `T`、再执行 `U`。一个 word

$$w=(h_1,\ldots,h_k)$$

对应

$$T_w=F_{h_1}\cdots F_{h_k}.$$

`F_h` 通常不是单射：许多输入会被压到同一个 `h`-sorted 输出，所以它没有逆映射。因而原先的“离散群作用”应修正为：

$$\boxed{M_n\text{ 对 }S_n\text{ 的有限变换幺半群作用。}}$$

从动力系统角度看，每个 generator 是一次不可逆投影，gap word 是一条离散控制轨迹；从算法角度看，我们要同时研究轨迹的终点和沿途成本。

## 2. 无成本代数结构

### 2.1 Preservation 与左正则带

我们给出了一个基于二值阈值化的自包含证明：若输入已经 `h`-ordered，那么执行任意 `k-sort` 后仍然 `h`-ordered。这个 preservation 命题本身已有先例，Poonen 1993 已证明同一事实；本项目的新推进是把它系统地组织成变换幺半群结构。

由 preservation 可得，每个复合变换都是到其像的幂等 retraction，并满足

$$\boxed{x^2=x,\qquad xyx=xy.}$$

因此：

$$\boxed{M_n\text{ 是有限左正则带（left regular band）。}}$$

LRB 的一般理论是经典的；这里证明的是 Shellsort 生成的这个具体幺半群确实属于该类。

### 2.2 Green 关系的完整刻画

对 `e,f in M_n`，我们证明

$$e\mathcal{L} f \iff \mathrm{Im}(e)=\mathrm{Im}(f).$$

同时，`M_n` 是 `R`-trivial：

$$e\mathcal{R} f\iff e=f, \qquad e\mathcal{H} f\iff e=f.$$

因为 `M_n` 有限，又有

$$\boxed{ \mathcal{L}=\mathcal{D}=\mathcal{J}, \qquad \mathcal{R}=\mathcal{H}=\Delta. }$$

所以最初的设想需要一个重要修正：在这个特定幺半群里，`J`-等价并不只是“具有同等级的收缩”，而已经等价于像集完全相同。真正表达收缩强弱的是 `J` 预序：

$$\boxed{ e\in M_nfM_n \iff \mathrm{Im}(e)\subseteq\mathrm{Im}(f). }$$

这给“可以通过前后追加步骤模拟更强收缩”一个精确含义。不过，同像只表示相同的可达状态集合，并不表示两个映射逐输入相等，因此不能把 `L/J`-等价直接当成无条件程序替换规则。

### 2.3 截断正加法闭包精确分类像

对 gap 集合 `G`，定义

$$C_n(G) =\left\{ d<n:d\text{ 可写成 }G\text{ 中元素的有限正整数和} \right\}.$$

这不是 gcd 闭包，因为不允许 Bézout 表示中的负系数。我们证明：

$$\boxed{ \mathrm{Im}(T_u)=\mathrm{Im}(T_v) \iff C_n(u)=C_n(v). }$$

若 `P_C` 是位置集合 `{0,...,n-1}` 上由

$$i\prec i+d\quad(d\in C)$$

生成的偏序，则

$$\boxed{ |\mathrm{Im}(T_w)|=e(P_{C_n(w)}), }$$

其中 `e(P)` 是线性扩张数。这把像的收缩程度化成了一个精确组合量。

闭包包含与像包含反向对应：

$$C\subseteq D \iff H_D\subseteq H_C.$$

因此 gap word 的 prefixes 确实沿一个有限像格下降，而不是只在比喻意义上类似抽象解释。

### 2.4 可执行的精确化简

若 prefix `u` 的闭包已经包含下一 gap `h`，则

$$\boxed{h\in C_n(u)\Longrightarrow T_uF_h=T_u.}$$

这是函数等式，而不只是像相等。它包含重复 gap 删除、整除吸收和更一般的正加法冗余删除。结合

$$XYX=XY,$$

每个元素都有不重复 gap 的短代表。

完整排序也有简单的充要条件：对 `n>=2`，有限 word 对全部输入完全排序，当且仅当 word 中实际出现 gap `1`。因此 `gcd(h_1,...,h_k)=1` 远远不够；例如若没有 `1`，相邻位置约束始终无法由正加法产生。

### 2.5 Closure geometry

我们进一步证明 `C_n` 满足 anti-exchange axiom，因此

$$\boxed{(\{1,\ldots,n-1\},C_n)\text{ 是有限 convex geometry。}}$$

其 extreme points 正是闭包的唯一最小正加法生成元；应用经典 convex-geometry 理论，support 闭集格是 meet-distributive，像格则是其对偶的 join-distributive 格。这个结论解释了为什么无冗余 gap-growth words 可以按 antimatroid 路径枚举，但它本身不保证任意贪心次序在带成本问题中最优。

## 3. 逐输入等价与符号问题

像只回答“哪些状态可能成为输出”，不能回答两个 words 是否定义同一个函数。我们证明了一个适用于该 word problem 的 0–1 忠实性定理：

$$\boxed{ T_u=T_v\text{ on }S_n \iff T_u=T_v\text{ on }\{0,1\}^n. }$$

经典 sorting-network 0–1 principle 是已知理论；这里得到的是两个完整多输出变换的等式判定版本。

由此定义

$$\mathrm{ShellEQ} =\{(n,u,v):T_u=T_v\}.$$

若两个 words 不等，一个 `n` 位二值输入就是多项式可验证的反见证，所以

$$\boxed{\mathrm{ShellEQ}\in\mathrm{coNP}.}$$

我们还证明了两个负结果：复合坐标函数不一定是单个线性阈值函数；低游程或只覆盖低/高 Hamming weight 的输入集也不能在已完整枚举的规模上区分全部变换。共享 ROBDD 可以作为规范表示实验工具，但目前没有证明其规模关于 `n` 为多项式。

## 4. 从终点等价到路径成本

任何含 gap `1` 的完整排序 word 最终都等于 `F_1`。因此无成本幺半群无法区分 `(7,3,1)` 和 `(5,2,1)` 哪个更快。为此，我们把变换升级成带路径成本的元素 `(T,c)`，并证明复合规律

$$\boxed{ (T,c)(U,d)=(TU,c+d\circ T). }$$

这可以看成变换幺半群对成本函数的半直积。

### 4.1 Moves、能量守恒与 comparisons

一次 `h-pass` 的标准 gapped-insertion move 成本是

$$\kappa_h(x) =\sum_{r=0}^{h-1} \mathrm{inv}(x_r,x_{r+h},x_{r+2h},\ldots).$$

定义 crossing bonus

$$B_h(x) =\frac{ \mathrm{inv}(x)-\kappa_h(x)-\mathrm{inv}(F_hx) }{2},$$

我们证明

$$\boxed{ B_h(x)\in\mathbb{N},\qquad \mathrm{inv}(x) =\kappa_h(x)+\mathrm{inv}(F_hx)+2B_h(x). }$$

若 word 最终以 gap `1` 排序，则总 moves 等于初始 inversions 减去两倍累计 crossing bonus。于是均匀输入下最小化 moves 等价于最大化长跳交换带来的额外 inversion 消除收益。

对一条互异元素链 `z`，若 `R(z)` 是从左到右严格新最小值的数量，我们还证明标准 insertion loop 的精确元素比较次数为

$$\boxed{ \mathrm{cmp}(z)=\mathrm{inv}(z)+|z|-R(z). }$$

这使 moves、comparisons、scan 和 pass count 可以作为独立精确指标，并非用一个经验常数代替。

### 4.2 最优路径与 Pareto 相图

均匀排列下，对状态 `T` 和 gap `h` 定义边权

$$W(T,h)=\sum_{x\in S_n}\kappa_h(Tx).$$

所有边权非负，所以固定 `n` 的最优平均 move word 是右 Cayley 图上从恒等变换到 `F_1` 的精确最短路。

我们还证明了一个对任意 `n` 成立的 move-only 结论：至少存在一个全局最优 word，在最终 `1` 前恰好使用所有 gaps `2,...,n-1` 各一次。这个结论依赖 move-only 势下降；加入 comparisons 或 pass overhead 后不再成立。

多指标情况下，不预先选择权重，而是保存

$$(\mathbb{E}[M],\mathbb{E}[C],S,P)$$

的 Pareto frontier。对

$$\alpha\mathbb{E}[M]+\beta\mathbb{E}[C]+\gamma P$$

取下包络，非负权重单纯形被分成有限个有理多边形最优区。

## 5. 概率成本商与最小行为自动机

固定输入分布 `nu` 时，未来期望成本不需要完整知道 `T`，只需要推前分布

$$\mu_T=T_*\nu.$$

我们证明分布相等对所有 continuation 稳定，并保持任意状态依赖 pass 成本的未来期望；因此它是精确的 cost-bisimulation。但它还不是最粗状态。

把可达分布看成带 action-cost observations 的 Moore machine，定义两个状态在所有 continuation 后具有相同终止标记和下一步期望成本。我们证明该关系是：

$$\boxed{ \text{保持目标和全部未来成本的唯一最粗右同余。} }$$

在线性层面，若 `P_g` 是 gap 推前矩阵、`a_{h,r}` 是成本列向量，则可观测模为

$$\mathcal{O}_{\mathcal{A}} =\mathrm{span}_{\mathbb{Q}} \{P_u a_{h,r}:u\in\{1,\ldots,n-1\}^*\},$$

并且

$$\boxed{ \mu\approx_{\mathcal{A}}\eta \iff \mu-\eta\in\mathcal{O}_{\mathcal{A}}^{\perp}. }$$

这是经典 Myhill–Nerode/Hankel realization 理论在 Shell gap-cost 语义上的具体化，不是对一般自动机理论的重新发现。

## 6. 计算机辅助的精确有限结果

下面这些结论是对所列固定规模的完整整数穷举。

1. 排列变换幺半群已完整枚举到 `n=8`，二值忠实作用推进到 `n=11`；它们给出同一 word problem 的交叉验证。
2. 均匀输入的推前分布状态数在 `n=8` 为 265，而最小 move 行为商只有 227 类；加入 comparisons 后为 228 类。
3. 一步 move-cost profile 在全部 `n<=9` 上恰好已经是稳定右同余；在 `n=10` 首次失败。显式反例

$$u=(5,3,4),\qquad v=(8,5,6,7,3,4)$$

   具有相同当前 profile，但追加 gap `2` 后的期望 inversions 相差 `2/105`。差异恰由二者不同的期望 crossing bonus 解释。`n=10` 的 Moore refinement 只需一轮，从 2,780 类增加到 2,783 类。
4. Closure-active reduction 把 `n=9` 的候选从 13,700 降到 1,738。精确四指标 Pareto frontier 有 48 个 vectors，三指标 frontier 有 45 个，权重空间有 20 个正面积最优区。
5. `n=9` 的 move-only 全局最优 word 是

$$\boxed{(8,7,4,5,6,3,2,1)}, \qquad \mathbb{E}[M]=\frac{841}{105}.$$

这些有限结果由 Python 与两个结构不同的 C++ 实现交叉复核；其中 `n=10` profile 反例又经过不使用 permutation rank 或生成元表的逐排列直接验证。

代码实现见：[Github](https://github.com/Flechazo098/shellsort-algebra)

## 7. 已否定的路线与仍开放的问题

- 不同 support 的线性扩张数 `e(P_C)` 在全部 `n<=24` 上无碰撞，但“rank 唯一决定 closure”仍是开放猜想，不是一般定理。
- Kernel 单射也只有有限证据；Green `R` 关系已经由 LRB 理论证明为相等关系，但这不等于外部 kernel 不变量已被证明单射。
- 一步 cost profile 的一般右同余猜想已被 `n=10` 反例否定。现在更合理的问题是 Moore refinement depth 随 `n` 如何增长，以及哪些三点 crossing/order-statistic moments 能形成封闭统计族。
- `ShellEQ` 已知属于 `coNP`，但目前尚未证明它在 `P` 中，也没有证明 `coNP`-complete。
- 精确 Pareto 最优只针对明确的数学成本模型；真实机器上的缓存、分支预测、写放大和向量化需要作为新 observations 单独建模。
- Convex geometry 能压缩无冗余 support 路径，却不能直接推出 gap 次序的贪心最优性。若干“把最大 gap 向左、把 gap 2 向右”的局部交换命题已经有小规模反例。

## 8. 结论

从最初的“把 Shellsort 看成离散动力系统”出发，我们最终得到了一条更适合不可逆排序的结构链：

$$\boxed{ \begin{array}{c} \text{Shell gap actions}\\ \Downarrow\\ \text{有限左正则带 }M_n\\ \Downarrow\\ \text{截断正加法 support / Green 像格}\\ \Downarrow\\ \text{带成本半直积与概率状态商}\\ \Downarrow\\ \text{Myhill--Nerode 最小成本自动机}\\ \Downarrow\\ \text{有限 }n\text{ 的精确最优 gap 与参数相图} \end{array} }$$

这个框架已经能回答三类原本容易混淆的问题：哪些 passes 在函数意义下是精确 no-op；哪些 gap words 只具有相同像而不能互换；以及在给定成本模型和输入分布下，哪条执行路径真正全局最优。下一步不再是继续把一个 rank 猜想推到更大的有限 `n`，而是寻找能够封闭描述 crossing bonus 和未来成本的低维统计动力系统。敬请期待。

## 参考文献

1. Zhenghan Zang, “[Improved lower bounds of the time complexity of shellsort](https://arxiv.org/abs/2607.08997),” arXiv:2607.08997v1, 2026。参数化生成函数、Tokuda 下界及近似几何 gap 序列推广属于该预印本。
2. Bjorn Poonen, “The Worst Case in Shellsort and Related Algorithms,” *Journal of Algorithms* 15(1), 101–124, 1993。Preservation 与正整数/Frobenius 组合思想已有明确先例。
3. Kenneth S. Brown, “Semigroups, Rings, and Markov Chains,” *Journal of Theoretical Probability* 13, 871–938, 2000。左正则带及其一般 support 理论是经典背景。
4. Paul H. Edelman, “Meet-distributive lattices and the anti-exchange closure,” *Algebra Universalis* 10, 290–299, 1980。Convex geometry 闭集格的一般结论来源于此。
5. J. W. Carlyle and A. Paz, “Realizations by Stochastic Finite Automata,” *Journal of Computer and System Sciences* 5, 26–40, 1971。Hankel/线性 realization 属于经典自动机理论。

本文所称“我们的成果”，是对 Shellsort 这个具体变换幺半群给出的自包含证明、结构特化、反例以及精确有限计算；不把 preservation、一般 LRB、一般 convex geometry、0–1 principle 或 Myhill–Nerode 理论本身主张为新发现。更详细的定理证明和复现命令还存于作者本机。
