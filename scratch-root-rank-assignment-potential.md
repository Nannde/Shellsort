# §501 最优 rank assignment 势：同一 actual word 的免费再优化与严格正向 drift

2026-10-16。Root 独立续 §500。以正的 rank-pair 储备核构造一个
每个状态上取最优 rank coupling 的非固定系数势。证明每个完整
gap-sort 后重新优化不会增加预算，且严格保留 actual weighted
occupation 的付款。gap word 始终预先固定；状态相关的是分析势，
不是算法选择 gap 的规则。新增未 Lean。

### 1. 新势的有限定义与正确量词

对任意长度 n 的 rank permutation x，按 §499 固定 padding 到
最小 dyadic M>=max(2,n)。用 §500 正核 P_alpha^(tau,sigma)(x)，
alpha>0。把 ranks 看作左、右两份，各含1,...,M。定义

\[
 \boxed{\quad
 \Phi_\alpha(x)=\frac1M\min_{\rho\in S_M}
       \sum_{\tau=1}^M\mathcal P_\alpha^{\tau,\rho(\tau)}(x).
 \quad}
 \tag{501.1}
\]

rho 是两份 ranks 之间的 bijection，可有任意 cycles；不要求它是
同一份 ranks 上的两两不交 involution。minimum 是实际输入当前
状态上的精确定义。不从不同输入选择各 rank 的最好状态，也不
让 sorting word 依输入变化。

所有 kernel entries 非负，sorted input 的 kernel 为0。对所有
rho 均匀平均，每个 entry 以相同概率出现，因此

\[
 0\le\Phi_\alpha(x)\le
       \frac1{M^2}\sum_{\tau,\sigma}\mathcal P_\alpha^{\tau\sigma}(x)
       =P_\alpha(v(x)),\qquad
 \Phi_\alpha(id)=0.
 \tag{501.2}
\]

这在每个 x 上至少与旧势同样强。严格改善的 exact example 是
n=3、x=(0,2,1)，pad M=4、alpha=1：old P=3，Phi=2。一组最优
rho 的零起始列号为(1,2,3,0)。该 x 的单 gap1 moves=1，新势正好
支付所需的2倍 moves。

### 2. 同一 actual pass 的 Bellman drift：再优化免费

令 x'=F_gx，I_tau 为从同一 x 投影的 binary g-pass crossings，
D=min(M,2^(v2(g)))。§500 对任意 rank pair 给
Delta P_kernel>=Mg D^alpha(I_tau+I_sigma)，D<M。取当前 x 上的
一个最优 rho_x，保持它经过这一个真实 pass，再在 x' 重新优化：

\[
 \begin{split}
 \Phi_\alpha(x)-\Phi_\alpha(x')
  &\ge\frac1M\sum_\tau
       [\mathcal P_\alpha^{\tau,\rho_x(\tau)}(x)
        -\mathcal P_\alpha^{\tau,\rho_x(\tau)}(x')]\\
  &\ge gD^\alpha\sum_\tau[I_\tau+I_{\rho_x(\tau)}]
    =2gD^\alpha\sum_\tau I_\tau
    \ge2gD^\alpha W_g(x).
 \end{split}
 \tag{501.3}
\]

第一式方向是关键：Phi(x')是所有 assignments 的 minimum，所以
它不大于保留旧 assignment 的价。第二式每种 bijection 的两份
marginals 完全一样，恰支付所有 thresholds 两次；故优化无需损失
occupation 系数。再优化额外节省非负，程序逐 pass 独立保存该项。
不存在每个 stage 重新领取 initial inventory。

g 为 M 的倍数时 pass zero moves；其他 g>=n 也实际 vacuous。
因此任意固定合法 word，任意 order/repeats/pass count，同一输入
整段实际轨道满足

\[
 \boxed{\quad
 \sum_t2g_tD(g_t)^\alpha
             \sum_\tau I_\tau(x_t,g_t)
       \le\Phi_\alpha(x_0)-\Phi_\alpha(x_T),\qquad
 \sum_t2g_tD(g_t)^\alpha W_{g_t}(x_t)
       \le\Phi_\alpha(x_0).
 \quad}
 \tag{501.4}
\]

word 是否完成排序不影响不等式，若完成则 terminal Phi=0。
该势完全覆盖任意 N 的 ordinary actual orbit，包含所有 ranks 的
共同耦合。比较和 scans 仍用 §499：C<=W+B、TOTAL<=2W+2B。
不能用 501.4 把本应实付的 gap scans 消掉。

### 3. 固定 rank marginals 的 transport 家族

更一般，固定非负 vector a，sum a=1。令 Omega 遍历满足
Omega*1=a、Omega^T*1=a 的非负 rank-pair couplings。定义

\[
 \Phi_{\alpha,a}(x)=\min_{\Omega\ge0,\ \Omega1=\Omega^T1=a}
                 \sum_{\tau,\sigma}\Omega_{\tau\sigma}
                         \mathcal P_\alpha^{\tau\sigma}(x),
 \quad
 \Delta\Phi_{\alpha,a}\ge2MgD^\alpha\sum_\tau a_\tau I_\tau.
 \tag{501.5}
\]

证明同样取旧 state 的最优 coupling，通过 pass 后的 minimum
只会更低。uniform a 时极点是 scaled permutation couplings，
恢复 501.1；可由循环消去或有限 doubly-stochastic decomposition
证明。a 固定，但最优 coupling 可沿每个实际 prefix 改变。
若还要改变 a，则新增边际持仓必须付款，不由本节免费保证。

这使 rank-local occupation 有不同的固定边际可选；某些 a_tau=0
时不支付该 threshold，不能把局部边际势自动当全部 moves 上界。
uniform 版本的付款与全部 ordinary rank-span 完全对应。

### 4. exact primal/dual 证书与实现范围

alpha 为正整数时，§500 charges 公式给所有 M*P_kernel entries
为整数。令 C_(tau,sigma)=M P_kernel，普通 integer assignment 的
primal/dual 表达式为

\[
 \Phi_\alpha(x)=\frac1{M^2}
       \min_\rho\sum_\tau C_{\tau,\rho(\tau)}
    =\frac1{M^2}
       \max_{u_\tau+w_\sigma\le C_{\tau\sigma}}
                    \left(\sum_\tau u_\tau+\sum_\sigma w_\sigma\right).
 \tag{501.6}
\]

module 用 exact integer Hungarian algorithm，返回完整 assignment
与 dual labels；检查全部 dual constraints、选中 edges 的等号和
primal=dual。该计算是势函数的可复现证书，不需在 Shellsort 运行
时执行；本节不将 Hungarian 时间计作一种新的排序 primitive。
有 kernel 后 assignment 用 O(M³) integer operations。
超出明确 period work cap 返回 UNKNOWN/value=None，不返回样本
猜测或部分配对冒充最优势。

### 5. 检验、校准与未完成的渐近步骤

verifier 对175个小整数成本矩阵，把 exact Hungarian primal/dual
与枚举全部 permutations 的最小值交叉核对；1452个 ordinary
actual complete passes 核旧 assignment 的 drift、free reoptimization
节省、完整历史的weighted occupation。228个输入有严格 Phi<old P，
36趟有严格再优化节省；同一 history 中不更换原始输入。
另8组 reverse scale/calibration 给 exact values，不作渐近外推。
所有核验通过。

一个实际约束是：对单 gap1 排序任意 x，501.3给
Phi_alpha(x)>=2 Inv(x)。因此正势不能无条件低于它必须支付的
实际工作。反序校准中该 assignment 势等于旧平均势；严格改善
的小输入数量不证明 worst 阶或 INPUT-mean 阶已经改变。本节的
正向成果是**可随实际状态重新优化且不额外收费的 rank transport
势**，及其完整 all-input Bellman occupation 证明。

下一主步骤是对具体固定 words 的可达 states 建立足够小的 Phi
或更精细的 rank marginals/时间预算，并实付比较 scans。现有
势的初始值、rank-span 相对 successful shifts 的利用率，仍需
定量研究；不把这个势的存在等同最终匹配复杂度已解决。
§496 的平均 TOTAL O(Nlog^(3/2)N) 保持；主 worst matching 与次
平均 NlogN 继续 OPEN/ACTIVE，新结果未 Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_rank_assignment_potential.py | 0569b4b388f6ad934197a90093e1c2b0acbd96f3cd4999fd4f4cf8b872485ad7 |
| verify_root_rank_assignment_potential.py | 00bd4d6d9ac7f4bcf1b5e70d3935d636fd0031ae383138e5f917ec71a2ebaba6 |
| scratch-root-rank-assignment-potential-audit.json | 65432c591d6d0a0dd24ae46e35c9cbc843c3936b444b50f4859fdbb7e4bd4e84 |
