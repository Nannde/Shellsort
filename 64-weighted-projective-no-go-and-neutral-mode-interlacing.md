# 加权 projective no-go 与 neutral-mode interlacing

第 63 篇证明 fixed finite-form、任意有限秩的 complete-block substitution motif
不可能存在，但 bounded interlacing 仍允许名义 level offset 为负的 parents。
本篇证明在 rank two 中，名义 offset 不是正确的尺度变量。真正控制 projective
收缩的是 parent 与 child 的 Perron leading-scale displacement。把 stable
coordinate 按 leading amplitude 加权后，任何最终严格更大的 parent 都严格降低
同一个 type potential。Perron-leading tie 在 rank two 中又必然变成 eventual
duplicate。因此：

$$\boxed{ \begin{aligned} &\text{不存在 fixed finite-type、rank-two、unimodular、}\\ &\text{eventually ordered 的 interlaced positive-witness substitution。} \end{aligned} }$$

这个结论允许任意 integer offsets、任意 global interlacing、finite transients 和
任意 witness coefficients；不依赖 coefficient box、look-ahead 或 $$a_{\max}$$。

rank two 封口后，fixed substitution 若要利用 Perron tie 逃逸，tie 后的 secondary
part 必须不衰减。对只有一个 expanding eigenvalue 的 rank-three unimodular
system，最小情形是一个 rational neutral eigenvalue

$$\varepsilon\in\{1,-1\}.$$

本篇定义 neutral tied tracks 和 $$\varepsilon=-1$$ 的 parity lift，建立结构化
rank-three 搜索器，并完成第一个精确有限窗口。没有找到 local motif candidate；
这不是一般 rank-three no-go。

必须保留一个重要边界：一般不可约 cubic unit 可以有第二个 modulus $$>1$$ 的
conjugate。因此 neutral $$\pm1$$ 类是“只有一个 expanding mode”假设下的最小
rank-three 逃逸，不是全部 rank-three possibilities 的无条件分类。

## 1. Rank-two scalar spectral form

设

$$M\in GL_2(\mathbb Z), \qquad \sigma=\det M\in\{1,-1\}, \qquad \tau=\mathrm{tr}M.$$

假设 $$M$$ 有 simple strict dominant real eigenvalue $$\lambda>1$$。另一个
eigenvalue 为

$$\mu=\frac{\sigma}{\lambda}, \qquad |\mu|=\lambda^{-1}<1.$$

判别式

$$\Delta=\tau^2-4\sigma$$

严格为正，且不是完全平方。否则 $$\lambda$$ 是有理 algebraic integer；由
unimodularity 只能为 $$\pm1$$，与 $$\lambda>1$$ 矛盾。

固定 integer initial vector $$V_0$$，对 finite form $$\ell_i\in\mathbb Z^2$$
定义

$$g_{k,i}=\ell_iM^kV_0.$$

由 Cayley--Hamilton，

$$g_{k+2,i} = \tau g_{k+1,i} - \sigma g_{k,i}.$$

因此存在唯一 coefficients $$\alpha_i,\beta_i$$，使

$$\boxed{ g_{k,i} = \alpha_i\lambda^k + \beta_i\mu^k. }$$

显式地，

$$\alpha_i = \frac{g_{1,i}-\mu g_{0,i}}{\lambda-\mu}, \qquad \beta_i = \frac{\lambda g_{0,i}-g_{1,i}}{\lambda-\mu}.$$

若 track 最终为正且以 Perron rate 增长，则 $$\alpha_i>0$$。

## 2. Perron scale displacement

定义 stable/projective scalar

$$\boxed{ z_i=\frac{\beta_i}{\alpha_i}. }$$

parent type $$(j,q)$$ 表示 row $$\ell_jM^q$$。即使 $$q<0$$，由于 $$M$$
unimodular，该 row 仍为 integer row。它的 leading coefficient 和 projective
scalar 分别为

$$\alpha_{j,q} = \lambda^q\alpha_j, \qquad z_{j,q} = \left(\frac{\mu}{\lambda}\right)^qz_j.$$

令

$$s_i=\log_\lambda\alpha_i$$

并定义 edge 的 Perron displacement

$$\boxed{ \delta_{i\to(j,q)} = q+s_j-s_i = \log_\lambda \frac{\lambda^q\alpha_j}{\alpha_i}. }$$

因此 $$\delta>0$$ 表示 parent 的 Perron leading term 严格大于 child；
$$\delta=0$$ 表示 Perron-leading tie；$$\delta<0$$ 的 parent 不可能最终一直
严格大于 child。nominal offset $$q$$ 本身没有 invariant 意义，负 $$q$$ 可以被
较大的 $$\alpha_j/\alpha_i$$ 抵消。

## 3. Scale-weighted projective potential

令

$$\kappa = \left|\frac{\mu}{\lambda}\right| = \lambda^{-2} <1.$$

定义

$$\boxed{ W_i = \kappa^{-s_i}|z_i| = \alpha_i|\beta_i|. }$$

对 parent type $$(j,q)$$，在 child $$i$$ 的 normalization 下，

$$\begin{aligned} \kappa^{-s_i}|z_{j,q}| &= \kappa^{-s_i}\kappa^q|z_j|\\ &= \kappa^{q+s_j-s_i} \left(\kappa^{-s_j}|z_j|\right)\\ &= \boxed{ \kappa^{\delta_{i\to(j,q)}}W_j. } \end{aligned}$$

所以只要 $$\delta>0$$，无论 $$q$$ 的符号是什么，

$$\kappa^{-s_i}|z_{j,q}|<W_j.$$

这正是第 63 篇 unweighted projective norm 在 interlacing 下缺失的补偿因子。

## 4. Positive row representation 的加权凸性

假设 child type $$i$$ 有任意正倍数 row identity

$$d\ell_i = \sum_e c_e\ell_{j_e}M^{q_e}, \qquad d>0, \quad c_e\in\mathbb Z_{\ge0}.$$

比较 Perron coefficients：

$$d\alpha_i = \sum_e c_e\lambda^{q_e}\alpha_{j_e}.$$

定义

$$\theta_e = \frac{c_e\lambda^{q_e}\alpha_{j_e}} {d\alpha_i}.$$

于是 $$\theta_e\ge0$$ 且 $$\sum_e\theta_e=1$$。比较 stable coefficients，
再除以 leading coefficient，得到

$$\boxed{ z_i = \sum_e \theta_e \left(\frac{\mu}{\lambda}\right)^{q_e} z_{j_e}. }$$

乘以 $$\kappa^{-s_i}$$ 并使用三角不等式：

$$\boxed{ W_i \le \sum_e \theta_e \kappa^{\delta_e} W_{j_e}. }$$

这不是近似式；它是 exact row identity 在两个 eigendirections 上的投影。

## 5. Strict-leading maximum principle

固定 finite type set，并令

$$W_{\max}=\max_iW_i.$$

有 $$W_{\max}>0$$。事实上，若非零 integer gap track 满足 $$\beta_i=0$$，则
$$g_{1,i}=\lambda g_{0,i}$$，从而由非零 integers 推出
$$\lambda\in\mathbb Q$$，与 rank-two unimodular hyperbolicity 矛盾。

选择满足 $$W_i=W_{\max}$$ 的任意 type。若它有一个正倍数 representation，且
每个实际使用的 parent 都满足 $$\delta_e>0$$，则

$$\begin{aligned} W_{\max} =W_i &\le \sum_e\theta_e\kappa^{\delta_e}W_{j_e}\\ &< \sum_e\theta_eW_{\max}\\ &= W_{\max}, \end{aligned}$$

矛盾。

### 定理 64.1：rank-two strict-leading no-go

对 fixed finite rank-two types，只要每条合法 parent edge 在 Perron leading scale
上严格向上，则至少一个 type 不存在任何正倍数 row representation。

这个结论允许 positive、zero 或 negative integer offsets、arbitrary interlacing、
任意 witness coefficient 和任意 $$a$$。任意具体 representation 只使用有限多个
parents，所以证明不要求全局 allowed-offset universe 有界。

## 6. Perron-leading tie 在 rank two 中变成 duplicate

剩余可能性是

$$\delta_{i\to(j,q)}=0, \qquad \lambda^q\alpha_j=\alpha_i.$$

考虑 integer difference track

$$D_k = g_{k+q,j}-g_{k,i}.$$

leading terms 抵消后，

$$\boxed{ D_k = \left(\beta_j\mu^q-\beta_i\right)\mu^k. }$$

由于 $$|\mu|<1$$，$$D_k\to0$$。对全部合法 $$k$$，两个 gaps 都是 integers，
所以充分大时

$$D_k=0.$$

tied parent 因而不可能最终严格大于 child；若 gap universe 要求 tracks 最终
distinct，它还直接违反 distinctness。

### 引理 64.2：rank-two tie-or-duplicate

$$\boxed{ \text{rank-two Perron tie} \Longrightarrow \text{eventual gap equality}. }$$

## 7. 全部 rank-two interlaced motifs 的 no-go

设 fixed schema 满足：

1. $$M\in GL_2(\mathbb Z)$$ 有 simple strict dominant real eigenvalue
   $$\lambda>1$$；
2. 有 finite nonzero integer forms；
3. 每个 gap track 最终为正；
4. 每条 witness parent edge 对充分大的合法 levels 都严格大于 child；
5. 每个 type 需要 positive-multiple representation，特别是 consecutive
   witnesses。

eventual strict order 先给出 $$\delta\ge0$$。若 $$\delta=0$$，引理 64.2 与
strict order 矛盾；故每条合法 edge 都有 $$\delta>0$$。再应用定理 64.1。

### 定理 64.3：fixed finite-type rank-two interlaced no-go

$$\boxed{ \begin{aligned} &\text{不存在满足上述条件的 fixed finite-type}\\ &\text{rank-two unimodular interlaced positive-witness substitution。} \end{aligned} }$$

特别地，不存在相应 consecutive-multiple additive-chain motif。

这个定理覆盖 signed 或 nonnegative integer $$M$$、primitive 或 nonprimitive
forms、任意 integer coefficients、arbitrary same/past/future-level parent 混合、
finite transient order、bounded 或 unbounded offsets。它不覆盖 infinitely many
types、varying $$M_k$$、rank three 或更高秩，以及不要求 parent 严格更大的抽象
row identities。

因此第 63 篇的有限 rank-two interlaced boxes 已被解析定理取代，不应继续扩大。

## 8. Potential 的纯整数公式

加权 potential 不需要计算 $$\lambda,\mu$$ 或 logarithm。记

$$x_i=g_{0,i}, \qquad y_i=g_{1,i}.$$

由显式 coefficients，

$$\begin{aligned} \alpha_i\beta_i &= \frac{(y_i-\mu x_i)(\lambda x_i-y_i)} {(\lambda-\mu)^2}\\ &= \frac{\tau x_iy_i-y_i^2-\sigma x_i^2} {\tau^2-4\sigma}. \end{aligned}$$

所以

$$\boxed{ W_i = \frac{ \left| \tau x_iy_i-y_i^2-\sigma x_i^2 \right|} {\tau^2-4\sigma}. }$$

同一个 matrix 下 denominator 公共，只需比较 integer numerators

$$\boxed{ \mathcal W_i = \left| \tau x_iy_i-y_i^2-\sigma x_i^2 \right|. }$$

## 9. Rank-two exact cross-check

新增工具：

tools/shell_sort_weighted_projective_neutral_motifs.py

SHA-256：

    D639CDF58669C7EC72AE2B72C0B15B0AB93681CAD7B9257BC62D512EA7BC552D

rank-two-weighted 模式复用第 63 篇 finite category：

$$M_{ab}\in\{0,1,2\}, \quad V_0=(1,1), \quad b=3, \quad \|\ell_i\|_\infty\le5, \quad q\in\{-1,0,1,2\}.$$

它以 exact quadratic-field sign test 检查 leading displacement，以
$$\mathcal W_i$$ 选出全部 maximum-weight children，再运行 exact cone test。
结果：

    status                                  weighted_maximum_principle_cross_check_passed
    matrices                               8
    normalized positive form tuples       16,596
    local orbit-duplicate rejects          2,312
    actual-larger parent edges            262,326
    strict-leading parent edges           262,326
    leading ties                                0
    nonpositive-leading edges                   0
    maximum-weight children                16,042
    maximum-weight cone failures           16,042
    maximum-weight cone violations              0
    UNKNOWN                                     0

$$\boxed{ 16{,}042/16{,}042 \text{ 个 maximum-weight children 全部 exact cone-fail。} }$$

有限诊断不是定理 64.3 的证明；解析证明与任何 coefficient box 无关。

## 10. 高秩 Perron tie 的必要 spectral 条件

若 fixed integer substitution 的 tied difference 在消掉 Perron part 后只含
$$|\nu|<1$$ 的 secondary modes，包括 Jordan polynomial factors，则 difference
仍趋于零，integer-valued difference 因而最终为零。nonduplicate tie 的必要条件是

$$\boxed{ \text{difference 支撑某个 }|\nu|\ge1 \text{ 的 non-Perron mode。} }$$

在 rank three、unimodular 且 $$\lambda>1$$ 时，另外两个 eigenvalues 的乘积模为
$$\lambda^{-1}$$。有两个分支。

### 分支 A：只有一个 expanding eigenvalue

若除 Perron root 外没有 modulus $$>1$$ 的 eigenvalue，又要避免全部 secondary
modes 衰减，就必须出现 real rational root

$$\varepsilon=\pm1.$$

于是 characteristic polynomial 可约为

$$\boxed{ \chi_M(x) = (x-\varepsilon) (x^2-Tx+\delta), \qquad \varepsilon,\delta\in\{1,-1\}. }$$

### 分支 B：第二个 expanding eigenvalue

一般 rank-three unit 也可能满足

$$1<|\nu_2|<\lambda, \qquad |\nu_3|<1.$$

它可以来自 irreducible cubic spectrum。因此 neutral $$\pm1$$ 类只是

$$\boxed{ \text{one-expanding-mode rank three 的最小 rational escape，} }$$

不是全部 rank-three fixed substitutions 的唯一可能性。

## 11. Neutral tied tracks 与 parity lift

设 nonzero integer row $$d$$ 满足

$$dM=\varepsilon d, \qquad \varepsilon\in\{1,-1\}.$$

若

$$\boxed{ \ell_jM^q-\ell_i=md }$$

则两个 tracks Perron-tied，而

$$\begin{aligned} g_{k+q,j}-g_{k,i} &= (\ell_jM^q-\ell_i)M^kV_0\\ &= m\varepsilon^kdV_0. \end{aligned}$$

当 $$\varepsilon=1$$，difference 是固定 nonzero integer，可以给出永不重合的
严格 parent。若 $$\varepsilon=-1$$，difference 随 parity 交替；正确接口是令

$$N=M^2$$

并把每个 form 拆成 $$\ell_i$$ 和 $$\ell_iM$$ 两个 phase types。在 $$N$$-dynamics
下 neutral eigenvalue 变成 $$+1$$，两种 parity 的 order 可分别认证。

## 12. Neutral-rank-three exact search

工具的 neutral-rank-three 模式只枚举：

1. primitive nonnegative unimodular $$3\times3$$ matrices；
2. characteristic polynomial 含 $$x-1$$ 或 $$x+1$$；
3. 剩余 factor 为 real quadratic Perron unit；
4. exact integer neutral eigenrow；
5. nonnegative primitive bounded forms；
6. $$\varepsilon=-1$$ 的 exact parity lift；
7. exact cone、integer lattice 与 bounded row-monoid filters。

搜索器不使用 floating point、SMT 或 numerical eigensolver。当前 parent-order
rule 是保守充分条件：tied difference 必须在 $$+1$$ neutral eigenspace 且在
$$V_0$$ 上为正；non-tied difference 只接受 componentwise nonnegative row。
因此 finite exhaustion 不覆盖更一般 eventual-order certificates。

## 13. 第一个 neutral-mode 有限窗口

为避免 symmetric vector 把常见 neutral rows 消成零，取

$$V_0=(1,2,3).$$

有限 category 为

$$M_{ab}\in\{0,1\}, \qquad b=3, \qquad 0\le(\ell_i)_a\le2,$$

forms primitive、base gaps distinct 且最小为 $$1$$，并取

$$q\in\{-1,0,1,2\}, \qquad a\le5.$$

精确结果：

    status                              exhausted_without_local_neutral_track_candidate
    reducible primitive matrices       12
    epsilon=+1 matrices                  3
    epsilon=-1 matrices                  9
    normalized base-form tuples      1,716
    phase-lifted distinct tuples      1,128
    local orbit-duplicate rejects       268
    tuples without tied edges           469
    children reaching filters           391
    cone rejects                        391
    lattice rejects                       0
    quotient rejects                      0
    local candidates                      0
    UNKNOWN                               0

$$\boxed{ 391/391 \text{ 个 checked children cone-fail。} }$$

这提示 neutral convex obstruction 可能继续存在，但不能外推为 neutral-mode
no-go。结果没有覆盖更大或 signed matrices/forms、更一般 $$V_0$$、更宽 offsets、
$$a>5$$、非 componentwise 的 eventual order、bottom completion、第二 expanding
mode、rank four 或 varying substitutions。没有 local candidate，因此没有进入
第 59 篇 actual quotient audit。

## 14. Prior-art 与声明边界

二阶线性递推、quadratic units、Perron decomposition、weighted maximum
principles、rational neutral eigenmodes、parity lifts 和 determinantal-divisor
lattice tests 都是经典工具。本篇不主张这些一般理论是新的。

项目内新增组合是：

- 用 Perron amplitude phase 修正第 63 篇 projective coordinate；
- 把任意 interlaced positive representation 化为 weighted convex inequality；
- 证明 rank-two Perron tie 必成 eventual integer duplicate；
- 封口全部 fixed finite-type rank-two interlaced witness substitutions；
- 把最小 one-expanding rank-three escape 压缩为 neutral tied tracks；
- 为 $$\varepsilon=-1$$ 建立 parity-lifted exact search interface。

当前没有完成针对同一 Shellsort application 的广泛专门文献检索。本篇不能推出：

- 所有 rank-three substitutions 不存在；
- neutral-mode motifs 一般不可能；
- fixed substitutions 已经全部排除；
- 第二 expanding eigenmode 只能在 rank four 出现；
- varying $$M_k$$ 或 S-adic systems 已经必要；
- 已经构造 worst-case $$O(n\log n)$$ Shellsort。

## 15. 复现

语法检查：

    python -m py_compile tools\shell_sort_weighted_projective_neutral_motifs.py

rank-two weighted diagnostic：

    python -B tools\shell_sort_weighted_projective_neutral_motifs.py --mode rank-two-weighted --matrix-bound 2 --forms 3 --form-bound 5 --offsets=-1,0,1,2 --max-a 6

neutral-rank-three search：

    python -B tools\shell_sort_weighted_projective_neutral_motifs.py --mode neutral-rank-three --matrix-bound 1 --forms 3 --form-bound 2 --initial-vector-rank-three 1,2,3 --offsets=-1,0,1,2 --max-a 5 --max-output 5

全部输出必须满足：

    unknown_instances = 0
    integer_self_tests = passed

若出现 exact_local_neutral_track_candidate，必须立即停止 enumeration，并依次：

1. 独立核验每条 row identity；
2. 检查 configured window 外的 orbit duplicates；
3. 证明全部 eventual parent orders；
4. 构造 parity-aware bottom completion；
5. 生成实际 gaps 并全局排序；
6. 用第 59 篇 checker 审计多个 $$n$$-truncations；
7. 最后应用第 63 篇 generalized truncation theorem。

## 16. 结论与下一步

本篇把 fixed finite-type rank-two category 全部封口：

$$\boxed{ \text{Perron displacement weighting} + \text{positive-representation convexity} + \text{tie-or-duplicate} \Longrightarrow \text{rank-two interlaced no-go}. }$$

因此不应再扩大第 63 篇 rank-two coefficient 或 offset boxes。

当前最小、机制明确的 one-expanding fixed-substitution candidate 是

$$\boxed{ \text{rank-three quadratic Perron growth} + \text{rational neutral mode }\varepsilon=\pm1 + \text{Perron-tied tracks}. }$$

第一个精确窗口没有 local candidate，且 391 个进入 filters 的 children 全部
cone-fail。下一步应先分析这些 tied-track cone failures，判断是否存在保留 neutral
coordinate 的第二个 weighted convex invariant。若该 invariant 失败，再放宽
eventual-order certificate 和 signed forms。

另一条必须并列保留的 fixed rank-three 分支是 second-expanding spectrum；它不能
被误推迟到 rank four。只有 neutral branch 与 second-expanding branch 都获得一般
no-go 后，才有理由转向 varying substitutions 或 S-adic systems。

### 第 65 篇后续状态

第 65 篇把本篇的单-mode weight 沿完整 eigenbasis 做 nested lexicographic
maximum，证明所有 fixed finite-type diagonalizable strict-Perron substitutions
都不可能。rank-three integer unimodular characteristic polynomial 在相关假设下
自动无重根，所以 neutral、second-expanding 和 complex-secondary 三阶分支已经
一次封口，不再需要任何 rank-three coefficient-box search。

该升级尚未覆盖 defective/Jordan matrices；Jordan powers 含 offset-dependent
triangular shear，不能只凭 invariant flag 就宣称同一 proof 完成。因此 S-adic
systems 尚未被证明为唯一剩余方向。
