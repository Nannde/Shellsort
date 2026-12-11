# Jordan fiber Lyapunov no-go 与 strategy checkpoint

第 65 篇用完整 eigenbasis 上的 lexicographic spectral maximum principle 排除了
全部 diagonalizable fixed finite-type substitutions，但明确留下 defective/Jordan
边界。本篇证明 Jordan shear 也不能提供逃逸：nilpotent polynomial shear 可由
scale-dependent gauge 精确吸收，gauged parent transition 只依赖总 Perron
displacement，并由一个连续 Lyapunov norm 严格收缩。

主结论是：

$$\boxed{ \begin{aligned} &\text{fixed finite types、fixed }M\in GL_r(\mathbb Z)\text{、}\\ &\text{simple strict dominant real root、eventual strict parent order}\\ &\Longrightarrow \text{至少一个 type 没有任何 positive-multiple representation。} \end{aligned} }$$

这里不再要求 $$M$$ 可对角化。因此，在 simple strict-Perron 范畴内，fixed
finite-type consecutive-witness substitution 主线到此封口；继续扩大 rank、matrix
entries、forms、offsets 或 Jordan coefficient boxes 都不会改变结论。

这个 no-go 仍不是 $$O(n\log n)$$ Shellsort 的不存在性定理。它只排除了第 60 篇
提出的 stationary、bounded-defect、fixed-linear-substitution 充分构造。第 57 篇
更宽的 weighted hole-mass certificate 仍完全开放。

## 1. Fixed substitution setup

令

$$M\in GL_r(\mathbb Z)$$

有 simple strict dominant real eigenvalue

$$\lambda>1, \qquad |\nu|<\lambda$$

对每个 non-Perron eigenvalue $$\nu$$ 成立。取 Perron right eigenvector $$v_0$$
与 left eigenrow $$\varphi_0$$，规范化为

$$Mv_0=\lambda v_0, \qquad \varphi_0M=\lambda\varphi_0, \qquad \varphi_0v_0=1.$$

固定 initial state $$V_0$$，假设

$$\varphi_0V_0>0.$$

对 finite nonzero integer forms

$$\ell_1,\ldots,\ell_b\in\mathbb Z^r$$

定义 gap tracks

$$g_{k,i}=\ell_iM^kV_0$$

和 Perron row coefficients

$$\alpha_i=\ell_iv_0.$$

假设每条 track 最终具有正 Perron leading term；调整 $$v_0$$ 方向后可写成

$$\boxed{\alpha_i>0.}$$

parent type $$e=(j,q)$$ 对应 integer row

$$p_e=\ell_jM^q, \qquad q\in\mathbb Z.$$

负 $$q$$ 合法，因为 $$M^{-1}\in GL_r(\mathbb Z)$$。每条允许用于 witness 的
parent edge 都假设对充分大的合法 $$k$$ 满足

$$p_eM^kV_0>\ell_iM^kV_0.$$

与第 64、65 篇一样，定义

$$s_i=\log_\lambda\alpha_i$$

及 Perron displacement

$$\boxed{ \delta_e = q+s_j-s_i = \log_\lambda \frac{\lambda^q\alpha_j}{\alpha_i}. }$$

eventual strict parent order 必然给出

$$\boxed{\delta_e\ge0.}$$

因为 $$\delta_e<0$$ 时，parent 的 Perron leading coefficient 严格小于 child，
而全部 non-Perron Jordan terms 至多是 polynomial-in-$$k$$ 乘以模小于
$$\lambda$$ 的指数项，不可能改变最终符号。

## 2. Jordan coordinate convention

在 complexified row space 上考虑右作用

$$\mathcal R(p)=pM.$$

除 Perron 一维块外，把 $$\mathcal R$$ 分解为 Jordan blocks。对 block $$b$$
选择列式 coordinate map

$$\Psi_b:(\mathbb C^r)^*\longrightarrow\mathbb C^{d_b}$$

使

$$\boxed{ \Psi_b(pM)=J_b\Psi_b(p). }$$

这个约定很重要：fiber vectors 是列向量，所以后面的 Lyapunov 方程为
$$B_b^*P_b+P_bB_b=-I$$。若改用行向量，矩阵顺序和 Lyapunov 方程都要转置。

写

$$J_b=\nu_b(I+R_b),$$

其中 $$R_b$$ nilpotent。由于 $$M$$ 可逆，$$\nu_b\ne0$$。定义有限多项式

$$\boxed{ N_b=\log(I+R_b) = R_b-\frac{R_b^2}{2}+\frac{R_b^3}{3}-\cdots. }$$

级数在 degree $$d_b-1$$ 前终止，并且

$$I+R_b=e^{N_b}.$$

所以对全部整数 $$q$$，包括负整数，

$$\boxed{ J_b^q=\nu_b^qe^{qN_b}. }$$

这把 $$q\nu^{q-1}$$、$$\binom q2\nu^{q-2}$$ 等 triangular shear 精确合并为
一个 nilpotent exponential，而不是把它们视为误差项。

## 3. Scale-dependent Jordan fiber gauge

定义 block coefficient 与 Perron-normalized fiber：

$$\beta_{b,i}=\Psi_b(\ell_i), \qquad z_{b,i}=\frac{\beta_{b,i}}{\alpha_i}.$$

再令

$$\kappa_b=\frac{|\nu_b|}{\lambda}<1$$

并定义 gauged coordinate

$$\boxed{ U_{b,i} = \kappa_b^{-s_i}e^{-s_iN_b}z_{b,i}. }$$

实数次 $$e^{-s_iN_b}$$ 仍是有限 matrix polynomial，所以这里不存在 logarithm
branch 问题。complex phase 只来自 $$\nu_b/|\nu_b|$$。

parent normalized fiber 为

$$\frac{\Psi_b(p_e)}{\lambda^{q_e}\alpha_{j_e}} = \left(\frac{\nu_b}{\lambda}\right)^{q_e} e^{q_eN_b}z_{b,j_e}.$$

把它放入 child $$i$$ 的 gauge，利用全部 matrices 都是 $$N_b$$ 的多项式而可交换，
得到

$$\begin{aligned} &\kappa_b^{-s_i}e^{-s_iN_b} \left(\frac{\nu_b}{\lambda}\right)^{q_e} e^{q_eN_b}z_{b,j_e}\\ &\qquad= \left(\frac{\nu_b}{|\nu_b|}\right)^{q_e} \kappa_b^{q_e+s_{j_e}-s_i} e^{(q_e+s_{j_e}-s_i)N_b}U_{b,j_e}. \end{aligned}$$

定义

$$\boxed{ B_b=(\log\kappa_b)I+N_b. }$$

则 parent transition 的精确形式是

$$\boxed{ U_{b,j_e,q_e}^{(i)} = \omega_{b,e}e^{\delta_eB_b}U_{b,j_e}, \qquad \omega_{b,e} = \left(\frac{\nu_b}{|\nu_b|}\right)^{q_e}, \quad |\omega_{b,e}|=1. }$$

关键点是：nominal offset $$q_e$$、form amplitude $$s_j-s_i$$、spectral
contraction 与 Jordan shear 已全部压缩进同一个实参数 $$\delta_e$$。

## 4. Continuous Lyapunov norm

因为 $$N_b$$ nilpotent，$$B_b$$ 的全部 eigenvalues 都等于

$$\log\kappa_b<0.$$

所以 $$B_b$$ 是 Hurwitz。可直接定义

$$\boxed{ P_b = \int_0^\infty e^{tB_b^*}e^{tB_b}\,dt. }$$

积分收敛，$$P_b$$ Hermitian positive definite，并满足

$$\boxed{ B_b^*P_b+P_bB_b=-I. }$$

定义 Hilbert norm

$$\|u\|_{P_b}^2=u^*P_bu.$$

对 $$u(t)=e^{tB_b}u$$，

$$\frac{d}{dt}\|u(t)\|_{P_b}^2 = -u(t)^*u(t).$$

因此对非零 $$u$$：

$$\boxed{ t>0 \Longrightarrow \|e^{tB_b}u\|_{P_b}<\|u\|_{P_b}. }$$

而 $$t=0$$ 时 $$e^{tB_b}=I$$。单位 scalar phase $$\omega_{b,e}$$ 不改变
Hermitian norm。故每个 parent edge 获得与 diagonalizable 单 mode 完全相同的二分：

$$\delta_e>0 \Longrightarrow \text{严格 fiber 收缩}, \qquad \delta_e=0 \Longrightarrow \text{只剩单位 phase}.$$

## 5. Positive representation 与共同 convex weights

假设 child $$i$$ 有 positive-multiple row representation：

$$d\ell_i = \sum_e c_ep_e, \qquad d>0, \quad c_e\in\mathbb Z_{\ge0}.$$

只保留 $$c_e>0$$ 的 parents。投影到 Perron coordinate：

$$d\alpha_i = \sum_ec_e\lambda^{q_e}\alpha_{j_e}.$$

定义

$$\boxed{ \theta_e = \frac{c_e\lambda^{q_e}\alpha_{j_e}} {d\alpha_i}. }$$

则 $$\theta_e>0$$、$$\sum_e\theta_e=1$$。同一组 Perron weights 同时适用于
全部 Jordan blocks。对 representation 应用 block $$b$$ 的 child gauge，得到

$$\boxed{ U_{b,i} = \sum_e \theta_e\omega_{b,e}e^{\delta_eB_b}U_{b,j_e}. }$$

因此

$$\boxed{ \|U_{b,i}\|_{P_b} \le \sum_e\theta_e \|e^{\delta_eB_b}U_{b,j_e}\|_{P_b}. }$$

这正是第 65 篇 modewise convex identity 的 Jordan-block 版本；polynomial shear
已经不再出现在 inequality 中。

## 6. Nested block maximum principle

给 non-Perron Jordan blocks 固定任意顺序 $$b=1,\ldots,m$$，定义

$$W_{b,i}=\|U_{b,i}\|_{P_b}.$$

从

$$\mathcal I_0=\{1,\ldots,b\}$$

开始做 nested selection：若第 $$t$$ 个 block 的 $$W_{t,i}$$ 在当前 set 上全为
零，则不缩小 set；否则只保留其 maximizers。最终取

$$i_*\in\mathcal I_m.$$

至少有一个 active block。否则某个非零 integer form 只位于 Perron left
eigenline，从而给出 integer Perron eigenrow；这会使 $$\lambda$$ 为 rational
algebraic integer。unimodularity 又迫使 rational eigenvalue 为 $$\pm1$$，与
$$\lambda>1$$ 矛盾。

设 $$t_1$$ 是第一个 active block，并反设 $$i_*$$ 有 positive representation。
由 $$\delta_e\ge0$$、Lyapunov contraction 与 maximum 定义，

$$\begin{aligned} W_{t_1,i_*} &\le \sum_e\theta_e \|e^{\delta_eB_{t_1}}U_{t_1,j_e}\|_{P_{t_1}}\\ &\le \sum_e\theta_eW_{t_1,i_*}\\ &= W_{t_1,i_*}. \end{aligned}$$

首尾相等。由于 $$W_{t_1,i_*}>0$$ 且每个 $$\theta_e>0$$，每个实际使用的
parent 必须满足

$$\boxed{ \delta_e=0, \qquad W_{t_1,j_e}=W_{t_1,i_*}. }$$

Hilbert norm 的严格凸性与 triangle-equality condition 还强迫完整 vector alignment：

$$\boxed{ \omega_{t_1,e}U_{t_1,j_e}=U_{t_1,i_*}. }$$

所以全部 parent base types 落入第一 nested maximizer set。对下一 active block 重复
同一个 argument；已经得到的 $$\delta_e=0$$ 对全部 blocks 共用，而此前 block 的
alignment 保持不变。有限归纳后，每个 actual parent 在全部 Jordan blocks 上都与
child 对齐。

## 7. Equality 意味着 exact row duplicate

Perron tie $$\delta_e=0$$ 给出

$$\lambda^{q_e}\alpha_{j_e}=\alpha_{i_*}.$$

对每个 block，equality chain 说 parent 的 normalized fiber 在 child gauge 中等于
child fiber。由于 gauge 可逆，

$$\Psi_b(p_e)=\Psi_b(\ell_{i_*}) \qquad(1\le b\le m).$$

Perron coordinate 与全部 generalized Jordan coordinates 构成 complexified row
space 的完整坐标系，故

$$\boxed{ p_e=\ell_{i_*}. }$$

于是每个 actual parent track 都与 child track 恒等：

$$p_eM^kV_0=\ell_{i_*}M^kV_0$$

对全部合法 $$k$$ 成立。这与 witness parent 必须 eventually strictly larger
直接矛盾。

## 8. Fixed-substitution 总 no-go

### 定理 66.1：Jordan--fiber Lyapunov maximum principle

设：

1. $$M\in GL_r(\mathbb Z)$$ 有 simple strict dominant real eigenvalue
   $$\lambda>1$$；
2. initial Perron coefficient 为正；
3. finite nonzero integer forms 的 Perron row coefficients 全为正；
4. 每条合法 parent edge 对充分大的合法 levels 严格大于 child。

不要求 $$M$$ 可对角化。则至少有一个 type 不存在任何 positive-multiple row
representation。因此：

$$\boxed{ \text{不存在满足上述假设的 consecutive-multiple substitution motif。} }$$

定理与下列参数无关：

- rank 与 Jordan block sizes；
- matrix/form coefficient bounds；
- positive 或 negative offsets；
- complete blocks 或 arbitrary global interlacing；
- finite transients；
- parent support size；
- witness multiplier $$a$$ 与 $$a_{\max}$$。

它仍然依赖：fixed finite types、fixed $$M$$、simple strict dominant real root、
positive Perron coefficients 与 eventual strict parent order。

### 推论 66.2：bounded consecutive witnesses 不存在

若每个 type 都有

$$a_i\ell_i=\sum_ec_ep_e, \qquad (a_i+1)\ell_i=\sum_ec'_ep_e,$$

则第一条本身已经是 positive-multiple representation，与定理 66.1 矛盾。因此
不只 bounded $$a_i$$，任意正整数 $$a_i$$ 都不能救活 fixed substitution。

## 9. 一个真正 defective 的非空边界例子

这个扩展不是对空类的形式补丁。考虑

$$M= \begin{pmatrix} 2&1&0&0\\ 1&1&0&0\\ 0&0&1&1\\ 0&0&0&1 \end{pmatrix}.$$

则

$$\det M=1$$

且

$$\chi_M(x) =(x-1)^2(x^2-3x+1).$$

dominant root 为

$$\lambda=\frac{3+\sqrt5}{2}>1,$$

其余 roots 的模严格小于 $$\lambda$$，但 eigenvalue $$1$$ 的 algebraic
multiplicity 为 $$2$$、geometric multiplicity 为 $$1$$。第 65 篇不覆盖这个
matrix；定理 66.1 覆盖。

## 10. Eventually periodic words 的准确归约

若 varying matrices 最终以 period $$p$$ 周期，取一个周期乘积

$$P=M_{p-1}\cdots M_0.$$

把周期内 phase 扩展为有限 types 后，可把系统写成 fixed $$P$$ substitution。若
phase lift 后满足：

- $$P\in GL_r(\mathbb Z)$$；
- $$P$$ 有 simple strict dominant real root $$>1$$；
- Perron positivity 与 eventual strict parent order 保持；

则定理 66.1 排除该 schema，无论 $$P$$ 是否 defective。

所以可以安全写成：

$$\boxed{ \text{strict-Perron 范畴内的 eventually periodic finite-type words 不可行。} }$$

不能无条件写“所有 eventually periodic systems 已排除”。若 period product 没有
simple strict dominant real root，当前 argument 不适用。

## 11. Exact structural certificate

新增工具：

tools/shell_sort_jordan_fiber_certificate.py

SHA-256：

    6B213D9BD860AF050A4BF39CF34E852C51C5773DF7491D21CB4A9270AAE1A676

工具不是 coefficient-box search，也不是一般定理的证明。它用 exact SymPy
rational arithmetic 检查：

1. 对 Jordan sizes $$1,\ldots,5$$，有限 nilpotent logarithm 满足
$$e^{q\log(I+R)}=(I+R)^q$$
   对正、零、负整数 $$q$$ 全部成立；
2. 三组 rational scale phases 上，gauge shear 精确合并为
   $$e^{(q+s_j-s_i)N}$$；
3. 对 $$B=-2I+N$$，exact symmetric Lyapunov solution 满足
$$B^{\mathsf T}P+PB=-I$$
   且全部 leading principal minors 为正；
4. 上节 defective rank-four matrix 的 determinant、characteristic polynomial 与
   neutral eigenspace dimension。

标准运行输出：

    status                                  jordan_fiber_identity_certificate_passed
    blocks_checked                          5
    power_identities_checked                45
    negative_power_identities_checked       20
    gauge_identities_checked                15
    lyapunov_residual_failures              0
    positive_definite_failures              0
    unknown_instances                       0

有限检查只审计坐标方向、负幂、gauge group law 与 Lyapunov sign；定理 66.1 不依赖
block size $$5$$、decay rate $$2$$ 或 SymPy。

## 12. Fixed-substitution 主线的停止条件

第 61–66 篇依次排除了：

1. scalar affine quotient cycles 的 slope-gcd 逃逸；
2. complete-block finite substitutions；
3. arbitrary rank-two interlacing；
4. arbitrary-rank diagonalizable fixed substitutions；
5. arbitrary-rank defective fixed substitutions。

因此本篇后不再运行：

- rank-four 或更高 rank coefficient boxes；
- 特殊 Jordan matrix 枚举；
- 更宽 offset windows；
- 更多 fixed forms；
- 更长 eventually periodic words。

这些搜索至多产生定理 66.1 的有限实例，不可能产生合法 positive-witness motif。

## 13. Strategy checkpoint A：严格限定的 S-adic 问题

若继续 unweighted bounded-defect 路线，fixed/periodic linear self-similarity 已经不是
候选。自然剩余对象是 genuinely nonperiodic cocycle：

$$V_{k+1}=M_kV_k, \qquad M_k\in\mathcal M.$$

但下一步不应立即枚举 matrix words。一个有终止标准的第一个问题应是：若 finite
alphabet $$\mathcal M$$ 在共同 invariant cone 上存在共同 gauged fiber Lyapunov
norm，使每条 strict Perron-up edge 都统一收缩，是否能复用本篇 maximum principle
排除 bounded witnesses？

建议目标写成条件式 no-go：

$$\boxed{ \text{common contracting fiber norm} \Longrightarrow \text{finite-alphabet bounded-witness chain 不存在。} }$$

若成立，它会精确说明成功的 S-adic construction 必须让 projective/Oseledets
directions 或 fiber norms 随尺度发生本质变化。若没有 constructive local motif，
不继续扩大 word length。

## 14. Strategy checkpoint B：回到 weighted hole mass

第 57 篇其实给出了严格更宽、仍为逐输入 worst-case 的 certificate。对 prefix holes

$$\mathcal D_n(P;g) = \{d:1\le d\le\lfloor(n-1)/g\rfloor,\ dg\notin C_n(P)\}$$

定义

$$W_n(P;g) = \sum_{d\in\mathcal D_n(P;g)}(n-dg).$$

整条 schedule 的 weighted bound 为

$$\boxed{ \mathfrak W_n(w) = \sum_j \left(W_n(P_{j-1};h_j)+n-h_j\right), }$$

并且逐输入

$$\boxed{ C_{\mathrm{cmp},w}(x) \le \mathfrak W_n(w) \le n\mathfrak C_n(w). }$$

所以得到 worst-case $$O(n\log n)$$ 真正只需

$$\boxed{ \mathfrak W_n(w_n)=O(n\log n), }$$

而不需要

$$p+\sum_j\Delta_j=O(\log n).$$

这允许很多 holes，只要它们靠近 cutoff、物理 pair mass $$n-dg$$ 小，或 prefix
结构能给出比逐 hole 全付费更细的 deterministic/spectral 控制。定理 66.1 排除的
是 stationary bounded-consecutive-witness construction，不排除 weighted
certificate。

## 15. 止损规则与推荐主线

后续采用明确停止规则：

1. 本篇完成 Jordan/fixed-$$M$$ 总封口；
2. 若继续 S-adic，只做一次“common Lyapunov norm no-go 与最小
   potential-breaking word”的严格问题；
3. 若没有 constructive local motif，暂停 bounded-witness 主线；
4. 回到 $$\mathfrak W_n$$，寻找允许
   $$\sum_j\Delta_j\gg\log n$$ 但 weighted mass 仍为 $$O(n\log n)$$ 的 schedule；
5. 只有出现可递归提升的正结构后，才恢复更大的机器搜索。

从主目标的建设性距离看，weighted hole mass 比无限扩张 S-adic word search 更适合
成为下一主线。S-adic common-norm 问题可作为最后一个边界清晰的 no-go，而不应
开启另一串无终止标准的反例分类。

## 16. Prior-art 与声明边界

Jordan normal form、nilpotent logarithm、unipotent integer powers、Hurwitz
operators、连续 Lyapunov 方程、Hermitian norm 的严格凸性和 periodic phase lift 都是
经典线性代数／动力系统工具。本篇不主张这些一般工具是新的。

项目内新增组合是：

- 用 Perron scale phase 同时 gauge 掉 Jordan shear 与 spectral contraction；
- 把 arbitrary-offset parent transition 化为 $$e^{\delta B}$$；
- 用共同 convex weights 沿全部 Jordan blocks 做 nested equality induction；
- 从 exact row duplicate 得到 arbitrary-rank defective fixed-substitution no-go；
- 把 fixed-state 搜索正式设为终止，并分离 S-adic 与 weighted certificate 两条路线。

本篇不能推出：

- $$O(n\log n)$$ Shellsort 不存在；
- closure bridge 无法达到 $$O(n\log n)$$；
- unweighted certificate 必须是 $$\Omega(\log^2n)$$；
- weighted hole-mass certificate 不可能；
- 没有 simple strict dominant root 的 fixed/periodic systems 已排除；
- infinite type sets 已排除；
- genuinely nonperiodic S-adic motif 存在；
- 已经构造出任何新的渐近最优 gap family。

## 17. 复现

语法检查：

    python -m py_compile tools\shell_sort_jordan_fiber_certificate.py

exact structural certificate：

    python -B tools\shell_sort_jordan_fiber_certificate.py --max-block-size 5 --decay-rate 2 --power-radius 4 --max-output 2

输出必须满足：

    status = jordan_fiber_identity_certificate_passed
    lyapunov_residual_failures = 0
    positive_definite_failures = 0
    unknown_instances = 0

## 18. 结论

Jordan shear 的准确结论是：

$$\boxed{ J^q=\nu^qe^{qN} \quad\xrightarrow{\text{scale gauge}}\quad e^{\delta((\log\kappa)I+N)} \quad\xrightarrow{\text{Lyapunov norm}}\quad \text{strict contraction unless }\delta=0. }$$

沿全部 Jordan blocks 逐层取等后，唯一可能的 parents 是 exact duplicate rows，
因而不能严格大于 child。fixed finite-type、simple strict-Perron substitution 范式
由此完整结束。

战略上，这不是正构造的进展，而是一次必要止损：继续固定矩阵搜索已无意义。下一
步若做 no-go，只应做一个范围严格的 S-adic common-norm 问题；从建设性主线看，
更值得回到第 57 篇的 weighted hole mass，放弃“每趟 bounded holes”这个已经显得
过强的充分条件。

## 第 67 篇后续状态

第 67 篇已执行本篇提出的 weighted-route 检查点。令

$$\mathcal E_{M,\xi}(Q) = \frac1{M+\xi} \sum_{\substack{1\le d\le M\\ d\notin Q}}(M+\xi-d).$$

利用 Apéry residues 证明：若 $$c(Q)>M$$，则

$$\mathcal E_{M,\xi}(Q) \ge \sqrt{M/8}-\frac12;$$

若 $$c(Q)\le M$$，则

$$\frac1{16}\mathrm{genus}(Q) \le \mathcal E_{M,\xi}(Q) \le \mathrm{genus}(Q).$$

所以 deep cutoff 的 stationary $$O(1)$$-energy pass 仍强迫 bounded genus 与
bounded consecutive witnesses，不能逃离本篇 fixed-substitution no-go。weighted
route 真正剩余的自由已压缩为 nonstationary amortization 与 sparse energy spikes；
后续不应回到 fixed/S-adic coefficient boxes。
