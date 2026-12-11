# §499 任意 N、任意原始输入的完整 atom 轨道桥与比较边界付款

2026-10-16。Root 独立续 §§497–498。将周期 divisor 尾、全部 atom
再生账与 actual weighted moves 不等式，精确接到任意长度的普通
Shellsort 输入。rank×residue 电荷保留所有 ranks 的共同交叉项；
块拼接独立给 actual comparison correction，不用 periodic comparisons
替代 finite roots。新增未 Lean。

### 1. 有序哨兵与 rank-separated 周期块的逐 prefix 精确桥

令 x 为长度 n>=1 的 rank permutation。取 M 为 >=max(2,n) 的最小
2 的幂，定义 y=P_M(x)=x 后接 n,n+1,...,M-1，并令
X(tM+i)=tM+y_i，0<=i<M。这是 zero-charge affine bijection，
displacement v_i=y_i-i，period M。没有概率假设。

每个 g-chain 都由各 rank-separated blocks 的有序串接组成。较左
block 的任何 key 都小于较右 block 的任何 key，所以完整 g-sort
不能产生跨块交换；每块内部的 g-chain 是它本地的同一完整插入
链。该分离在每个 prefix 后保持。对任意 finite gap word w，包括
任意顺序、重复、vacuous gaps、未完成排序的 prefixes，严格有

\[
 S_wX(tM+i)=tM+F_w(y)_i,\qquad
 F_w(y)=P_M(F_wx),\qquad
 K_w(X)=W_w(y)=W_w(x).
 \tag{499.1}
\]

K 是每period successful shifts，W 是有限 ordinary successful
shifts。这个等式沿整段实际轨道成立，不是逐 pass 换输入。
第一个等式不要求 g|M，所有 nondivisor gaps 也包括。finite rank
separation 的证明可直接在每个 g-chain 的 sorted output 中看出。

ordered sentinel 的逐 prefix 性质及精确 finite C 差复用已有
`scratch-root-ordered-tail-padding-transfer.md`；这里增加的是其
与 rank-separated infinite blocks、全部真实 atoms 的联合使用。
哨兵不参与任何成功移动，其 displacement 在每个 prefix 仍为0。

### 2. 全部有限输入继承非扩张 tails 与 atom 再生付款

每个 actual prefix x_t 取 padded forward displacement
v_t=P_M(x_t)-id，M 始终固定。§497 的每个 divisor d|M 都有
V_d(v_(t+1))<=V_d(v_t)。dyadic A_d=U_(2d)-U_d，由 §498 得

\[
 \sum_{t<T}(A_d(v_{t+1})-A_d(v_t))_+
        \le V_{2d}(v_0)-V_{2d}(v_T),\qquad
 \sum_{t<T}|\Delta A_d|
        \le A_d(v_0)+2V_{2d}(v_0).
 \tag{499.2}
\]

令 P_alpha=sum_d d^alpha A_d，alpha>0。对 D(g)=min(M,2^(v_2(g)))，
同一有限输入、同一任意完整 word，所有 actual moves 同时满足

\[
 \boxed{\quad
 \sum_{t:D(g_t)<M}2g_tD(g_t)^\alpha W_{g_t}(x_t)
    \le P_\alpha(v_0)-P_\alpha(v_T),\qquad
 \sum_d d^\alpha\sum_{t<T}(\Delta A_d)_+
    \le\frac{P_\alpha(v_0)}{2^\alpha-1}.
 \quad}
 \tag{499.3}
\]

D=M 的 pass 为零 moves；对合法原始 gaps g<n 实际不会出现该项。
式 499.2–3 现在覆盖所有 ordinary inputs，任意 n，任意 gap order/
repetition/pass count。它们是 deterministic actual-orbit identities/
inequalities，不需要 §494 的 good counts 或任何平均输入条件。
但其 weights 和初始势尚不自动给最优的渐近 TOTAL 界。

### 3. 全 rank Green moment 与 rank×residue 的 exact 共同电荷

对原始 x，令 p_r 为 rank r 的位置，binary initial cut moment 为
M_tau=sum_(r<tau)p_r-tau(tau-1)/2。所有 tau=0,n moments 为0，且

\[
 Q(v)=\sum_{i<n}(x_i-i)^2
       =2\sum_{\tau=1}^{n-1}M_\tau(x).
 \tag{499.4}
\]

证明 sum_tau sum_(r<tau)p_r=sum_r(n-1-r)p_r，perm squares 和
固定，展开平方即得。每个 actual inverted g-swap 跨过的每个 rank
threshold 都把对应 M_tau 降低 g，因此该等式也是完整 Q 的真实
rank-span 付款分解。sentinel ranks 的 moments 为0，没有虚构预算。

对 padded size M 的 actual threshold tau，定义 physical residue
的 LOW count 差
b_(tau,a)^(d)=sum_(i mod d=a)[1_(y_i<tau)-1_(i<tau)]。
当 tau>=n 时各差为0，所以无需人工 sentinel ranks。令
z_a^(d)=sum_(i mod d=a)(y_i-i)，则

\[
 z_a^{(d)}=-\sum_{\tau=1}^{n-1}b_{\tau,a}^{(d)},\qquad
 U_d=\frac d M\sum_{a<d}(z_a^{(d)})^2,\qquad
 A_d=\frac d M\sum_{a<d}
       \left[\sum_{\tau=1}^{n-1}
          (b_{\tau,a}^{(2d)}-b_{\tau,a+d}^{(2d)})\right]^2.
 \tag{499.5}
\]

所有 ranks 先在同一 actual input 的 residue 电荷里相加，再平方。
这保留了 rank×residue 的全部共同项；不能把平方无证改为逐 rank
平方和，也不能让不同 ranks 分别取最大后假装同一输入取得。
该表达对每个 actual prefix 都成立；与 499.2 的 regeneration
付款同用，提供完整有限轨道的 rank-residue atom ledger。

### 4. 有限比较、scans 与任意块长拼接的 MIN-record 边界

finite scan B_w(n)=sum_(g in w)(n-g)_+，始终
0<=C_w(x)-W_w(x)<=B_w(n)。有序 sentinel 的精确差为

\[
 C_w(P_Mx)-C_w(x)=B_w(M)-B_w(n).
 \tag{499.6}
\]

每个 appended sentinel 是较大且递增的，只贡献一项实际失败比较
当其为该 chain 的非根；原始 keys 的比较完全不变。故不把 infinite
period 的无 roots comparison counter用于 finite C。全 ordinary
TOTAL 上界可以直接用 W+C+B<=2W+2B，scans 必须实付。

对一般 x⊕y（长度分别 n,m，全部 y ranks 较大，y 可尚未排序），
完整 g-sort 的 successful shifts 精确相加，output 保持 direct
sum；比较的边界项则需逐个 actual MIN record。对 y 的 local site
j，若 y_j 是其 local g-chain 的 prefix minimum，且该链在前块有
更早 site，即 n+(j mod g)>=g，计一次 R_g(x|y)。那么

\[
 \begin{split}
 F_g(x\oplus y)&=F_gx\oplus F_gy,\qquad
 W_g(x\oplus y)=W_gx+W_gy,\\
 C_g(x\oplus y)&=C_gx+C_gy+R_g(x\mid y),\qquad
 B_g(n+m)-B_g(n)-B_g(m)\le R_g(x\mid y)\le m.
 \end{split}
 \tag{499.7}
\]

证明 y-chain 的 prefix minimum 在单独 y 上不会遇到失败比较，
而串接后会遇到一个前块的较小 key；非 MIN records 已在 y 内部
发生失败比较，不新增。是否在前块存在 chain site 只由 root 的
数值条件决定。逐 actual prefix 求这些 records，即得任意 full
word 的精确 block-stitching comparison correction。

**已修正的未登记草稿错误：** 最初将一般未排序 y 的 correction
误写为 scan 差。独立 ordinary 完整 pass 核验失败后，已按上式
保留所有 MIN records。扫描差只数新接入 roots；非根 MIN records
也会新增一次失败比较。有序 sentinel 时只有 roots 是 records，
才退化为 499.6。该修正不影响 499.1 的 moves 桥或已登记旧哨兵
引理，也不修改 §§497–498。

### 5. 核验、规模与未完成义务

verifier 检查 993 个 ordinary 原始排列的 Green moment 恒等式、
3936 个 exact 共同 rank-residue 电荷；1986 条任意 n 的同源完整
word atom/cost histories，13902 个 actual/padded/periodic 成功
移动与 finite root correction，8937 个普通 rank-separated 多块
完整 passes；另120条较大任意 n 全历史用 alpha=2 权重，6534个
任意块长 actual MIN-record comparison 边界全部通过。覆盖 odd n、
nondivisor/vacuous/repeated gaps，words 可在 prefix 未排序。全量
all-N/ALL-input 结论由 direct-sum separation 与 499.1–7 证明。

这完成了 §§497–498 周期能量预算到 **任意普通原始输入** 的正向
桥，并同时接到共同 rank×residue 电荷、Green moments 和实际
比较/扫描边界。它没有完成最终最优渐近上、下界：目前初始势及
occupation 的几何权重仍需匹配具体 fixed schedule。不能把新增
全输入不等式直接读作一个更小的 TOTAL complexity。

此确定性 padding 不用于伪造 INPUT law：uniform S_n 加 ordered
sentinels并非 uniform S_M。§496 的均匀平均全N证明仍使用其真实
cap/cap-1 factorial pushforward，不能换成 padding-uniform reset。
当前平均 TOTAL O(Nlog^(3/2)N) 保持；主 worst matching 与次 NlogN
继续 OPEN/ACTIVE，新增未 Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_ordinary_divisor_energy_bridge.py | 90d87d7ed1675d17a9693bcfd83e5c8d96b399d9153e224a3ab7f38c1359a691 |
| verify_root_ordinary_divisor_energy_bridge.py | 8e97cbd8578b359853ec1a510d5fdfd73db3030d3854a501d739c45fcaf1c5ad |
| scratch-root-ordinary-divisor-energy-bridge-audit.json | 98910fa06a19b32a27f926566c1b0d0b87ba6c3c1014ed14b4f7dd84b8cf8af9 |
