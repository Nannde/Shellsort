# 突破七：高度 2 Toeplitz 子族与归一化 rank 提升

本篇研究主猜想中一个结构完整、又能把小核心碰撞提升到任意大数组的子族。

## 1. 高度 2 子族

写

$$n=2a+z, \qquad z\ge0,$$

并令最小 gap

$$m=a+z=n-a\ge n/2.$$

取任意

$$0\in K\subseteq\{0,1,\ldots,a-1\},$$

定义

$$C_{n,a,K}=\{m+k\mid k\in K\}.$$

因为任意两个成员之和至少为 `2m >= n`，集合中没有小于 `n` 的新正和需要加入，所以每个这样的 `C` 都自动是截断正加法闭包。

## 2. 偏序分解

位置分成三部分：

- 下层：`0,...,a-1`；
- `z` 个孤立位置：`a,...,m-1`；
- 上层：`m,...,m+a-1`。

若把上层位置写成 `m+t`，则存在关系

$$i<_{P_C}m+t \iff t-i\in K.$$

所以非孤立核心是一个由对角集合 `K` 决定的上三角 Toeplitz 二部偏序，记为 `Q_(a,K)`。整个偏序是无交并：

$$P_{C_{n,a,K}} \cong Q_{a,K}\sqcup A_z,$$

其中 `A_z` 是 `z` 元反链。

无交并的线性扩张数给出：

$$\boxed{ e(P_{C_{n,a,K}}) =\frac{n!}{(2a)!}\,e(Q_{a,K}). }$$

因此归一化 rank

$$\boxed{ \frac{e(P_{C_{n,a,K}})}{n!} = \frac{e(Q_{a,K})}{(2a)!} }$$

与孤立点数 `z` 完全无关。

## 3. 碰撞提升引理

若两组参数 `(a,K)`、`(b,L)` 满足

$$\frac{e(Q_{a,K})}{(2a)!} = \frac{e(Q_{b,L})}{(2b)!},$$

取任意

$$n\ge2\max(a,b),$$

分别使用 gap 集合

$$C=\{n-a+k\mid k\in K\},$$

$$D=\{n-b+\ell\mid \ell\in L\},$$

就有

$$e(P_C)=e(P_D).$$

只要提升后的 gap 集合不同，这就是主 rank-injectivity 猜想的反例。因此搜索归一化核心 rank 比逐个固定 `n` 搜索更强：一个核心碰撞会自动产生无穷多个更大 `n` 的碰撞。

## 4. 专用 O(a^2 2^a) 递推

一般 subset-DP 会记录全部 `2a` 个核心顶点的已选集合，状态数为 `2^(2a)`。

高度 2 时只需记录：

- 已放置的下层集合 $$S\subseteq\{0,\ldots,a-1\}$$；
- 已放置的上层顶点数 `k`。

令

$$A(S)=\mathrm{card}\,\{t\mid \mathrm{Pred}(t)\subseteq S\}.$$

因为上层顶点没有后继，已经放置的是哪些上层顶点不会影响未来；在状态 `(S,k)` 上，可选但尚未放置的上层顶点数恒为

$$A(S)-k.$$

若 `D[S,k]` 是到达该状态的部分线性扩张数，则转移为：

$$D\lbrack S,k+1\rbrack\mathrel{+}=D\lbrack S,k\rbrack(A(S)-k),$$

以及对每个 `i notin S`：

$$D\lbrack S\cup\{i\},k\rbrack\mathrel{+}=D\lbrack S,k\rbrack.$$

状态数为 `(a+1)2^a`，总复杂度 `O(a^2 2^a)`，空间 `O(a2^a)`。

该递推已用原始 `2^(2a)` 一般位置偏序 DP 对 `a=1,...,8` 的每一个模式逐 rank 比较，全部精确一致。

## 5. 两个独立实现

Java 实现：[ShellHeightTwoRankSearch.java](../../tools/ShellHeightTwoRankSearch.java)。

C++ 实现：[shell_height_two_rank_search.cpp](../../tools/shell_height_two_rank_search.cpp)。C++ 版本使用 GCC `unsigned __int128`，比较约分后的精确有理数，不使用浮点数或模指纹。

编译和运行：

```powershell
$env:PATH = 'C:\msys64\ucrt64\bin;' + $env:PATH

g++.exe `
    -std=c++20 `
    -O3 `
    -march=native `
    -pthread `
    -static `
    tools/shell_height_two_rank_search.cpp `
    -o build/research-tools/shell_height_two_rank_search.exe

.\build\research-tools\shell_height_two_rank_search.exe 17 16
```

## 6. 精确结果

完整搜索

$$1\le a\le17$$

共包含

$$1+2+4+\cdots+2^{16}=131071$$

个对角模式。结果：

```json
{
  "maximum_half_size": 17,
  "threads": 16,
  "pattern_count": 131071,
  "distinct_normalized_rank_count": 131071,
  "first_normalized_rank_collision": null
}
```

Java 与 C++ 在 `a <= 16` 的累计计数和无碰撞结论一致；C++ 又完成了 `a=17`。`34! < 2^128`，所以整个范围都被 `unsigned __int128` 精确覆盖。

由碰撞提升引理得到：

$$\boxed{ \text{高度 2 子族在 }n\le34\text{ 无 rank 碰撞。} }$$

更强地，对任意大的 `n`，只要两个候选的非孤立半宽 `a,b <= 17`，它们也不会因添加孤立点而产生碰撞。

这仍不是对全部 `a` 的证明。专用算法虽把单个模式从 `4^a` 降到约 `a^2 2^a`，模式本身仍有 `2^(a-1)` 个，所以枚举全部模式的总成本依然以约 `4^a` 增长。
