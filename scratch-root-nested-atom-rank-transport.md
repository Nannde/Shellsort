# §532 嵌套 atom 的非负 rank 能量储备：共同极值、激活前不再生与任意 word 的实付 Abel 公式

2026-10-16，root 独立续推531。正向结果推广到任意合法固定 gap
word：局部秩能量的 coarsening difference 非负，全部嵌套 divisor
储备的非负加权初值最大值可由一个普通逆序输入同时达到；未来层
激活前的耗散有显式非负公式。真正混合旧 atoms 后，其能量再生由
同一个储备支付，保留 actual rank-span excess、repricing 和 scans。
不是声称这些付款的总量已经 nearlinear。新增未 Lean/外部审阅，
不主张 inversion/Q identity、Möbius 或 Abel 工具的优先权。
主 ALL-schedule 最优 matching 保持 ACTIVE。

### 1. 局部秩不能偷换成全局秩

对普通 N-key permutation x、整数 d>=1，将每条物理 d-chain 内的
keys 单独 rank-compress。定义 I_d 为链内 inversions 总数，
L_d 为这些局部 permutations 的 squared displacement Q 总和的一半，
E_d=d L_d。E_1=Q(x)/2，但 d>1 时局部 rank span 一般不同于
global rank span。N不必被 d 整除；d>=N时三个量全0。

对 i<j、d|(j-i)、x_i>x_j，记 ell_d(i,j) 为二者在该 d-atom 的
局部 numeric rank 差，则精确有

\[
 L_d=\sum_{\substack{i<j,\ d\mid j-i\\x_i>x_j}}
       \left(1+\#\{k:d\mid k-i,\ x_j<x_k<x_i\}\right),
 \qquad E_d=d\sum\ell_d(i,j).
 \tag{532.1}
\]

这是实际 rank×residue 的 pair/triple 计数。第三个 key 可以在物理
interval 外，不能把它当作普通 inversion-drop 的中间位置 bonus。

### 2. 全部 divisor 有一个正的共同 zeta basis

令 H_a 为：physical lag 恰 a 的 inversion pairs 数，加上
extreme ranks 组成 inverted pair (i,j) 的 rank triples 数，其中第三
个 key 处于二者 numeric ranks 中间，且 gcd(j-i,|k-i|)=a。
那么 H_a>=0，且

\[
 L_d=\sum_{d\mid a}H_a,\qquad
 H_d=\sum_{m\ge1}\mu(m)L_{md}\ge0,\qquad
 L_{\gcd(d,e)}+L_{\operatorname{lcm}(d,e)}-L_d-L_e
   =\sum_{\substack{\gcd(d,e)\mid a\\d\nmid a,\ e\nmid a}}H_a\ge0.
 \tag{532.2}
\]

所有和都在0<a<N内有限。正 basis 来自同一个输入，兼容全部
divisor overlaps。532.2针对 **L_d=E_d/d**，不能把 d 因子省掉后
错误地声称 E_d 本身具有同一个 Möbius positivity。
H_a 没有被声明逐 pass monotone；下面改用真正嵌套的储备。

### 3. 强 coarsening inequality 与真实非负分解

对 e|d，定义 R^I_(e,d)=I_e-I_d、R^E_(e,d)=E_e-E_d。
前者明显数 coarse atom 中跨 fine atoms 的 inversions。
后者虽含 d/e 物理尺度，仍然非负，且有一个具体分解。

把 F_d x 只作为分析用的完整 fine-chain sorting projection。
它保持每个 fine/coarse atom 的 key set。对 entry d-chain 的每个
inversion，ell_e>=ell_d；实际 d-sort 每对恰交换一次，故

\[
 R^E_{e,d}(x)=E_e(F_dx)
      +d\sum_{\substack{\text{entry }d\text{-chain}\text{inversions}}}
                  (\ell_e-\ell_d)\ge0.
 \tag{532.3}
\]

两项分别是 fine-sort 后仍剩的 coarse 能量，和实际 inversions 的
foreign-rank transport。普通 distinct ranks、任意不等长有限 atoms
都精确成立，无 padding 或周期近似。F_d 不需由算法执行才能定义
储备；如果真正执行，它的 W/C/scans 必须照付，不能当免费取得。

### 4. 全部储备的共同精确最大值

写 N=d a+b，0<=b<d，令

\[
 P_d(N)=b\binom{a+1}{2}+(d-b)\binom a2,
 \qquad
 C_d(N)=d\left[b\binom{a+2}{3}+(d-b)\binom{a+1}{3}\right].
 \tag{532.4}
\]

它们分别是 max I_d、max E_d，普通全逆序输入同时达到全部 d。
更强的结论是，对于任意有限 collection 的 nested edges (e,d)、
任意非负固定 rational weights lambda_(e,d)，有

\[
 \max_x\sum_{e\mid d}\lambda_{e,d}R^I_{e,d}(x)
   =\sum\lambda_{e,d}(P_e-P_d),\qquad
 \max_x\sum_{e\mid d}\lambda_{e,d}R^E_{e,d}(x)
   =\sum\lambda_{e,d}(C_e-C_d).
 \tag{532.5}
\]

关键是先证明每个 R^E 的 upper 为差值 C_e-C_d，而不是仅用 C_e。
固定 fine atoms 的 key sets，532.3 的第一项固定，各 rank spans
固定、差 ell_e-ell_d 非负。倒置各 fine chains 使所有这些 pairs
同时 inverted，从而不减 R^E。倒置后 E_d 恰 C_d，而 E_e<=C_e，
故 R^E<=C_e-C_d。全逆序 x 同时使全部 E_d=C_d，达到每个差值，
因此非负 weighted sum 也由同一个输入达到。R^I 用 pair inclusion
和相同逆序来源即可。不是未经证明地拼接独立 maxima。

532.5 是 **初始储备** 的 exact joint optimum，不是整条实际 word
费用的 optimum：执行之前已经耗散的储备下面会明确扣去。

### 5. 未来层在激活前不再生

若执行 g-pass 且 d|g，所有 swaps 均在 fine atoms 内。每个成功
exchange 的 endpoints i<j=i+g、keys A>B，在 coarse/fine atoms 的
局部 ranks 都保持同一 key set；记 ell_e、ell_d 为当时 rank span，
M_e、M_d 为物理 endpoints 之间、numeric ranks 在(B,A)内的对应
atom keys 数。标准两个耗散 identity 给

\[
 R^E_{e,d}(x)-R^E_{e,d}(F_gx)
        =g\sum_{\rm actual\ swaps}(\ell_e-\ell_d)\ge0,
 \qquad
 R^I_{e,d}(x)-R^I_{e,d}(F_gx)
        =2\sum_{\rm actual\ swaps}(M_e-M_d)\ge0.
 \tag{532.6}
\]

这些非负 terms 来自同一 rank strip 的不同 physical occupancy，
不是把能量耗散当 unit moves。该 monotonicity 要求 d|g；不允许
推广成任意 g。例如 x=(2,0,4,3,5,1)，e1/d5、完整g2使 R^E 从8增到9。

若 g 混合 fine atoms，仅需 e|g，则 coarse E_e 仍耗散，但 E_d 可以
增长。其精确外部 transport 也可直接计算：对 u=i mod d !=v=j mod d，

\[
 \Delta E_d=\sum_{\substack{k\equiv i\ (d)\\B<x_k<A}}(i-k)
              +\sum_{\substack{k\equiv j\ (d)\\B<x_k<A}}(k-j),
 \qquad
 \Delta E_d+g\ell_e=R^E_{e,d}(\text{before})-R^E_{e,d}(\text{after}).
 \tag{532.7}
\]

证明把 atom u 中 A 替换成 B：中间 t 个局部 ranks 依次升1，Q_u
改变2*sum(active_row-middle_row)；atom v反向，乘d/2即得。
这是 signed equality，不把 ΔE_d 或 R 的变化剪正。

来源 x=(2,0,3,...,N-1,1)、N=2t+2，标准gap1的第一个真实交换：
ΔE_2=2t，global rank-span excess仅1；R^E_(1,2)的真实减少恰2t+2。
这显示储备能精确支付真实的大再生，而非假定它可由本次 excess
单独给一个统一常数付款。

### 6. 任意 fixed word 的 running-gcd 激活账本

令任意合法 word 为 g_1,...,g_T，普通实际 states x_t。分析用
d_0>=1可任选，d_t=gcd(d_(t-1),g_t)。默认 d_0=N，初始 atoms为
单点，I/E都0；这没有额外执行非法 gap N。
定义 active J_t=I_(d_t)(x_t)、A_t=E_(d_t)(x_t)，非负 activation
purchase mu_t^I=R^I_(d_t,d_(t-1))(x_(t-1))，mu_t^E类似。
当 gcd不变时 purchase精确0。

令 X_t=sum_actual(ell_(d_t)-1)>=0，B_t为实际交换的 active-atom
middle counts之和。逐 pass 精确有

\[
 J_t=J_{t-1}+\mu_t^I-W_t-2B_t,\qquad
 A_t=A_{t-1}+\mu_t^E-g_t(W_t+X_t).
 \tag{532.8}
\]

对任意未来层 j>t，其 fine divisor d_(j-1)整除g_t。因此532.6
适用，future reserve在激活前只减不增。更精确地 mu_j 等于其
initial R_j(x_0) 减去此前全部真实 foreign-rank/middle耗散。
所有 initial R_j(x_0) 作为同一条嵌套链望远镜到
E_(d_T)(x_0)-E_(d_0)(x_0)（I类似），没有重复购入别的层。

设 a_t=1/g_t，按真正 word 次序，不假定 gap 递减，则

\[
 W=\sum_t\frac{\mu_t^E}{g_t}
      +\frac{A_0}{g_1}-\frac{A_T}{g_T}
      +\sum_{t<T}\left(\frac1{g_{t+1}}-\frac1{g_t}\right)A_t
      -\sum_tX_t.
 \tag{532.9}
\]

上式是实际 acquisition+再生+repricing+退款的共同 Abel 公式。
它对任意顺序、重复、趟数成立，不要求word完成排序；terminal不删。
X_t是当前active atom内的局部 rank excess，不能换成global excess
再把未来层的foreign-rank耗散也扣一遍。

还可把这些已付款的退款写成一个非负 triangular occupation matrix。
令 F_(s,j) 是第 s 趟真实 swaps 在未来第 j 层消耗的
sum(ell_(d_j)-ell_(d_(j-1)))，s<j。由532.6有

\[
 \sum_t\frac{\mu_t^E}{g_t}
  =\sum_j\frac{R^E_{d_j,d_{j-1}}(x_0)}{g_j}
     -\sum_{s<j}\frac{g_s}{g_j}F_{s,j},\qquad F_{s,j}\ge0,
 \quad X_{d_T,s}=X_s+\sum_{j>s}F_{s,j}.
 \tag{532.10}
\]

所以跨尺度退款的系数是实际 g_s/g_j，不是每层独立相加的常数1。
每个 foreign rank 在嵌套 residue shells 中有唯一层；第二式精确
划分 coarsest excess，禁止把它与未来层退款重复扣除。将第一式
代回532.9得到共同 initial-fund 减非负 actual occupation 的形式。

### 7. 一个不依赖输入的有限 word 上界及530接口

用532.5和激活前损失非负，sum mu_t^E/g_t 的 sharp initial-fund
upper为 sum (C_(d_t)-C_(d_(t-1)))/g_t。
对 repricing 只把正系数乘上 active class 的安全上界；若暂无更强
class，就用 C_(d_t)。得到全部有限 N、全部原始 input 的

\[
 W\le\sum_t\frac{C_{d_t}-C_{d_{t-1}}}{g_t}
       +\frac{C_{d_0}}{g_1}
       +\sum_{t<T}\left(\frac1{g_{t+1}}-\frac1{g_t}\right)_+C_{d_t}.
 \tag{532.11}
\]

空word取0。可同时取逐pass chain caps与globalInv cap的minimum。
532.11不是声称改进Pratt阶；它使共同初始资金与后来重定价分开，
更强的 attained-class bound 可以只替换相应正系数。

在530实际 CRT prefix，第j阶段 d_j=q/productprocessed radices，
A_j<=d_j N[V_j-(q_j^2-1)/12]/2，J_j<=N U_j。
这些是同一个真实 prefix 的安全上界，可以代入532.9的正 repricing
项。首q取得费仍由531支付；若从首q之后开始分析，d0=q、A0=J0=0。
尚未证明相应 weighted purchases/repricing的总量足够小，不能就此
宣布完整最优复杂度已闭合。

comparisons精确 C=W+sum(N-g_t)-R_records；scans也实付。
因此 TOTAL=2W+2sum(N-g_t)-R_records。原始WORD/INPUT分布没有
被替换，本节全为deterministic同一输入的有限恒等式和上界。

### 8. 实现与复现

pure module scratch_root_nested_atom_rank_transport.py：本地rank energy、
正pair/triple histogram、精确共同reserve caps、actual micro transport、
running-gcd ledger和 O(T) arithmetic的all-input scalar word bound。
显式轨道超预算UNKNOWN，无partialledger；scalar不展开输入。

新 verifier 使用独立普通insertion和局部rank重算，检查全部小输入
的reserve/共同extrema、zeta/Möbius、supermodularity、真实micro交换、
完整任意word、未激活层的所有非负耗散及CRT付费前缀的接口。
一般proof是532.3--532.9的全参数真实交换/排序投影推导；有限核验
用于审查实现，不替代无限参数证明。

最终 verifier terminal exit0。独立使用保存 key/右移的标准 insertion，
核对生产 ledger 的 conceptual swaps：5913 个原始排列、46232 个独立
local-rank states、114301 个 nested reserve inequalities、5913 个
weighted common-extremum checks；873 个 positive pair/triple histograms、
4166 个 Möbius atoms、40318 个 supermodularity checks；1981 个正
projection decompositions、3999 个 internal/external microswaps。
280 条实际任意 word ledgers/triangular occupations，595 个 activation
stages、801 个 future-layer checks；12 条实际已付 CRT prefix 接口、
16 个530 class bounds；7个任意大再生的精确付款族，1个超出
internal-monotonicity假设的校准；3个N到2^10000的scalarwordbounds；
3个UNKNOWN无partialledger，5个非法声明拒绝。

| frozen file | sha256 |
|---|---|
| scratch_root_nested_atom_rank_transport.py | 42e872655e84895abf9aff33e1aa4e222822c5f2b81c5e24c27f5cd79f922695 |
| verify_root_nested_atom_rank_transport.py | ed2b3aa26b731174f407cb404aeecb517666119c0352f008cd43706ca863821e |
| scratch-root-nested-atom-rank-transport-audit.json | 6101c8e6415678ef936fefb7ef20cac5c2c3d8e9407db841d887b4e65bfbf1f5 |
