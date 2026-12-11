# §504 实际 moves 的 rank-span 退款与全部未加权再生实付

2026-10-16。Root 独立续 §503。将单调 rank-span 库存细化成所有
exact-position-lag、所有 rank-excess thresholds 的 hinge clocks。
由此把 ordinary successful shifts 精确写为 gross能量付款减去
实际 excess退款，并把未加权/调和费用的反复增长归入同一输入上
nondivisor passes 的真实库存耗散。覆盖任意N、所有gap顺序/重复/
趟数。新增未Lean，不声明文献首创。

### 1. 精确位置间距与 rank-excess 的共同单调库存

令 x 为长度n的rank permutation，ell>=1、整数r>=0，定义

\[
 L_{\ell,r}(x)=\sum_{i+\ell<n}(x_i-x_{i+\ell}-r)_+,
 \qquad H_{d,r}(x)=\sum_{a\ge1}L_{ad,r}(x).
 \tag{504.1}
\]

H_(d,0)=S_d 是 §503 的 actual d-chain rank-span。r>=n-1 或
ell>=n时各项为0。所有这些 quantity 都直接定义在普通数组，
不需要扩大实际输入、概率padding或给不同ranks选不同输入。

核心是 shifted hinge 的 exact Monge defect。a<=b、c<=d 时

\[
 (a-d-r)_++(b-c-r)_+-(a-c-r)_+-(b-d-r)_+
       =|[a,b]\cap[c+r,d+r]|\ge0.
 \tag{504.2}
\]

所以两个数组同序排序使该配对cost和下降。取 rank-separated
periodic extension X，以及其 shift数组 X_(i+ell)，在同一个
g-chain分别完整排序。第二个排序的bulk输出正是 X'_(i+ell)。
增长窗口两端只有固定宽度的边界差，cost有界，除以period数后
消失。跨 rank-separated block 的正向 pair没有inversion，r>=0
时hinge也为0；因此period平均恰等于普通有限L。由此严格得

\[
 \boxed{\quad
 L_{\ell,r}(F_gx)\le L_{\ell,r}(x),\qquad
 H_{d,r}(F_gx)\le H_{d,r}(x)
       \quad\text{对每个 }n,g,\ell,d,r.
 \quad}
 \tag{504.3}
\]

这是固定 exact position lag 的结论，比只对d倍数间距求和更细。
任意非负hinge组合也单调；特别任意normalized、nondecreasing
convex span fee的chain inversion库存单调。有限核验不是该量词
的证明，证明由504.2与完整pass的实际Monge配对给出。

### 2. 未加权 rank-span 尾的全部正生产预算

rank为整数，令N_(d,r)为d-chain中rank差至少r+1的initial inverted
pairs数。它有精确两个单调clock分解

\[
 N_{d,r}=H_{d,r}-H_{d,r+1},\qquad
 N_{d,0}=W_d(x),\qquad
 \sum_{t<T}(\Delta N_{d,r}(t))_+
       \le H_{d,r+1}(x_0)-H_{d,r+1}(x_T).
 \tag{504.4}
\]

W_d(x)在这里是“若此时执行完整d-pass”的未加权moves库存，不
宣称它沿其他gap单调。证明DeltaN=DeltaH_r-DeltaH_(r+1)，两项
H均不增，因此positive DeltaN最多消耗同一时刻的高阈值clock。
望远镜一次支付所有重新生成，任意长word、反复经过同一位置
都不重新领取初始预算。exact-lag版本也由相同差分成立。

这直接控制了 actual unweighted inversion数量的再生，补足
§503只用rank-span时的费用缺口。右侧是实际剩余excess的耗散，
尚需schedule几何证明其总量达到匹配阶。

### 3. actual successful shifts 的精确能量退款

完整g-pass的成功移动数恰为initial g-chain inversions，每对计1。
span与excess之差等于该计数，故由§503的Qdrop身份，严格有

\[
 \boxed{\quad
 W_g(x)=H_{g,0}(x)-H_{g,1}(x)
       =\frac{Q(x)-Q(F_gx)}{2g}-H_{g,1}(x).
 \quad}
 \tag{504.5}
\]

因此不能只把gross rank-span付款当moves；其excess退款可以很大。
对任意固定word或任意非负分析乘数b_t，都有完整同源exact ledger

\[
 \sum_t b_tW_{g_t}(x_t)
    =\sum_t\frac{b_t}{2g_t}[Q(x_t)-Q(x_{t+1})]
       -\sum_t b_tH_{g_t,1}(x_t).
 \tag{504.6}
\]

每项退款来自该pass之前同一actual输入；未用逐pass均匀化或
另一个最有利输入。ordinary C仍满足W<=C<=W+B，B=sum(n-g)_+，
所以refund账不替代failed comparisons或scans。

### 4. 调和等concave fees：不假设单调，改为实际再生付款

取span fee phi(0)=0、nondecreasing concave，定义
G_(d,phi)(x)=sum_(actual d-chain inverted pairs)phi(rankspan)。
其离散负曲率kappa_r=2phi(r)-phi(r-1)-phi(r+1)>=0。有限rank范围内

\[
 G_{d,\phi}=\phi(1)H_{d,0}-\sum_{r\ge1}\kappa_rH_{d,r},
 \qquad
 (G_{d,\phi}(F_gx)-G_{d,\phi}(x))_+
       \le\sum_{r\ge1}\kappa_r[H_{d,r}(x)-H_{d,r}(F_gx)].
 \tag{504.7}
\]

归一化phi(delta)=1_(delta>=1)时只有kappa_1=1，恢复actual未加权
W_d库存与H_(d,1)付款。调和fee phi(delta)=sum_(j<=delta)1/j时
kappa_r=1/[r(r+1)]，每对费用最多O(logn)，但它可以在其他pass
后增长；不能把“接近moves”作为单调性的依据。

一个 exact example：x=(2,0,3,4,5,1)，g=3后，d=2调和库存从11/6
增至2。该增加1/6在同一实际轨道上被504.7右侧支付；它不是
终局反例，也不否定使用有偿concave费用的正向路线。

### 5. 只有 nondivisor passes 能产生 d-chain fee

若d|g，g-sort的每个conceptual exchange都发生在同一d-chain内。
交换inverted endpoints A>B时，端点项phi(A-B)消失。对位置夹在
两端之间的key C：C<B时费用由phi(A-C)换成phi(B-C)，C>A时
由phi(C-B)换成phi(C-A)，B<C<A时两项正费用都消失；外部keys的
总费用不变。因此任何nondecreasing phi均有G_(d,phi)(F_gx)<=
G_(d,phi)(x)，无需phi convex/concave。

故concave费用的全history positive production有更尖锐的foreign
budget（foreign在此精确定义为d不整除g）：

\[
 \begin{split}
 \sum_{t<T}(\Delta G_{d,\phi}(t))_+
   &\le R_{d,\phi}(T):=
       \sum_{\substack{t<T\\d\nmid g_t}}\sum_{r\ge1}\kappa_r
                 [H_{d,r}(x_t)-H_{d,r}(x_{t+1})]\\
   &\le\sum_{r\ge1}\kappa_r[H_{d,r}(x_0)-H_{d,r}(x_T)].
 \end{split}
 \tag{504.8}
\]

同样，504.4的rank-tail count正生产只需用d不整除g的高阈值
hinge耗散支付。它不向divisor-related的正常消耗重复记债，也不
把foreign budget当无条件小；跨d复用仍需共同occupation控制。

### 6. 全word actual fees 的已付 foreign-regeneration 势

固定非负coefficients c_d，定义P_phi(x)=sum_d c_dG_(d,phi)(x)。
每个actual g-pass使自身G_(g,phi)完全归0；其余d|g的components
也不增加，nondivisor components的增加已由504.8支付。望远镜给

\[
 \boxed{\quad
 \sum_{t<T}c_{g_t}G_{g_t,\phi}(x_t)
     \le P_\phi(x_0)-P_\phi(x_T)
             +\sum_d c_dR_{d,\phi}(T).
 \quad}
 \tag{504.9}
\]

phi(delta)>=1对所有positive spans时，左侧支付actual weighted
moves sum c_gW_g；raw和harmonic两种费用均适用。与仅要求势
单调不同，本式允许状态费用真实生产，但production一次实付。
若要选time-dependent c_d，还要按§503的actual post-pass库存
支付repricing，不能免费上调价格。

### 7. 原始uniform INPUT 的所有rank-excess精确均值

对X~Unif(S_n)、n>=2、整数0<=r<n-1，令P_d(n)为actual d-chain
position pairs数，则

\[
 \mathbb E H_{d,r}(X)
   =P_d(n)\frac{(n-r-1)(n-r)(n-r+1)}{6n(n-1)},
 \qquad
 \mathbb E W_d=\frac{P_d(n)}2,\qquad
 \mathbb E H_{d,1}=\frac{n-2}{6}P_d(n).
 \tag{504.10}
\]

证明单个有序position pair的rank gap delta出现正向inversion
的概率为(n-delta)/(n(n-1))，对(delta-r)_+求和，用
sum_(u=1..m)u(m+1-u)=m(m+1)(m+2)/6。n1及r>=n-1取0。
后两式是gross减refund的同一INPUT均值；它们不允许在后继state
重置成uniform law。

### 8. 独立核验与未完成的渐近付款

verifier核156340个ordinary exact-lag/rank-hinge完整pass单调；
70个枚举全部原始INPUT的mean，8096个完整同源rank-tail foreign
regeneration账，176条raw/harmonic费用完整history、1760个actual
successfulexchanges的exact gross-minus-rebate。另5000个独立
shifted-Monge overlap恒等式，以及上述真实调和增长与退款付款。
全部最终核验通过。一次新verifier字典初始化拼写错误已修正再核，
未修改任何旧冻结源。无限量词由504.1–10的解析证明承担。

本节的正向推进是将此前的span付费细化为**实际moves退款与
未加权/调和再生的nondivisor hinge共同账**。接下来需要对具体
fixed schedules证明foreign预算及repricing的跨gap复用有匹配阶，
同时支付scans；不能将恒等式或initial均值直接升级成终局界。
主ALL-schedule worst matching与次uniform-original TOTAL NlogN
继续OPEN/ACTIVE；§496平均TOTAL Nlog^(3/2)N保持。新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_rank_excess_hinge_ledger.py | 54b0a40d88bac5f0fb2f073a3b93f3e774757d260054564e292ed25bb93e1bb2 |
| verify_root_rank_excess_hinge_ledger.py | d958c2f92ce56db26ad9962e1b4efa1dbe1f4e23d6e9578b168be2d2d678f257 |
| scratch-root-rank-excess-hinge-ledger-audit.json | 049758b365988f8d78b69a47b953b7077afad1d290f7983ea2081af320d74882 |
