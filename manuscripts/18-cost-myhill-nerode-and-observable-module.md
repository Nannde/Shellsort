# 突破十四：成本 Myhill–Nerode 最小商与可观测模

概率分布 `T_*nu` 是固定输入分布下期望成本规划的精确状态，但不一定是最粗状态。本篇把可达概率状态图看成带向量 action observations 的 Moore/Mealy 自动机，构造唯一最粗的成本行为右同余；再用线性可观测模和 Hankel rank 刻画全部未来期望成本。

**后续状态说明。** 本篇最初提出的一步 cost-profile congruence 猜想后来被 [19-cost-profile-congruence-counterexample.md](19-cost-profile-congruence-counterexample.md) 的 `n=10` 反例否定；它完整成立到 `n=9`。Myhill–Nerode 最粗商定理与可观测模定理不受影响。

## 1. 成本自动机

固定长度 `n`、初始分布 `nu` 和成本指标集合 `A`。可达概率状态为

$$\mathcal D_{n,\nu} =\{T_*\nu:T\in M_n\}.$$

对 gap `h`，确定性转移为

$$\delta_h(\mu)=(F_h)_*\mu.$$

若第 `r` 类 pass 成本在排列 `y` 上为 `a_{h,r}(y)`，当前 action observation 为

$$o_{h,r}(\mu) =\sum_y\mu(y)a_{h,r}(y).$$

另外加入终止 observation

$$\tau(\mu)= \mathbf 1[\mu\text{ 是完全排序目标分布}].$$

对 moves，`tau` 实际上是冗余的：

$$o_{1,\mathrm{moves}}(\mu) =\mathbb E_\mu[\mathrm{inv}(Y)] =0$$

当且仅当 `mu` 全部质量位于唯一升序排列上。

## 2. 成本行为等价

定义

$$\mu\approx_{\mathcal A}\eta$$

当且仅当对任意 continuation `u`、任意下一 gap `h` 和任意指标 `r`，

$$o_{h,r}(\delta_u(\mu)) =o_{h,r}(\delta_u(\eta)),$$

并且对任意 `u`，

$$\tau(\delta_u(\mu)) =\tau(\delta_u(\eta)).$$

它表示：从两个状态开始，所有未来 gap words 的逐步期望成本序列与目标到达行为完全相同。

## 3. Myhill–Nerode 最粗商定理

### 定理

`approx_A` 是保持终止 observation、全部 action costs 和确定性 gap 转移的唯一最粗右同余。

**证明。**

首先，若 `mu approx_A eta`，则定义中取任意 continuation `gu` 可得

$$\delta_g(\mu)\approx_{\mathcal A}\delta_g(\eta),$$

所以它是右同余。取空 continuation 可知同类状态有相同当前终止 observation 和全部当前 action costs。

反过来，设 `R` 是任意保持这些 observations 的右同余，且 `mu R eta`。右同余性反复给出

$$\delta_u(\mu)[R]\delta_u(\eta)$$

对每个 `u` 成立；observation-preserving 又迫使这两个后继状态的终止标记与全部下一 action costs 相同。因此

$$\mu\approx_{\mathcal A}\eta.$$

所以任何 cost-preserving 右同余都细化 `approx_A`，后者就是唯一最粗者。`□`

这正式补全了概率商报告留下的边界：

- 分布相等一定推出成本行为相等；
- 分布相等不是必要条件；
- 真正最小的有限规划状态是成本行为等价类；
- Dijkstra、Pareto label-setting 和参数最短路都可以在这个商上精确运行。

## 4. Moore partition refinement

有限自动机的最小商可以直接计算：

1. 按当前 `tau` 和全部 `o_{h,r}` 分组；
2. 检查同组状态在每个 gap 下是否转移到同一组；
3. 若不是，则按后继 block vector 继续分裂；
4. 重复直到稳定。

每次非稳定迭代至少增加一个 block，故最多经过

$$|\mathcal D_{n,\nu}|-1$$

次严格细化后终止。稳定分区由上一定理唯一确定，不依赖分裂顺序。

新增工具 [shell_sort_cost_automaton.py](../../tools/shell_sort_cost_automaton.py) 构造均匀排列的整数 fiber-distribution 自动机、计算 action-cost observations、执行 Moore refinement，并在最终商上重新运行 move Dijkstra。

## 5. 概率分布确实不是最粗成本状态

只观察 moves，并加入终止 observation，完整结果为：

| `n` | 概率分布状态 | 最小 move-cost 行为状态 | refinement rounds |
| ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 0 |
| 3 | 3 | 3 | 0 |
| 4 | 6 | 6 | 0 |
| 5 | 10 | 10 | 0 |
| 6 | 31 | 30 | 0 |
| 7 | 64 | 57 | 0 |
| 8 | 265 | 227 | 0 |

同时观察 moves 和 comparisons：

| `n` | 概率分布状态 | 最小 move+comparison 行为状态 | refinement rounds |
| ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 0 |
| 3 | 3 | 3 | 0 |
| 4 | 6 | 6 | 0 |
| 5 | 10 | 10 | 0 |
| 6 | 31 | 30 | 0 |
| 7 | 64 | 57 | 0 |
| 8 | 265 | 228 | 0 |

因此：

$$\boxed{ T_*\nu\text{ 仍然不是平均成本规划的最粗状态。} }$$

`n=8` 的 move 行为商把 265 个分布状态继续压到 227 个。直接在 227 blocks 上运行 Dijkstra，仍得到

```text
word = (7,5,4,6,3,2,1)
expected moves = 697/105
```

并且实际访问的 blocks 数就是 227。

## 6. Cost-profile congruence：完整成立到 `n=9`，在 `n=10` 失败

对均匀排列，用整数分子定义一步 move profile

$$K_n(T) =\left( \sum_{x\in S_n}\kappa_1(Tx), \ldots, \sum_{x\in S_n}\kappa_{n-1}(Tx) \right).$$

概率分布自动机工具对所有 `n<=8` 的初始 profile 分区都得到零轮 refinement。后续紧凑 C++ 工具又枚举 `n=9` 的全部 1,738 个 closure-active prefixes 和排序吸收态；563 个初始 profile blocks 仍然不需要分裂。这等价于完整验证

$$K_n(T)=K_n(U) \Longrightarrow K_n(TF_g)=K_n(UF_g)$$

对全部 `n<=9` 的可达状态和 gaps `g` 成立。

本篇据此曾提出：

$$\boxed{ \textbf{Cost-profile congruence conjecture:} \quad K_n(T)=K_n(U) \Longrightarrow K_n(TF_g)=K_n(UF_g) \text{ 对任意 }n,g\text{ 成立。} }$$

该猜想对任意 `n` 的版本现在已经被否定。`n=10` 的显式见证是

$$u=(5,3,4), \qquad v=(8,5,6,7,3,4),$$

它们有相同 `K_10`，但追加 gap `2` 后 profile 不同。完整整数与 crossing-bonus 解释见第 19 篇报告。

多指标版本把

$$\left( \sum_x\chi_h(Tx) \right)_{h=1}^{n-1}$$

也加入 profile；到 `n=8` 同样已完整验证初始分区稳定。

在 `n<=9` 的有限实例上，每个 profile 确实存在良定义的转移函数

$$\Phi_g(K_n(T))=K_n(TF_g).$$

但 `n=10` 反例说明这种 `n-1` moments 压缩不是一般定理。`n=10` 的 Moore refinement 只需一轮：深度一 context profile 已经稳定，不过它记录了全部下一 gap 后的 profiles，而不再只是当前 `n-1` 个 moments。

## 7. Move profile 的 pair-moment 解释

定义按物理距离聚合的 inversion numerator

$$A_d(T) =\sum_{x\in S_n} \sum_{i=0}^{n-d-1} \mathbf 1[(Tx)_i>(Tx)_{i+d}].$$

一条 gap `h` 链的所有 inversion pairs 恰好是距离 `h,2h,3h,...` 的位置对，所以

$$\boxed{ K_h(T)=\sum_{m\ge1:mh<n}A_{mh}(T). }$$

在正整数整除偏序上做 Möbius 反演得到

$$\boxed{ A_d(T) =\sum_{m\ge1:md<n} \mu_{\mathrm{NT}}(m)K_{md}(T), }$$

其中 `mu_NT` 是 number-theoretic Möbius function。

因此一步 move profile 与以下 `n-1` 个量包含完全相同的信息：

> 当前分布中，按物理距离聚合的成对 inversion probabilities。

这曾把猜想转化为更具体的问题：这组 distance-aggregated pair moments 是否在 Shell 可达分布上对后续 gap sorts 封闭？第 19 篇的 `n=10` 反例给出否定答案；两个状态具有相同 pair moments，却具有不同的期望 gap-2 crossing bonus。一般 order-statistic sorting 所需的高阶联合信息最终确实在 Shell 可达分布中出现。

## 8. Profile 转移已经不是仿射线性的

即使在 profile congruence 有限成立的规模，`Phi_g` 也未必简单。工具对可达 profile 点检查是否存在

$$K(TF_g)=A_gK(T)+b_g$$

这样的有理仿射映射。

它在 `n=6` 已经失败。以模素数 `1000003` 做 rank certificate：

| gap `g` | 5 个 successor profile 坐标中非仿射的坐标数 |
| ---: | ---: |
| 1 | 0 |
| 2 | 3 |
| 3 | 4 |
| 4 | 4 |
| 5 | 4 |

模素数下增广矩阵秩严格增加意味着相应整数 minor 非零，因此也否定有理数上的仿射表示。这排除了最简单的固定矩阵动力系统：若存在低维显式 `Phi_g`，它至少需要非线性、分段线性或额外 moments。

## 9. 线性可观测模

把排列分布看成行向量。gap `g` 的确定性推前矩阵记为 `P_g`，成本函数列向量记为 `a_{h,r}`。则

$$o_{h,r}(\mu)=\mu a_{h,r},$$

经过 continuation

$$u=(g_1,\ldots,g_k)$$

后观察下一 gap 成本为

$$\mu P_{g_1}\cdots P_{g_k}a_{h,r}.$$

定义

$$\boxed{ \mathcal O_{\mathcal A} =\mathrm{span}_{\mathbb Q} \{P_u a_{h,r}:u\in\{1,\ldots,n-1\}^*\}. }$$

它是包含所有基本成本列、并对每个 `P_g` 封闭的最小有理线性空间。

可以迭代构造：

$$\mathcal O_0 =\mathrm{span}\{a_{h,r}\},$$

$$\mathcal O_{k+1} =\mathcal O_k +\mathrm{span}\{P_gv:g, v\in\mathcal O_k\}.$$

环境空间维数是 `n!`，所以迭代必在有限步后稳定。

### 可观测模定理

若只比较全部未来线性期望成本，则

$$\boxed{ \mu\approx_{\mathcal A}\eta \iff \mu-\eta\in\mathcal O_{\mathcal A}^{\perp}. }$$

这是定义的直接线性化：左侧要求 `(mu-eta)P_u a_{h,r}=0` 对全部 contexts 成立，右侧正是它消灭这些列的 span。

这里需要区分终止 observation：任意布尔目标测试未必是分布的线性函数。对包含 moves 的模型，`E[inversions]=0` 已经等价于到达排序目标，所以终止标记不额外改变等价；对不含 moves 的其他指标模型，应单独保留 Moore terminal observation，或证明它可由某个线性 observable 表示。

## 10. Observable dimension 与 reachable Hankel rank

定义成本 Hankel 矩阵：

- 行是从固定初始分布可达的 `mu`；
- 列是 continuation `u`、下一 gap `h` 和指标 `r`；
- 元素是 `mu P_u a_{h,r}`。

它的列空间是 `O_A` 在可达分布集合上的限制。故需要区分：

1. ambient observable-module dimension `dim O_A`；
2. 固定初始分布的 reachable Hankel rank。

后者才是这个具体规划问题最小线性 realization 的维数，可能严格小于前者。

Moves-only 的精确／模素数结果：

| `n` | `n!` | ambient `dim O_moves` | reachable Hankel rank |
| ---: | ---: | ---: | ---: |
| 2 | 2 | 1 | 1 |
| 3 | 6 | 3 | 2 |
| 4 | 24 | 7 | 4 |
| 5 | 120 | 14 | 7 |
| 6 | 720 | 30 | 14 |
| 7 | 5,040 | 61 | 21 |
| 8 | 40,320 | `>=140`（两个模素数均为 140） | `>=42`（两个模素数均为 42） |

Moves+comparisons：

| `n` | ambient observable dimension | reachable Hankel rank |
| ---: | ---: | ---: |
| 2 | 2 | 2 |
| 3 | 6 | 3 |
| 4 | 12 | 6 |
| 5 | 27 | 9 |
| 6 | 57 | 17 |
| 7 | 131 | 30 |
| 8 | `>=310`（两个模素数均为 310） | `>=57`（两个模素数均为 57） |

计算使用两个素数 `1000003` 与 `1000033`；`n<=7` 又用 `Fraction` 有理 Gaussian elimination 交叉验证，ambient dimension 和 reachable Hankel rank 全部一致。因此表中 `n<=7` 是精确有理维数，`n=8` 的 `140/42` 与 `310/57` 是两个有限域上一致的维数，并给出相应有理维数的严格下界。两个素数一致本身不是有理 rank 上界证明，不能单独把 `n=8` 标成精确有理维数。

数据揭示一个重要分叉：ambient observable dimension 增长很快，reachable Hankel rank 明显更小。现在不能从 `n<=8` 判断二者是多项式还是指数；下一阶段必须分别提出问题，而不能把它们混成一个“可观测维数”。

## 11. Closure-active Pareto 路径

若 prefix `u` 的 support closure 已包含 gap `h`，则

$$T_uF_h=T_u.$$

这个 pass moves 为零，却增加 `n-h` 次标准 comparisons、`n-h` scan work 和一次 pass count。删除它保持全部未来状态和成本不变，并严格 Pareto 改善。因此每个 Pareto-optimal vector 有 closure-active 代表：

$$\boxed{ h_j\notin C_n(h_1,\ldots,h_{j-1}). }$$

工具已默认只枚举这种 antimatroid/convex-geometry 路径：

| `n` | 全部不重复 ordered subsets | closure-active words |
| ---: | ---: | ---: |
| 5 | 16 | 12 |
| 6 | 65 | 41 |
| 7 | 326 | 118 |
| 8 | 1,957 | 501 |
| 9 | 13,700 | 1,738 |
| 10 | 109,601 | 8,227 |

在 `n=8`，501 条 active paths 与原 1,957 条安全候选得到完全相同的 32 个四维 Pareto vectors、30 个三指标 vectors、16 个相区和轴向相变链。

这个 reduction 降低的是 word 数；Python 期望成本实现仍对每个状态保存长度 `n!` 的稠密 tuples。后续 [20-n9-exact-pareto-phase-diagram.md](20-n9-exact-pareto-phase-diagram.md) 已按这里建议实现紧凑 C++ permutation ranks 和按 DFS 深度复用的 transformation arrays，完成 `n=9` 的 48 个四指标 Pareto vectors 与 20 个精确相区。

## 12. 当前结论与开放问题

本轮已经严格建立：

$$\boxed{ \begin{aligned} &\text{概率分布不是平均成本的最小有限状态；}\\ &\text{成本行为具有唯一 Myhill--Nerode 最粗右同余；}\\ &\text{该行为可由线性可观测模精确刻画；}\\ &\text{一步 cost profile 在全部 }n\le9\text{ 实例上是稳定同余，但在 }n=10\text{ 失败。} \end{aligned} }$$

下一组真正核心的问题是：

1. Moore refinement depth `r(n)` 有多快增长，是否存在小的统一上界？
2. 哪些 crossing/order-statistic moments 能修复 pair moments 的不封闭性？
3. 深度 context profile 是否有不显式枚举所有 contexts 的规范压缩？
4. Ambient observable dimension 和 reachable Hankel rank 分别是多项式还是指数？
5. Fiber distribution 是否能用 P-partitions、0-Hecke/parabolic projections 或 comparator-network region counts 表示？

## 13. 文献与新颖性边界

Myhill–Nerode 最小化、Moore machine partition refinement、weighted/stochastic automata 的 Hankel realization 都是经典理论，不能作为本项目新理论宣称。一个直接相关的早期来源是：

- J. W. Carlyle and A. Paz, “Realizations by Stochastic Finite Automata,” *Journal of Computer and System Sciences* 5 (1971), 26–40, DOI `10.1016/S0022-0000(71)80005-3`。

本篇的对象级推进是把 Shellsort 的均匀推前分布、gap actions、精确 moves/comparisons observations 具体组成这个成本自动机，并计算其最小 Moore 商、observable module、reachable Hankel rank 与 profile-congruence 现象。最稳妥的新颖性表述是“经典自动机／线性 realization 理论在 Shell gap-cost 语义上的具体识别和新计算数据”，而不是重新发现一般 Myhill–Nerode 或 Hankel 理论。

正式发表前还应系统检索 weighted automata、probabilistic bisimulation、lumpability、observable operator models 和 deterministic transducer minimization 文献。

## 14. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'

python tools/shell_sort_cost_automaton.py `
    --n 8 `
    --metrics moves

python tools/shell_sort_cost_automaton.py `
    --n 8 `
    --metrics moves,comparisons

python tools/shell_sort_observable.py `
    --n 6 `
    --metrics moves `
    --rational-check `
    --hankel `
    --profile-affine-test

python tools/shell_sort_observable.py `
    --n 8 `
    --metrics moves `
    --moduli 1000003,1000033 `
    --hankel

python tools/shell_sort_pareto.py `
    --n 8

python tools/shell_sort_pareto.py `
    --n 8 `
    --include-closure-noops
```

[shell_sort_observable.py](../../tools/shell_sort_observable.py) 依赖 NumPy 进行模素数向量消元；有理交叉验证和其他研究工具仍只使用 Python 标准库。
