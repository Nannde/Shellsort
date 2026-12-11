# 突破十八：`B_2` 精确补全 `n=10` 的最小 move 行为商

第 19 篇发现，一步 move profile `K_10` 的 2,780 个 classes 经一轮 Moore refinement 变成 2,783 个行为 classes；首个反例恰由不同的 gap-2 crossing bonus 分开。本篇完整检查全部 `n<=10` 状态，证明在 `n=10` 上不需要完整的二次大小 context profile：只给 `K_10` 增加一个标量 `E[B_2]`，就恰好得到最小 move-cost 行为商。

## 1. Energy-augmented profile

对均匀随机排列 `X`，仍使用整数分子：

$$K_h(T)=\sum_{x\in S_n}\kappa_h(Tx),$$

$$Q_h(T)=\sum_{x\in S_n}B_h(Tx).$$

定义

$$\boxed{ J_n(T) =\bigl(K_1(T),\ldots,K_{n-1}(T), Q_2(T),\ldots,Q_{n-1}(T)\bigr). }$$

它有 `2n-3` 个坐标，而完整深度一 profile

$$K_n^{[1]}(T) =\left(K_n(T),(K_n(TF_g))_{g=1}^{n-1}\right)$$

有二次数量的坐标。

## 2. Energy profile 是深度一 observable 的结构化子集

能量守恒式逐输入给出

$$\mathrm{inv}(y) =\kappa_h(y)+\mathrm{inv}(F_hy)+2B_h(y).$$

对全部原输入求和，并注意 `K_1(T)` 就是当前期望全局 inversions 的整数分子，得到

$$\boxed{ 2Q_h(T) =K_1(T)-K_h(T)-K_1(TF_h). }$$

因此 `Q_h` 不是任意加入的经验特征：在特征不为 `2` 的域上，它属于深度一可观测空间

$$\mathcal O_1 =\mathcal O_0+\mathrm{span} \{\kappa_j\circ F_g:j,g\}.$$

Energy profile 可以理解为从完整 depth-one contexts 中，按 inversion-energy 守恒挑出的线性大小坐标族。

## 3. 完整类数

紧凑 C++ 后端枚举全部 closure-active prefixes 和排序吸收态，分别按 `K_n`、`J_n` 分组，并检查每个 gap 的后继 class。结果为：

| `n` | `K_n` classes | `J_n` classes | 最小 move 行为 classes | `K` rounds | `J` rounds |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 2 | 0 | 0 |
| 3 | 3 | 3 | 3 | 0 | 0 |
| 4 | 6 | 6 | 6 | 0 | 0 |
| 5 | 10 | 10 | 10 | 0 | 0 |
| 6 | 30 | 30 | 30 | 0 | 0 |
| 7 | 57 | 57 | 57 | 0 | 0 |
| 8 | 227 | 227 | 227 | 0 | 0 |
| 9 | 563 | 563 | 563 | 0 | 0 |
| 10 | 2,780 | 2,783 | 2,783 | 1 | 0 |

于是得到固定规模的精确结论：

$$\boxed{ J_{10}(T)=J_{10}(U) \Longrightarrow J_{10}(TF_g)=J_{10}(UF_g) \quad\text{对全部 }g, }$$

并且 `J_10` 的分区不是最小行为分区的真细化，而是与它逐类完全相同。

## 4. 实际只需要一个 bonus 坐标

进一步对每个 `Q_h` 单独测试 profile

$$(K_n,Q_h)$$

得到 `n=10` 的结果：

| 额外坐标 | classes | 是否右同余 | 是否等于最小 move 行为商 |
| --- | ---: | --- | --- |
| `Q_2` | 2,783 | 是 | 是 |
| `Q_3` | 2,780 | 否 | 否 |
| `Q_4` | 2,780 | 否 | 否 |
| `Q_5` | 2,780 | 否 | 否 |
| `Q_6` | 2,780 | 否 | 否 |
| `Q_7` | 2,780 | 否 | 否 |
| `Q_8` | 2,780 | 否 | 否 |
| `Q_9` | 2,780 | 否 | 否 |

因此最强的有限结论是：

$$\boxed{ \bigl(K_{10}(T),Q_2(T)\bigr) \text{ 恰好是 }n=10\text{ 的最小 move-cost 状态。} }$$

它完整解释了首次 refinement 新增的三个 blocks。此前的显式反例

$$u=(5,3,4), \qquad v=(8,5,6,7,3,4)$$

满足相同 `K_10`，但

$$\mathbb E[B_2(T_uX)]=\frac35, \qquad \mathbb E[B_2(T_vX)]=\frac{62}{105}.$$

## 5. 不能外推成一般定理

本结果严格证明的是完整有限状态集上的 `n<=10` 结论。它还不能推出：

- `J_n` 对任意 `n` 都是右同余；
- crossing bonuses 是所有规模唯一缺失的统计量；
- 单独 `B_2` 对更大 `n` 仍然足够；
- energy profile 有无需排列枚举的多项式转移公式。

更大规模可能需要按 residue、物理距离或局部 order pattern 分层的三点、四点甚至更高阶 moments。当前结果的意义是：第一次 profile 失败没有立即要求完整 `O(n^2)` contexts，而被一个具有明确能量意义的标量精确修复。

这里的“精确修复”是离散状态分区意义下的结论，不表示 `(K,Q_2)` 线性张成了全部深度一未来成本函数。第 24 篇将证明：在 `n=10`，`Q_2` 只增加一个线性方向，而完整深度一可观测空间相对 `O_0` 增加了 42 个方向。

## 6. 复现

```powershell
$env:PATH='C:\msys64\ucrt64\bin;' + $env:PATH

& 'C:\msys64\ucrt64\bin\g++.exe' `
    -std=c++20 -O3 -Wall -Wextra -pedantic `
    tools\shell_sort_pareto_compact.cpp `
    -o build\shell_sort_pareto_compact.exe

build\shell_sort_pareto_compact.exe `
    --n 10 `
    --check-move-profiles `
    --output build\shell-sort-pareto-n10-energy.json
```

计算对每个输入排列和 gap 同时检查 energy remainder 非负且为偶数，再以 64 位整数累计 `K_h,Q_h`；没有使用浮点数。
