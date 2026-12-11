# §479 全部 divisor atoms 的真实 pair-lag occupation：周期采样、介值耗散、跨分量通量与实付重定价

2026-10-16。Root 独立从 §478 返回 whole-word actual occupation。
本节对任意已持 gap q 和下一合法 gap g 给出一个非负的截断 pair-lag
transport；它与实际 swap bonus 及同一输出的剩余 inversion stock 精确
相连，并可在 ONE original/ONE fixed word 上对所有 divisor atoms
同时累计。另给相邻取得中高费用事件的严格 occupation bound。
新增推导未 Lean 验证，不作周期采样/一般 inversion transport 的文献
首创声明。复用标准 insertion inversion-pair bijection、Report15/§427
的实际 swap bonus，以及 §304 半孔洞库存上界。

### 1. 定义：全尺寸原始 pair 及真实 divisor atom

普通 x 真 q-sorted，1<=q,g<N。令 d=gcd(q,g)，Q=q/d，G=g/d。
I_d(x) 是两端位置同模 d 的普通逆序数；这是当前物理 residue atoms
内的库存，不是给固定命名 keys 分组。

\[
 I_d(x)=\sum_{\substack{i<j\\d\mid j-i}}[x_i>x_j],\quad
 J_a(x)=\sum_{i=0}^{N-ag-1}[x_i>x_{i+ag}],\quad
 W_g(x)=\sum_{a\ge1}J_a(x).
 \tag{479.1}
\]

完整 insertion g-sort 中，每个 entry g-chain 的逆序 key pair
恰被 conceptual adjacent-in-g-chain swap 一次。因此 J_a 记录同一
实际 pass 的初始 pair lineage，a 是该 pair 在 pass 入口时的间距/g；
不是把实际每次 swap 的物理距离误写成 ag。

定义非负整数权及 capped pair-lag transport：

\[
 w_{Q,G}(a)=
  \min\{G-1,\lceil aG/Q\rceil-1\},\qquad
 T_{q,g}(x)=\sum_{a\ge1}w_{Q,G}(a)J_a(x).
 \tag{479.2}
\]

它可以沿实际成功 swaps 的原始 key-pair positions 直接复测。
G=1 时 T=0；Q=1 时 g 已由 q-order 保证无 moves。

### 2. 非负周期采样缺陷：不要求等长旧链

把每个物理 d-atom 缩放，得到旧 gap Q、新 gap G 且 gcd(Q,G)=1。
固定两个旧 Q-residues，按 physical forward/reverse direction
统计每个 row-shift c 上的实际 inverse 数 n_c。链内递增性使 n_c
随 c 非增，实际链长不齐也成立。

新 G-pass 在该 direction 上恰每 G 个 row diagonals 采样一次。
若其第一个 admissible target-pair lag 是 a0，1<=a0<Q，
第一个 sampled diagonal 之前（含自身）恰有
h0=ceil(a0 G/Q) 个可用 diagonals；其后每个采样块长 G。
各块中的早 diagonal 的 n_c 不小于块末 sampled n_c，因此

\[
 G\sum_{\text{sampled }c}n_c
 \le \sum_{\text{all }c}n_c+(G-h0)n_{\text{first}}.
 \tag{479.3}
\]

所有旧 residue pairs、两个 directions 和全部真实 d-atoms 共同求和。
同旧 residue 的逆序为零；其余 first sampled pairs 恰按 a=1,...,Q-1
计一次。得到

\[
 I_d(x)\ge G W_g(x)-E_{q,g}(x),\qquad
 E_{q,g}(x)=
  \sum_{a=1}^{Q-1}(G-\lceil aG/Q\rceil)J_a(x),\qquad
 R_{q,g}:=I_d-W_g-T_{q,g}\ge0.
 \tag{479.4}
\]

最后一个式子使用 T=(G-1)W-E；其逐 lag 权恰为 479.2。
R 是上述各 monotone sampling blocks 的真实非负余量，不是一个
假定为非负的未来 Bellman oracle。

### 3. 接上同一个 pass 的实际 bonus 和残余库存

设 y=T_g x。每个真实 g-chain conceptual swap 的 endpoints 在同一个
d-atom；令 B_d 为所有这些 swaps 的介值数之和，只计位于同一
d-atom、physical endpoints 之间且 numeric rank 在二者之间的 keys。
标准 inversion-drop identity 在真实 d-atoms 内逐步相加给

\[
 I_d(x)-I_d(y)=W_g(x)+2B_d(x),\qquad
 \boxed{\,2B_d(x)+I_d(y)=T_{q,g}(x)+R_{q,g}(x)\,}.
 \tag{479.5}
\]

这是正向的同历史连接：长 pair-lag occupation 必须成为实际耗散或
同一输出的 inversion stock。不能同时把它用于取得费和另一个独立
挑选的昂贵 suffix。所有取得前缀费用仍由完整 word 的真实 moves 计入。

### 4. 任意其他 pass 的跨 atom 注入有精确 rank-residue 公式

考虑当前实际 inverted swap，positions i<j、keys A=x_i>B=x_j，
旧 atom residues u=i mod d、v=j mod d。
u=v 时库存变化为 -1-2M_d，已用于 479.5。
u!=v 时只有 rank strip B<x_k<A 中的 keys 可以改变 I_d。
令 U 为该 strip 中「k<i 且 k mod d=u」或「k>j 且 k mod d=v」
的数；令 D 为「k<i 且 residue=v」、「k>j 且 residue=u」和
「i<k<j 且 residue 属于 {u,v}」的数。则

\[
 I_d(\text{after swap})-I_d(\text{before swap})=U-D.
 \tag{479.6}
\]

这由受影响 pairs 的 indicator 逐项相减得到。正注入位于两个外侧
rank-by-residue rectangles；中间 strip 和相反外侧给负项。
交换 numeric adjacent ranks 时 strip 为空，外部通量精确为零。
一般外部通量有正有负，不能剪掉负项或假设每个 pass 都消耗 I_d。

### 5. ONE fixed word 的全部 atom occupation

令实际 checkpoints x_0,...,x_t，对任意固定 d，内部 passes 是
P_d={j:d divides g_j}，其实际 moves 总量为 W_int(d)。
外部 passes 的 signed injection 保留为

\[
 {\cal J}_d=\sum_{j\notin P_d}
       [I_d(x_j)-I_d(x_{j-1})],\qquad
 W_{\rm int}(d)+2\sum_{j\in P_d}B_{d,j}
      =I_d(x_0)-I_d(x_t)+{\cal J}_d.
 \tag{479.7}
\]

任意选择 A_d subset P_d，只要求各 j 的真实 entry 已持某个 q_j，
且 gcd(q_j,g_j)=d；可仅按已经执行的固定 prefix 半群选择，完全
不观察 realized input。对这些 j 用 479.5，精确得到

\[
 W_{\rm int}(d)+\sum_{j\in A_d}(T_j+R_j)
 =I_d(x_0)-I_d(x_t)+{\cal J}_d+
      \sum_{j\in A_d}I_d(x_j)
       -2\sum_{j\in P_d\setminus A_d}B_{d,j}.
 \tag{479.8}
\]

各 T_j/R_j 使用本次 actual q_j/g_j 及同一 output x_j。
残余库存和外部注入没有被重置，因而本式可跨不同 acquired gaps、
任意顺序、重复和任意长度的剩余 suffix 使用。

所有 d 的 479.8 同时来自一个普通 input 和同一 word，可用非负
固定权 omega_d 相加。内部 moves 的系数是
kappa(g_j)=sum_(d|g_j) omega_d；若 kappa(g_j)>=1，覆盖实际总 moves。
这不是将各 atom 独立达到的最坏值相加。

### 6. 改变多尺度权重必须实付

允许每个真实 checkpoint 后变成另一组非负权 omega_(d,j)。
以 pass j 之前的权 omega_(d,j-1) 给该 pass 收费，定义实际库存势
P_j=sum_d omega_(d,j) I_d(x_j)。外部通量同样乘旧权；改变权重的费用是

\[
 {\cal R}_{\rm price}
   =\sum_{j,d}(\omega_{d,j}-\omega_{d,j-1})I_d(x_j).
 \tag{479.9}
\]

于是 479.8 的共同加权版本为

\[
 \begin{split}
 \sum_j\kappa_j(g_j)W_j+
     \sum_d\sum_{j\in A_d}\omega_{d,j-1}(T_j+R_j)
 ={}&P_0-P_t+{\cal J}_{\omega}+{\cal R}_{\rm price}\\
 &+\sum_d\sum_{j\in A_d}\omega_{d,j-1}I_d(x_j)
   -2\sum_d\sum_{j\in P_d\setminus A_d}\omega_{d,j-1}B_{d,j}.
 \end{split}
 \tag{479.10}
\]

kappa_j(g)=sum_(d|g)omega_(d,j-1)。覆盖条件 kappa_j(g_j)>=1
才可把第一项换成 W_total 得上界。改变权重可以依赖 N、固定 word
或可验证的 checkpoint；任何 proof 中的改变都必须保留 479.9，
不能将旧 stock 在每层重新定义后免费支付。

对于固定权，P(x) 是 weighted distance-inversion energy，核为
K(h)=sum_(d|h)omega_d。479.6 对所有 d 相加，正是该核在两个
endpoint rank strips 上的 signed transport；这与已有 endpoint
Green/Monge 记账相容。本节不把这种一般 telescoping 工具当作新颖性
主张；新增的非负 T/R 使 retained-gap 周期 geometry 进入实际占用项。

### 7. 无外部 atom 的整 word 正向折扣

d=1 时所有 passes 都是内部，J_1=0。
对任意一组 gcd(q_j,g_j)=1 的真实 acquisition checkpoints，由 479.8

\[
 W_{\rm total}+\sum_{j\in A}(T_j+R_j)
 =I(x_0)-I(x_t)+\sum_{j\in A}I(x_j)
       -2\sum_{j\notin A}B_j.
 \tag{479.11}
\]

若选出的事件满足 I(x_j)<=theta T_j，0<=theta<1，则

\[
 \boxed{\quad
 W_{\rm total}+(1-\theta)\sum_{j\in A}T_j
        \le I(x_0)-I(x_t).\quad}
 \tag{479.12}
\]

这是任意真实剩余 suffix 的 bound，不依赖把不同 terminal-one dual
重新当作下一个 suffix dual。事件可事后分类作证明；生成 gap word
仍须独立于输入。残余库存较大的事件不能套用此折扣，必须继续付款。

### 8. 相邻取得的显式大费用 occupation

g=q+1 时 Q=q,G=q+1，T=sum_a min(a,q)J_a=qW-E，
E=sum_(a=1)^(q-1)(q-a)J_a。全尺寸的安全界为

\[
 E\le Z_N(q):=\sum_{a=1}^{q-1}(q-a)(N-a(q+1))_+
         \le {Nq(q-1)\over2},\qquad
 I(y)\le J_N(q):=
   \min\left\{\binom N2,{Nq(q-1)\over4}\right\}.
 \tag{479.13}
\]

第二项复用 §304 的半孔洞界：y 真持 q,q+1，genus=q(q-1)/2。
若更强的实际 prefix 半群已持有，可用其联合 finite-hole 库存界，
不必把各 retained constraints 独立累加。

由 479.5 得

\[
 2B_{q+1}\ge qW_{q+1}-{3Nq(q-1)\over4}.
 \tag{479.14}
\]

特别当 W_(q+1)>=3N(q-1)/2，便有 B>=(q/4)W。
令 A_hi 为 ONE fixed word 中所有满足此前 q-held 和该实际大费用
条件的相邻取得事件；整个 original 的全 word，包括建立 q-order
的所有 prefix 和任意 suffix，满足

\[
 \boxed{\quad
 W_{\rm total}+\frac12\sum_{j\in A_{\rm hi}}q_j W_j
      \le I(x_0)-I(x_t).\quad}
 \tag{479.15}
\]

因此这类高费用取得不能在一条 history 上独立反复取最大值；它们按
q 加权真实消耗原始 inversion budget。原输入可有 I=Theta(N^2)，
故该正向 bound 尚不是最终 NlogN upper。中等费用事件、未清空的
atom stock、signed injections 和 reprice 项仍是剩余主要预算。

### 9. Comparisons、验证与目标边界

每个 pass 保留标准 insertion 的实际 prefix-MIN records，
C_j=W_j+N-R_(g_j)，所以 C_total-W_total<=Scan_word。
所有上述整 word moves bounds 可以合法转移为

\[
 C_{\rm total}\le W_{\rm certified\ upper}
             +\sum_j(N-g_j).
 \tag{479.16}
\]

本式保留全部 scans，不声称比较数自动等于 moves+scan。
对 uniform original INPUT 可以对同一实际 ledger 取期望；
不能把 checkpoint law 重置为均匀 image，也没有随机 WORD 推论。

独立 general verifier 通过：88997 个全部小 q/g/d 的采样及实际
pair-lineage 核验、347155 个全部小 inverted swaps 的 rank-residue
flux 核验、3324 个同时 atom 的 whole-word ledgers、492 个同源
weighted sums 及492个实际 time-varying reprice 恒等式。
确实观察到正、负 external flux，未当成耗散。

另一个独立 adjacent verifier 通过20027个全部小实际取得 credits、
46224个全部原始输入的 complete-word telescopes、708个任意顺序/
重复的完整 histories、1946个 acquired checkpoints、16个增长参数
高费用 credit examples 和8个同 original 实付 prefix 后的非空大费用
occupation bounds。未因随机小样本里大费用事件为空而声称大费用
结论得到验证；非空增长族另行复测。全尺寸证明仍是 479.3 的 monotone
sampling、实际 inversion/bonus 恒等式和通量逐 pair 分类。

本节把所有 gcd atoms 接回同一 actual word 的 transport/Green 库存，
提供可用于 Carleson 求和的正向 occupation 项和必须支付的再生项。
尚未构造使所有库存/通量/reprice 总和达到目标的固定 schedule，
也未证明排除全部 schedules 的 matching lower。原长期 goal 和
均匀 ORIGINAL INPUT expected TOTAL 次方向继续 ACTIVE/OPEN。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_divisor_atom_sampling_transport.py | 126e4b83a78aecc84415e09c378d50a1e95214b36188fabc8c6134c9881082fa |
| verify_root_divisor_atom_sampling_transport.py | 88f6cbbb90a71e01ffd973ed529e0d26287cac5ace6ad8585af581b3a985778b |
| scratch-root-divisor-atom-sampling-transport-audit.json | 01897296228eec511e8f8fffba5a018b76061781f404c791c44f020294cc7385 |
| scratch_root_adjacent_sampling_paid_credit.py | f8d15b46deab9655af735668da061bf1794a78a2da9405aef74db660f7767849 |
| verify_root_adjacent_sampling_paid_credit.py | 48cd9f0922136778e760e407573d6b998609cd6bc12e92277bdcce1d624cfc86 |
| scratch-root-adjacent-sampling-paid-credit-audit.json | b418d13d41c51842e4ddd0c09544f96ad1c966c3f0c18bcbedd34715faac619f |
