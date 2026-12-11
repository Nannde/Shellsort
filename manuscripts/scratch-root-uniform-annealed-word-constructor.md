# §516 输入出现前的均匀随机构造与多项式离线固定化

2026-10-16。Root 独立续 §§494–496、515。新增正向结果是消除
§496 的逐字精确枚举依赖：一个统一程序只看 N，便能生成完整合法
word，并将生成费用计入算法的平均总成本。另给多项式期望费用的
离线固定化，输出对未来输入固定的 word，具有严格的事前概率保证。
这里没有改善 log^(3/2) 指数；没有将随机 word 的均值说成每条 word
的确定保证。worst 匹配与原始 INPUT 平均 NlogN 都保持 OPEN/ACTIVE。
未 Lean，不作随机构造、Chernoff 或经验风险选择的一般首创声明。

### 1. 结论和随机模型

使用独立无偏 bits；在读取待排序 keys 之前，只由其长度 N 生成
word R_N。每条支持中的 word 都是 ordinary complete insertion
Shellsort，所有 gaps 在 [1,N)，N1为空，全部互异 keys 均能排序。
gap 的随机选择不访问待排序数组。令 Gen 表示 word 生成的 bit 工作，
排序仍按常规 key comparison / move / scan 模型收费，则

\[
 \boxed{\quad
 \mathbb E_{\rm WORD,\,X\sim Unif(S_N)}
       [W(R_N,X)+C(R_N,X)+B(R_N)]
       =O\bigl(N\log^{3/2}(N+1)\bigr),\qquad
 \mathbb E_{\rm WORD}\operatorname{Gen}(R_N)
       =O\bigl(\log^{5/2}(N+1)\bigr).
 \quad}
 \tag{516.1}
\]

故在 word-RAM sorting 模型上，加入 bit 生成工作也不改变前一阶。
这是一条具有高效统一 word 生成的随机算法定理，不再需要离线
枚举 N! 输入来执行排序。第6节另处理真正固定 word。该随机模型
和仅对 uniform ORIGINAL INPUT 取期望的 §496 固定 word 定理不同。
理想无偏 bits 的拒绝采样几乎必然终止，所有生成出的有限 word
确定排序；seeded PRNG 只作为核验重放，不承担独立 bits 的证明。

### 2. 完全指定的构造，并将有限 base 改为 Pratt

固定 n0=2^256。cap n>n0 时完全沿496：b=floor(log2(n-1))，
s=floor(sqrt b)，k=2^s，c=ceil(n/k)。递归取得同一 child word
Q_c；在输入出现前，从495的每个确定温度区间独立均匀选奇 gap，
接全部 2^a3^j<min(n,256k²) 的降序 cleanup，得到随机 merger w_n。
输出 k Q_c 后接 w_n。整个实际 node depth 只共用一次抽取的 w_n，
没有对每个 node 按已出现的 key set 改选 gap。

n<=n0 的 base 改用全部 2^a3^j<n 的降序 word。对 actual size n
及 n-1，每个 base gap g 的 2g、3g 都已完成或确实 vacuous；
每条 g-chain 仅有不相交的相邻 inversions，故 W_g<=m/2，
actual TOTAL<=3m。没有沿用 gap1 的巨大 n0*m base 预算。
Pratt<n0 的 pass 数小于33000，base TOTAL<=100000m。

每个 parent 的两个 actual sizes m=n,n-1，494/496 的 rank-tail、
bad-state、共同 cycle law 及全部已付 children 不变。496.4 给
E_WORD E_INPUT W_w<=m(128L+4P+1)，B<=m(L+P)，故

\[
 \mathbb E_{\rm WORD,\,U_{k,m}}[W_w+C_w+B_w]
       \le m(258L+10P+2)
       \le33400m(b+1),\qquad L+P\le133(b+1).
 \tag{516.2}
\]

这里期望始终是同一完整 w 的真实入口 law，未将各 pass 的入口
重新均匀。L<=129(b+1)、P<=4b，258*129+40=33322，给上式。
两个 sizes 的预算对同一个 word 分布成立，无须先选 joint minimum。

各 children 均确定排序，因此其输出分布只依原始 INPUT 的
rank allocation，不依 children 所用的随机 word。parent w_n 与
INPUT、children choices 独立。依 key set 条件化，入口恰为真正
uniform Fix(k,m)，这一步不假设随机 pass 保持 image 均匀。
同 depth node 的费用可以相关，线性期望足够，费用总乘数是 N。

### 3. 任意 N、全部实际费用与显式预算

同一 cap path 有 bnext=b-floor(sqrt b)，每个 s 区间最多三次。
令 S=floor(sqrt(floor(log2(N-1))))，N1单独处理。沿496.9得

\[
 \mathbb E_{\rm WORD,INPUT}(W+C+B)
   \le N[100000+33400(S+2)^3],\qquad
 p_N=|R_N|\le33000+133(S+2)^3.
 \tag{516.3}
\]

N<=n0 时更紧的逐 word 确定预算为3N*p_N，N1的量全部为0。
pass 数只依 N，与抽到哪些奇 gaps 无关。合法性、cap/cap-1
stitching、scaled child 的 W/C/B exact additivity 沿494/496；
没有 dummy random keys，也不免除完成 children 的 acquisition fee。
所有 C 都是实际 key comparisons，0<=C-W<=B；B逐趟实付。

### 4. word 生成本身的费用

对温度 h，奇 gap 数 a=|[h,2h)∩odd|。用 width=ceil(log2 a)
bits 拒绝掉 >=a 的值，然后取 firstodd+2value。a1不用 bits；
每次接受概率>1/2，得到严格均匀分布，期望抽取次数<2。
全部温度、arity、cap 与 cleanup 都由整数平方根、常数乘法、
bit shifts 构造。所有 scaled arities 为2的幂，global gap 只需
left shift。Pratt 列表用乘2/3生成及排序；常数33000可视为有限
base表，增长部分的排序 bit 工作在下列界内。

\[
 \mathbb E\operatorname{RandBits}(R_N)
      \le2(\lfloor\log_2N\rfloor+1)\sum_jL_j,
 \qquad
 \mathbb E\operatorname{Gen}(R_N)
      =O\bigl(1+\log^{5/2}(N+1)\bigr).
 \tag{516.4}
\]

输出 p_N 个 O(logN)-bit 整数已经在此内。用比较排序生成不同
Pratt gaps 只引入 O(P logP) 次 O(logk)-bit 比较；每层
P=O(b)，logP=O(logb)<=O(s)，总工作不超过 O((logN)^(5/2))。
整数平方根可用逐位算法 O(b²)，但 cap path 有 O(sqrt b) 层，
总仍 O(b^(5/2))；不把算术当免费。存储 word O(log^(5/2)N)
bits。若接口的 pass/draw 预算耗尽，明确 UNKNOWN，不返回部分
word 或虚构均值。理论算法取无限工作预算，拒绝采样 a.s.终止。

### 5. 从 word 分布选定可重复使用的固定 word

以下给通用选择引理，并具体用于上述 R_N。令 fee(q,x)=W+C+B，
对全部合法固定 word q 有 W<=Inv(x)<=N(N-1)/2，故用确定 p_N 得

\[
 0\le\operatorname{fee}(q,x)\le H_N:=N(N-1)+2Np_N,
 \quad \mu(q):=\mathbb E_{X\sim Unif(S_N)}\operatorname{fee}(q,X),
 \quad \mathbb E_{q\sim R_N}\mu(q)\le U_N\le H_N.
 \tag{516.5}
\]

U_N 取516.3（base用3Np）与H_N的较小值。这是已证解析 upper，
不能由 sampled average 冒充。以下一般记H,U。H0的N1单独输出空word。
给整数 q>=2，目标失败概率1/q。设

\[
 r=\lceil\log_2(2q)\rceil,\quad
 A=\operatorname{bitlength}(4rq),\quad
 m=\left\lceil16HA/U\right\rceil.
 \tag{516.6}
\]

独立抽 r 条 candidate words，另取 m 个真正独立 uniform S_N
训练输入，计算每条 candidate 的真实 TOTAL 样本和，选择和最小
的第一条。训练输入可以在 candidates 间共用；它们与所有 candidate
独立。部署时保存 word，未来实际待排序输入绝不参与选择。

### 6. 有限样本的严格事前保证，不伪称精确证书

对任意固定 candidate，bounded-cost Chernoff 只需独立训练输入。
若mu<=2U，样本均值>3U的概率<=exp(-mU/(8H))；若mu>4U，
样本均值<=3U的概率也<=同一值。证明对Z=fee/H∈[0,1]用
E exp(tZ)<=1+(exp(t)-1)EZ。上偏取t1/4，e^(1/4)<=31/24；
下偏取t-1/4，e^(-1/4)<=25/32，两个指数皆不大于-mU/(8H)。
不假设样本方差已知，不按所见平均值重新估计分布。

由 Markov，每条 candidate 有概率至少1/2满足mu<=2U；candidate
independence只在此用于其全部失败概率。对上/下训练事件用union：

\[
 \Pr\{\text{没有 }\mu\le2U\text{ 的 candidate}\}\le2^{-r}\le1/(2q),
 \qquad
 2r\exp[-mU/(8H)]\le\frac{2r}{(4rq)^2}\le1/(2q).
 \tag{516.7}
\]

在补事件中至少一个好 candidate 的 samplemean<=3U，而任何
mu>4U的candidate都达不到该阈值，因此 empirical minimum 满足

\[
 \boxed{\quad
 \Pr_{\rm preprocessing}
     \{\mu(\widehat Q_N)\le4U_N\}\ge1-1/q,
 \qquad \widehat Q_N\text{ 对全部实际输入确定排序}.
 \quad}
 \tag{516.8}
\]

第二个结论无概率失败，因为每条 candidate 自身都确定排序。
第一个是严格事前概率定理，**不能**把一次 sampled selection 的
输出说成其真实均值已经 exact 验证。代码状态区分 conditional PAC、
具体已证 sampler 的 PAC、确定 base/worst upper 与 UNKNOWN。
generic selector 必须由调用者给出已证明的均值前提。

若4U>=H，或整个支持为确定 Pratt base，直接输出一条即可获得
相应确定 upper，不必抽训练输入。一般算法的每次评估费用<=H，
且在选择前所有 candidates 都保持原来的已证均值<=U，因此

\[
 \mathbb E\!\sum_{i=1}^{r}\sum_{j=1}^{m}
                  \operatorname{fee}(Q_i,X_j)
      \le rmU\le rH(16A+1)
      =O\bigl(H\log q\log(q\log q)\bigr).
 \tag{516.9}
\]

实际训练可逐输入流式评估，存储O(N+rp_N)个整数。Fisher–Yates
用同一精确randbelow产生独立 uniform排列，word-RAM期望O(mN)
次抽样/交换，所需bits另计O(mNlogN)。N>=2时U>=N，所以该
RAM生成费用也被上式阶控制。word生成费为r*polylogN。
这是多项式期望 preprocessing，不含在单次部署排序费内；若把
第一次预处理也计入一次查询，不能宣称它仍为Nlog^(3/2)N。
直接使用第1–4节的随机算法则没有这笔预处理。

### 7. 同一条全 N 固定 family 的概率，不只逐 N

给Q>=2，对各N使用q_N=Q*N*(N+1)，预先生成/缓存对应固定word。
每个N的训练数据均与未来实际输入独立。可用可数product空间；
不要求不同N的成功事件独立。union bound精确给

\[
 \Pr\{\forall N\ge1:\ \mu(\widehat Q_N)\le4U_N\}
       \ge1-\sum_{N\ge1}\frac1{QN(N+1)}
       =1-1/Q.
 \tag{516.10}
\]

有限查询只需按N惰性生成并保存，未实际执行无限预处理。固定word
family在成功事件上有统一的原始INPUT平均TOTAL Nlog^(3/2)N。
此概率构造不替代496的确定性exact选择存在定理；它给多项式期望
离线合成及明确失败概率，并保留所有W/C/scans与训练费用。

### 8. 证明边界与下一接口

本节关闭已有平均上界的“执行时必须进行极慢精确选词”缺口，并把
一次选词改为可量化的多项式随机离线过程。worst-case over INPUT
未获新阶，均匀随机INPUT的NlogN目标未获证明，log^(3/2)保持。
所有 conclusions 只使用已注册494–496的mean lemma；不依赖尚未
证明的低温通用drift，也不把参照均匀σ当原始INPUT重新洗牌。
新的主接口仍是同一真实prefix下的small-tail取得/低温消耗及
跨gap的共同occupation预算；word生成/学习不替代该量化义务。

verifier的有限original-input枚举、普通插入轨道、精确随机range
分布、coherent-cap重放、finite训练概率积分与工作预算拒绝，均
只核实现及边界。all-N概率和渐近证明由516.1–10及引用引理承担。

本次核验：256个精确拒绝采样range、5913条精确排列支持路径；
46233个全部原始输入及230246个base Pratt pass费用检查；64个
完整local WORD支持atom、768条周期whole-word实际重放；162条
普通cap/cap-1全history。5个256至512bit的巨大N构造及28个
已付rank-transfer cap参数；10001条整数staircase/bitwork检查。
另5个含非零训练失败事件的exact有限概率积分、2条真实tournament
协议、96条实际固定word确定预算、4个真UNKNOWN资源分支与15个
countable-union有限部分和。全部通过，未重跑任何旧冻结verifier。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_uniform_annealed_word_constructor.py | 3f0bbe9fc5745fe2b5c884687c2e9486f5033628dd8eb126e86a9b0716012b23 |
| verify_root_uniform_annealed_word_constructor.py | 2695ba2075406e601d3d1370f6613408953ef7d8ddf5738107f7550dc8bcd6c9 |
| scratch-root-uniform-annealed-word-constructor-audit.json | 4af9a40bf9ee4497be658b6d7566687d78c2ab6f70ff76b0ad46d0404936f69d |
