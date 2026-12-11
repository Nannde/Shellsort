# 突破十九：可观测过滤揭示 energy profile 的能力边界

第 23 篇证明，在 `n=10` 的完整可达状态集上，只给一步 move profile 增加一个 `E[B_2]` 坐标，就能把 2,780 个 profile 类精确修成 2,783 个最小 move-cost 行为类。本篇从线性可观测模重新检查这一现象。结论有两面：`B_2` 确实完整解释了三个离散行为 split；但它只解释深度一新增线性方向中的一个，全部 crossing bonuses 也远未张成完整的深度一可观测空间。

这个区别澄清了两种不同的“充分统计量”概念：一个低维 profile 可以在有限可达集上唯一决定未来行为，却不一定线性生成所有未来成本函数。

## 1. 深度过滤

在 closure-active prefixes 形成的有限可达状态图上，令

$$K_h(T)=\sum_{x\in S_n}\kappa_h(Tx), \qquad 1\le h<n.$$

右乘 gap `g` 的转移记为

$$\delta_g(T)=TF_g.$$

把 `K_h` 看成状态图上的有理值函数，定义 move 可观测空间的深度过滤：

$$\mathcal O_0=\mathrm{span}_{\mathbb Q}\{K_h:1\le h<n\},$$

$$\boxed{ \mathcal O_{d+1} =\mathcal O_d+ \mathrm{span}_{\mathbb Q} \{f\circ\delta_g:f\in\mathcal O_d,\;1\le g<n\}. }$$

稳定空间 `O_infinity` 包含全部“先执行有限 continuation，再观察下一 gap move 成本”的线性观测。它在可达状态上的 evaluation matrix rank，就是相应 reachable cost Hankel matrix 的秩，也就是最小线性 realization 的维数。

这里的深度与第 22 篇的 Moore refinement depth 使用相同的 transition-prefix 约定，但二者不是同一个量：前者研究函数的线性张成，后者研究有限状态的等值分区。

## 2. Crossing bonus 严格属于深度一

令

$$Q_h(T)=\sum_{x\in S_n}B_h(Tx), \qquad 2\le h<n.$$

逐输入的 inversion-energy 守恒式为

$$\mathrm{inv}(y) =\kappa_h(y)+\mathrm{inv}(F_hy)+2B_h(y).$$

由于 `K_1(T)` 正是当前全局 inversion 数之和，对所有原输入求和得到

$$\boxed{ 2Q_h(T)=K_1(T)-K_h(T)-K_1(TF_h). }$$

因此，在特征不为 `2` 的域上，

$$Q_h\in\mathcal O_1.$$

这不是从数据拟合出的相关性，而是一般恒等式。反过来，它也给出

$$K_1(TF_h)=K_1(T)-K_h(T)-2Q_h(T),$$

所以 crossing bonus 精确编码了 gap `h` 后继 profile 的 gap-1 坐标。然而它并没有编码 `K_j(TF_h)` 的全部 `j>1` 坐标，这正是下面线性秩仍会增长的原因。

## 3. 精确与模素数计算

工具从每个可达状态的 move vector、bonus vector 和全部 gap 后继编号出发，迭代构造上述空间。`n<=9` 使用有理数消元；`n=10` 使用两个大素数独立计算。

| `n` | `dim O_0, dim O_1, ...` | energy rank | 稳定 rank | 线性稳定深度 |
| ---: | --- | ---: | ---: | ---: |
| 2 | `1` | 1 | 1 | 0 |
| 3 | `2` | 2 | 2 | 0 |
| 4 | `3, 4` | 4 | 4 | 1 |
| 5 | `4, 7` | 7 | 7 | 1 |
| 6 | `5, 14` | 9 | 14 | 1 |
| 7 | `6, 20, 21` | 11 | 21 | 2 |
| 8 | `7, 31, 41, 42` | 13 | 42 | 3 |
| 9 | `8, 40, 67, 68` | 15 | 68 | 3 |
| 10 | `9, 51, 126, 132`* | 17* | 132* | 3* |

其中 energy rank 是

$$\mathrm{rank}\{K_1,\ldots,K_{n-1},Q_2,\ldots,Q_{n-1}\}.$$

表中 `n<=9` 的数字是精确的 `Q`-rank。`n=10` 的两组结果分别在

$$\mathbb F_{1000003},\qquad \mathbb F_{1000033}$$

上计算，均得到

$$9,51,126,132.$$

星号行是模素数结果。模素数 rank 不会超过有理 rank，所以这些数字给出严格的有理 rank 下界；两个素数完全一致是很强的交叉验证，但本篇不把 `132` 或有理数上的稳定深度 `3` 宣称为已经严格证明的精确值。

## 4. 离散完备不等于线性完备

`n=10` 的结果最能说明二者的差别：

$$\dim\mathcal O_0=9, \qquad \dim\mathcal O_1=51,$$

所以深度一共增加了 `42` 个线性方向。另一方面，

$$\mathrm{rank}(K_1,\ldots,K_9,Q_2)=10,$$

全部 bonuses 也只给出

$$\mathrm{rank}(K_1,\ldots,K_9,Q_2,\ldots,Q_9)=17.$$

因此：

$$\boxed{ Q_2\text{ 只贡献深度一新增的一个线性方向。} }$$

并且

$$\boxed{ \mathrm{span}(K,Q_2,\ldots,Q_9) \subsetneq\mathcal O_1. }$$

这与第 23 篇并不矛盾。第 23 篇证明的是，在实际可达状态的有限集合上，`(K,Q_2)` 的**等值类**恰好等于最小 move 行为类。于是每个未来成本都是该离散 profile 的某个良定义函数，但这个函数不必是 profile 坐标的线性组合。

事实上，这种分离在更小规模已经出现：`n<=9` 的一步 `K` 分区均已是稳定右同余，Moore depth 为 `0`；可是从 `n=4` 起，线性空间仍在后续深度增长。一个 profile 可以 set-theoretically 决定后继，同时不存在把后继成本写成其坐标线性组合的公式。

## 5. 本轮得到的准确结论

现在可以同时保留两个互不替代的事实：

1. 在 `n=10` 的完整可达状态集上，`(K,Q_2)` 是最小 move-cost 行为的离散充分统计量；它精确分开一步 profile 漏掉的三个行为类。
2. `B_2` 不是深度一 observable extension 的完整线性基；全部 `B_h` 也不是。一般线性 realization 仍需要更多 order-statistic 联合信息。

因此，energy profile 是一次结构上非常精准的有限修复，却还不是任意规模的闭式状态方程。下一步更有针对性的问题是：深度一新增的其余方向能否由按 residue、物理跨度或局部 order pattern 分层的少量三点与四点 moments 统一描述。

## 6. 复现

先由紧凑后端输出可达状态图：

```powershell
build\shell_sort_pareto_compact.exe `
    --n 10 `
    --check-move-profiles `
    --dump-observable-data `
    --output build\shell-sort-pareto-n10-observable.json
```

再计算两个模素数下的过滤维数：

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools\shell_sort_context_observable.py `
    --input build\shell-sort-pareto-n10-observable.json `
    --moduli 1000003,1000033
```

对 `n<=9` 可增加 `--rational-check`，用有理数消元逐项交叉验证。
