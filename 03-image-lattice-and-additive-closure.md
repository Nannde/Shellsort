# 突破三：像格由截断加法闭包精确描述

保持定理把“像是什么”化成共同 gap 约束。本篇进一步把这些约束压缩成纯粹的整数加法对象，这就是原设想中“由间隙序列代数性质给出优化公式”的严格版本。

Shellsort 与非负整数组合/Frobenius 问题的联系已有先例：Poonen 1993 §3
Lemma 2 用 gap 的非负整数组合推出较远的 order，§8 Lemma 12 还构造了 0–1
Frobenius pattern。本篇的推进点不是首次引入 Frobenius 思想，而是对固定有限
`n` 给出整个共同像、像相等和格运算的充要分类。文献边界见
[08-literature-novelty-and-validation.md](08-literature-novelty-and-validation.md)。

## 1. 截断加法闭包

对 gap 集合 $$G\subseteq\{1,\ldots,n-1\}$$，定义

$$C_n(G)=\left\{ \sum_{j=1}^m g_j<n \;\middle|\; m\ge1,\;g_j\in G \right\}.$$

它是 `G` 的正加法闭包，但只保留对长度 `n` 的数组仍能产生比较边的数。也可以把它看成一个包含 `0` 的加法子幺半群在区间 `{0,...,n-1}` 上的正部分。

若数组对每个 `g in G` 都 `g`-有序，则沿比较链有：

$$x_i\le x_{i+g_1}\le x_{i+g_1+g_2}\le\cdots.$$

因此 `G` 的约束自动蕴含 `C_n(G)` 中每个 gap 的约束。

## 2. 位置偏序

定义位置集合 `{0,...,n-1}` 上的偏序 `P_G`，其生成边为

$$i\prec i+g \qquad(g\in G,\;i+g<n).$$

可达性有一个非常简单的算术刻画：

$$i\prec j \iff j-i\in C_n(G).$$

所以 `P_G` 只依赖 `C_n(G)`。对互异值的排列，满足所有 gap 约束，恰好等价于“值从小到大的位置次序是 `P_G` 的一个线性扩张”。于是：

$$\boxed{ \left|\mathrm{Im}(T_w)\right| =e(P_{C_n(w)}), }$$

其中 `e(P)` 是有限偏序 `P` 的线性扩张数。这给出了状态空间收缩等级的精确组合解释。

## 3. 像相等的充要条件

**定理 4**：对任意两个 gap word `u,v`，

$$\boxed{ \mathrm{Im}(T_u)=\mathrm{Im}(T_v) \iff C_n(u)=C_n(v). }$$

“若”方向由位置偏序相同立即得到。

对“只若”方向，假设存在 `d in C_n(u) \setminus C_n(v)`。在 `P_v` 中，位置 `0` 无法到达位置 `d`，因为这条路径会把 `d` 表示成 `v` 中 gap 的和；而所有边都向较大下标前进，所以 `d` 也无法到达 `0`。两位置不可比，因此存在一个线性扩张把 `d` 放在 `0` 之前。按该线性扩张给位置赋值，就得到一个满足 `v` 的全部约束、却违反 `x_0 <= x_d` 的排列。两个像不可能相等。

结合 Green 结构，还得到：

$$T_u\mathcal L T_v \iff C_n(u)=C_n(v).$$

## 4. gap 冗余的精确公式

对 `h<n`，把约束 `h` 加入 `G` 不改变共同像，当且仅当

$$\boxed{h\in C_n(G).}$$

也就是 `h` 可以写成已知 gap 的有限个正整数和。例子：

- 已有 gap `2` 时，`4,6,8,...`（小于 `n`）的约束都冗余；
- 已有 `2,3` 时，所有 `h >= 2` 都在无限加法闭包中，因此在数组长度允许的范围内都不再增加像约束；
- `gcd(2,3)=1` 并不会生成 gap `1`，因为这里不允许负系数；这正是 gcd 丢失的信息。

每个截断闭包有唯一的最小正生成元集合：依次删除能由更小元素之和表示的 gap 即可。它给出像/后置条件层面的规范 support，但不给出逐输入函数的规范 word；同一 support 中仍可能有多个不同 retraction。

## 5. 像集合确实形成一个有限格

令 `C_n` 是 `{1,...,n-1}` 中所有满足下述条件的集合族：若 `a,b` 属于集合且 `a+b<n`，则 `a+b` 也属于集合。它们就是所有截断加法闭包。

映射

$$C\longmapsto H_C$$

是从截断闭包格到 `M_n` 像集合格的反序同构：

$$C\subseteq D \iff H_D\subseteq H_C.$$

以像集包含为序，格运算是：

$$H_C\wedge H_D =H_C\cap H_D =H_{C_n(C\cup D)},$$

$$H_C\vee H_D =H_{C\cap D}.$$

所以“gap 序列沿像格下降”可以被严格证明。对 prefix `w_j=(h_1,...,h_j)`：

$$C_n(w_0)\subseteq C_n(w_1)\subseteq\cdots,$$

$$S_n=\mathrm{Im}(T_{w_0}) \supseteq\mathrm{Im}(T_{w_1}) \supseteq\cdots.$$

当且仅当 `h_j` 已在前一 prefix 的闭包中时，该步在像格上停留于同一点。

这不是只类似 abstract interpretation：它已经给出一个具体的有限抽象域。support map

$$T_w\mapsto C_n(w)$$

忘掉“同一像内如何选择输出”，只保留共同后置条件；它正是从非交换变换幺半群到交换幂等 support 格的抽象。

## 6. 单 gap 的像大小与核

单个 `h` 的每条剩余类链长度记为

$$m_r=\left\lfloor\frac{n-1-r}{h}\right\rfloor+1 \quad(0\le r<\min(h,n)).$$

指定每条链获得哪些值后，链内顺序唯一。因此：

$$|H_h|=\frac{n!}{\prod_r m_r!}.$$

而 `F_h` 的每个核纤维大小都是

$$\prod_r m_r!.$$

一般复合的像大小则是位置偏序的线性扩张数，核纤维通常不再等大。这提示后续若要用数值指标比较“收缩强度”，可以研究 `log e(P_C)`、纤维大小分布或最坏纤维，而不能只用 gcd。

## 7. 后续加强：这是一个 convex geometry

进一步的 anti-exchange 证明见
[17-additive-closure-convex-geometry.md](17-additive-closure-convex-geometry.md)。
因此本篇的 support 闭包格实际上是 meet-distributive，反序同构的像格是
join-distributive；每个闭包的唯一最小加法生成元正是其 extreme points。
