# §480 Rank×residue 真实采样与 endpoint 通量：全部区间单调核、共同余量及带孔洞容量

2026-10-16。Root 独立继续 §479。复用 §111 的 rank-interval upset
库存及实际 inversion-pair lineage，不声称一般 weighted inversion
transport 新颖。本节的正向连接是：§479 的周期采样余量可以同时保留
rank 两端点、全部 gcd atoms、实际 external flux 和 acquired-semigroup
容量，不限于无权 inversion scalar。新结果未 Lean 验证。

### 1. 固定在真实 key ranks 上的非负区间核

对 rank interval [b,a]、b<a，给定 f([b,a])>=0，要求
J subset J' implies f(J)<=f(J')。每个 f 固定在同一组 numeric ranks
上，不能在各阶段按不同输入重新规范化后省略 rank 信息。
对当前实际 x 定义

\[
 I_d^f(x)=\sum_{\substack{i<j\\d\mid(j-i)\\x_i>x_j}}
            f([x_j,x_i]),\qquad
 J_a^f(x)=\sum_{\substack{i<N-ag\\x_i>x_{i+ag}}}
            f([x_{i+ag},x_i]).
 \tag{480.1}
\]

实际完整 g-pass 的 weighted move count 是
W_g^f=sum_(actual successful swaps e) f([B_e,A_e])。
Entry g-chain 的每个 inversion key pair 在实际 insertion 中恰交叉
一次，所以 W_g^f=sum_a J_a^f，含 gross 返回，不只计最终 endpoint
净变化。与普通 W_g 的区别必须保留：f 不覆盖某个 rank interval 时，
对应成功 move 可能没有出现在 W_g^f 中。

### 2. 同一 retained gap 产生非负 rank-weighted 采样缺陷

Entry x 真 q-sorted；next gap g 合法。令 d=gcd(q,g)，Q=q/d，
G=g/d。每个 d-atom 缩放后是 Q-held 旧链。固定旧链 A/B，
weighted shifted diagonal 是 sum_i [A_i>B_(i+c)] f([B_(i+c),A_i])。
随着 c 增加，B 的 rank 增加，区间缩小；失去的 pair 的费用非负。
因此该 diagonal 序列非增。另一个 physical direction 同理。
§479 的 first partial block + 后续 full G-block 采样证明逐项成立：

\[
 T_{q,g}^f(x)=
  \sum_{a\ge1}\min\{G-1,\lceil aG/Q\rceil-1\}J_a^f(x),\qquad
 R_{q,g}^f(x):=I_d^f(x)-W_g^f(x)-T_{q,g}^f(x)\ge0.
 \tag{480.2}
\]

不要求各旧链等长，不假定 actual prefix pushforward 均匀。
T^f 可沿 actual successful key-pair 的 ENTRY positions 直接重算，
其权重用该 pair 的原始间距/g；不是用每个 conceptual swap 固定长度
g 代替 pair lineage。所有 q/g/d、所有固定 rank 核共享同一实际数组。

### 3. 每个实际 swap 的两个非负 endpoint 差分

当前 inverted swap i<j，keys A=x_i>B=x_j。对其他 key c 定义

\[
 L_f(c;A,B)=[c>B]f([B,c])-[c>A]f([A,c])\ge0,
 \qquad
 R_f(c;A,B)=[c<A]f([c,A])-[c<B]f([c,B])\ge0.
 \tag{480.3}
\]

不满足 interval endpoints 顺序的项由 indicator 置零。
两个函数非负直接来自区间包含单调性：例如 c>A 时
[A,c] subset [B,c]。对内部 rank strip B<c<A，L=f([B,c])、
R=f([c,A])；对 strip 之外也可能非零，不能继续使用无权的 bare strip
计数来代替这个 weighted flux。

令 u=i mod d、v=j mod d。精确 inventory change 是

\[
 \begin{split}
 \Delta I_d^f={}&-[u=v]f([B,A])
   +\sum_{k<i}([k\bmod d=u]-[k\bmod d=v])L_f(x_k;A,B)\\
 &+\sum_{k>j}([k\bmod d=v]-[k\bmod d=u])R_f(x_k;A,B)\\
 &-\sum_{i<k<j}
       \left([k\bmod d=u]R_f(x_k;A,B)
             +[k\bmod d=v]L_f(x_k;A,B)\right).
 \end{split}
 \tag{480.4}
\]

证明逐个受影响的 physical pair 比较 before/after indicators。
同一 residue 时两个外侧差分抵消；不同 residue 时 direct pair 不属于
I_d^f，外侧和保留为 signed endpoint flux，中间项为非正。
本式没有让任意 joint rank×physical upset 获得免费的单调性，
也没有构造已被 §357/358 排除的双坐标 particle injection。

### 4. Actual internal dissipation 与同一个 output 的余量

若 d|g，每个实际 g-swap 的 u=v，定义
V_d^f(e)=sum_(i<k<j,k mod d=u)(L_f(x_k)+R_f(x_k))>=0。
沿完整 pass 求和，并记 V_d^f 为全部这些非负项之和，得到

\[
 I_d^f(x)-I_d^f(y)=W_g^f(x)+V_d^f(x),\qquad
 \boxed{\ V_d^f(x)+I_d^f(y)=T_{q,g}^f(x)+R_{q,g}^f(x)\ }.
 \tag{480.5}
\]

这将 rank×residue pair-lag occupation 接到实际 endpoint 耗散和
真实 post-stock；不是独立挑选一个 next-pass worst input。

三种校准严格成立：

\[
 \begin{array}{ll}
 f\equiv1:&V_d^f=2B_d\quad\text{恢复 §479};\\
 f([b,a])=a-b:&
     V_d^f(e)=(g/d-1)(A_e-B_e);\\
 f([b,a])=[b\le u<u+1\le a]:&
     V_d^f=(g/d-1)W_g^f.
 \end{array}
 \tag{480.6}
\]

最后一个是实际 binary cut mass drop 的已知校准，不作为新 binary
复杂度结论。一般 separated two-endpoint rectangle f 则保留 cut
观察量遗漏的两秩端点关系。

### 5. 全 word、全部 atoms、多个 rank 核使用同一轨道

固定 actual word，P_d 为 d|g_j 的内部 passes；
F_d^f 为其余 passes 按 480.4 计算的真实 signed flux 总和。
任选取得事件 A_d，只要求当时真持 q_j 且 gcd(q_j,g_j)=d。
与 §479 同样 telescoping，但把无权 2B 换成 V^f：

\[
 \begin{split}
 W_{\rm int}^f(d)+\sum_{j\in A_d}(T_j^f+R_j^f)
  ={}& I_d^f(x_0)-I_d^f(x_t)+F_d^f\\
     &+\sum_{j\in A_d}I_d^f(x_j)
          -\sum_{j\in P_d\setminus A_d}V_{d,j}^f.
 \end{split}
 \tag{480.7}
\]

该式同时对全部 d 及全部固定合法 rank 核成立；非负 mixture 可对
同一历史精确相加。Verifier 直接核实组合核的 W/T/R/初末库存/flux/
reserve/其他耗散均等于同一输入上两个核的和，不取各自 worst maxima。

若要覆盖 ordinary moves，必须另有足够 rank-residue coverage：

\[
 \sum_{\substack{d\mid g_j\\\ell}}
    \omega_{d,\ell,j-1} f_\ell([B_e,A_e])\ge1
 \quad\text{对该 pass 的每个实际 successful swap }e.
 \tag{480.8}
\]

可用对所有可能 rank pairs 的较强条件来保证 deterministic ALL-input
覆盖；不能因某个 rank rectangle 成本已控就宣称全 W 已控。
对满足覆盖的 joint mixture，480.7 左端的 paid W 项覆盖真实 W_total。

改变各 checkpoint 的 mixture 权重仍必须保留 actual reprice：

\[
 {\cal R}_{\rm price}
   =\sum_{j,d,\ell}
        (\omega_{d,\ell,j}-\omega_{d,\ell,j-1})
             I_d^{f_\ell}(x_j).
 \tag{480.9}
\]

其余 time-weight ledger 与 §479 一样，库存势
P_j=sum_(d,ell)omega_(d,ell,j) I_d^(f_ell)(x_j)，所有 pass 以旧权收费。
不存在换一个 rank/atom mixture 就免费获得同一 initial stock 的许可。

### 6. 同一 actual output 的 endpoint×residue×semigroup 容量

给定当前 checkpoint 真持 retained semigroup S（含 0）。
固定 rectangle f_(u,v)([b,a])=[b<=u<v<=a]。
在 physical d-atom r 中，长度为 n_r，
low_r=#{keys<=u}，high_r=#{keys>=v}，并定义真实有限孔洞数

\[
 \Gamma_r(S:d)=
    \#\{1\le k<n_r:kd\notin S\},\qquad
 I_d^{f_{u,v}}(x)\le
   \sum_{r=0}^{d-1}
     \min\{\mathrm{low}_r\,\mathrm{high}_r,\,
             \Gamma_r\,\mathrm{low}_r,\,
             \Gamma_r\,\mathrm{high}_r\}.
 \tag{480.10}
\]

证明：该 atom 的任意实际 key 在 same-d inversions 中的 degree
至多 Gamma_r，由 §304 的 A,B,A+B 同时属于 finite holes 的注入
证明。Rectangle 的每条逆序有一个 LOW endpoint、一个 HIGH endpoint；
分别对任一侧握手再加全部 pair 数，即得三个同时有效的上界。
low/high counts 是真实当前 atom 的 key 数，不是独立可选的分布。
S 是所有已持约束的联合 semigroup，不分别累加多个 divisor 的孔洞。

因此 480.7 的 selected post-stock 可用同一 actual output 的
480.10 支付。若尚未取得 retained constraints，或者 microstep
暂时破坏了旧 order，就不能使用该 checkpoint 容量；该界只在实际
held 的完整边界应用。外部 pass 会改变 atom low/high counts，其
rank-residue injection 已由 480.4 保留。

更粗但可不观察各 atom 分布的安全界为

\[
 I_d^{f_{u,v}}(x)\le
   \min\{(u+1)(N-v),\
          \Gamma_{\max}\min(u+1,N-v)\}.
 \tag{480.11}
\]

多个 rectangles 可以非负共同求和，但仍只是共同输入的 upper，
不声称这些容量同时 sharp。一般 interval-upset 不必是正 rectangle
mixture；480.10 仅对已显式给出的 rectangle 或其非负 mixture 使用。

### 7. 正向用途、验证与剩余终局义务

这个提升把 §479 的纯标量残余，改成保留 rank 两端点的 weighted
transport。对外部 pass，正注入具体落在 480.4 两个 endpoint 差分
的 opposing residue sums 中，中间量实际消耗；对内部取得，非负
采样余量与 post-stock 精确分账。它允许将 endpoint Green 或
Abel–Carleson 的实际 rank mixture 作为核输入，不丢失 signed flux、
真实 held 约束和取得费用。

独立 verifier 通过：94980 个全部小 rank-weighted q/g/d 采样与实际
pair costs、1041465 个 rank-endpoint/residue inverted-swap flux
恒等式、976 个同一 whole history 的 mixture ledgers、300 个实际
binary-cut 校准、2904 个实际 acquired-prefix 后的 joint semigroup/
rank/residue 容量，并拒绝不满足 upset 的核。全尺寸论证由 monotone
diagonal sampling、逐 physical pair 的 480.4 和 §304 度界给出，
不由这些有限实例推断。

本节给的是 positive common-history occupation/capacity theorem。
仍需找到一个 fixed input-independent schedule 与 joint 权重族，
使 coverage、初始势、signed external flux、post-stock、reprice 和
comparisons scans 同时满足目标预算；没有完成最终 matching。
Uniform original INPUT 的期望仍须沿真实 prefix pushforward 取，
不能用 rank-graph 均匀状态或随机 word 代替。Goal 继续 ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_rank_residue_sampling_transport.py | 9db150c74f3eaf3e15ed658d698e78e402eec7c6e5bcb05a4cade688720ed23d |
| verify_root_rank_residue_sampling_transport.py | cf8e5e0fe6169ca724fab4677b72598035f4efd811a4a16ccc649b6cf450afac |
| scratch-root-rank-residue-sampling-transport-audit.json | 8be48c9ba6f359987b25bbdf9b5c7965a95f3925217281e0302249ce2a136276 |
