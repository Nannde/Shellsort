# 突破十七：成本上下文深度至多为 `n-2`

第 19 篇定义了从一步 move profile 出发，经 Moore refinement 达到完整成本行为右同余所需的深度 `r(n)`。本篇证明一个对任意 `n` 成立的线性上界：对 moves、标准 insertion comparisons、scan 和 pass count，区分两个状态所需的有效 continuation prefix 不会超过 `n-2`。

## 1. 深度约定

令状态空间是从给定输入分布可达的概率状态，gap 转移为

$$\delta_h(\mu)=(F_h)_*\mu.$$

`O_h(mu)` 表示在状态 `mu` 上执行下一 gap `h` 的 observation vector。定义深度 `d` 等价：

$$\mu\equiv_d\eta$$

当且仅当，对每个长度不超过 `d` 的 transition prefix `u`，两者在 `delta_u` 后具有相同终止标记和全部下一 action observations。

这里 `d` 只计最终被观察 action 之前的转移数。例如，比较

$$O_1(\delta_{(5,3)}\mu) \quad\text{与}\quad O_1(\delta_{(5,3)}\eta)$$

使用深度 `2`，最终被观察的 gap `1` 不计入 prefix 长度。这正对应 Moore refinement：`equiv_0` 是当前一步 profile 分区，做一轮 refinement 得到 `equiv_1`。

## 2. 适用的成本条件

定理不对任意人造的状态依赖成本成立。需要以下 quiescent-cost 条件：存在只依赖 `n,h` 的常数 `q_h`，使得

$$y\in\mathrm{Fix}(F_h) \Longrightarrow a_h(y)=q_h.$$

本文的指标满足：

| observation | `h`-sorted 状态上的值 |
| --- | ---: |
| gapped-insertion moves `kappa_h` | `0` |
| crossing bonus `B_h` | `0` |
| 标准元素 comparisons `chi_h` | `n-h` |
| scan work | `n-h` |
| pass count increment | `1` |

对这些指标，精确 no-op 不仅不改变状态，也不携带关于历史状态的额外信息。任意 cache proxy 若在同一个 `h`-sorted 状态集合上仍随排列内容变化，则不能直接套用本定理。

## 3. 最短区分 context 的 reduction

假设 `mu,eta` 的完整未来成本行为不同。取一个长度最短的 transition prefix

$$u=(g_1,\ldots,g_k)$$

使得 `delta_u(mu),delta_u(eta)` 的终止标记或某个下一 action observation 不同。

### 3.1 Prefix 中不可能出现 gap `1`

一旦执行 `F_1`，两个状态都变成集中于完全升序排列的同一目标状态。此后的全部 observations 完全相同。因此，若 `1` 出现在区分 prefix 内，`u` 不可能真正区分两个状态。

Gap `1` 可以作为 prefix 之后的最终被观察 action；例如它的 move observation 是当前期望 inversion 数。但它不需要占用 transition depth。

### 3.2 Prefix 必须 closure-active

设在第 `j` 步之前已经执行 gaps

$$G_{j-1}=\{g_1,\ldots,g_{j-1}\}.$$

Preservation 保证两条轨迹的当前状态都同时满足全部 `G_{j-1}`-orders。若

$$g_j\in C_n(G_{j-1}),$$

正加法传递性进一步保证当前状态已经 `g_j`-sorted。因此

$$\delta_{g_j}\delta_{(g_1,\ldots,g_{j-1})} =\delta_{(g_1,\ldots,g_{j-1})}$$

对两条轨迹都成立，而且该 action 的成本 observation 是相同常数 `q_{g_j}`。删除 `g_j` 不改变后续状态，也不会删除一个可区分 observation，与 `u` 的最短性矛盾。

所以最短区分 prefix 必须满足

$$\boxed{ g_j\notin C_n(g_1,\ldots,g_{j-1}) \quad(1\le j\le k). }$$

特别地，同一个 gap 不可能重复出现。

## 4. 线性上界定理

### 定理

对固定 `n>=2`，若 action observations 满足 quiescent-cost 条件，则任何两个成本行为不同的可达状态，都能被某个长度至多 `n-2` 的 transition prefix 区分。因此从当前 action-profile 分区开始的 Moore refinement 至多经过 `n-2` 轮稳定：

$$\boxed{r(n)\le n-2.}$$

**证明。** 由上一节，最短区分 prefix 不含 gap `1`，且是 closure-active，因而尤其不含重复 gap。可用 alphabet 只剩

$$\{2,3,\ldots,n-1\},$$

共 `n-2` 个 symbols，所以 prefix 长度至多 `n-2`。若 `equiv_{n-2}` 仍把两个完整行为不同的状态放在同一类，它们应存在更长的最短区分 prefix，与上述长度界矛盾。`□`

## 5. 结论与边界

这个定理排除了 refinement depth 关于 `n` 的指数增长：

$$\boxed{r(n)\text{ 至多线性增长。}}$$

它限制的是最短 context 的深度，不是 context 数量；closure-active words 的数量仍可能很快增长。当前完整数据为

$$r(n)=0\quad(n\le9), \qquad r(10)=1.$$

剩余问题因而缩小为：

1. `r(n)` 是否存在统一常数上界？
2. 是否存在 `r(n)>=2` 的实例？
3. 能否把 `n=10` 的深度一反例提升成无穷族？
4. 线性上界 `n-2` 是否在某个成本模型或子族上可达到？

本证明只依赖 preservation、截断正加法闭包和 no-op 成本常数性，不依赖 `n!` 枚举。
