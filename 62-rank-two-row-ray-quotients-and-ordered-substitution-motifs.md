# Rank-two row-ray quotients 与有序 substitution motifs

第 61 篇证明 pure scalar affine recursion 因 slope gcd 不可能，并把正确候选空间
转到 unimodular substitutions：

$$V_{k+1}=MV_k, \qquad M\in GL_r(\mathbb Z).$$

但第 61 篇的原型仍让 Z3 同时猜 row forms、proof coefficients 和有限层 ordering，
因而把大量局部不可能 configurations 留给通用求解器。本篇把固定 child row 的
witness feasibility 精确分离成一个 coefficient-space quotient：

$$\boxed{ Q(\mathcal P;\ell) = \{d\ge0:d\ell\in\mathsf N(\mathcal P)\}. }$$

在 rank two 中，row cone、row lattice 和 bounded-length monoid membership 都能
用普通整数运算完全判定。这样可以安全加入同层已经执行的较大 parents，并把一个
明确规范化类别穷尽到零 `UNKNOWN`。

本篇完成：

1. row-ray quotient 与 consecutive witnesses 的精确等价；
2. cone、lattice、bounded-length 三个解析过滤器；
3. 有序 same-level parent DAG 定理；
4. rank-two determinant/lattice criteria 与固定独立 parent-pair no-go；
5. Cayley--Hamilton 全层 positivity/order certificate；
6. 一个完全不调用 SMT 的 exact motif enumerator；
7. 对 28,800 个规范化 rank-two matrix/form combinations、三个 look-ahead 值的
   零 `UNKNOWN` 判定。

没有发现 substitution motif。有限盒排除不等于一般 rank-two no-go。

## 1. Parent row monoid 与 ray quotient

固定非零 child row

$$\ell\in\mathbb Z^r$$

和有限 parent row multiset／集合

$$\mathcal P=\{p_1,\ldots,p_m\}\subset\mathbb Z^r.$$

定义 parent row monoid

$$\boxed{ \mathsf N(\mathcal P) = \left\{ \sum_{j=1}^m c_jp_j: c_j\in\mathbb Z_{\ge0} \right\}. }$$

沿 child ray 定义 quotient

$$\boxed{ Q(\mathcal P;\ell) = \{d\in\mathbb Z_{\ge0}:d\ell\in\mathsf N(\mathcal P)\}. }$$

`Q(P;ell)` 是 `Z_(>=0)` 的加法子幺半群：`0 in Q`；若 `d,e in Q`，则两份
nonnegative row representations 相加给出 `(d+e)ell in N(P)`。

### 定理 62.1：row-ray quotient witness equivalence

child row `ell` 对 parent set `P` 存在 consecutive-multiple row witnesses，当且仅当

$$\boxed{ \exists a\ge2: \quad a,a+1\in Q(\mathcal P;\ell). }$$

这只是定义的展开，却完成了一个重要解耦：

- substitution dynamics 决定可用 parent rows；
- row-ray quotient 决定 child 是否局部可认证。

它是第 59 篇 `S(P)/g` 在有限 coefficient lattice 中的对应对象。两者不是同一个
semigroup：第 59 篇 quotient 作用于实际 integer gaps；这里的 quotient 作用于
row vectors。但将 row identity 右乘 `V_k` 后，就得到每一层实际 gaps 的 closure
witness。

## 2. Row-cone 必要条件

若某个 `d>0` 满足

$$d\ell=\sum_jc_jp_j, \qquad c_j\ge0,$$

除以 `d` 得

$$\ell=\sum_j\frac{c_j}{d}p_j.$$

所以：

### 定理 62.2：row-cone filter

$$\boxed{ Q(\mathcal P;\ell)\cap\mathbb Z_{>0}\ne\varnothing \Longrightarrow \ell\in\mathrm{cone}_{\mathbb R_{\ge0}}(\mathcal P). }$$

rank two 时不需要线性规划。若独立 parent rows `p,q` 包围 child ray，则唯一有理
坐标为

$$\ell=\alpha p+\beta q,$$

$$\boxed{ \alpha=\frac{\det(\ell,q)}{\det(p,q)}, \qquad \beta=\frac{\det(p,\ell)}{\det(p,q)}. }$$

因此 `ell` 落在该二维 cone 中当且仅当

$$\det(\ell,q)\det(p,q)\ge0,$$

$$\det(p,\ell)\det(p,q)\ge0.$$

再加上 child 与单个 parent 位于同一正 ray 的退化分支，枚举所有 parent pairs
即可精确判定 cone membership。若所有 parent directions 都在 child ray 的同一
严格侧，立即排除，无需枚举 proof coefficients。

## 3. Row-lattice 必要条件

定义 parent row lattice

$$L(\mathcal P)=\mathrm{span}_{\mathbb Z}\mathcal P.$$

若

$$a\ell,(a+1)\ell\in L(\mathcal P),$$

作差得到

$$\ell=(a+1)\ell-a\ell\in L(\mathcal P).$$

### 定理 62.3：row-lattice filter

$$\boxed{ a,a+1\in Q(\mathcal P;\ell) \Longrightarrow \ell\in L(\mathcal P). }$$

这正是第 61 篇 slope-gcd obstruction 的高维版本：rank one 时 lattice membership
就是一个 gcd divisibility condition。

### Rank-two full-lattice criterion

若 parent rows 在 `Q^2` 中张成二维空间，令

$$I(\mathcal P) = \gcd_{j<k}|\det(p_j,p_k)|.$$

这是 parent lattice 在 `Z^2` 中的 index。把 `ell` 加入 generators 后，新 index
为

$$I(\mathcal P\cup\{\ell\}) = \gcd\left( I(\mathcal P), \{|\det(p_j,\ell)|\}_j \right).$$

所以

$$\boxed{ \ell\in L(\mathcal P) \iff I(\mathcal P\cup\{\ell\})=I(\mathcal P). }$$

这等价于 rank-two Smith normal form，但只需计算整数 determinants 与 gcd。

### Rank-one branch

若全部 nonzero parents 共线，写成

$$p_j=c_ju,$$

其中 `u` 是统一定向的 primitive row。则

$$L(\mathcal P) = \gcd_j(c_j)\,\mathbb Zu.$$

所以 `ell in L(P)` 当且仅当：

1. `ell` 与 `u` 共线；
2. `ell=cu` 中的 coefficient `c` 被 `gcd_j(c_j)` 整除。

工具显式处理该分支，而不是把零 minors 错当成 full-rank index。

## 4. Bounded-length quotient 是有限整数问题

设 row identities 沿真实正轨道评价为 gaps，并且每个合法 parent gap 严格大于
child gap：

$$p_j(V_k)>\ell(V_k)>0.$$

若

$$d\ell=\sum_jc_jp_j,$$

在 `V_k` 上评价得到

$$d\ell(V_k)=\sum_jc_jp_j(V_k) > \left(\sum_jc_j\right)\ell(V_k).$$

因此

$$\boxed{ \sum_jc_j<d. }$$

特别地，搜索 `2<=a<=A` 的 witnesses 时：

- `a ell` 的 parent multiset 长度至多 `a-1`；
- `(a+1)ell` 的长度至多 `a`。

所以无需无限 coefficient search。只要枚举 parent multisets 的总长度
`0,...,A`，记录每个 reachable row 的最短 representation，就精确计算了 witness
问题所需的

$$Q(\mathcal P;\ell)\cap[0,A+1].$$

### 定理 62.4：bounded multiset completeness

在全部 parents 沿轨道严格大于 child 的假设下，上述有限 multiset enumeration
对 `a<=A` 的 consecutive-witness existence 是充要判定，不只是启发式 cutoff。

## 5. 固定独立 parent-pair no-go

设全部可用 parent rows 只有两个线性独立 rows `p,q`，且沿某个真实状态 `V` 有

$$p(V)>\ell(V)>0, \qquad q(V)>\ell(V)>0.$$

在 `Q^2` 中唯一写成

$$\ell=\alpha p+\beta q.$$

若 `a ell` 与 `(a+1)ell` 都在 `N{p,q}`，则

$$a\alpha,a\beta,(a+1)\alpha,(a+1)\beta$$

都是非负整数。两组相减给出

$$\alpha,\beta\in\mathbb Z_{\ge0}.$$

所以

$$\ell=\alpha p+\beta q \in\mathsf N\{p,q\}.$$

因为 `ell` 非零，`alpha+beta>=1`。在 `V` 上评价：

$$\ell(V) = \alpha p(V)+\beta q(V) > (\alpha+\beta)\ell(V) \ge \ell(V),$$

矛盾。

### 定理 62.5：fixed independent parent-pair no-go

$$\boxed{ \text{若全部可用 parents 恰为同一对独立 rows，且二者均严格大于 child，} \text{则不存在 consecutive witnesses。} }$$

这一定理允许两份 witnesses 在 `{p,q}` 内使用不同 supports 或 multiplicities；
关键是两份表示都属于同一个二生成元自由 cone。

不能把它外推成无条件“至少需要三个 parents”：

- parents 可能共线；
- 完整 parent monoid 可能有三个以上 rows；
- 两份 witnesses 可能依赖不同的二元 subcones；
- same-level cascade 会逐 child 改变 parent monoid。

但它给出了一个透明的局部 no-go，并解释为什么仅检查一个固定 independent pair
不会产生可行 child。

## 6. 安全的 same-level parent sharing

每层 forms 按 gap 从小到大编号：

$$g_{k,1}<g_{k,2}<\cdots<g_{k,b}.$$

Shellsort 实际按递减 gaps 执行，所以同 block 的执行顺序是

$$g_{k,b},g_{k,b-1},\ldots,g_{k,1}.$$

对 child `i` 定义合法 parent rows：

$$\boxed{ \mathcal P_i = \{\ell_t:t>i\} \cup \{\ell_tM^q:1\le q\le L,\;1\le t\le b\}. }$$

第一部分是同层已经更早执行的较大 gaps；第二部分来自全部未来 blocks。若 blocks
完全分离，则第二部分同样全部严格大于 child。

### 定理 62.6：ordered same-level witness DAG

若：

1. 每层 gaps 严格按上述顺序；
2. 相邻 blocks 完全分离；
3. 每个 child `ell_i` 对 `P_i` 有 consecutive row witnesses；

则所有 row identities 都是合法 prefix closure proofs，且同层 witness dependency
graph 无环。

**证明。** 最大 gap `g_(k,b)` 没有 same-level parents，只能使用未来 blocks。
证明它后，处理 `g_(k,b-1)`，此时 `g_(k,b)` 已在 prefix 中；依次下降到
`g_(k,1)`。每条 same-level edge 都从较小 index 指向较大 index，故 index 严格
增加，不可能形成 cycle。未来 block edges 又严格增加 level。`□`

因此同层 sharing 捕捉了第 61 篇原型遗漏的级联机制：少量未来 rows 可以先认证
本层最大节点，本层已认证的大节点再参与较小节点的 witnesses。

第 61 篇 truncation theorem 仍然适用。对 fully included internal blocks，所有
same-level larger nodes 和 bounded-look-ahead future blocks 都被包含；partial top
block 继续整体按真实 defect 收费。

## 7. Rank-two Cayley--Hamilton 全层 order certificate

固定 rank-two matrix `M`，令

$$T=\mathrm{tr}(M), \qquad \delta=\det M\in\{-1,1\}.$$

对任意 row `r`，标量序列

$$x_k=rM^kV_0$$

由 Cayley--Hamilton 满足精确递推

$$\boxed{ x_{k+2}=Tx_{k+1}-\delta x_k. }$$

对 primitive nonnegative unimodular rank-two matrices，有两个简单的充分证书：

### Determinant `-1`

此时 `T>=1`，递推为

$$x_{k+2}=Tx_{k+1}+x_k.$$

若

$$x_0>0, \qquad x_1>0,$$

则所有 `x_k>0`。

### Determinant `+1`

primitive hyperbolic 情形有 `T>=3`。若

$$0<x_0<x_1,$$

则

$$x_2=Tx_1-x_0>(T-1)x_1>x_1,$$

归纳得到序列始终严格递增且为正。

工具把这个 positivity certificate 应用于三类 difference rows：

1. 最小 form `ell_1`，证明全部 gaps 为正；
2. `ell_(i+1)-ell_i`，证明每层内部严格顺序；
3. `ell_1M-ell_b`，证明
$$g_{k+1,1}>g_{k,b}$$
   的 complete block separation。

因此本篇有限搜索类别中的 order 是对全部 `k` 的精确递推证明，不是“多检查几层
看起来稳定”。它是充分但不完备的 category：某些 eventual-positive/order motifs
可能不满足这些初始单调条件，或需要丢弃有限 transient blocks。

## 8. Look-ahead two 时 lattice filter 自动通过

rank two 的 Cayley--Hamilton identity 是

$$M^2-TM+\delta I=0.$$

左乘任意 child row `ell`：

$$\delta\ell=T\ell M-\ell M^2.$$

因为 `delta=+-1`，得到

$$\boxed{ \ell = \delta\left(T\ell M-\ell M^2\right) \in \mathrm{span}_{\mathbb Z}\{\ell M,\ell M^2\}. }$$

所以只要 parent set 包含同一个 form 的未来第一、第二层，row-lattice condition
自动满足。它不保证 cone 或 nonnegative monoid membership，因为上式含有负系数。

这解释了工具统计：look-ahead `2,3` 时 lattice rejections 为零，真正的障碍集中在
row cone 和 bounded nonnegative quotient；look-ahead `1` 时 lattice filter 则
确实排除了 60 个 child configurations。

## 9. Exact row-ray motif enumerator

新增工具：

`tools/shell_sort_rank_two_row_ray_motifs.py`

SHA-256：

```text
7C7A5547E90AB4417FA0AA95963404A7AA7F44445156DC88BD630CD787912AA9
```

该工具完全不导入或调用 Z3。搜索顺序是：

1. 枚举 entry-bounded、nonnegative、primitive、unimodular rank-two matrices；
2. 枚举一个明确 coefficient box 中的 primitive integer row forms；
3. 以 `V_0=(1,1)` 的最小 gap 为 `1` 作 normalization；
4. 用第 7 节递推证书证明全部 levels 的 positivity、within-block order 和 block
   separation；
5. 对每个 child 构造第 6 节的合法 ordered parent set；
6. 依次应用 cone、lattice、fixed-pair filters；
7. 穷举总长度至多 `A` 的 parent multisets，精确查找 `a,a+1 in Q`；
8. 若全部 children 通过，输出 exact matrix、forms 和 parent multiset proofs。

工具内建普通整数回归：

- 正／负 cone examples；
- full-rank index `4` lattice example；
- rank-one lattice step example；
- quotient `<2,3>` 的 consecutive witness；
- fixed independent pair no-go detector。

输出只有：

- `exact_candidate`；或
- `exhausted_without_candidate`。

不存在 solver timeout 或 `UNKNOWN` 状态。

## 10. 明确规范化区域的完整判定

以下所有运行固定：

$$M\in\mathrm{Mat}_{2\times2}(\{0,1,2\}), \qquad |\det M|=1,$$

并要求 `M` primitive；满足条件的 matrices 共 `8` 个。另固定：

$$V_0=(1,1), \qquad a\le6,$$

row forms primitive，且采用第 7 节的 exact complete-block order certificate。

### 两 forms 基线

参数：

```text
forms=2, form_bound=3, lookahead=2.
```

结果：

- normalized matrix/form combinations：`432`；
- 通过全层 ordered-block certificate：`52`；
- cone rejections：`38`；
- bounded quotient rejections：`14`；
- candidates：`0`；
- unknown：`0`。

### 三 forms 主停止区域

参数：

```text
forms=3, form_bound=5, lookahead=1,2,3, max_a=6.
```

每个 look-ahead 都枚举：

- normalized matrix/form combinations：`28,800`；
- 通过全层 ordered-block certificate：`468`。

精确结果：

| look-ahead | children checked | cone reject | lattice reject | quotient reject | candidates | unknown |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 472 | 262 | 60 | 146 | 0 | 0 |
| 2 | 476 | 242 | 0 | 226 | 0 | 0 |
| 3 | 476 | 242 | 0 | 226 | 0 | 0 |

计数按每个 ordered tuple 从最大 child 向下检查，并在首个失败 child 处停止；因此
`children checked` 不等于 `3*468`，不同 rejection columns 也不是对全部 child
configurations 的无条件分类。

look-ahead `2` 与 `3` 在这个盒中计数相同，表示第三未来层没有挽救任何已经通过
前置 filters 的 child；这不是一般的 `L=2` sufficiency theorem。

### 这个 exhaustion 精确覆盖什么

它严格排除且只排除：

- nonnegative primitive unimodular rank-two matrices，entries 至多 `2`；
- `V_0=(1,1)`；
- 三个 primitive row forms，coordinates 绝对值至多 `5`；
- base smallest gap 恰为 `1`；
- 第 7 节初值递推证书可认证的 complete block separation；
- ordered same-level parents；
- look-ahead `1,2,3`；
- `a<=6`。

它没有排除：

- matrix negative entries；
- 其他 primitive `V_0`；
- nonprimitive／更大 row forms；
- 需要有限 transient base blocks 的 eventual order；
- blocks 互相 interlace、但全局仍可拓扑排序的 motifs；
- same-level 与 future levels 的更一般 DAG order；
- `a>6`；
- rank three；
- varying matrices 或 S-adic systems。

因此这是第一个零 `UNKNOWN`、允许 ordered same-level sharing、并具有全层 order
证明的有意义 rank-two 停止区域，但不是一般 rank-two no-go。

## 11. Perron 接口与候选后的立即停止规则

第 7 节的 recurrence certificate 已足以认证当前 normalized category。对更一般
SAT/exact candidate，可使用特征多项式

$$x^2-Tx+\delta$$

的两个 roots

$$\lambda>1, \qquad \mu=\frac{\delta}{\lambda}, \qquad |\mu|<1.$$

任意 gap sequence 有

$$g_{k,i}=c_i\lambda^k+d_i\mu^k.$$

因此：

- eventual positivity 由 `c_i>0` 控制；
- eventual within-block order 由 dominant coefficients 的严格顺序控制；
- complete block separation 最终由
$$\lambda\min_i c_i>\max_i c_i$$
  控制；
- transient 只需有限精确检查。

当前没有 candidate，所以本篇不实现复杂的通用 quadratic-algebraic-number
certificate。接口已经明确：一旦 row-ray enumerator 返回 `exact_candidate`，立即
停止扩大搜索，并按以下顺序验证：

1. 精确生成几十层 gaps；
2. 检查 positivity、严格全局顺序与无重复；
3. 对多个 `n` truncations 调用第 59 篇 quotient checker；
4. 计算真实 `mathfrak C_n`；
5. 用 recurrence／Perron 证明全层 order；
6. 检查 partial top block；
7. 最后调用第 61 篇 truncation theorem。

## 12. Prior-art 与声明边界

Finitely generated affine semigroups、rational cones、Smith normal form、lattice
index/minors gcd、二维 determinant coordinates、Cayley--Hamilton recurrence 和
Perron--Frobenius theory 都是经典工具。本篇不主张这些一般结果是新的。

项目内新增组合是：

- 把第 61 篇 substitution child witness 精确识别为 coefficient row-ray quotient；
- 将 cone/lattice/bounded-length filters 组合为 Shellsort additive-chain 的局部
  exact feasibility test；
- 证明 ordered same-level sharing 与真实递减 gap prefix 完全兼容；
- 给出 fixed independent parent-pair no-go；
- 用 rank-two Cayley--Hamilton 同时认证无限层 order，并解释 look-ahead two 时
  lattice filter 自动消失；
- 对一个明确 primitive rank-two 类别完成零 `UNKNOWN` exhaustion。

当前没有完成针对 row-ray quotient substitution motifs 的广泛专门文献检索，不能
声称该对象级组合在世界文献中首次出现。

本篇不能推出：

- 一般 rank-two ordered motif 不存在；
- 三个 forms 或 look-ahead three 在所有尺度足够；
- row coefficient bound `5` 之外无候选；
- rank-three motifs 不存在；
- `mathfrak C_n^*=Omega(log^2 n)`；
- 已经构造 `O(n log n)` Shellsort。

## 13. 复现

语法检查：

```powershell
python -m py_compile tools\shell_sort_rank_two_row_ray_motifs.py
```

内建整数自测与两-form基线：

```powershell
python -B tools\shell_sort_rank_two_row_ray_motifs.py
```

三 forms、look-ahead `1`：

```powershell
python -B tools\shell_sort_rank_two_row_ray_motifs.py `
    --forms 3 `
    --form-bound 5 `
    --lookahead 1 `
    --max-a 6
```

把 `--lookahead` 改为 `2`、`3` 即复现其余两行。所有运行都输出

```text
unknown_instances = 0
integer_self_tests = passed
```

若以后输出 `exact_candidate`，立即使用第 59 篇工具审计生成的实际 gap word，而
不是继续扩大当前 enumeration。

## 14. 结论与下一步

本篇把 rank-two substitution 的局部 witness feasibility 从通用 SMT 问题压缩为
一个精确、有限、可解释的 row-ray quotient 判定：

$$\boxed{ \text{cone} \longrightarrow \text{lattice} \longrightarrow \text{bounded nonnegative row monoid} \longrightarrow a,a+1\in Q. }$$

并证明 same-level sharing 可以在 block 内按“大 gap 到小 gap”安全级联，不产生
dependency cycle。

当前明确停止区域中没有 candidate：

$$\boxed{ r=2, \quad M_{ij}\in\{0,1,2\}, \quad b=3, \quad \|\ell_i\|_\infty\le5, \quad L\le3, \quad a\le6, }$$

加上 primitive、`V_0=(1,1)` 和 exact complete-block recurrence certificate。这个
结论是有限规范化类别的解析／穷尽排除，不是一般 rank-two no-go。

下一步不应机械增加 matrix bound。应先分析 468 个通过全层 order certificate 的
tuples 为什么最终只剩 cone 或 nonnegative quotient obstruction，并尝试提取一个
对 coefficient bound 无关的 rank-two row-cone/monoid invariant。若能证明该
invariant 覆盖全部 fixed rank-two complete-block substitutions，再进入 rank three；
否则应有针对性地放宽最可能过强的假设，例如允许 finite transient base blocks 或
可拓扑排序的 block interlacing，而不是恢复无结构的大型 SMT。

### 第 63 篇后续状态

第 63 篇已经把上述 468 个 tuples 背后的 cone 现象提升为与 rank 和 coefficient
bound 无关的 projective contraction no-go：只要使用 fixed finite forms、严格
Perron spectral gap、complete block separation，并且 same-level parents 只能指向
本层更大 gaps，其余 parents 都来自 positive level offsets，就必有一个 extremal
form 连任意正倍数 representation 都不存在。因此 complete-block category 已经解析
封口，不再需要进入 rank-three complete-block search。

当前仍开放的 fixed-substitution 逃逸是 bounded block interlacing：允许名义 offset
为负、但真实数值仍更大的 parents。第 63 篇同时指出这种模型必须另行给出最低有限
层的 witness-certified base completion；只验证 infinite tail 的 row identities 不足以
推出 `O(n log n)` 截断定理。
