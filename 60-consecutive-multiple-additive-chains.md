# 连续倍数加法链：从局部恒等式到 closure certificate

第 57 篇把任意 gap schedule 的逐输入 comparison cost 控制为 prefix closure
holes 的总数；第 58 篇证明低 defect 在 cutoff 足够长时必然产生一对连续倍数
witness；第 59 篇则用 numerical-semigroup quotient 精确记录全部 holes。

本篇补上反方向，并把上界构造接口进一步压缩：

$$\boxed{ ag,(a+1)g\in S(P) \quad\Longrightarrow\quad \Delta_n(P;g)\le \frac{a(a-1)}2. }$$

因此，仅为了**证明上界**，每个新 gap 不必携带完整 Apéry／quotient state；
两条显式的连续倍数加法恒等式已经给出 uniform defect bound。完整 quotient
holes 仍然是候选审计、精确 defect 计算和否定性研究所必需的对象。

本篇没有构造出 `O(log n)` 权重的加法链，也没有证明 `O(n log n)`
Shellsort。新增 SMT 工具只搜索一个明确有限的符号 affine motif 类；它的有限
`UNSAT` 或 `UNKNOWN` 结果不能外推成一般不存在性。

## 1. 记号

设已经执行的严格递减 prefix 为

$$P=(h_1,\ldots,h_k),$$

其无限正加法半群和在数组长度 `n` 下的截断 closure 分别为

$$S(P)=\langle h_1,\ldots,h_k\rangle, \qquad C_n(P)=S(P)\cap[1,n-1].$$

准备执行 gap `g` 时，令

$$M=\left\lfloor\frac{n-1}{g}\right\rfloor$$

并定义

$$\Delta_n(P;g) = \left| \{1\le d\le M:\;dg\notin C_n(P)\} \right|.$$

若 `P` 为空，则 `S(P)={0}`。以下正向 witness 定理只使用加法封闭性，不要求
`gcd(P)=1`，也不要求 cutoff 越过任何 conductor。

## 2. 连续倍数 witness 给出 uniform defect 上界

假设存在整数 `a>=2`，使

$$ag\in S(P), \qquad (a+1)g\in S(P).$$

因为 `S(P)` 对加法封闭，对任意 `u,v>=0` 都有

$$\bigl(ua+v(a+1)\bigr)g =u(ag)+v((a+1)g) \in S(P).$$

所以

$$\boxed{ \langle a,a+1\rangle \subseteq S(P)/g, }$$

这里右侧只表示集合

$$S(P)/g=\{d\ge0:dg\in S(P)\};$$

本结论不需要它已经是 gcd-one numerical semigroup。

由于 `a` 与 `a+1` 互质，Sylvester 二生成元公式给出

$$F(\langle a,a+1\rangle) =a(a+1)-a-(a+1) =a^2-a-1,$$

$$c(\langle a,a+1\rangle)=a(a-1),$$

以及

$$\mathrm{genus}\langle a,a+1\rangle =\frac{(a-1)((a+1)-1)}2 =\frac{a(a-1)}2.$$

若 `1<=d<=M` 且 `d in <a,a+1>`，则 `dg<=Mg<n`；上面的加法表示因而不仅
证明 `dg in S(P)`，还证明

$$dg\in C_n(P).$$

所以当前 cutoff 内的 holes 至多是 `<a,a+1>` 的全部正整数 holes。

### 定理 60.1：consecutive-witness upper bound

对任意 `n,P,g`，若某个整数 `a>=2` 满足

$$ag,(a+1)g\in S(P),$$

则

$$\boxed{ \Delta_n(P;g) \le \mathrm{genus}\langle a,a+1\rangle = \frac{a(a-1)}2. }$$

这个结论对每个 cutoff 都成立。即使 `ag>=n`，证明仍然有效：凡是落入实际
cutoff 的 represented ratio `d` 都满足 `dg<n`，同一加法恒等式自动属于截断
closure。

特别地，若 `2<=a<=A`，则

$$\boxed{ \Delta_n(P;g) \le\frac{A(A-1)}2. }$$

## 3. 反方向与 cutoff 条件

第 58 篇已经证明如下 counting lemma。这里重述以明确双向控制的参数范围。

令

$$D=\Delta_n(P;g).$$

若

$$M\ge2D+3,$$

则区间

$$\{2,3,\ldots,2D+3\}$$

包含 `2D+2` 个 ratios，其中至多 `D` 个是 holes，故至少 `D+2` 个被 covered。
长度 `2D+2` 的整数区间中，不含相邻整数的子集至多有 `D+1` 个元素。因此必有

$$a,a+1$$

同时被 covered，其中

$$2\le a\le2D+2.$$

也就是

$$ag,(a+1)g\in C_n(P)\subseteq S(P).$$

结合定理 60.1 得到：

### 定理 60.2：bounded defect 与 bounded witnesses 的粗粒度等价

$$\boxed{ D=\Delta_n(P;g),\quad M\ge2D+3 \Longrightarrow \exists\,2\le a\le2D+2: ag,(a+1)g\in C_n(P). }$$

反之，对任意 cutoff，

$$\boxed{ ag,(a+1)g\in S(P) \Longrightarrow \Delta_n(P;g)\le\frac{a(a-1)}2. }$$

所以 bounded defect 与 bounded consecutive-multiple witnesses 在常数损失下
等价；从 `D` 到 `a` 是线性损失，从 `a` 回到 defect 是二次损失。

必须保留两点边界：

1. `D -> a` 方向需要 `M>=2D+3`；短 cutoff 可以没有任何连续 covered pair；
2. `a -> D` 方向不需要 cutoff 或 gcd 条件，但要求两条 witness 是在完整
   prefix semigroup 中成立的真实加法恒等式。

## 4. 显式加法 proof objects 自动稀疏

对严格递减 schedule

$$h_1>h_2>\cdots>h_p=1,$$

令 `P_(j-1)=(h_1,...,h_(j-1))`。一个 gap `h_j` 的 **consecutive-multiple
additive proof object** 是：

- 一个整数 `a_j>=2`；
- 两组非负整数系数 `u_(j,i),v_(j,i)`，只允许 `i<j`；
- 精确整数恒等式

$$\boxed{ a_jh_j=\sum_{i<j}u_{j,i}h_i, }$$

$$\boxed{ (a_j+1)h_j=\sum_{i<j}v_{j,i}h_i. }$$

若把重复 summand 也计数，因为每个 `h_i>h_j`，第一式自动给出

$$\sum_{i<j}u_{j,i}<a_j,$$

第二式自动给出

$$\sum_{i<j}v_{j,i}<a_j+1.$$

因此 `a_j` 有界时，每份证明的总 summand 数也自动有界；不必另外假设 bounded
fan-in。系数向量只是把重复 parent 节点压缩后的写法。

## 5. Consecutive-multiple additive-chain certificate

对完整 schedule 的 pass indices 作一个划分

$$\{1,\ldots,p\}=W\sqcup T.$$

- `W` 中每个 pass 带有上一节的显式 proof object；
- `T` 是顶部 gcd-normalization、base cases 或尚未提供 witness 的 passes，直接按
  真实 defect 收费。

定义

$$\boxed{ \mathfrak A_n(w;W,T) = p + \sum_{j\in W}\frac{a_j(a_j-1)}2 + \sum_{j\in T}\Delta_n(P_{j-1};h_j). }$$

第 57 篇的 closure certificate 是

$$\mathfrak C_n(w) =p+ \sum_{j=1}^p\Delta_n(P_{j-1};h_j).$$

对 `j in W` 应用定理 60.1，对 `j in T` 保留等号，逐项相加即得：

### 定理 60.3：additive-chain domination

$$\boxed{ \mathfrak C_n(w) \le \mathfrak A_n(w;W,T). }$$

继承第 57 篇的逐输入 comparison bridge：

$$C_{\mathrm{cmp},w}(x) \le n\mathfrak C_n(w),$$

所以

$$\boxed{ C_{\mathrm{cmp},w}(x) \le n\mathfrak A_n(w;W,T) \qquad\text{对每个输入 }x. }$$

这不是平均输入结论，也没有隐藏概率假设。

## 6. `O(log n)` 加法链的直接复杂度后果

### 定理 60.4：additive-chain sufficiency theorem

假设对每个充分大的 `n`，存在严格递减、以 `1` 结束的 gap schedule `w_n`，以及
划分 `W_n,T_n` 和显式 consecutive-multiple proof objects，使

$$\boxed{ \mathfrak A_n(w_n;W_n,T_n)=O(\log n). }$$

则

$$\boxed{ \max_x C_{\mathrm{cmp},w_n}(x)=O(n\log n). }$$

**证明。** 由定理 60.3 和第 57 篇逐输入 bridge，

$$\max_xC_{\mathrm{cmp},w_n}(x) \le n\mathfrak C_n(w_n) \le n\mathfrak A_n(w_n) =O(n\log n).$$

`□`

一个更易检查的充分条件是

$$p_n=O(\log n), \qquad \sup_{j\in W_n}a_j\le A<\infty, \qquad \sum_{j\in T_n}\Delta_j=O(\log n).$$

更一般地，只需

$$\boxed{ p_n+ \sum_{j\in W_n}\frac{a_j(a_j-1)}2 + \sum_{j\in T_n}\Delta_j =O(\log n). }$$

不需要统一约束 `a_j`。

由于 comparison sorting 的 decision-tree lower bound 为 `Omega(n log n)`，若
上述假设真的被构造并严格验证，它将使 Shellsort 的 worst-case comparison
复杂度达到最优阶。但本篇只证明条件式蕴含，不证明该假设成立。

## 7. 可递归参数化 motif 的充分接口

为了避免只拟合单个大 `n`，候选应是可对所有尺度迭代的符号 schema。下面给出
不保存完整 Apéry state 的充分接口。

固定：

- 缩放率整数 `rho>=2`；
- 有限 remainder/state 集合 `Sigma`；
- 每个 state 的有限组 affine interface roots
$$R_{\sigma,i}(N)=A_{\sigma,i}N+B_{\sigma,i};$$
- 每个分支 `N=rho K+s` 的有限个新 affine gaps；
- 一个 output state `tau=tau(sigma,s)`。

每个 transition 必须对全部 `K>=K_0` 严格证明：

1. 输入 roots 已在 prefix 中执行；
2. 新 gaps 与 output roots 按执行顺序严格递减并为正，且与相邻 transitions
   拼接后仍严格递减；
3. 每个 witness-charged 新节点都有两条只引用更早节点的精确 affine 恒等式，
   分别证明 `a_jg_j` 与 `(a_j+1)g_j`；恒等式的 `K` 系数和常数项分别相等；
4. 每层 pass 数加 `sum a_j(a_j-1)/2` 至多固定常数 `B`；
5. output roots 正好等于下一 state 在缩小尺度 `K` 上的 input roots；
6. top gcd-normalization 的真实 defects 总和为 `O(log n)`；
7. `K<K_0` 的所有 base branches 有统一有限的完成 schedule，并最终执行 gap
   `1`。

有限 remainder branches 的作用仅是消除 floor/rounding：若所有 affine 系数是
有界分母有理数，可取共同分母 `L` 并按 `N mod L` 分支，把每条等式化成精确
整数恒等式。

每次 transition 把 scale 从 `N` 变成

$$K=\left\lfloor\frac N\rho\right\rfloor,$$

所以层数为

$$\log_\rho n+O(1).$$

每层 additive-chain weight 至多 `B`，顶部和 base 另付 `O(log n)`，于是

$$\mathfrak A_n(w_n) \le B\log_\rho n+O(\log n) =O(\log n).$$

由定理 60.4 立即得到逐输入 `O(n log n)`。

与第 59 篇相比，这个接口只对**前向上界证明**保存显式加法 identities；它不
声称两条 witness 能恢复真实 quotient holes。若需要计算精确 defect、比较候选
优劣或证明接口外不存在 gadget，仍必须回到第 59 篇的 Apéry/quotient 坐标。

## 8. 符号 affine-motif SMT 原型

新增工具：

`tools/shell_sort_affine_additive_motif_smt.py`

SHA-256：

```text
8BD39DA399DFEE930F7F48B56DB0D465FF89E3D418DC79A3703B4FAAF8BB3E09
```

工具使用 Z3 搜索上一节接口的一个明确有限子类：

$$R_i(N)=A_iN+B_i, \qquad N=\rho K+s, \qquad s=0,\ldots,\rho-1.$$

对每个 remainder branch，它依次放置：

1. 已执行的 input roots `R_i(rho K+s)`；
2. 固定数量的 branch-specific affine middle nodes；
3. output roots `R_i(K)`。

每个新节点都必须拥有两份只引用早先节点的 bounded-`a` proof。Z3 约束分别比较
斜率和截距，因此 SAT model 是对符号变量 `K` 的恒等式候选，不是对某个固定
`n` 的数值拟合。严格 ordering 由 nonincreasing slopes 加 `K=K_0` 处严格不等式
保证，因而覆盖全部 `K>=K_0`。

默认搜索盒为：

```text
rho=2, roots=2, middle_nodes=1,
1<=slope<=16, |offset|<=8, 2<=a<=6, K>=16.
```

其结果为 `UNSAT`。将每分支 middle nodes 增加到 `2` 后仍为 `UNSAT`。将
interface roots 增加到 `3` 时，`middle_nodes=1` 与 `2` 两个配置均在 20 秒
timeout 内返回 `UNKNOWN`。

这些结果只说明上述有限 affine 参数盒的求解状态：

- `UNSAT` 不排除更宽 roots、更多 middle nodes、更大系数、更大 `a`、不同
  `rho`、非 affine formulas 或不同状态接口；
- `UNKNOWN(timeout)` 既不是 SAT 也不是 UNSAT；
- 即使以后得到 SAT，也只得到 symbolic additive-identity candidate。

## 9. 两阶段候选验证协议

候选发现与定理验证必须分离。

### 第一阶段：SMT 发现

求解器输出：

- interface 与 branch affine gaps；
- 每个新节点的 `a_j`；
- 两份 proof 的 parent multiset；
- 每个 remainder branch 的严格执行顺序。

这只验证受约束参数类内的符号 identities。

### 第二阶段：独立审计与递归提升

任何 SAT candidate 必须另外完成：

1. 用第 59 篇 `tools/shell_sort_semigroup_quotients.py` 在多组具体 scales 上独立
   计算真实 truncated quotient holes 与 defects；
2. 人工／精确整数检查所有 remainder branches 的 affine identities；
3. 证明全部 `K>=K_0` 时 gaps 为正、严格递减、低于数组长度并可跨层拼接；
4. 处理 top gcd-normalization 与所有有限 base cases；
5. 最后才应用第 7 节的递归提升和定理 60.4。

第 59 篇 checker 的有限审计不能单独证明“对所有 `K`”；SMT identities 也不能
代替 quotient-hole 审计。二者承担不同职责。

## 10. Prior-art 与声明边界

二生成元 numerical semigroup 的 Sylvester Frobenius/genus 公式是经典结果；
有界大小整数加法证明、affine remainder branching 和 SMT 约束也都是标准工具。
本篇不主张这些一般事实或算法是新的。

项目内新增组合是：

- 把 `<a,a+1>` 的 classical genus 直接用作 Shellsort prefix closure defect 的
  uniform upper certificate；
- 与第 58 篇必要 witness lemma 合成 bounded defect／bounded consecutive
  witnesses 的双向常数控制；
- 定义能够支配第 57 篇 `mathfrak C_n` 的 additive-chain certificate；
- 把可递归 gadget 的前向证明接口缩成少量显式 affine 加法恒等式，同时保留第
  59 篇 quotient checker 作为独立审计层。

当前没有完成对“consecutive-multiple additive chain 用于 Shellsort”这一对象的
专门广泛文献检索，因此不能声称世界首次。

本篇不能推出：

- 存在 `mathfrak A_n=O(log n)` 的 schedules；
- `mathfrak C_n^*=O(log n)`；
- Shellsort 已达到 `O(n log n)` worst-case comparisons；
- 默认 SMT 盒的 `UNSAT` 能推广到其他参数类；
- 两条 witnesses 足以重建完整 quotient／Apéry state；
- `UNKNOWN(timeout)` 提供任何数学下界。

## 11. 复现

语法检查：

```powershell
python -m py_compile tools\shell_sort_affine_additive_motif_smt.py
```

默认符号搜索：

```powershell
python -B tools\shell_sort_affine_additive_motif_smt.py
```

增加一个 middle node：

```powershell
python -B tools\shell_sort_affine_additive_motif_smt.py `
    --roots 2 `
    --middle-nodes 2 `
    --timeout-ms 20000
```

三 interface roots 的诊断盒：

```powershell
python -B tools\shell_sort_affine_additive_motif_smt.py `
    --roots 3 `
    --middle-nodes 1 `
    --timeout-ms 20000
```

任何 SAT output 都必须再交给第 59 篇工具逐尺度审计，例如：

```powershell
python -B tools\shell_sort_semigroup_quotients.py `
    --n 64 `
    --word 27,24,18,16,12,9,8,6,4,3,2,1
```

## 12. 结论与下一步

本篇严格证明：

- `ag,(a+1)g in S(P)` uniform 地给出
  `Delta<=a(a-1)/2`；
- 与第 58 篇合并后，在 `M>=2D+3` 的方向上，bounded defect 与 bounded
  consecutive witnesses 等价到常数／二次损失；
- additive-chain certificate `mathfrak A_n` 支配 closure certificate
  `mathfrak C_n`；
- `mathfrak A_n=O(log n)` 足以推出逐输入 worst-case `O(n log n)`
  Shellsort；
- affine/remainder SMT 可以只搜索符号加法 proof objects，而把真实 holes 留给
  quotient checker 独立审计。

真正开放的存在性问题现在被压缩为：

$$\boxed{ \text{是否存在 }O(\log n)\text{ 个严格递减 gap nodes，} \quad \sum_j\frac{a_j(a_j-1)}2=O(\log n), }$$

并且每个 witness-charged node 都有两条只使用更大 gaps 的精确连续倍数加法恒等式，
同时 top normalization 与 base branches 的真实 defects 总计 `O(log n)`。

### 第 61 篇后续状态

第 61 篇已证明 pure witness-generated scalar affine cycle 存在与所有有限搜索边界
无关的 slope-gcd obstruction：输入 slopes 的公共因子会被每个 consecutive-
multiple witness operation 永久保留，因此 `N=rho K+s -> K`、`rho>=2` 不可能
恢复未缩放 output slopes。旧工具现在默认以解析 precheck 直接返回 `UNSAT`；
有效的新候选坐标已经改为保持整数格的 unimodular substitution，而不是继续扩大
scalar affine boxes。
