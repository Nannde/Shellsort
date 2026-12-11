# §483 一个明确全 N 固定 word 的真平均主项：纯三进制 merger、完整 parity 拼接与 actual comparisons

2026-10-16。Root 独立继续 §481/482，补一个正向可执行构造及全尺寸
解析平均式。Gap support 是经典 Pratt 的全部 2/3-smooth integers；
不声称新 gap family、新 O(Nlog^2 N) 时间阶或全局最优性。
本节明确选定其中一种 column order，沿真实 uniform ORIGINAL INPUT
的完整历史计算 moves/comparisons 主项。新增推导未 Lean 验证。
以下 log 未注明底数时为 natural logarithm。

### 1. 全 N 构造及结果

对任意 N>=2，令 P_N 为所有 3^b<N 按递减排列的 binary merger。
完整 word G_N 将所有 distinct 2^a3^b<N 依次按 a 递减、同一 a
内 b 递减执行。例如

\[
 {\cal G}_{16}=(8,12,4,6,2,9,3,1),\qquad
 {\cal G}_N=
 \mathop{\rm concat}_{a\ {\rm decreasing},\,2^a<N}
       2^a P_{\lceil N/2^a\rceil}.
 \tag{483.1}
\]

这是标准完整 insertion passes，任意 N 不补实际 dummy array，
所有 gaps 在 1,...,N-1，word 与 realized input 无关。
对于 uniform N-key original permutations，

\[
 \boxed{\quad
 \mathbb E W_{{\cal G}_N}
   ={N(\log N)^2\over12\log2\log3}+O(N\log N),\qquad
 \mathbb E C_{{\cal G}_N}
   ={7N(\log N)^2\over12\log2\log3}+O(N\log N).
 \quad}
 \tag{483.2}
\]

它给这个明确 fixed full-sorting word 的 sharp leading means，
不是对未知最优 schedule 的 lower/upper matching。
随机性只在 INPUT，排序过程和 gap 顺序完全确定。

### 2. Fixed pure-three merger 的精确 bridge 公式

写 N=2m+epsilon。§275/469 已证明 P_N 的 actual paired-edge action
等于整数 e 的 nonzero balanced-ternary digits 数 H(e)。
P_N 的最大 gap<N，且 m 在其完整 balanced-digit 半径内，所以任意 N
不需要补上一个非法的大 gap。复用 §482 的实际 uniform Fix(2) law，

\[
 M_3(N):=\mathbb E_{U_{2,N}}W_{P_N}
       =\sum_{e=1}^{m}\mu_e(N)H(e).
 \tag{483.3}
\]

算法以 exact binomial numerators/Fractions 计算本式。
这不是在每一趟后重置为 uniform Fix(2)：H 已含同一个 input rank
path 沿整个 fixed word 的 gross action。

### 3. Bridge 量级与两个共同 moments

令 b_j=binom(N,m-j)/binom(N,m)。由 §482 的 product formulas，
对 1<=j<=m，
b_j<=exp(-j^2/(3m))。因而以下界的常数对 even/odd N 统一：

\[
 \mu_1=O(\sqrt m),\qquad
 S_m:=\sum_{e=1}^{m}\mu_e
       =m-\sum_{j=1}^{m}b_j=m+O(\sqrt m),\qquad
 Q_m:=\sum_{e=1}^{m}e\mu_e=O(m^{3/2}).
 \tag{483.4}
\]

精确 mass identity 来自总 upsteps=m+epsilon，扣去 edge 0：
even 时 E U_0=sum_(j>=1)b_j；odd 时 E U_0=1+sum_(j>=1)b_j。
这也可直接对 §482 binomial tails 求和。
Q_m 用 mu_e<=2sum_(j>=e)b_j 给
Q_m<=sum_j j(j+1)b_j，再用同一个 Gaussian sum bound。
没有独立最大化不同 ranks 的 occupation。

### 4. Weighted digits 的 Abel 估计，含明确有限尾项

令 delta_j(e) 是第 j 个 balanced-ternary digit 非零的 indicator。
它关于 e 的周期是 p_j=3^(j+1)，每周期恰 2p_j/3 个非零位置。
因此 prefix discrepancy 的绝对值至多 p_j。§482 的 mu_e 非增，
离散 Abel 求和严格给

\[
 \left|\sum_{e=1}^{m}\mu_e\delta_j(e)
                  -\frac23S_m\right|\le p_j\mu_1.
 \tag{483.5}
\]

取 J 使 3^J<=sqrt(m)<3^(J+1)。对 j=0,...,J-1 求和，
sum p_j=O(sqrt(m))，所以总误差 O(m)。主项为 (2/3)J S_m。

高位不能免费删除，但若 delta_j(e)=1，必有 3^j<=2e-1。
因此所有同一 e 的高位满足

\[
 \sum_{j\ge J}\delta_j(e)\le
        \sum_{j\ge J}{2e\over3^j}
        ={3e\over3^J},\qquad
 0\le\sum_e\mu_e\sum_{j\ge J}\delta_j(e)
       \le{3Q_m\over3^J}=O(m).
 \tag{483.6}
\]

这是真实高位 occupation 的支付，不用固定最大高度代替期望。
结合 J=(1/2)log_3m+O(1)，以及 sqrt(m)log m=O(m)，得到

\[
 \boxed{\quad M_3(N)
      ={m\over3}\log_3m+O(m)
      ={N\log N\over6\log3}+O(N).\quad}
 \tag{483.7}
\]

所有误差常数对全 N 统一。有限核验中分别复测每位的 exact prefix
discrepancy、weighted Abel error、未截掉的 high-digit term 及 483.6；
渐近依据是以上估计，不由拟合常数得出。

### 5. Merger 的 actual comparison transfer

任意 2-sorted ordinary input 的一条 odd g-chain，沿 physical order
交替取自两条 increasing parity subsequences。因此 prefix minimum
records 最多是 chain root 和第一次遇到另一 parity 的 key，共至多
两个；以 R_g 记所有 g-chains 的实际 record 数，便有 R_g<=2g。
它只需要 entry 的 2-order，不假定 microstep 全程保留该 order。

标准 insertion 精确恒等式与 pure-three geometric sum 给

\[
 C_{P_N}=W_{P_N}+N t_N-\sum_{g\in P_N}R_g,\qquad
 0\le\sum_gR_g\le2\sum_{g\in P_N}g=O(N),\qquad
 t_N=\lceil\log_3N\rceil.
 \tag{483.8}
\]

Hence E C_(P_N)=7N log N/(6 log3)+O(N)。
这里计入全部真实失败比较，没把 C=W+scan 当作逐趟等号。

### 6. 全 N 完整排序与不等长节点的 exact 拼接

在 a-column 开始前，所有更大 2-adic columns 已执行，特别地 2d-order
已持或其 gap>=N vacuous，其中 d=2^a。
所以每条 physical d-residue list 的两个 parity children 已经完整
排序。该 column 的 actual passes 恰是该 list 的 pure-three merger。
若全数组使该 list 长度为 n 或 n+1，两者使用同一 P_(n+1)；
在 n-list 上多出的 gap 如有也恰>=n，vacuous，因此其实际费用等于
P_n。归纳到 d=1，完整数组有序。

同样可以用经典 Pratt closure 核对：每个 g 执行时，2g 和 3g 都已持
（更早执行或>=N），故 g-chain 仅可能有 pairwise-disjoint 相邻
inversions，每趟 W_g<=N/2。这个经典 worst upper 保留，但不承担
下面精确均值证明。

对 uniform original INPUT，在每个 node **仅条件于该 node 的 rank
set**，其原始排列均匀；两个 children 的完整排序输出按 §482 的
factorial preimage 计数恰为 uniform Fix(2)。
其他节点的费用可以相关，线性期望足够。令 d=2^a<N，
n=floor(N/d)、s=N-dn。则全 N exact identity 为

\[
 \boxed{\quad
 \mathbb E_{\mathrm{uniform}\ S_N}W_{{\cal G}_N}
   =\sum_{\substack{d=2^a\\d<N}}
       \bigl[s\,M_3(n+1)+(d-s)M_3(n)\bigr],
 \qquad M_3(1)=0.
 \quad}
 \tag{483.9}
\]

它来自一个真实 fixed word 的 disjoint physical nodes；不是先选
各尺度的独立 uniform images 再拼费用。所有节点的输入 rank sets
沿同一 original 传递，取得 children 的费用完整包含在其他 columns。

### 7. Exact 平均式的主项与全部扫描

每个 column 的 node sizes n_r 取 floor/ceil(N/d)，总和 N。
因此 sum_r n_r log n_r=N log(N/d)+O(d)。
把 483.7 代入 483.9，全部 O(n_r) 项每层共 O(N)，
一共 L=ceil(log_2N) 层。于是

\[
 \mathbb E W_{{\cal G}_N}
  ={N\over6\log3}
      \sum_{a=0}^{L-1}\log(N/2^a)+O(N\log N)
  ={N(\log N)^2\over12\log2\log3}+O(N\log N).
 \tag{483.10}
\]

每个 g-pass 的 entry 已持 2g-order，所以同一个 record bound R_g<=2g
也直接对整数组的各 g-chains 成立。
Smooth support 的 lattice count 和按 columns 的 geometric sum 是

\[
 p(N):=\#{2^a3^b<N}
       ={(\log N)^2\over2\log2\log3}+O(\log N),\qquad
 \sum_{g\in{\cal G}_N}g=O(N\log N).
 \tag{483.11}
\]

因此实际 whole-word 比较数精确为 C=W+Np(N)-sum_gR_g，
扣除的 records 总量 O(Nlog N)，得到 483.2 的第二个主项。
不只移动，所有 mandatory scans 和失败比较都已支付。

对任意 realized input，经典 per-pass bound 另给
W<=Np(N)/2、C<=3Np(N)/2。483.2 是此确定 word 的 uniform INPUT
精确平均主项，不是从这个 worst bound 推出的经验比例。

### 8. 可复现核验与最终问题边界

独立新 verifier 通过：26363 条全部小 uniform binary input histories、
15 个 exact merger means、20000 个 balanced digits/actual folds、
29523 个 digit prefix discrepancies；409113 条全部 original complete
grouped-word histories，覆盖 N=1,...,9，并对这些非 2 的幂尺寸的
uniform original moves exact mean 与 483.9 逐项核对。

另948条较大任意 N 的 ordinary sorting/actual-record histories，
316个 exact weighted-digit Abel decompositions，6个较大 full-word
mean calibrations。records 从 literal insertion 中独立统计，公式
计算不导入旧 mutating verifier；新算法只读复用 §482 coefficients。
All-size sorting/leading means 由以上归纳和求和证明，未 Lean 验证。

这是一个正向、明确、任意 N、fixed input-independent、完整支付
children prefix、binary actual orbit、block stitching 和 comparisons
的 full sorting 结论。Support 和 O(Nlog^2 N) 级别本身是经典的，
这里没有声称改进 unrestricted 已知 asymptotic upper，更没有将本
word 的 sharp mean 认作所有 schedules 的最优 mean。

§481/482 的增长 lower 与本构造共同表明 completed binary barrier
路线仍有 loglog 间隙，但无法达到平均 TOTAL O(Nlog N)。
原主目标的 unrestricted matching 与次方向的一般 fixed schedules
均继续 OPEN/ACTIVE。之后应把该全历史可算构造用作真正 cross-level
interleaving 的定量基准，而不能只增加局部符号势或忽略 scans。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_grouped_pratt_uniform_mean.py | 2c8c3d2ad8b6738fe428dddec35e0a9aa91dead2560a9073a1c77581ed919183 |
| verify_root_grouped_pratt_uniform_mean.py | aaa940dc11cd93b2224ad6110989886c58e4b8e7b7164aeb1b5290398004337c |
| scratch-root-grouped-pratt-uniform-mean-audit.json | 98476860cfea5c4c1014f787729393ce86e4784017dd1460f65e83cfa6b771c3 |
| scratch-root-grouped-pratt-uniform-mean-lab.json | 22c361251df8cff4d8b32c5208fadf7ef6cdbc254a16ffcb2e2711a183e5500e |
