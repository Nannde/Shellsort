# §502 显式 rank–residue Green 势：对角最优、快速求值与原始 INPUT 精确均值

2026-10-16。Root 独立续 §§500–501。进一步解析最优 rank coupling，
证明它总能由同一个对角 pairing 达到，并给无 matching solver 的
闭式 Green/absolute-rank 表达式与 O(nlogn) exact arithmetic 求值。
得到真实 uniform-original INPUT 的精确势均值。实际 gap word
仍固定，比较与扫描费用另付。新增未 Lean。

### 1. 固定数量 HIGH sites 的能量最大者是均匀 residue counts

M 为2的幂，c_d=d^alpha，alpha>0，W_alpha=sum_(d<M)c_d(Pi_(2d)-Pi_d)。
对任意 real vector f，记 E_alpha(f)=<f,W_alpha f>。它作用于所有
dyadic divisor atoms；constant part 的能量为0。Abel 展开是

\[
 \mathcal E_\alpha(f)
   =c_{M/2}\|f\|^2-c_1\|\Pi_1f\|^2
      -\sum_{2\le d\le M/2}(c_d-c_{d/2})\|\Pi_df\|^2.
 \tag{502.1}
\]

对 f=1_S、|S|=t，前两项固定。每个 U_d=(d/M)sum_a count_a²，在
counts 的整数和固定时由各 class 相差至多1达到最小（将差>=2
的两项拉近平方和严格下降）。连续 t 个 physical sites 对所有
divisors 同时满足此 balanced 条件。因此对任意 rank interval
J，其 sorted 位置是连续区间，严格有

\[
 \mathcal E_\alpha(1_{\{i:x_i\in J\}})
       \le\mathcal E_\alpha(1_J).
 \tag{502.2}
\]

不要求当前 x 的实际 rank sites 连续。该论证对任意 nonnegative
nondecreasing divisor weights c 同样成立。

### 2. 最优 assignment 与 rank cover 的显式解

取 §500 的正储备 kernel P_alpha^(tau,sigma)(x)。两 rank basis
相减是 M 倍区间 indicator；target basis 的差是同样大小的 sorted
区间。用二次型 polarization 与 502.2，得到精确 deficit

\[
 \begin{split}
 2\mathcal P_\alpha^{\tau\sigma}
      -\mathcal P_\alpha^{\tau\tau}-\mathcal P_\alpha^{\sigma\sigma}
    &=M^2[\mathcal E_\alpha(1_{[\tau,\sigma)})
          -\mathcal E_\alpha(1_{\{i:\tau\le x_i<\sigma\}})]\ge0
       \qquad(\tau<\sigma).
 \end{split}
 \tag{502.3}
\]

所以任意 bijection rho 的 cost 不小于 diagonal sum，对角 pairing
总为最优。§501 的势因而有全 state 的闭式

\[
 \boxed{\quad
 \Phi_\alpha(x)=\frac1M\sum_{\tau=1}^M
                  \mathcal P_\alpha^{\tau\tau}(x),\qquad
 P_\alpha(v(x))-\Phi_\alpha(x)
    =\sum_{\tau<\sigma}
       [\mathcal E_\alpha(1_{[\tau,\sigma)})
        -\mathcal E_\alpha(1_{\{i:\tau\le x_i<\sigma\}})]\ge0.
 \quad}
 \tag{502.4}
\]

这把旧平均势与新势的差，精确解释为同一输入上全部 rank intervals
的 residue imbalance deficits；不会给各 interval 选不同输入。

还可把 §501 的 exact marginals 放宽成 rank cover：两份 ranks
tau<M 各需至少一次覆盖，boundary tau=M 不设 demand。任意这种
bipartite edge cover 仍支付全部 binary crossings，因为每个有效
cut 在左右两份都至少计一次。502.3 给 dual labels
u_tau=w_tau=P_kernel^(tau,tau)/2，boundary label0；它们非负且
u_tau+w_sigma<=P_kernel^(tau,sigma)。diagonal edges 正好达到该
dual 值。因此 coverage relaxation 的 minimum 仍等于 502.4。

**对 §501 的解释推进：**其 minimum 定义、Bellman drift、严格
优于旧平均势的实例都有效；现在证明无需实际动态求 optimizer，
可一直选 identity pairing。旧程序在 ties 中选出的其他最优解，
未来可失去最优性，解释了其正的 reoptimization savings；这些
savings 不证明 identity pairing 失去最优。不能继续把必须动态
求 assignment 当作该势的本质。cover 未进一步下降也不是仅凭
有限样本断言，而是本节的 primal/dual 闭式结论。

### 3. 不再需要配对器：O(nlogn) exact rank-charge 求值

任意 n 按 §499 固定 pad 到 dyadic M，positions[r] 为 rank r 的
位置。令 T_d=sum_tau K_d^(tau,tau)。由 §500 的 joint charges，
普通 Q=sum_i(x_i-i)²，得

\[
 T_d=M Q-\frac d M\sum_{\tau=1}^M\sum_{a<d}
          [(z_{\tau,a}^{(d)}(x))^2-(z_{\tau,a}^{(d)}(id))^2],
 \qquad
 \Phi_\alpha(x)=\frac1M\sum_{d<M}d^\alpha(T_d-T_{2d}).
 \tag{502.5}
\]

给定 d，一开始 tau=0 所有 sites 为 HIGH。每升一个 rank threshold，
只在 positions[tau-1] mod d 的 charge 中减去 M；sum z² 只需
一次 `M²-2M*z_old` 更新。初始化各 class 的 charge 用等差和，
所以求所有 tau 的 sum z² 用 O(M+d) operations，actual/target
各算一遍。全部 dyadic d 的合计 O(MlogM)=O(nlogn) exact arithmetic
operations，额外 memory O(M)。alpha 为固定正整数时可直接用
integer/Fraction，未用浮点拟合。

这只是势函数的高效 evaluation；不是把这个 evaluation 当作
排序 primitive，更不意味着 Shellsort 排序时间已是 O(nlogn)。
初始势、drift 支付与 actual gap scans 仍分开。

### 4. residue Laplacian 的 absolute-rank Green 表达式

W_alpha 是 complete residue graph 的 Laplacian。对 i<j，它的
正 edge weight 是

\[
 w_{ij}^{(\alpha)}=-[W_\alpha]_{ij}
   =\frac1M\left[1+\sum_{\substack{2\le d<M\\d\mid j-i}}
                d(d^\alpha-(d/2)^\alpha)\right]>0,
 \quad
 w_{ij}^{(1)}=\frac{2D(j-i)^2+1}{3M}.
 \tag{502.6}
\]

sum中的d为dyadic，D(a)=2^(v2(a))。indicator energy是该图 cut
weight；sum_tau indicator cut weight等于 sum_(i<j)w_ij|x_i-x_j|。
将 rank trace 展开，得到独立的显式 nonquadratic 形式

\[
 \boxed{\quad
 \Phi_\alpha(x)=\sum_{i<j}w_{ij}^{(\alpha)}
    \left\{M[|x_j-x_i|-(j-i)]
        -2(j-i)[(x_j-x_i)-(j-i)]\right\}.
 \quad}
 \tag{502.7}
\]

对任意 n 用 padded y 代替 x，M固定。单条 edge 的大括号可为
负；总和非负由正 kernel 的 trace 证明，不能删掉负 edge 项。
该式把实际 ranks 的 absolute variation、physical residue
Green weights 和位置 transport 放在同一 state functional 中。
§501 的 actual Bellman 支付完整保留：DeltaPhi>=2gD(g)^alpha
sum_tau I_tau>=2gD(g)^alpha W_g。所有 ranks 来自同一 input。

### 5. 真正 uniform-original INPUT 的精确势均值

仅本节均值公式取原始 size M=2^s、X~Unif(S_M)，不是把较小均匀
输入加 ordered sentinels 后称为 Unif(S_M)。记
S_1=sum_(d<M)d^(alpha+1)，S_2=sum_(d<M)d^(alpha+2)。则

\[
 \boxed{\quad
 \mathbb E\Phi_\alpha(X)=\frac{M(M+1)}6 S_1,\qquad
 \mathbb E P_\alpha(v(X))=
       \frac{M(M+1)}{12}S_1+\frac M4S_2.
 \quad}
 \tag{502.8}
\]

证明可独立由 indicator subsets 推出。t个HIGH sites在原始均匀
排列中为uniform t-subset，其 centered covariance是
`t(M-t)/(M(M-1))*(I-Pi_1)`；tr W_alpha=S_1。对 sorted contiguous
subset，balanced residues 给 sum_(t=0..M-1)E_alpha(h_sorted)=S_2/2。
又令 L(x)=-<W_alpha id,x-id>，则由 trace展开
Phi=2L-M sum_t[E_alpha(h_sorted)-E_alpha(h_actual)]。
E L=E_alpha(id)=MS_2/4，sum_t t(M-t)=M(M²-1)/6，代入即得
第一式。第二式来自 uniform rank permutation covariance
`M(M+1)/12*(I-Pi_1)` 与 deterministic mean displacement，完全
不借助后继 image uniform reset。

alpha=1时，E Phi~M^4/18，旧势均值~4M^4/63，新旧 leading ratio
为7/8。这里降低的是**势预算**的首项，不是已证明排序时间减少
12.5%，也没有把两者仍为quartic的初始预算说成匹配复杂度阶。

### 6. 验证与下一定量步骤

verifier核446个balanced-indicator最大性、242个fast trace/完整
exact assignment/edgecover三重一致与独立Green式；6062个精确
rank-interval deficit及diagonal dual约束，1210个普通完整实际
passes的新快速势drift。枚举全部原始 S_2、S_4、S_8（含全部40320
个S_8输入），对alpha1/2核6个精确均值；另6个较大任意n直至1024
的fast charge求值和实际单gap1 lower payment。全部通过。

cover solver另对30个任意非负整数cost matrices用全部bipartite
edge subsets作独立交叉核对，并核1452个actual cover Bellman
passes；此程序现明确核cover=assignment，不宣称其进一步严格
改善。新增程序、audit一起冻结登记。解析 all-size 证明由502.1–8
给出，有限核验不代替这些量词。

本节得到一个**显式、可快速求值、覆盖全部ordinary actual word
并有精确平均预算的 rank–residue Green 势**，同时解决了§501的
配对优化。接下来需对具体fixed schedules的可达states和rankspan
利用率，证明该势或其时间/层级分配能给匹配的moves/comparisons
总阶；不能只凭存在良好势函数就宣布最终复杂度已解决。
§496平均TOTAL O(Nlog^(3/2)N)保持，主worst matching、次平均NlogN
继续OPEN/ACTIVE，新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_rank_assignment_closed_form.py | d5f9fc18812bd830f7757f131a996d0061ab441cdc7ae9c4edb0cd55687f9b0c |
| verify_root_rank_assignment_closed_form.py | abb242b67d5b811fbd6a65710431158915f72ffe80fe96df2f5910df0031db7c |
| scratch-root-rank-assignment-closed-form-audit.json | b1d3099b43bf340f6b9588544fd7b68b89056c17dcf3261d38792792523e633f |
| scratch_root_rank_edgecover_potential.py | 06561a994ee02caa6946ba04e99945f9455c2769fc2779646644df599324751d |
| verify_root_rank_edgecover_potential.py | 0f0784fbd66f4b2e14ce008f7d2e2f6296e486721b46924867d28976db8fc8a3 |
| scratch-root-rank-edgecover-potential-audit.json | 0a7cb528845b5a1b300a92fada7d372de84da6f4abe70baf2db3d4361dbd3d3d |
