# Affine slope-gcd 障碍与 unimodular substitution gadgets

第 60 篇把 `O(n log n)` worst-case Shellsort 的一个充分目标压缩为：构造
`O(log n)` 个 gaps，并为每个内部 gap 给出两条 bounded consecutive-multiple
加法恒等式。最初的机器搜索尝试用 scalar affine transition

$$N=\rho K+s \longrightarrow K, \qquad \rho\ge2,$$

递归生成这种结构。

本篇证明这个 scalar ansatz 存在一个与搜索边界无关的普适障碍：

$$\boxed{ \text{consecutive-multiple witness operation 不能降低 affine slopes 的 gcd。} }$$

因此，若 transition 的所有 middle/output nodes 都由这种 witnesses 生成，则任何
整数 scalar rescaling cycle 都不可能存在。原先有限 Z3 boxes 的 `UNSAT` 只是
该解析 no-go theorem 的实例；原先 timeout 的 boxes 也无需继续搜索。

这并不否定第 60 篇的 additive-chain 路线。正确的下一递归坐标应允许指数增长，
同时保持整数格可逆。本篇采用

$$V_{k+1}=MV_k, \qquad M\in GL_r(\mathbb Z), \qquad |\det M|=1,$$

并证明：一旦存在具有 bounded look-ahead witnesses 的无限、指数增长
unimodular substitution gap family，把它在 `n` 处截断便严格给出
`mathfrak A_n=O(log n)`，继而由第 60 篇得到逐输入 worst-case `O(n log n)`。

本篇没有找到这样的 substitution family，也没有证明固定秩模型不可能存在。

## 1. Witness operation 的 slope-gcd invariance

设当前已经可用的 affine parent nodes 为

$$H_m(K)=C_mK+D_m, \qquad m\in I,$$

其 slopes 的一个公共因子为 `q`：

$$q\mid C_m \qquad(m\in I).$$

一个新 affine node

$$G(K)=CK+D$$

具有 consecutive-multiple witnesses，若存在 `a>=2` 和非负整数系数，使恒等式

$$aG(K)=\sum_{m\in I}u_mH_m(K),$$

$$(a+1)G(K)=\sum_{m\in I}v_mH_m(K)$$

对全部 `K` 成立。

比较 `K` 的系数：

$$aC=\sum_m u_mC_m, \qquad (a+1)C=\sum_m v_mC_m.$$

因此

$$q\mid aC, \qquad q\mid(a+1)C.$$

由于

$$\gcd(a,a+1)=1,$$

存在整数 `x,y` 使

$$xa+y(a+1)=1.$$

所以

$$C=x(aC)+y((a+1)C)$$

也被 `q` 整除。

### 定理 61.1：slope-gcd preservation

$$\boxed{ q\mid C_m\;(m\in I), \quad aG,(a+1)G\in\langle H_m:m\in I\rangle \Longrightarrow q\mid C. }$$

特别地，加入一个纯 witness-generated affine node 后，全部已生成 slopes 的 gcd
不会降低。对任意有限或无限生成序列归纳，初始 slope gcd 的每个因子都会永久
保留。

证明甚至不使用：

- offsets `D_m,D`；
- coefficients 的大小；
- parent support 的大小；
- nodes 的数量；
- `a` 的统一上界；
- 非负性以外的任何数值半群结构。

若允许整数系数，divisibility 结论仍成立；非负性是 closure proof 的语义要求，
不是 slope-gcd 论证所需的额外输入。

## 2. Scalar affine quotient cycle 的普适 no-go

考虑第 60 篇旧搜索器的 shared interface roots：

$$R_i(N)=A_iN+B_i, \qquad i=1,\ldots,r,$$

其中 `A_i` 是正整数。一个 remainder branch 写成

$$N=\rho K+s, \qquad \rho\ge2.$$

输入 roots 为

$$R_i(\rho K+s) = \rho A_iK+(A_is+B_i),$$

所以输入 slopes 全被

$$q=\rho d, \qquad d=\gcd(A_1,\ldots,A_r)>0$$

整除。

若每个 middle node 和每个 output root 都由早先 nodes 的 consecutive-multiple
witnesses 生成，定理 61.1 归纳给出：每个新 slope 都被 `q` 整除。

但 output roots 是

$$R_i(K)=A_iK+B_i,$$

所以必须有

$$q\mid A_i \qquad(i=1,\ldots,r).$$

这意味着

$$\rho d=q \mid \gcd(A_1,\ldots,A_r)=d,$$

与 `rho>=2`、`d>0` 矛盾。

### 定理 61.2：pure scalar affine cycle no-go

对任意整数 `rho>=2`、任意有限正 slope interface、任意 remainder `s`，不存在
满足下列条件的 scalar affine transition：

1. 输入 roots 为 `R_i(rho K+s)`；
2. 输出 roots 为 `R_i(K)`；
3. 每个 middle/output node 都由先前 nodes 的两条 consecutive-multiple affine
   identities 生成。

即：

$$\boxed{ \text{pure witness-generated scalar affine quotient cycle 不存在。} }$$

这个结论与以下搜索参数完全无关：

- interface roots 数；
- middle nodes 数；
- `a_max`；
- slope/offset box；
- proof-support encoding；
- symmetry breaking；
- solver timeout；
- remainder branch。

因此继续扩大旧 affine SMT boxes 没有数学意义。

## 3. 与第 59 篇实际 gcd barrier 的关系

第 59 篇在实际 gaps 上证明：若 prefix gcd 为 `q`、当前 gap 为 `g`，则只有满足
相应 divisibility 的距离层能够被 closure 覆盖。低 defect 无法在深 cutoff 中
随意改变实际 prefix gcd。

定理 61.1 是这个现象在 affine leading coefficients 上的投影：scalar transition
试图把全部 slopes 中的共同因子 `rho` 除掉，但正加法 witness operation 只能形成
已有 slopes 的整数和。连续的 `a,a+1` 两条证明进一步强迫新 slope 本身仍带有
同一个公共因子。

两者的作用域不同：

- 第 59 篇控制每个有限 `n` 的实际 gap/closure divisibility；
- 本篇控制参数化 affine identities 的 leading coefficients。

但它们指向同一结构事实：不可逆 scalar multiplication 不是低 defect 递归的正确
内部坐标。

## 4. 每层 free `T`-node 不能无条件逃逸

可以尝试在每个 scalar transition 中加入一个不带 witness 的 `T`-node，用它的
新 slope 打破 gcd。若该节点每层都按真实 defect 收费，要保持总 certificate 为
`O(log n)`，通常希望它的 defect 一致有界。

这类逃逸需要谨慎表述。对任意 schedule，仅从 `Delta<=D` 不能立即推出一个固定
affine identity；第 58 篇只逐规模给出某一对 witnesses。要把它提升到 slope
identity，必须使用有限 affine schema 的紧致性。

### 有限 affine-schema 假设

固定一个 scalar finite-state schema，并假设：

1. 每层只有有限个 affine node types；
2. 所有相关 node types 对局部无界参数 `K` 都有正 slope；
3. 层间具有统一 geometric separation，scale ratio 至少为 `rho>1`；
4. remainder/state branches 有限；
5. 某个重复出现的 `T`-type `G(K)=CK+D` 满足
$$\Delta(K)\le D_0, \qquad M(K)\longrightarrow\infty.$$

对充分大 `K`，有

$$M(K)\ge2D_0+3.$$

第 58 篇于是给出某个

$$2\le a(K)\le2D_0+2$$

和两份 prefix representations：

$$a(K)G(K)\in C_n(P_K), \qquad (a(K)+1)G(K)\in C_n(P_K).$$

每份 representation 的 summand 数分别小于 `a(K)` 与 `a(K)+1`，故统一有界。
又因为所有 summands 都大于 `G(K)`，同时每个单独 summand 不超过
`(a(K)+1)G(K)`；geometric separation 因而把可用 parent levels 限制在一个
只依赖 `D_0,rho` 和有限 type constants 的 bounded look-ahead window。

所以：

- `a(K)` 只有有限种选择；
- remainder/state 只有有限种选择；
- bounded look-ahead 中的 parent multiset patterns 也只有有限种选择。

可取一个无穷子列，使 branch、`a` 和两份 parent multisets 全部固定。在该子列上，
两个 affine expressions 相等于无穷多个 `K`，所以它们是完全相同的 affine
polynomials。定理 61.1 随即适用。

### 定理 61.3：bounded-defect affine escape collapse

在上述 finite-state、positive-slope、geometrically separated scalar affine
schema 中，若一个重复的 free node type 满足 uniform bounded defect，且其 cutoff
沿深层递归趋于无穷，则它在一个固定 branch/pattern 上自动获得两条 bounded
consecutive-multiple affine identities。因此它不能降低全部 parent slopes 的
公共因子。

所以一个 hypothetical `O(log n)` scalar gadget 不能在每层靠同类 bounded-cost
`T`-node 重新除掉 factor `rho`。

这一定理不声称排除任意自由 schedules 中的 `T`-nodes。它依赖：

- 有限 affine types；
- uniform geometric separation；
- uniform bounded defect；
- cutoff `M(K)->infinity`。

真正允许直接按实际 defect 收费的 free nodes 可以位于全局最高常数层：那里 cutoff
保持 `O(1)`，第 58 篇的深 cutoff witness extraction 不适用，而且节点总数和总
defect都只有 `O(1)`。

## 5. Unimodular substitution 为什么避开 obstruction

改用整数状态向量

$$V_k\in\mathbb Z^r, \qquad V_{k+1}=MV_k, \qquad M\in GL_r(\mathbb Z).$$

由于

$$\det M=\pm1,$$

逆矩阵 `M^(-1)` 仍为整数矩阵。因此 `M` 是整个整数格的自同构，而不是某个
proper sublattice 的嵌入。

特别地，若坐标生成的理想记为

$$I(V)=\langle V_1,\ldots,V_r\rangle_{\mathbb Z},$$

则

$$I(MV)\subseteq I(V).$$

应用整数逆矩阵又得到反向包含，故

$$\boxed{ I(MV)=I(V). }$$

也就是说 primitive vector 在所有层保持 primitive；整数格信息没有像
`V -> rho V` 那样不可逆丢失。

同时，unimodular matrix 完全可以有 spectral radius 大于 `1`。经典 rank-two
例子是

$$M= \begin{pmatrix} 1&1\\ 1&0 \end{pmatrix}, \qquad \det M=-1,$$

其 Perron eigenvalue 为 golden ratio。于是 state 可以指数增长，同时保持格
自同构。

这只说明 obstruction 被移除，不说明所需 additive witnesses 自动存在。

## 6. Substitution gap forms 与矩阵 proof identities

固定整数 row forms

$$\ell_i\in\mathbb Z^r, \qquad i=1,\ldots,b,$$

定义第 `k` 层 gaps：

$$\boxed{ g_{k,i}=\ell_i^{\mathsf T}V_k =\ell_i^{\mathsf T}M^kV_0. }$$

允许一个 gap 使用未来至多 `L` 层的 parents。若存在非负整数 coefficients，使

$$\boxed{ a_i\ell_i^{\mathsf T} = \sum_{\ell=1}^{L}\sum_{t=1}^{b} u_{i,\ell,t}\ell_t^{\mathsf T}M^\ell, }$$

$$\boxed{ (a_i+1)\ell_i^{\mathsf T} = \sum_{\ell=1}^{L}\sum_{t=1}^{b} v_{i,\ell,t}\ell_t^{\mathsf T}M^\ell, }$$

则右乘 `V_k`，对每个 `k` 都得到精确整数恒等式

$$a_ig_{k,i} = \sum_{\ell,t}u_{i,\ell,t}g_{k+\ell,t},$$

$$(a_i+1)g_{k,i} = \sum_{\ell,t}v_{i,\ell,t}g_{k+\ell,t}.$$

因此全层正确性被压缩成有限个精确 row-vector identities，不需要逐层归纳或数值
拟合。

为了让这些 identities 成为 prefix closure proofs，还必须保证所有使用的 parent
gaps 在全局递减 schedule 中严格大于当前 `g_(k,i)`。以下截断定理采用一个简单
充分条件：相邻 blocks 完全分离。

## 7. 无限 unimodular substitution chain 的截断定理

### 定义 61.4：exponentially ordered substitution schema

固定 `r,b,L,A`、`M in GL_r(Z)`、`V_0 in Z^r` 和 row forms `ell_i`。称其为
exponentially ordered bounded-witness substitution schema，若：

1. 全部 `g_(k,i)` 是正、互异整数，且某个 gap 等于 `1`；
2. 每个 block 内有固定严格顺序；
3. blocks 严格分离：
$$\max_i g_{k,i}<\min_i g_{k+1,i};$$
4. 存在 `rho>1` 和常数 `c_1,c_2>0`，使
$$c_1\rho^k \le g_{k,i} \le c_2\rho^k \qquad(k\ge0,1\le i\le b);$$
5. 每个 form 有某个 `2<=a_i<=A` 和第 6 节的两条 row-vector identities，且只
   使用 levels `k+1,...,k+L`；
6. 最小 gap 是 `1`，所以任意有限 truncation 按递减顺序执行后以 gap `1` 结束。

允许前面有限多个 exceptional blocks：把它们并入固定 base gadget，不影响以下
渐近结论。

### 定理 61.5：unimodular substitution truncation theorem

若存在定义 61.4 的 schema，则对每个 `n`，取

$$\mathcal H_n = \{g_{k,i}:g_{k,i}<n\}$$

并按严格递减顺序执行。所得 Shellsort schedule 满足

$$\boxed{ p_n=O(\log n), \qquad \mathfrak A_n=O(\log n), }$$

从而

$$\boxed{ \max_xC_{\mathrm{cmp},\mathcal H_n}(x) =O(n\log n). }$$

### 证明

由 exponential bounds，`g_(k,i)<n` 只可能发生于

$$k\le\log_\rho n+O(1).$$

每层只有 `b` 个 gaps，所以

$$p_n=O(\log n).$$

令 `K_n` 为最大的、使第 `K_n` 层全部 gaps 都小于 `n` 的 level。由于 blocks
严格分离，`K_n+1` 至多是唯一的 partially included block；更高 blocks 全部被
排除。

对任意

$$k\le K_n-L,$$

该 gap 的所有 witness parents 位于 levels `k+1,...,k+L<=K_n`，所以全部已经
包含于 `H_n`，并在递减执行时早于当前 gap。定理 60.1 给出

$$\Delta_{k,i} \le \frac{a_i(a_i-1)}2 \le \frac{A(A-1)}2.$$

剩余未由 witness 收费的 nodes 只位于：

- full levels `K_n-L+1,...,K_n`；
- 至多一个 partial level `K_n+1`。

总数至多 `b(L+1)`，是常数。又因为 level `K_n+1` 至少有一个 gap 不小于 `n`，
exponential upper bound 给出

$$n\le c_2\rho^{K_n+1}, \qquad \rho^{K_n}\ge\frac{n}{c_2\rho}.$$

所以顶部 `L+1` 层中每个被包含 gap 都满足

$$g_{k,i} \ge c_1\rho^{K_n-L} \ge \frac{c_1}{c_2\rho^{L+1}}n.$$

它们的 cutoff 因而统一为

$$\left\lfloor\frac{n-1}{g_{k,i}}\right\rfloor =O(1).$$

即使把这些 top nodes 全部放入第 60 篇 certificate 的 `T` 集合，其真实 defects
总和仍为 `O(1)`。

内部每个 node 的 witness charge 为常数，内部 nodes 共 `O(log n)` 个；pass
charges 也是 `O(log n)`。因此

$$\mathfrak A_n=O(\log n).$$

应用第 60 篇定理 60.4，得到逐输入 worst-case `O(n log n)` comparisons。`□`

### 为什么需要处理 partial top block

不能简单令 `K` 为“存在某个 gap 小于 `n`”的最高 level，然后断言全部 level-`K`
parents 都被包含。一个 block 内不同 forms 可能跨过 cutoff。上面的 `K_n` 定义为
最高 fully included level，并把唯一 partial block 与前 `L` 个 full top blocks
一起按真实 defect 收费，避免了这个 truncation 漏洞。

## 8. 旧 affine 搜索器的解析 precheck

工具

`tools/shell_sort_affine_additive_motif_smt.py`

更新后 SHA-256：

```text
8BD39DA399DFEE930F7F48B56DB0D465FF89E3D418DC79A3703B4FAAF8BB3E09
```

现在默认在建立 Z3 model 前应用定理 61.2，返回：

```text
status = unsat
method = analytic_slope_gcd_precheck
```

这把第 60 篇的：

- `roots=2,middle_nodes=1,2` 的有限 `UNSAT`；
- `roots=3,middle_nodes=1,2` 的 timeout `UNKNOWN`；

统一升级为整个 pure scalar affine schema 的解析 `UNSAT`。

保留参数

```text
--skip-gcd-precheck
```

只用于回归旧 bounded Z3 encoding；它不表示绕过数学障碍后得到的 model 会成为
有效递归候选。

## 9. Unimodular substitution 搜索原型

新增工具：

`tools/shell_sort_unimodular_substitution_search.py`

SHA-256：

```text
9DF84A85E8D29C91B0600C0E43197486C72122E8D68CD7F78375057C870C5CBC
```

它枚举小型 nonnegative primitive unimodular matrices `M`，然后用 Z3 搜索 bounded
integer row forms `ell_i` 和第 6 节的 exact witness identities。

当前原型支持：

- rank `2` 或 `3`；
- `|det M|=1` 的精确整数检查；
- 用 Wielandt bound 内的精确正矩阵幂检查 primitivity；
- signed bounded row forms；
- bounded `a` 与 bounded look-ahead；
- 对有限层窗口检查 positivity、block ordering 和 gap `1` normalization；
- SAT payload 的普通整数 row-identity 二次复核；
- 分开统计每个固定 matrix instance 的 `UNSAT` 与 `UNKNOWN`。

必须区分两类约束：

1. row-vector witness identities 是精确符号等式，SAT 后对全部 `k` 成立；
2. positivity、block separation 和 spectral growth 目前只在有限窗口中筛选，SAT
   后仍需独立的 Perron/spectral 证明。

### 已运行的 rank-two boxes

固定 `V_0=(1,1)`、`|ell|_infinity<=5`、`a<=6`、8 层 ordering sample：

| matrix entry bound | forms | look-ahead | matrices tested | result |
| ---: | ---: | ---: | ---: | --- |
| 2 | 2 | 2 | 8 | 全部固定矩阵实例 `UNSAT` |
| 2 | 3 | 2 | 8 | `7 UNSAT, 1 UNKNOWN(timeout)` |
| 2 | 2 | 3 | 8 | `8 UNSAT, 0 UNKNOWN` |
| 3 | 2 | 2 | 22 | `22 UNSAT, 0 UNKNOWN` |

四行都运行于同一个 exact identity encoding，且没有产生 SAT candidate；其中
第二行仍有一个未判定 matrix instance，不能写成该 box 已完全排除。即使其余
instances 全部严格 `UNSAT`，这些有限结果也不构成任何固定秩 no-go theorem。

另做了 rank-three CLI smoke test：matrix entry bound `1`、最多 3 个 matrices、
每实例 1 秒，结果为 `1 UNSAT,2 UNKNOWN(timeout)`。它只验证 rank-three 参数、
默认三维 primitive vector `(1,1,1)` 和 UNKNOWN 统计路径工作正常。

搜索范围目前没有覆盖：

- matrices 的负 entries；
- 不同 primitive initial vectors；
- 更大 form coefficients 或 `a`；
- same-level parents；
- 非完全 block-separated ordering；
- rank 大于 `3`；
- 随层变化的 matrices；
- S-adic／非周期 substitutions。

## 10. 候选验证协议

任何 SAT substitution candidate 必须依次完成：

1. 精确复核 `det M=+-1` 和全部 row-vector identities；
2. 证明 Perron growth，给出显式 `c_1,c_2,rho`；
3. 证明 eventual positivity、block separation 和 gap distinctness；
4. 验证 base block 包含 gap `1`；
5. 精确生成几十层，并把每个有限 truncation 交给第 59 篇
   `shell_sort_semigroup_quotients.py` 计算真实 holes/defects；
6. 解析处理 partial top block 与全部有限 exceptional levels；
7. 最后应用定理 61.5。

有限层 quotient checks 是独立审计，不替代全层 matrix proof；matrix identities
也不自动证明真实 gap ordering。两层都完成后才能声称存在 `O(n log n)` schedule。

## 11. Prior-art 与声明边界

Bezout divisibility、unimodular integer lattices、primitive matrices、Perron--
Frobenius theory、substitution systems、Wielandt primitivity bound 和 spectral
growth 都是经典工具。本篇不主张这些一般理论是新的。

项目内新增组合是：

- 把第 60 篇 consecutive-multiple witnesses 投影到 affine slopes，得到 scalar
  affine quotient cycle 的一般 no-go；
- 在明确 finite affine schema 假设下，证明重复 bounded-defect `T`-node 会被第
  58 篇 witness lemma 重新捕获；
- 定义能够避开 scalar gcd obstruction 的 unimodular substitution gap schema；
- 证明无限 exponentially ordered bounded-witness substitution family 的有限
  truncations 具有 `mathfrak A_n=O(log n)`。

当前没有完成针对 Shellsort additive substitution chains 的广泛专门文献检索，
因此不能声称对象级组合在世界文献中首次出现。

本篇不能推出：

- 存在合法 unimodular substitution chain；
- 当前 rank-two boxes 之外不存在候选；
- 固定秩、固定 substitution、bounded look-ahead 模型不可能；
- 一般 `mathfrak C_n^*=O(log n)` 或 `Omega(log^2 n)`；
- Shellsort 已达到 `O(n log n)`；
- spectral radius 大于 `1` 自动产生 closure witnesses；
- 旧 affine no-go 可以排除 non-affine、projective 或 S-adic recursion。

## 12. 复现

语法检查：

```powershell
python -m py_compile `
    tools\shell_sort_affine_additive_motif_smt.py `
    tools\shell_sort_unimodular_substitution_search.py
```

解析 scalar no-go precheck：

```powershell
python -B tools\shell_sort_affine_additive_motif_smt.py
```

默认 rank-two substitution search：

```powershell
python -B tools\shell_sort_unimodular_substitution_search.py
```

增加 forms：

```powershell
python -B tools\shell_sort_unimodular_substitution_search.py `
    --forms 3 `
    --timeout-ms 5000
```

增加 look-ahead：

```powershell
python -B tools\shell_sort_unimodular_substitution_search.py `
    --lookahead 3 `
    --timeout-ms 5000
```

任何 SAT candidate 的有限 quotient audit 应继续使用：

```powershell
python -B tools\shell_sort_semigroup_quotients.py `
    --n 64 `
    --word 27,24,18,16,12,9,8,6,4,3,2,1
```

## 13. 结论与下一步

本篇严格证明：

1. consecutive-multiple affine witnesses 保持 parent slope gcd；
2. 所有 pure witness-generated scalar affine transitions
   `N=rho K+s -> K` 都不可能存在；
3. 在有限 affine types、geometric separation、deep cutoff 假设下，逐层重复的
   uniformly cheap free `T`-node 也会自动产生固定 witness pattern，不能逃逸；
4. 一个合法的无限 unimodular substitution additive chain 一旦存在，其有限
   truncations 便给出 `mathfrak A_n=O(log n)`，从而逐输入 worst-case
   `O(n log n)` Shellsort。

正确的新搜索目标因此是：

$$\boxed{ M\in GL_r(\mathbb Z), \quad \rho(M)>1, \quad \text{有限 row forms}, \quad \text{bounded-look-ahead consecutive witnesses}. }$$

当前最有价值的下一步不是增大旧 scalar affine boxes，而是：

- 完成 rank-two primitive unimodular matrices 的更强结构削减；
- 允许经过证明安全的 same-level parent order；
- 对任何 SAT output 立即做 quotient audit 和 Perron/order 认证；
- 若固定 substitution 小秩搜索持续失败，再区分 fixed-substitution no-go 与更一般
  S-adic/projective systems，而不能直接宣布 closure certificate 超对数。

### 第 62 篇后续状态

第 62 篇已把 rank-two child witness feasibility 精确化为 coefficient row-ray
quotient，并用 determinant cone、minors-gcd lattice 和 bounded parent-multiset
enumeration 取代 proof-coefficient SMT。它还安全加入 ordered same-level parents，
并用 Cayley--Hamilton recurrence 对一个明确 primitive category 证明全层 block
ordering。该类别在 28,800 个 matrix/form combinations 和 look-ahead `1,2,3`
上均零 `UNKNOWN`、零候选；这缩小了 fixed rank-two 搜索空间，但不是一般 no-go。
