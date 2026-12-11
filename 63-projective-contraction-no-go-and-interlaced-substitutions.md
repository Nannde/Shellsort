# Projective contraction no-go 与 interlaced substitutions

第 61 篇把 scalar affine recursion 排除并转向 unimodular substitutions；第 62 篇
又把 rank-two complete-block child feasibility 化为 row-ray quotient，并在一个
明确 coefficient box 中观察到：全部 candidates 最终都在 cone 或 nonnegative
quotient 处失败。

本篇证明这不是 rank-two 小盒偶然，而是一个任意固定有限秩的 projective
contraction obstruction。

设 fixed substitution `M` 有简单严格主导 eigenvalue `lambda>1`。把任意正增长
row 按 Perron coefficient 归一化后，其 transversal/projective coordinate 在右乘
`M` 时由一个严格收缩算子作用。正加法 representation 则把 child projective
coordinate 写成 parent coordinates 的凸组合。对 complete-block order，取有限
forms 中 projective norm 最大、且在 block order 最靠后的 form；它的全部合法
parents 都具有严格更小 norm，产生矛盾。

因此：

$$\boxed{ \text{所有 fixed finite-form、spectral-gap、complete-block-separated} \text{ consecutive-witness substitution motifs 都不存在。} }$$

这个 no-go 与 rank、matrix/form coefficient bounds、look-ahead 和 `a_max` 无关。
所以不应进入 rank-three complete-block search。

真正的最小逃逸是 block interlacing：允许名义 level offset `q<0` 的 row，由于 form
coefficient 较大而在真实 gap order 中仍位于 child 之上。因为 `M` unimodular，
`M^q` 对负 `q` 仍为整数矩阵。本篇定义这种 motif，证明带显式 base completion
的 generalized truncation theorem，并实现第一个

$$q\in\{-1,0,1,2\}$$

的无 SMT、零 `UNKNOWN` 局部搜索。

没有发现 interlaced candidate，也没有证明一般 interlaced motifs 不存在。

## 1. Spectral-gap substitution 的 dual 分解

设

$$M\in GL_r(\mathbb Z)$$

具有简单实 eigenvalue

$$\lambda>1$$

且严格主导其余 spectrum：

$$|\nu|<\lambda \qquad \text{对每个其他 eigenvalue }\nu.$$

取 right eigenvector

$$Mv=\lambda v, \qquad v>0,$$

以及 left eigenrow

$$\varphi M=\lambda\varphi, \qquad \varphi v=1.$$

对任意 row `p` 定义 Perron coefficient

$$\boxed{ \alpha(p)=pv. }$$

只考虑

$$\alpha(p)>0$$

的 forms；这是 `pM^kV_0` 具有正 dominant exponential term 的必要方向条件。

把 row 归一化到 affine hyperplane `{r:rv=1}`，并定义 stable/projective
coordinate：

$$\boxed{ z(p) = \frac{p}{\alpha(p)}-\varphi. }$$

它位于 invariant quotient model

$$W=\{z\in(\mathbb R^r)^*:zv=0\},$$

因为

$$z(p)v=1-1=0.$$

这个定义比抽象写 `R^r/E_lambda^*` 更具体：`W` 是 projective quotient 的一个
canonical affine chart，而 `varphi` 是 Perron ray 的原点。

## 2. Projective stable operator 严格收缩

先计算

$$\alpha(pM)=pMv=\lambda pv=\lambda\alpha(p).$$

所以

$$\begin{aligned} z(pM) &= \frac{pM}{\lambda\alpha(p)}-\varphi\\ &= \left(\frac p{\alpha(p)}-\varphi\right)\frac M\lambda, \end{aligned}$$

其中使用 `varphi M=lambda varphi`。定义

$$\boxed{ T:W\longrightarrow W, \qquad Tz=\frac{zM}{\lambda}. }$$

于是

$$\boxed{ z(pM^q)=T^qz(p) \qquad(q\ge0). }$$

`W` 上 `T` 的 spectrum 是 `M` 的非 Perron eigenvalues 除以 `lambda`，包括可能的
Jordan blocks。因此

$$\rho(T)<1.$$

取任意

$$\rho(T)<\eta<1.$$

有限维线性代数保证存在一个 adapted norm `||.||_*`，使

$$\boxed{ \|Tz\|_* \le \eta\|z\|_* \qquad(z\in W). }$$

这不要求 `M` 可对角化。一种显式构造是令 `A=T/eta`，则 `rho(A)<1`，离散
Lyapunov series

$$P=\sum_{k\ge0}(A^*)^kA^k$$

收敛到 positive-definite operator，并满足

$$P-A^*PA=I.$$

由 quadratic norm `||z||_P^2=<Pz,z>` 得 `||Az||_P<=||z||_P`，故
`||Tz||_P<=eta||z||_P`。

归纳得到：

### 定理 63.1：future-row projective contraction

$$\boxed{ \|z(pM^q)\|_* \le \eta^q\|z(p)\|_* \qquad(q\ge1). }$$

## 3. 正 row representation 变成凸组合

设 child `ell` 和全部 parents `p_j` 满足

$$\alpha(\ell)>0, \qquad \alpha(p_j)>0.$$

若存在任意正倍数 representation

$$d\ell=\sum_jc_jp_j, \qquad d>0,\quad c_j\in\mathbb Z_{\ge0},$$

对 `alpha` 应用线性性：

$$d\alpha(\ell) = \sum_jc_j\alpha(p_j).$$

定义

$$\theta_j = \frac{c_j\alpha(p_j)}{d\alpha(\ell)}.$$

则

$$\theta_j\ge0, \qquad \sum_j\theta_j=1.$$

把 row identity 除以 `d alpha(ell)`：

$$\frac\ell{\alpha(\ell)} = \sum_j\theta_j\frac{p_j}{\alpha(p_j)}.$$

两边减去 `varphi`，得到精确公式：

### 定理 63.2：projective convex-hull identity

$$\boxed{ z(\ell) = \sum_j\theta_jz(p_j), \qquad \theta_j\ge0, \quad \sum_j\theta_j=1. }$$

因此一个正倍数 representation 已经强迫

$$\boxed{ z(\ell) \in \mathrm{conv}\{z(p_j)\}. }$$

这个条件比 consecutive witnesses 更强：若 child 连一个正倍数都不能由合法
parents 表示，就不可能同时表示 `a ell` 与 `(a+1)ell`。

## 4. 有限 integer forms 不可能全部位于 Perron ray

固定有限 nonzero integer forms

$$\ell_1,\ldots,\ell_b\in\mathbb Z^r, \qquad \alpha(\ell_i)>0.$$

定义

$$Z=\max_i\|z(\ell_i)\|_*.$$

必须先证明 `Z>0`。若 `Z=0`，则每个 form 都满足

$$\ell_i=\alpha(\ell_i)\varphi,$$

所以任取一个 nonzero integer form `ell`，它本身就是 Perron eigenrow：

$$\ell M=\lambda\ell.$$

选取 `ell_j!=0` 的 coordinate，得到

$$\lambda = \frac{(\ell M)_j}{\ell_j} \in\mathbb Q.$$

`lambda` 是 integer matrix 的 eigenvalue，因此是 algebraic integer；有理 algebraic
integer 必为整数。又因为 `M` unimodular，characteristic polynomial 的常数项为
`+-1`，rational-root theorem 强迫 integer eigenvalue 只能为 `+-1`。这与
`lambda>1` 矛盾。

### 引理 63.3：nontrivial projective spread

$$\boxed{ M\in GL_r(\mathbb Z),\quad\lambda>1 \Longrightarrow \max_i\|z(\ell_i)\|_*>0 }$$

对任意非空 finite integer form set 成立，只要所有 forms 的 Perron coefficients
为正。

## 5. Complete-block projective no-go

假设最终每层具有固定 order

$$g_{k,1}<g_{k,2}<\cdots<g_{k,b}, \qquad g_{k,i}=\ell_iM^kV_0,$$

并且 complete blocks 分离：

$$g_{k,b}<g_{k+1,1}.$$

因此 child `i` 的全部合法 parent types 只能来自：

1. 同层严格更大的 forms `ell_t`，其中 `t>i`；
2. 未来 rows `ell_tM^q`，其中 `q>=1`。

在满足

$$\|z(\ell_i)\|_*=Z$$

的 forms 中，选 block order 最靠后的 index `i_*`。则：

- 对每个合法 same-level parent `t>i_*`，由 `i_*` 的选择有
$$\|z(\ell_t)\|_*<Z;$$
- 对任意 future parent，定理 63.1 给出
$$\|z(\ell_tM^q)\|_* \le \eta^q\|z(\ell_t)\|_* \le \eta^qZ <Z.$$

所以 `ell_(i_*)` 的每个合法 parent `p` 都满足

$$\|z(p)\|_*<Z.$$

若存在一个正倍数 representation

$$d\ell_{i_*}=\sum_jc_jp_j,$$

定理 63.2 给出凸组合，故

$$\begin{aligned} Z &=\|z(\ell_{i_*})\|_*\\ &=\left\|\sum_j\theta_jz(p_j)\right\|_*\\ &\le\sum_j\theta_j\|z(p_j)\|_*\\ &<Z, \end{aligned}$$

矛盾。最后一个严格不等式成立，因为 representation 只使用有限多个 parents、每个
positive-weight parent norm 都严格小于 `Z`。

### 定理 63.4：fixed-substitution complete-block no-go

设：

1. `M in GL_r(Z)` 有简单严格主导 real eigenvalue `lambda>1`；
2. 存在 positive right eigenvector `v`；
3. finite integer forms 的 Perron coefficients 全部为正；
4. gaps 最终具有固定 within-block order 和 complete block separation；
5. same-level parents 只能引用本层更大的 gaps，其他 parents 只能来自 `q>=1`
   的未来 levels。

则至少有一个 form 连任意正倍数 representation 都不存在。因此：

$$\boxed{ \text{不存在满足上述条件的 complete-block consecutive-witness motif。} }$$

这个结论与以下参数全部无关：

- rank `r`；
- matrix entries；
- primitive/nonprimitive forms；
- form coefficient bounds；
- `a_max`；
- finite 或 infinite future look-ahead；
- parent multiset size；
- finite transient base blocks；
- `V_0` 的具体值，只要最终 order 与 positive Perron coefficients 成立。

所以 rank-three complete-block search 也被同一个定理排除，不应继续执行。

## 6. 第 62 篇有限数据的 projective 交叉验证

新增工具在 `complete-diagnostic` 模式下：

1. 复现第 62 篇的 8 个 matrices 与 28,800 个 normalized matrix/form
   combinations；
2. 保留 468 个通过全层 complete-block recurrence certificate 的 tuples；
3. 暂时忽略 lattice 与 quotient failures；
4. 对每个 tuple 的每个 child，把全部 cone conditions 检查到底。

结果：

```text
ordered tuples                         468
tuples with at least one cone failure 468
tuples with all child cones feasible    0
total child cone failures             1060
unknown                                  0
```

即：

$$\boxed{ 468/468 \text{ 个 complete-block tuples 都被某个 child cone obstruction 捕获。} }$$

这不是定理 63.4 的证明；解析证明不依赖 coefficient box。它是对实现、index order
和 parent-set construction 的有限交叉验证。

## 7. 为什么最小逃逸是 block interlacing

定理 63.4 的关键是：

- same-level parents 只能来自 `q=0` 且在 extremal form 之后；
- 未来 parents 全部具有 `q>=1`，所以 projective coordinate 被 `T^q` 收缩。

同层 sharing 已经不足以逃逸，因为可在最大 projective norm forms 中选择 block
order 最靠后的一个。

要打破 strict contraction，合法较大 parent 必须允许名义 offset

$$q<0.$$

这表示某个 row 虽来自较低 substitution level `k+q`，但 form coefficient 足够大，
使真实数值仍满足

$$g_{k+q,t}>g_{k,i}.$$

由于 `M` unimodular，

$$M^{-1}\in GL_r(\mathbb Z),$$

所以

$$\ell_tM^{-1},\ell_tM^{-2},\ldots$$

仍为 integer rows。projective dynamics 变成 `T^(-1),T^(-2),...`，可扩张 stable
coordinate，正好破坏最大范数收缩论证。

## 8. Interlaced substitution motif

仍定义

$$g_{k,i}=\ell_iM^kV_0, \qquad k\ge0.$$

删除 complete block separation，直接按全部 pairs `(k,i)` 的真实 gap 值全局排序。
固定 offsets window

$$-L_-\le q\le L_+.$$

child `(k,i)` 可以使用 type `(q,t)`，若：

$$\boxed{ g_{k+q,t}>g_{k,i} \quad \text{对全部充分大的合法 }k. }$$

对应 parent row 是

$$p_{i;q,t}=\ell_tM^q.$$

一个 interlaced consecutive-witness identity 是

$$\boxed{ a_i\ell_i = \sum_{q,t}u_{i,q,t}\ell_tM^q, }$$

$$\boxed{ (a_i+1)\ell_i = \sum_{q,t}v_{i,q,t}\ell_tM^q, }$$

其中 coefficients 非负，且只有真实更大的 parent types 可有正 coefficient。

### 定义 63.5：bounded interlaced motif

一个 bounded interlaced motif 必须给出：

1. fixed `M in GL_r(Z)` 与 finite forms；
2. positive、distinct、指数增长的实际 gap family；
3. bounded offset window `[-L_-,L_+]`；
4. 对每个 internal type 的 bounded-`a` row identities；
5. 每条 parent edge 在最终真实 gap order 中严格向上；
6. 对最低有限层的显式 witness-certified base completion；
7. parent/child gap ratio 的统一上界。

第 6 项不可省略。若 generic identity 使用 `q<0`，最低若干层没有对应 parent。
这些 bottom gaps 往往是 `O(1)`，其真实 defect 可随 `n` 线性增长，不能像 top
nodes 一样直接放入 `T` 集合收费。必须为它们另外给出真实 larger-gap witnesses，
或提供等价的 uniformly bounded base certificate。

所有 witness edges 都严格增加真实 gap value，所以无论名义 level offset 正负，
global dependency graph 自动无环。

## 9. Generalized interlaced truncation theorem

Complete blocks 不是 `O(log n)` 提升的本质。下面给出真正需要的条件。

设无限 gap family

$$\mathcal H=\{g_{k,i}:k\ge0,1\le i\le b\}$$

满足：

1. gaps 是正、互异 integers，并包含最小 gap `1`；
2. 存在 `rho>1`、`c_1,c_2>0`，使
$$c_1\rho^k\le g_{k,i}\le c_2\rho^k;$$
3. generic witness offsets 和 `a` 一致有界；
4. 每个 generic parent 严格大于 child，且
$$\frac{p}{g}\le R$$
   有统一上界；
5. 最低有限层有显式 witness-certified base completion；
6. 除该有限 base 外，每个 node 都有定义 63.5 的 exact witnesses。

对数组长度 `n`，取

$$\mathcal H_n=\{g\in\mathcal H:g<n\}$$

并按真实 gap value 严格递减执行。

### 定理 63.6：interlaced truncation theorem

在上述假设下：

$$\boxed{ p_n=O(\log n), \qquad \mathfrak A_n=O(\log n), }$$

从而

$$\boxed{ \max_xC_{\mathrm{cmp},\mathcal H_n}(x) =O(n\log n). }$$

### 证明

由 exponential lower bound，`g_(k,i)<n` 强迫

$$k\le\log_\rho n+O(1).$$

每层只有 `b` 个 nodes，故 `p_n=O(log n)`。

若某个 included child 的一条必要 parent 被 cutoff 排除，则

$$p\ge n.$$

由 uniform ratio bound `p<=Rg` 得

$$g\ge\frac nR.$$

所以所有失去 parent 的 nodes 都落在 physical top band

$$[n/R,n).$$

由 exponential two-sided bounds，这个 band 只涉及

$$O\!\left(1+\log_\rho\frac{Rc_2}{c_1}\right)$$

个 levels，故只有 `O(1)` 个 nodes。每个这样的 gap 满足 `g>=n/R`，所以其真实
defect 至多

$$\left\lfloor\frac{n-1}{g}\right\rfloor \le R.$$

把它们放入 additive-chain certificate 的 `T` 集合，总 charge 为 `O(1)`。

其余 generic nodes 的全部 parents 都被包含，故每个 witness charge 至多
`A(A-1)/2=O(1)`。最低 finite base 已由显式 witnesses 完成，不产生随 `n` 增长的
free defect。总 nodes 为 `O(log n)`，于是

$$\mathfrak A_n=O(\log n).$$

最后应用第 60 篇 additive-chain bridge。`□`

这个证明只使用指数稀疏、真实 parent order、bounded ratio 和 base completion；
不使用 complete blocks。

## 10. Exact projective/interlaced searcher

新增工具：

`tools/shell_sort_projective_interlaced_motifs.py`

SHA-256：

```text
C3BB3A823E6B30854DD8C520664839F556A376D402D60B3F896CCF40EC1C2C0D
```

它完全使用普通整数运算，并有两个 modes。

### `complete-diagnostic`

- 复现第 62 篇 exact complete-block category；
- 忽略 quotient early exit；
- 检查所有 children 的 cone；
- 验证每个 ordered tuple 至少有一个 cone failure。

### `interlaced`

固定 offset window，例如

$$q\in\{-1,0,1,2\}.$$

对每个 child 和 type `(q,t)`：

1. 用 integer `M^q` 构造 row `ell_tM^q`；
2. 用 rank-two Cayley--Hamilton recurrence 精确认证
$$(\ell_tM^q-\ell_i)M^kV_0>0$$
   对全部 `k>=0`；
3. 只把通过者加入真实更大 parent set；
4. 运行第 62 篇 cone、lattice 和 bounded row-ray quotient tests；
5. 在首个 exact local candidate 处立即停止。

工具还检查搜索 window 内的 exact orbit-shift duplicates，并对 Fibonacci matrix 的
`M^(-1),M^(-2)` 做整数 inverse/power 自测。

当前 order certificate 要求从 `k=0` 起就成立，比“eventually larger”更强；因此
有限 exhaustion 不覆盖需要 transient base branches 的 interlacing。

## 11. Bounded interlacing 的有限结果

所有运行固定：

$$M_{ij}\in\{0,1,2\}, \quad M\text{ primitive nonnegative}, \quad |\det M|=1,$$

共有 8 个 matrices，并取

$$V_0=(1,1), \quad a\le6, \quad q\in\{-1,0,1,2\}.$$

forms 为 primitive integer rows，base values 正且互异，最小 base gap 为 `1`；每个
form 的正增长和每个 parent/child order 都由全层 recurrence certificate 证明。

### 两 forms，coefficient bound `5`

```text
normalized positive tuples  1,390
local duplicate reject          72
children checked             1,334
cone reject                  1,180
lattice reject                   0
quotient reject                138
candidate                        0
unknown                          0
```

### 三 forms，coefficient bound `5`

```text
normalized positive tuples 16,596
local duplicate reject       2,312
children checked            14,776
cone reject                 11,940
lattice reject                   0
quotient reject              2,344
candidate                        0
unknown                          0
```

### 四 forms，coefficient bound `3`

```text
normalized positive tuples  1,400
local duplicate reject         734
children checked               760
cone reject                    588
lattice reject                   0
quotient reject                 78
candidate                        0
unknown                          0
```

三组都完整结束为

```text
exhausted_without_local_interlaced_candidate
```

没有 candidate，因此本篇没有进入第 59 篇 finite quotient audit 或 base-completion
证明。

这些结果只覆盖打印出的 matrix/form/offset/order category，不是 bounded
interlacing no-go。尤其没有覆盖：

- matrix negative entries；
- 其他 primitive `V_0`；
- nonprimitive 或更大 forms；
- offset `q<=-2` 或 `q>=3`；
- `a>6`；
- eventually ordered、但 `k=0` 有 transient 的 parent types；
- search window 外的 orbit duplicates；
- rank greater than two；
- varying substitutions。

## 12. Prior-art 与声明边界

Perron projective contraction、adapted norms、discrete Lyapunov equations、positive
cone convexity、unimodular lattices 和 substitution dynamics 都是经典工具。本篇
不主张这些一般理论是新的。

项目内新增组合是：

- 把第 62 篇 row-cone failures 提升成 fixed finite-form complete-block substitution
  的 rank-independent no-go；
- 用 normalized Perron coefficient 把 positive row representations 精确转成
  projective convex combinations；
- 识别 negative level offset/block interlacing 是 fixed substitution 避开
  contraction extremal argument 的最小自然机制；
- 给出带 finite base completion 的 interlaced truncation bridge；
- 建立第一个 `q in {-1,0,1,2}` 的 exact global-order parent search。

当前没有完成针对这一 Shellsort projective/interlaced motif formulation 的广泛
专门文献检索，不能声称对象级组合在世界文献中首次出现。

本篇不能推出：

- interlaced motif 不存在；
- rank two interlacing 一般无解；
- negative offsets 总能产生 candidate；
- finite local row identities 自动拥有 base completion；
- 已经构造 `O(n log n)` Shellsort；
- varying `M_k` 或 S-adic systems 必要。

## 13. 复现

语法检查：

```powershell
python -m py_compile tools\shell_sort_projective_interlaced_motifs.py
```

projective complete-block diagnostic：

```powershell
python -B tools\shell_sort_projective_interlaced_motifs.py `
    --mode complete-diagnostic
```

三-form interlaced search：

```powershell
python -B tools\shell_sort_projective_interlaced_motifs.py `
    --mode interlaced `
    --offsets=-1,0,1,2 `
    --forms 3 `
    --form-bound 5 `
    --max-a 6
```

把 `--forms` 改成 `2`，或改成 `4 --form-bound 3`，可复现其余两个 finite boxes。
全部输出都满足：

```text
unknown_instances = 0
integer_self_tests = passed
interlaced_integer_self_tests = passed
```

若以后出现 `exact_local_interlaced_candidate`，必须立即停止 enumeration，并依次：

1. 检查 search window 外的 orbit duplicates；
2. 构造 negative-offset 的 finite base completion；
3. 生成几十层真实 gaps 并全局排序；
4. 用第 59 篇 checker 审计多个 `n` truncations；
5. 证明 eventual Perron order 与 uniform parent ratio；
6. 最后应用定理 63.6。

## 14. 结论与下一步

本篇已经解析封口 fixed finite-form、任意有限秩的 complete-block motifs：

$$\boxed{ \text{projective contraction} + \text{positive-representation convexity} + \text{extremal form} \Longrightarrow \text{no-go}. }$$

这使 rank-three complete-block search 失去意义。

固定 substitution 的自然逃逸现在被压缩为：

$$\boxed{ \text{bounded block interlacing with some }q<0. }$$

第一个精确窗口

$$q\in\{-1,0,1,2\}, \quad b=2,3,4$$

没有找到 local candidate，但这只是有限 category。

下一步不应扩大 matrix entry bound。应先分析 interlaced search 中仍然占主导的
cone failures，尝试把 projective convex-hull argument 扩展为一个允许有限
`T^(-1)` parents 的 extremal invariant。若该不变量失败，应有针对性地允许 finite
transient order/base completion，寻找第一个真正 local identity candidate；只有
fixed interlacing 也出现 rank-independent no-go 后，才有理由转向 varying
substitutions 或 S-adic systems。

### 第 64 篇后续状态

第 64 篇以 Perron leading-scale displacement 加权 stable coordinate，证明所有
fixed finite-type rank-two interlaced motifs 都不可能；negative offsets 不再构成
逃逸，因为真实严格 parent order 强迫加权收缩，而 leading tie 会成为 eventual
integer duplicate。因此本篇的 rank-two finite interlaced windows 已被解析 no-go
取代，不应继续扩大。

高秩最小结构化候选转为 one-expanding rank-three 的 neutral `epsilon=±1` tied
tracks；但一般 rank three 还可能有第二 expanding conjugate，所以 neutral 类不是
全部高秩 fixed substitutions 的穷尽分类。
