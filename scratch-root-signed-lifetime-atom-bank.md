# §540 任意实际 word 的 signed lifetime atom 共同库存

2026-10-16。并行正向研究的共同预算路线，主代理接入。复用§497–499的真实
projection-tail 单调性，新增任意时间价格的整段 signed 支持与空间边界一次付款。
完整证明与独立实现见 `scratch-route-joint-budget-transport.md` 及同前缀模块。
不等同于§537/539的 local-rank energies，不声称 ordinary sharpness 或最终匹配界。
主 goal ACTIVE，未 Lean/外部验证。

### 1. 同一实际历史的质量路径

将 ordinary N 输入加有序哨兵到固定2幂 M=2^J，哨兵不成功移动，不计入实际扫描。
令 v_i=x_i−i，U_d=(d/M)Σ_(r<d)(Σ_(i≡r mod d)v_i)^2。定义

\[
 A_j=U_{2^{j+1}}-U_{2^j}\ge0,\qquad
 \sum_{j=0}^{J-1}A_j=Q=\sum_i v_i^2,\qquad
 r_t=\min(J,v_2(g_t)).
 \tag{540.1}
\]

§497–499给每个 complete actual pass 的全部高层 tails 非增，且 j<r_t 的
atoms 真正保持。因而存在实际前后 atoms 的质量耦合：低层原地不动，高层
j≥r_t 只能去 i∈[r_t,j] 或死亡，死亡量恰为 Q-drop。证明先匹配保持低层，
再从高到低填充目标；每个 tail dominance 保证不缺源质量。将各趟耦合接起来，
每份初始可分质量沿同一整段历史不升层，至多死亡一次。不是物理 key 路由假设。

### 2. 包含任意 signed checkpoints 的时间×层级支持

每个 checkpoint 给任意有理 signed λ_(t,j)，每趟实际 moves 给非负 α_t。
定义 V_T(j)=λ_(T,j)，并从后向前递推

\[
 V_t(j)=\lambda_{t,j}+
 \begin{cases}
 V_{t+1}(j),&j<r_t,\\
 \max\{\alpha_t/(2g_t),\ \max_{r_t\le i\le j}V_{t+1}(i)\},&j\ge r_t.
 \end{cases}
 \qquad
 \sum_t\alpha_tW_t+\sum_{t,j}\lambda_{t,j}A_j(x_t)
 \le\sum_jA_j(x_0)V_0(j).
 \tag{540.2}
\]

每死亡单位以 α_t/(2g_t) 支付；由实际 rank-span bill，Q-drop/(2g_t)≥W_t。
survivor 选合法下一层，递推支付全部后继 signed 项。沿共同耦合求和即证。
右侧是这个**抽象 transport 类与 death proxy**的 exact support：每初始层沿
maximizing edge 可达。普通 Shellsort 只继承上界；没有普通输入可达的声明。
实现 O(TJ²)，以层级 prefix maxima 可降为 O(TJ)，精确数的 bit 长另计。

### 3. 空间边界只买一次，任意切换次数

给各趟任意非负价格 p_t(j)，保留完整 signed bill D_t=Σ_jp_t(j)(A_jt−A_j,t+1)。
令 b_0=sup_t p_t(0)，b_j=sup_t[p_t(j)−p_t(j−1)]_+，B_j=Σ_(a≤j)b_a。则

\[
 \boxed{\quad\sum_tD_t\le\sum_j B_jA_j(x_0).\quad}
 \qquad
 \sum_tD_t=P_0(x_0)-P_{T-1}(x_T)
                 +\sum_{t=1}^{T-1}(P_t-P_{t-1})(x_t),\quad
 P_t=\sum_jp_t(j)A_j.
 \tag{540.3}
\]

单份质量从 j 降到 i 的真实 signed charge 为 p_t(j)−p_t(i)，至多跨过的
空间梯度之和；死亡再跨 cemetery 边界0。整条不升层路径每边界最多跨一次，
故始终只付 B_(初始层)。全部负 switch、终点退款均保留，无时间切换次数因子。
它比逐 checkpoint 正部上界严格更强，但540.2可继续利用真实时间顺序而更紧。

若所有时间 p_t(j)≤C·2^(αj)，α>0，则即使任意振荡仍有

\[
 \sum_tD_t\le\frac{C}{1-2^{-\alpha}}\sum_j2^{\alpha j}A_j(x_0).
 \qquad
 \left[p_t\text{ 在 active 层非减且 }p_t(r_t)\ge\frac1{2g_t}\right]
 \Longrightarrow W_w\le\sum_tD_t\le\sum_j B_jA_j(x_0).
 \tag{540.4}
\]

active survivor 的 charge 非负，死亡 charge 至少1/(2g_t)，故最后一个充分条件
确实支付实际 moves。Bscan=Σ_t(N−g_t)_+，C≤W+Bscan，TOTAL=W+C+Bscan≤2W+2Bscan。
若从 paid prefix 后使用，取其真实输出 atoms 并加入该 prefix 全部费用。

### 4. 正向收益、验证与仍缺义务

2000次切换的 abstract 例子中，共同支持与初始空间梯度 bank 均为2；独立正
checkpoint 价格1001。此 sharpness 是 abstract，不能改成 ordinary attainment。
真正 ordinary x=(7,6,5,4,3,2,1,0)、w=(7,3,6,2,5,1)上，实际 moves=(1,3,0,2,0,0)，
C26、扫描24；signed bill327/2，Bellman296，gradient bank456，独立正项cap784。
第二趟 A_1 从1/2增至8，验证没有假定 atomwise monotonicity。

新 verifier terminal0：7948 ordinary histories/26872 actualpasses，7848 signed histories，
140独立 brute abstract supports/140 maximizing paths，100真实 moves-paying histories。
root已重跑这份尚未冻结的新验证器，未运行旧verifiers或覆写旧audit。

仍需把 local-rank frame switches 表示或支配为这里的 projection-atom charges，
并证明小空间梯度 envelope。§539的 E_d 与540.1的 U_d/A_j 不可直接等同。
初始加权库存对全部原始输入可能很大；必须构造 growing fixed schedule、付清
acquisition/scans 并控制这个库存，才能改善最终上界。此节新增的是整段共同
付款定理，不是对原目标的缩小，也不是最终渐近进展的夸大声明。

| 文件 | SHA-256 |
|---|---|
| scratch-route-joint-budget-transport.md | b522e2a207f6c31f819bb42ca99b073d5dc5f08d3f0e399fad6f29a59c8a7cf3 |
| scratch-route-joint-budget-transport.py | 724fb3524a6a050022bde7f0215409f6f2a96ebef603164cafd60f1cbffd19e1 |
| scratch-route-joint-budget-verify.py | 2cec601800e6b09ba909f0e564b996c0dddeddd0471d55a829048a59117c342a |
| scratch-route-joint-budget-audit.json | 005316b0824e721f171d228ab129c40921944e3aa13f96d312c35fb6c0e847ca |
