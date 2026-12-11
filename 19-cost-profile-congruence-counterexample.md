# 突破十五：Cost-profile 同余的最小反例与深度一修复

一步 move-cost profile 在全部 `n<=9` 实例上恰好就是成本行为同余，但这个现象不能推广到任意 `n`。本篇给出 `n=10` 的完整反例，并用独立的逐排列程序复核。反例同时指出缺失信息的具体来源：profile 记录了当前各 gap 的链内 inversions，却没有记录 long-jump crossing bonus 这样的高阶联合统计。

## 1. 被否定的猜想

对均匀随机排列 `X`，定义整数分子

$$K_n(T) =\left( \sum_{x\in S_n}\kappa_1(Tx), \ldots, \sum_{x\in S_n}\kappa_{n-1}(Tx) \right).$$

第 18 篇报告提出：

$$K_n(T)=K_n(U) \Longrightarrow K_n(TF_g)=K_n(UF_g) \quad\text{对任意 }g.$$

若成立，`K_n` 的相等关系就是右同余，平均 move 规划状态可能压成 `n-1` 个整数。完整验证表明它对 `n<=9` 成立，但在 `n=10` 失败。

## 2. 为什么 closure-active 审计覆盖整个幺半群

完整审计不需要枚举任意长 word。

- 若 prefix 的截断加法闭包已经包含下一 gap `h`，则 `T_uF_h=T_u`，可删除该 no-op；
- 因此，不含 gap `1` 的每个幺半群元素都有 closure-active 代表；
- 一旦执行 gap `1`，排列已经完全排序，所有后续 gap 都是 no-op，所以所有含 `1` 的 word 都等于 `F_1`。

故枚举 `{2,...,n-1}` 上的全部 closure-active prefixes，再加入一个排序吸收态，就覆盖 `M_n` 的全部元素。不同 prefixes 可能表示同一元素，但这只造成重复检查，不会漏掉状态或转移。

专用 C++ 后端对每个 prefix 精确保存变换在全部 `n!` 个排列上的作用，计算 `K_n`，并为每个 gap 建立后继。按 `K_n` 初分组后执行标准 Moore refinement，得到：

| `n` | closure-active prefixes 加排序态 | 一步 profile 类 | 最小 move 行为类 | 严格 refinement 轮数 |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 2 | 0 |
| 3 | 3 | 3 | 3 | 0 |
| 4 | 6 | 6 | 6 | 0 |
| 5 | 13 | 10 | 10 | 0 |
| 6 | 42 | 30 | 30 | 0 |
| 7 | 119 | 57 | 57 | 0 |
| 8 | 502 | 227 | 227 | 0 |
| 9 | 1,739 | 563 | 563 | 0 |
| 10 | 8,228 | 2,780 | 2,783 | 1 |

所以 `n=10` 不只是找到某个任意碰撞：全部 2,780 个初始 profile blocks 经过一轮精确细化增加为 2,783 个 blocks，随后稳定。

## 3. `n=10` 的显式反例

取

$$u=(5,3,4), \qquad v=(8,5,6,7,3,4).$$

两个 support 的截断加法闭包相同：

$$C_{10}(u)=C_{10}(v)=\{3,4,5,6,7,8,9\}.$$

对全部 `10!=3,628,800` 个输入排列精确求和，得到完全相同的一步 profile：

$$\boxed{ K_{10}(T_u)=K_{10}(T_v) =(19054080,5760000,0,0,0,0,0,0,0). }$$

但是追加 gap `2` 后：

$$\boxed{ K_{10}(T_uF_2) =(8939520,0,0,0,0,0,0,0,0), }$$

$$\boxed{ K_{10}(T_vF_2) =(9008640,0,0,0,0,0,0,0,0). }$$

两个后继的第一个坐标相差

$$9008640-8939520=69120,$$

除以 `10!` 后是

$$\frac{69120}{3628800}=\frac{2}{105}.$$

因此这是严格有理差异，不涉及浮点舍入或统计抽样。

追加 `2` 后，closure 变成 `{2,3,...,9}`，所以后继 profile 只有 gap `1` 坐标可能非零。这使反例尤其干净：它不是多个坐标之间的复杂抵消，而是两个状态在相同当前 profile 下，经同一个 gap `2` 后留下了不同的期望全局 inversion 数。

## 4. Crossing bonus 精确解释缺失信息

令 `Y_u=T_uX`、`Y_v=T_vX`。共同 profile 给出

$$\mathbb E[\mathrm{inv}(Y_u)] =\mathbb E[\mathrm{inv}(Y_v)] =\frac{1654}{315},$$

$$\mathbb E[\kappa_2(Y_u)] =\mathbb E[\kappa_2(Y_v)] =\frac{100}{63}.$$

而 gap `2` 后的期望 inversions 分别是

$$\mathbb E[\mathrm{inv}(F_2Y_u)] =\frac{776}{315},$$

$$\mathbb E[\mathrm{inv}(F_2Y_v)] =\frac{782}{315}.$$

应用第 15 篇报告的能量等式

$$\mathrm{inv}(y) =\kappa_2(y)+\mathrm{inv}(F_2y)+2B_2(y),$$

可反推出

$$\mathbb E[B_2(Y_u)]=\frac35, \qquad \mathbb E[B_2(Y_v)]=\frac{62}{105}.$$

二者恰好相差

$$\frac35-\frac{62}{105}=\frac1{105}.$$

能量式中的系数 `2` 随即给出后继 inversion 期望的差 `2/105`。

这精确定位了一步 profile 的信息缺口：

> `K_n` 知道当前全局 inversions 和每条 gap 链的 inversions，却不知道一次 long-jump sort 会跨过多少数值位于端点之间的中间元素；后者是至少三位置/三数值的联合统计。

所以第 18 篇的 distance-aggregated pair moments 解释仍然正确，但“这些 pair moments 在 Shell 可达分布上封闭”的进一步猜想已经被本反例否定。

## 5. 深度一 context profile 在 `n=10` 已经足够

反例否定了裸 profile，但完整 Moore refinement 只进行一轮。定义深度一 context profile

$$K_n^{[1]}(T) =\left( K_n(T), \bigl(K_n(TF_g)\bigr)_{g=1}^{n-1} \right).$$

它等价于记录当前一步成本向量以及每种下一 action 后的一步成本向量。在 `n=10` 的完整可达状态集上：

$$\boxed{ K_{10}^{[1]}(T)=K_{10}^{[1]}(U) \Longrightarrow K_{10}^{[1]}(TF_g)=K_{10}^{[1]}(UF_g) }$$

对全部 gaps 成立，因为第一轮分裂后分区已经稳定。于是：

- `K_10` 给出 2,780 类，但不是右同余；
- `K_10^[1]` 给出 2,783 类，并且已经是完整 move-cost 行为商；
- 失败规模很小，只新增 3 个行为 blocks，但逻辑上足以否定原猜想。

这不能推出任意 `n` 都只需深度一。更稳健的新问题是定义递归 context profiles

$$K_n^{[0]}(T)=K_n(T),$$

$$K_n^{[r+1]}(T) =\left( K_n^{[r]}(T), \bigl(K_n^{[r]}(TF_g)\bigr)_{g=1}^{n-1} \right),$$

并研究达到稳定所需的最小深度 `r(n)`：

$$\boxed{ r(n)\text{ 是否有常数、对数或多项式上界？} }$$

这正是 Moore refinement depth 的成本语义版本。即使裸 `O(n)` profile 失败，若 `r(n)` 很小并且 context moments 可压缩，仍可能得到远小于概率分布的精确规划状态。

## 6. 下一步应研究的统计量

反例把下一阶段从“证明 pair moments 封闭”改成以下三个更准确的问题：

1. 加入 `E[B_g]` 后，能否预测所有 `K_h(TF_g)`，还是只能预测 `h=1` 坐标？
2. 是否存在有限族 crossing/order-statistic moments，使其在全部 gap sorts 下封闭？
3. Moore refinement depth `r(n)` 与最终行为类数如何增长？

单独加入 `E[B_g]` 已足以修复本反例的后继 `K_1`，因为能量等式直接给出它；但它未必决定后继的其他 `K_h`。更自然的候选可能是按物理距离、链 residue 和跨越区间共同分层的三点模式矩，而不是继续只增加成对 inversion moments。

## 7. 独立验证

反例经过两条独立计算路径：

1. `shell_sort_pareto_compact.cpp` 使用 permutation rank、预计算生成元和 closure-active DFS，完成全部状态的 profile 分组与 Moore refinement；
2. `shell_sort_profile_witness.cpp` 不使用 rank、生成元表或 DFS，而是直接流式枚举全部 `10!` 个排列，对两个 word 逐次执行链排序并重新累计 profile。

两条路径得到逐坐标相同的整数结果。第二条路径只验证显式见证，代码结构与完整搜索器不同，因而可以发现 rank 顺序、生成元复合或 DFS 后继记录方面的实现错误。

## 8. 复现

```powershell
$env:PATH='C:\msys64\ucrt64\bin;' + $env:PATH

& 'C:\msys64\ucrt64\bin\g++.exe' `
    -std=c++20 -O3 -Wall -Wextra -pedantic `
    tools\shell_sort_pareto_compact.cpp `
    -o build\shell_sort_pareto_compact.exe

build\shell_sort_pareto_compact.exe `
    --n 10 `
    --check-move-profiles `
    --output build\shell-sort-pareto-n10-audit.json

& 'C:\msys64\ucrt64\bin\g++.exe' `
    -std=c++20 -O3 -Wall -Wextra -pedantic `
    tools\shell_sort_profile_witness.cpp `
    -o build\shell_sort_profile_witness.exe

build\shell_sort_profile_witness.exe `
    --n 10 `
    --left 5,3,4 `
    --right 8,5,6,7,3,4 `
    --gap 2
```

## 9. 结论

本轮最重要的结论不是继续支持原猜想，而是找到其精确失效边界：

$$\boxed{ \begin{aligned} &K_n\text{ 的相等关系对全部 }n\le9\text{ 是 move-cost 右同余；}\\ &K_{10}\text{ 不是右同余，显式反例由 gap }2\text{ 分离；}\\ &\text{缺失量可由不同的期望 crossing bonus 精确解释；}\\ &n=10\text{ 的深度一 context profile 已达到最小 move 行为商。} \end{aligned} }$$

这保留了 Myhill–Nerode 主线，却排除了“仅用当前 `n-1` 个一步 costs 就能解决任意 `n`”的过强压缩目标。
