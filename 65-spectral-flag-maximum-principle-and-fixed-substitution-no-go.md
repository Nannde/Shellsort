# Spectral lexicographic maximum principle 与 fixed-substitution no-go

第 64 篇用单个 stable mode 的 scale-weighted potential 排除了全部 rank-two
interlaced substitutions，并指出 rank three 仍可能通过 neutral 或 second-expanding
mode 保持 Perron-leading ties。

本篇证明这些并不是独立逃逸。若 fixed matrix 在 $$\mathbb C$$ 上可对角化，则可对
全部 non-Perron spectral coordinates 依次应用同一个 maximum principle。第一层
取等强迫 Perron scale tie 和第一 spectral coordinate tie；在这些 types 中继续
最大化第二 coordinate，再强迫第二 coordinate tie。有限次后，每个实际使用的
parent 与 child 在完整 eigenbasis 上相同，故 rows 本身相同，与严格 parent order
矛盾。

主结论是：

$$\boxed{ \begin{aligned} &\text{fixed finite types、fixed diagonalizable }M\text{、}\\ &\text{simple strict Perron root、eventual strict parent order}\\ &\Longrightarrow \text{至少一个 type 没有任何正倍数 representation。} \end{aligned} }$$

因此不存在相应 consecutive-multiple additive-chain motif。

所有满足上述 Perron 假设的 rank-three integer unimodular matrices 自动具有
simple spectrum，所以全部 rank-three fixed finite-type interlacing 同时封口：
neutral $$+1$$、neutral $$-1$$、second-expanding real roots 和 complex secondary
pairs 都不再需要分别搜索。

本篇没有把结论无条件扩展到 defective/Jordan matrices。invariant flag 虽然存在，
但 generalized coordinates 在 $$M^q$$ 下含依赖 $$q$$ 的 triangular translation；
逐 quotient 的绝对值 maximum 还需要新的校正项。最终周期 matrix word 也只有在
period product 满足同一 diagonalizable strict-Perron 假设时才被本篇覆盖。因此
“全部 fixed $$M$$ 已排除”与“必须进入 S-adic”仍不能无条件声称。

## 1. Spectral setup

设

$$M\in GL_r(\mathbb Z)$$

在 $$\mathbb C$$ 上可对角化，并有 simple strict dominant real eigenvalue
$$\lambda>1$$。取 right eigenbasis

$$Mv_0=\lambda v_0, \qquad Mv_m=\nu_m v_m \quad(1\le m\le r-1),$$

其中

$$|\nu_m|<\lambda.$$

取 Perron left eigenrow $$\varphi_0$$，规范化为

$$\varphi_0v_0=1.$$

固定 integer initial state $$V_0$$，假设

$$\varphi_0V_0>0.$$

对 finite nonzero integer forms

$$\ell_1,\ldots,\ell_b\in\mathbb Z^r$$

定义 spectral row coefficients

$$\boxed{ \alpha_i=\ell_iv_0, \qquad \beta_{m,i}=\ell_iv_m. }$$

假设每个 gap track

$$g_{k,i}=\ell_iM^kV_0$$

最终具有 positive Perron leading term。因此可选择 $$v_0$$ 的方向，使

$$\alpha_i>0 \qquad(1\le i\le b).$$

这里使用 row 在 right eigenbasis 上的 coefficients，而不是只记录一个
$$V_0$$ 产生的 scalar sequence amplitudes。完整 eigenbasis 最终会把 spectral
equality 升级为 row equality。

## 2. Parent types 与 Perron displacement

parent type $$e=(j,q)$$ 对应

$$p_e=\ell_jM^q, \qquad q\in\mathbb Z.$$

由于 $$M$$ unimodular，负 $$q$$ 时 $$p_e$$ 仍为 integer row。其 coefficients 为

$$\alpha(p_e)=\lambda^q\alpha_j, \qquad \beta_m(p_e)=\nu_m^q\beta_{m,j}.$$

定义

$$s_i=\log_\lambda\alpha_i$$

及 edge displacement

$$\boxed{ \delta_e = q+s_j-s_i = \log_\lambda \frac{\lambda^q\alpha_j}{\alpha_i}. }$$

若 parent 在真实 gap order 中对充分大的合法 $$k$$ 严格大于 child，则

$$\boxed{\delta_e\ge0.}$$

否则负 Perron coefficient difference 乘以共同正系数
$$\varphi_0V_0$$ 后最终支配全部 secondary modes，强迫 parent 小于 child。

## 3. Modewise weighted coordinates

对 $$m\ge1$$，定义

$$\kappa_m = \left|\frac{\nu_m}{\lambda}\right| <1, \qquad z_{m,i} = \frac{\beta_{m,i}}{\alpha_i}.$$

再定义

$$\boxed{ Y_{m,i} = \kappa_m^{-s_i}z_{m,i}, \qquad W_{m,i}=|Y_{m,i}|. }$$

若 $$\nu_m=|\nu_m|e^{\mathrm i\phi_m}$$，则 parent type $$e=(j,q)$$ 在 child
$$i$$ 的 normalization 下满足

$$\begin{aligned} \kappa_m^{-s_i} \left(\frac{\nu_m}{\lambda}\right)^qz_{m,j} &= \kappa_m^{q+s_j-s_i} e^{\mathrm iq\phi_m} Y_{m,j}\\ &= \boxed{ \kappa_m^{\delta_e} e^{\mathrm iq\phi_m} Y_{m,j}. } \end{aligned}$$

所以 $$\delta_e>0$$ 时每个 non-Perron coordinate 都严格收缩；
$$\delta_e=0$$ 时只剩 eigenvalue phase rotation。

## 4. Positive representation 的共同 convex weights

假设 child $$i$$ 有 representation

$$d\ell_i = \sum_e c_ep_e, \qquad d>0, \quad c_e\in\mathbb Z_{\ge0}.$$

只保留 $$c_e>0$$ 的 parents。投影到 Perron eigenvector：

$$d\alpha_i = \sum_e c_e\lambda^{q_e}\alpha_{j_e}.$$

定义

$$\boxed{ \theta_e = \frac{c_e\lambda^{q_e}\alpha_{j_e}} {d\alpha_i}. }$$

则 $$\theta_e>0$$ 且 $$\sum_e\theta_e=1$$。关键是同一组 weights 同时适用于
全部 modes：

$$\boxed{ Y_{m,i} = \sum_e \theta_e \kappa_m^{\delta_e} e^{\mathrm iq_e\phi_m} Y_{m,j_e}. }$$

因此

$$\boxed{ W_{m,i} \le \sum_e \theta_e \kappa_m^{\delta_e} W_{m,j_e}. }$$

## 5. Lexicographic type selection

固定 non-Perron modes 的任意顺序。初始令

$$\mathcal I_0=\{1,\ldots,b\}.$$

依次处理 modes $$m=1,\ldots,r-1$$：

- 若 $$W_{m,i}=0$$ 对全部 $$i\in\mathcal I_{m-1}$$ 成立，令
  $$\mathcal I_m=\mathcal I_{m-1}$$；
- 否则令
$$\mathcal I_m = \mathrm{arg}\,\max_{i\in\mathcal I_{m-1}}W_{m,i}.$$

最后选择

$$i_*\in\mathcal I_{r-1}.$$

至少有一个 active mode。否则 integer form $$\ell_{i_*}$$ 的全部 non-Perron
coefficients 都为零，它就是 Perron left eigenrow：

$$\ell_{i_*}M=\lambda\ell_{i_*}.$$

由非零 integer coordinate 得 $$\lambda\in\mathbb Q$$。有理 algebraic integer
为 integer，而 unimodularity 强迫 rational eigenvalue 为 $$\pm1$$，与
$$\lambda>1$$ 矛盾。

## 6. 第一 active mode 强迫 Perron tie

假设所选 child $$i_*$$ 有 positive representation。令 $$m_1$$ 是第一个 active
mode。由 nested maximum 和 $$\delta_e\ge0$$，

$$\begin{aligned} W_{m_1,i_*} &\le \sum_e\theta_e \kappa_{m_1}^{\delta_e} W_{m_1,j_e}\\ &\le \sum_e\theta_eW_{m_1,i_*}\\ &= W_{m_1,i_*}. \end{aligned}$$

首尾相等，全部中间 inequalities 都取等。因为 $$\theta_e>0$$，每个实际使用的
parent 满足

$$\boxed{ \delta_e=0, \qquad W_{m_1,j_e}=W_{m_1,i_*}. }$$

complex triangle equality 还强迫完整 phase alignment：

$$\boxed{ \left(\frac{\nu_{m_1}}{\lambda}\right)^{q_e} z_{m_1,j_e} = z_{m_1,i_*}. }$$

所以每个 parent base type 都进入第一 nested maximum set。

## 7. 沿全部 modes 归纳

假设已证明每个实际 parent：

1. 满足 $$\delta_e=0$$；
2. base type 属于当前 nested set；
3. 在所有已处理 coordinates 上与 child 完全一致。

若下一 mode 在该 set 上恒为零，则 child 与全部 parent base types 的 coordinate
都为零。若下一 mode active，则同样的 equality chain 强迫

$$W_{m,j_e}=W_{m,i_*}$$

和

$$\boxed{ \left(\frac{\nu_m}{\lambda}\right)^{q_e} z_{m,j_e} = z_{m,i_*}. }$$

有限归纳后，对每个 actual parent $$p_e=\ell_{j_e}M^{q_e}$$，

$$\lambda^{q_e}\alpha_{j_e}=\alpha_{i_*}$$

且对全部 $$m\ge1$$，

$$\nu_m^{q_e}\beta_{m,j_e}=\beta_{m,i_*}.$$

所以

$$p_ev_m=\ell_{i_*}v_m \qquad(0\le m\le r-1).$$

right eigenvectors 构成 basis，故

$$\boxed{p_e=\ell_{i_*}.}$$

每个实际 parent row 都与 child row 相同，与 eventual strict parent order
矛盾。

## 8. Diagonalizable fixed-substitution no-go

### 定理 65.1：lexicographic spectral maximum principle

设：

1. $$M\in GL_r(\mathbb Z)$$ 在 $$\mathbb C$$ 上可对角化；
2. $$M$$ 有 simple strict dominant real eigenvalue $$\lambda>1$$；
3. $$\varphi_0V_0>0$$；
4. finite integer forms 的 Perron coefficients 全为正；
5. 每条合法 parent edge 对充分大的合法 levels 严格大于 child。

则至少有一个 type 不存在任何 positive-multiple row representation。因此：

$$\boxed{ \text{不存在满足上述假设的 consecutive-multiple substitution motif。} }$$

定理与 rank、coefficient bounds、offset signs、finite transients、interlacing、
parent support size、$$a_{\max}$$ 和 allowed-offset universe 无关。它仍依赖 fixed
finite types、fixed diagonalizable $$M$$、simple strict Perron root 与 eventual
strict parent order。

## 9. Neutral potential 是第一层特例

对 spectrum

$$\lambda>1, \qquad \varepsilon\in\{1,-1\}, \qquad |\mu|<1,$$

设 neutral coefficient 为 $$\gamma_i$$。此时

$$\kappa_\varepsilon=\lambda^{-1}$$

且

$$\begin{aligned} W_{\varepsilon,i} &= \kappa_\varepsilon^{-s_i} \left|\frac{\gamma_i}{\alpha_i}\right|\\ &= \boxed{|\gamma_i|}. \end{aligned}$$

第一层 equality 强迫

$$\delta_e=0, \qquad \boxed{ \varepsilon^{q_e}\gamma_{j_e}=\gamma_i. }$$

第二 stable coordinate 再取等后，全部三个 modes 相同，故 parent row 等于 child
row。这解析解释第 64 篇的 neutral tied-track cone failures。

## 10. Second-expanding 与 complex modes

若

$$\lambda>|\nu_2|>1, \qquad |\nu_3|<1,$$

则第二 mode potential 为

$$\boxed{ W_{2,i} = \left|\frac{\nu_2}{\lambda}\right|^{-s_i} \left|\frac{\beta_{2,i}}{\alpha_i}\right|. }$$

maximum equality 同样强迫 $$\delta_e=0$$ 和

$$\nu_2^{q_e}\beta_{2,j_e}=\beta_{2,i}.$$

再处理第三 mode 即得 duplicate。因此 second-expanding spectrum 不是独立逃逸。

若 $$\nu_m$$ 为 complex，proof 使用 complex triangle inequality；等号强迫完整
argument alignment。定理不要求 spectrum 全实。

## 11. Rank three 自动可对角化

### 引理 65.2：rank-three simple-spectrum lemma

设 $$M\in GL_3(\mathbb Z)$$ 有 simple strict dominant eigenvalue
$$\lambda>1$$。则 characteristic polynomial 没有重根。

若重根 $$\rho$$ 非有理，其最小多项式 degree 至少为 $$2$$，而重根要求最小多项式
平方整除 cubic characteristic polynomial，degree 至少为 $$4$$，矛盾。

所以重根只能是 rational algebraic integer，即 integer。由 determinant
$$\pm1$$，只能有

$$\rho=\pm1.$$

若 spectrum 为 $$\rho,\rho,\lambda$$，则

$$\det M=\rho^2\lambda=\lambda,$$

与 $$\det M=\pm1$$ 和 $$\lambda>1$$ 矛盾。故 spectrum simple，$$M$$ 在
$$\mathbb C$$ 上可对角化。`□`

### 推论 65.3：全部 rank-three fixed finite-type no-go

满足 simple strict Perron 假设的 integer unimodular rank-three substitutions
全部落入定理 65.1。因此一次排除：

- neutral $$+1$$；
- neutral $$-1$$ 与 parity lift；
- irreducible cubic second-expanding spectrum；
- real 或 complex secondary roots；
- arbitrary rank-three interlacing、offsets、coefficients 和 finite transients。

所以不应继续运行任何 rank-three coefficient-box motif search。

## 12. Exact neutral spectral certificate

新增工具：

tools/shell_sort_spectral_flag_certificate.py

SHA-256：

    151436AE78F9E15E3F32F01749CBDAF27E74C318277F516AA6A49CED0A2CC629

它对第 64 篇 finite neutral category 构造两个 exact lexicographic weights。

第一层取 parity-lift 后的 primitive integer right neutral eigenvector：

$$\boxed{ U_i=|\ell_iv_\varepsilon|\in\mathbb Z_{\ge0}. }$$

若剩余 factor 为

$$x^2-Tx+\delta,$$

工具以 polynomial cross product 构造 right eigenvector $$v(x)$$，把
$$f_i(x)=\ell_iv(x)$$ 模 quadratic factor 约化成 linear polynomial，并取

$$\boxed{ S_i=|f_i(\lambda)f_i(\mu)|. }$$

由 $$\lambda+\mu=T$$、$$\lambda\mu=\delta$$，$$S_i$$ 是 exact rational。
整个 comparison 只使用 integers、Fractions 和 polynomial remainders，不使用
floating-point eigenvalue ordering。

## 13. 391 个 neutral tuples 的 certificate

有限 category 与第 64 篇一致：

$$M_{ab}\in\{0,1\}, \quad V_0=(1,2,3), \quad b=3, \quad 0\le(\ell_i)_a\le2, \quad q\in\{-1,0,1,2\}.$$

工具按 $$(U_i,S_i)$$ 选 lexicographic maximum child，再对其完整 parent set
执行 exact rational cone test。结果：

    status                             neutral_spectral_flag_certificate_passed
    matrices                          12
    epsilon=+1 matrices                3
    epsilon=-1 matrices                9
    base-form tuples                1,716
    phase-lifted tuples             1,128
    orbit-duplicate rejects           268
    tuples without tied edges         469
    lexicographic children            391
    lexicographic cone failures       391
    lexicographic cone violations       0
    UNKNOWN                             0

$$\boxed{ 391/391 \text{ 个 spectral-lexicographic children 全部 exact cone-fail。} }$$

这比“每个 tuple 的某个 child cone-fail”更贴近解析 proof；有限 certificate 仍不是
定理 65.1 的证明。

## 14. Jordan/spectral-flag 扩展的准确状态

任意 complex matrix 都可上三角化，stable hyperplane 上也存在 invariant complete
flag。但 defective 情形有一个不能忽略的技术项：在 Jordan coordinates 中，
$$M^q$$ 产生

$$q\nu^{q-1}, \quad \binom q2\nu^{q-2}, \quad\ldots$$

等 triangular translations。第一 quotient 取等会把 difference 压入下一 flag
layer，却不自动把下一层变成只乘 $$\nu^q$$ 的 typewise absolute-value potential。

因此本篇没有证明所有 defective fixed $$M$$ 都不可能。要完成 Jordan extension，
需要构造吸收 polynomial-in-$$q$$ shear 的 fiber potential，或证明 equality
conditions 先消掉全部 lower-chain translations。仅写出 invariant flag 不足以完成
证明。

## 15. Eventually periodic systems 的条件式归约

若 matrices 最终以 period $$p$$ 周期，令

$$P=M_{p-1}\cdots M_0.$$

把一个周期内的 phases 扩展成 finite types 后，可用 $$P$$ 作为 fixed
substitution。若 $$P$$ 是 integer unimodular、diagonalizable、具有 simple strict
Perron root，并满足 phase-lift 后的 positive/order 假设，则定理 65.1 排除该
eventually periodic schema。

若 $$P$$ defective 或没有 simple strict dominant root，本篇不能排除。因此不能
无条件写“所有 eventually periodic systems 都已排除”。

## 16. Prior-art 与声明边界

Spectral decomposition、complex triangle equality、lexicographic maxima、
square-free characteristic polynomials、Jordan flags 和 polynomial Jordan powers
都是经典线性代数。本篇不主张这些一般工具是新的。

项目内新增组合是：

- 把第 64 篇单 mode potential 迭代到完整 eigenbasis；
- 证明共同 convex weights 允许 nested equality analysis；
- 得到任意有限秩 diagonalizable fixed-substitution 的 no-go；
- 用 cubic repeated-root argument 自动封口全部 rank-three cases；
- 把 391 个 neutral failures 升级为 exact two-layer spectral certificates；
- 明确分离 diagonalizable theorem、未完成的 Jordan extension 与条件式 periodic
  reduction。

本篇不能推出：

- 所有 fixed matrices 已排除；
- defective/Jordan substitutions 不存在；
- 所有 eventually periodic words 已排除；
- genuinely nonperiodic S-adic dynamics 已被证明必要；
- infinite type sets 不可能；
- 已经构造 $$O(n\log n)$$ Shellsort。

## 17. 复现

语法检查：

    python -m py_compile tools\shell_sort_spectral_flag_certificate.py

exact neutral certificate：

    python -B tools\shell_sort_spectral_flag_certificate.py --matrix-bound 1 --forms 3 --form-bound 2 --initial-vector 1,2,3 --offsets=-1,0,1,2 --max-output 5

输出必须满足：

    status = neutral_spectral_flag_certificate_passed
    lexicographic_cone_violations = 0
    unknown_instances = 0
    integer_and_symbolic_self_tests = passed

工具使用 SymPy exact polynomial remainder 和 Rational arithmetic。一般定理不依赖
该有限计算或 SymPy。

## 18. 结论与下一步

本篇已经解析排除全部 diagonalizable fixed finite-type substitutions：

$$\boxed{ \text{modewise weighted convexity} + \text{lexicographic equality induction} \Longrightarrow \text{exact parent-row duplicate}. }$$

结合 cubic simple-spectrum lemma，全部 rank-three fixed finite-type interlacing
同时封口。neutral 与 second-expanding 不再是独立搜索线。

下一步不应扩大任何 rank-three matrix/form box。准确的剩余分支是：

1. defective fixed matrices：构造吸收 Jordan shear 的 flag/fiber potential；
2. period products 不满足 diagonalizable strict-Perron 假设的周期系统；
3. 只有这些固定／周期边界也被封口后，才正式转向 genuinely nonperiodic S-adic
   cocycles、Oseledets directions 与 joint projective contraction。

因此目前尚不能直接宣布 S-adic 是唯一剩余路线，但 fixed diagonalizable
substitution 范式已经完整结束。

## 第 66 篇后续状态

第 66 篇已用 scale-dependent Jordan fiber gauge 解决本篇保留的 defective
边界。对每个 block 写

$$J=\nu e^N, \qquad U_i=\kappa^{-s_i}e^{-s_iN}z_i,$$

则 offset parent 在 child gauge 中精确变为

$$\omega e^{\delta((\log\kappa)I+N)}U_j.$$

括号内 operator 为 Hurwitz，continuous Lyapunov norm 在 $$\delta>0$$ 时严格
收缩；沿全部 Jordan blocks 做 nested equality 后仍强迫 exact parent-row
duplicate。因此第 66 篇已把本篇定理从 diagonalizable $$M$$ 扩展到任意满足
simple strict-Perron 假设的 fixed $$M$$。本篇关于 Jordan 未完成的边界应以第 66
篇为准；没有 simple strict dominant root 的 fixed/periodic systems、S-adic
cocycles 与 weighted hole-mass certificates 仍未被排除。
