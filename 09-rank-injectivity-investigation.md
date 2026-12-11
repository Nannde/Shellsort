# 第三轮主问题：线性扩张数能否唯一决定截断闭包？

## 1. 问题的精确定义

固定 `n`，令 `C_n` 表示 `{1,...,n-1}` 上所有截断正加法闭包。对 `C in C_n`，定义位置偏序

$$i<_{P_C}j \iff j-i\in C.$$

研究映射

$$\rho_n:\mathfrak C_n\to\mathbb N, \qquad \rho_n(C)=e(P_C),$$

其中 `e(P_C)` 是 `P_C` 的线性扩张数，也就是对应 Shellsort 共同像的排列 rank。

本轮要判断：

$$\boxed{ e(P_C)=e(P_D)\stackrel{?}{\Longrightarrow}C=D }$$

是否对任意 `n` 成立。

## 2. 当前结论：仍是开放猜想，不是已证明定理

截至本轮完成时：

- 没有找到反例；
- 也没有得到对任意 `n` 的证明；
- 已把“全部闭包精确无碰撞”的范围从 `n <= 17` 推进到 `n <= 24`；
- 已对一个可通过孤立点提升到更大 `n` 的完整高度 2 子族做了额外搜索，见 [10-height-two-normalized-ranks.md](10-height-two-normalized-ranks.md)。

因此最准确的状态是：

> **Rank-injectivity conjecture.** 对每个固定 `n`，`rho_n` 在截断正加法闭包格上是单射。

当前计算证据很强，但有限计算不能回答“任意 `n`”。正式文本不得把它写成定理。

## 3. 已证明的一般必要结构

### 3.1 在可比闭包上严格反单调

若

$$C\subsetneq D,$$

则 `P_D` 比 `P_C` 多至少一个比较关系。取 `d in D \setminus C`，在 `P_C` 中位置 `0` 与 `d` 不可比：`0 < d` 会要求 `d in C`，而所有边都向较大下标，故不可能有 `d < 0`。

所以存在一个 `P_C` 的线性扩张把 `d` 放在 `0` 之前；它不是 `P_D` 的线性扩张。另一方面，每个 `P_D` 线性扩张都是 `P_C` 线性扩张。于是：

$$\boxed{ C\subsetneq D \Longrightarrow e(P_D)<e(P_C). }$$

因此任何 rank 碰撞只能发生在闭包格中的不可比元素之间。主问题不是由“增加关系严格减少线性扩张”自动解决的，因为不同不可比偏序完全可能拥有相同的线性扩张数。

### 3.2 完整前缀 rank 序列可以恢复闭包

若不是只知道单个 `e(P_C)`，而是知道每个前缀长度的序列

$$e(P_{C\cap[1,k-1]}) \qquad(1\le k\le n),$$

那么可以逐步恢复闭包：已知长度 `k-1` 的截断闭包后，在长度 `k` 处若新 gap `k-1` 尚未被旧 gap 的正和强制产生，就只存在“加入”与“不加入”两个候选；在同一个 `k` 上前者严格增加关系，因而 rank 严格更小。困难恰恰在于主问题只给出最终的一个整数；目前没有证明这个整数必然无损编码全部前缀信息。

## 4. 输出敏感的闭包枚举

旧实现扫描全部 `2^(n-1)` 个 gap 子集，再把它们闭包化和去重。新实现使用 Ganter 的 NextClosure 算法，直接按 lectic order 枚举 closure system 的每个闭集一次。

Python 入口仍是：

```powershell
python tools/shell_sort_monoid.py --n 19 --mode support-ranks
```

`truncated_additive_closures(n)` 的每一步只调用截断加法 closure operator，不依赖“先枚举所有生成集”。它已在 `n=2,...,17` 与旧子集扫描逐集合比较完全一致，并在 `n=19` 给出与独立 Java 实现相同的 `1655` 个闭包和 rank。

## 5. 独立精确实现

为避免同源 bug，新工具 [ShellSupportRankSearch.java](../../tools/ShellSupportRankSearch.java) 不调用 Python 的任何代码：

- 用 `long` 位集独立实现截断加法闭包；
- 独立实现 NextClosure；
- 独立构造位置偏序 predecessor masks；
- 用原生数组 subset-DP 精确计算线性扩张数；
- `n <= 20` 使用单个 64 位数组；
- `n >= 21` 使用两个 64 位字组成的精确无符号 128 位整数，不使用模哈希。

复现命令：

```powershell
javac -encoding UTF-8 `
    -d build/research-tools `
    tools/ShellSupportRankSearch.java

java -Xmx4g `
    -cp build/research-tools `
    ShellSupportRankSearch 24 8
```

## 6. 完整精确搜索结果

| `n` | 截断闭包数 | 不同 rank 数 | 碰撞数 | 主要核验路径 |
| ---: | ---: | ---: | ---: | --- |
| 17 | 785 | 785 | 0 | Python + Java |
| 18 | 1,250 | 1,250 | 0 | Python/Java |
| 19 | 1,655 | 1,655 | 0 | Python + Java |
| 20 | 2,616 | 2,616 | 0 | Java exact-64 |
| 21 | 3,516 | 3,516 | 0 | Java exact-128 |
| 22 | 5,344 | 5,344 | 0 | Java exact-128 |
| 23 | 7,257 | 7,257 | 0 | Java exact-128 |
| 24 | 11,353 | 11,353 | 0 | Java exact-128 |

其中 `n=24` 对每个闭包做完整 `2^24` subset-DP，8 线程运行约 253 秒。最终比较的是完整精确整数；不存在两个模值碰撞被误判或漏判的问题。

结合第二轮报告，当前严格实验陈述可以更新为：

$$\boxed{ 2\le n\le24 \Longrightarrow \rho_n\text{ 在全部截断闭包上单射（计算机精确验证）}. }$$

“计算机精确验证”不能删掉；它不是一般数学证明。

## 7. 为什么暂时不能外推为任意 n

一般有限偏序的线性扩张数远不是完整不变量，不同偏序拥有同一个 `e(P)` 很常见。这里可能单射，只能来自“差集属于截断加法闭包”这一强烈的 Toeplitz/传递结构。

目前尚缺少以下任一项：

1. 从整数 `e(P_C)` 递归恢复 `min(C)` 或最小生成元的算法；
2. 证明不同 multiplicity/Apéry 数据对应互不相交的 rank 集；
3. 把 `e(P_C)` 分解成能唯一编码 Kunz/闭包坐标的因子；
4. 一个给出相同 rank 的可参数化不可比闭包构造。

而且 [11-failed-lexicographic-strengthening.md](11-failed-lexicographic-strengthening.md) 已证明，最自然的“最小不同 gap 决定 rank 大小”强化命题是假的，所以不能用简单字典序夹逼证明主猜想。

## 8. 下一步证明路线

最值得继续的路线是：

- 研究 `P_C` 的 order polytope 体积
$$e(P_C)/n!$$
  是否能由 Apéry/Kunz 坐标得到递归连分式或行列式表示；
- 按 multiplicity `m=min(C)` 分层，寻找每层 rank 集的算术分离性质；
- 使用 deletion recurrence 时保留一族“删去边界位置”的辅助计数，而非只保留一个最终 rank；
- 在高度 2、固定宽度或固定 embedding dimension 子族中先证明单射，或先构造反例；
- 若继续计算，优先发展 treewidth/transfer-matrix 算法，而不是把一般 `2^n` subset-DP 硬推一个规模。

## 9. Rank-injectivity 会自动推出 kernel-injectivity

没有必要在主猜想尚未解决时把 kernel 单射作为同等优先级的独立主线。假设两个排列变换 `T,U` 有相同 kernel partition，则 kernel blocks 数相同，所以

$$|\mathrm{Im}(T)|=|\mathrm{Im}(U)|.$$

若 rank-injectivity 对该 `n` 成立，像大小相同会推出 support closure 相同，进而由像分类定理得到

$$\mathrm{Im}(T)=\mathrm{Im}(U).$$

`T,U` 都是到其像的幂等 retraction。每个共同 kernel block 与共同像恰好相交于一个固定代表；同一个输入必须被两者送到该 block 中同一个代表。因此

$$T=U.$$

所以有逻辑蕴含：

$$\boxed{ \text{rank-injectivity} \Longrightarrow \text{kernel-injectivity}. }$$

Kernel 猜想只有在 rank-injectivity 被反例否定后，才会成为真正更弱、值得单独研究的问题。当前优化主线已转向概率成本商和多指标最短路，本猜想保留为组合副线。
