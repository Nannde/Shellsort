# §520 完整word高阶矩、可调风险与同一固定词的有限族证书

2026-10-16。Root独立续519，推进主方向的risk/固定word接口。
新增正向结论是整条真实word的高阶TOTAL矩与可调置信构造，不是
逐pass重新挑最坏输入。全部gap顺序预定于INPUT之前，仍为标准
完整insertion。次方向519结论保持，主ALL-schedule worst匹配
仍OPEN/ACTIVE。新增未Lean，不作moment/Markov/cover一般方法首创声明。

### 1. 同一actual轨道的一阶drift提升成moment tower

沿518记delta=1/1024、B0=2^51。每趟Qnext<=Q逐样本成立，故
对任意整数s>=1、任意真实prefix sigma-field都有

\[
 \mathbb E[Q_{j+1}^s\mid\mathcal F_j]
    \le(1-\delta)Q_j^s+B_0nh_j^2Q_j^{s-1}.
 \tag{520.1}
\]

Q0时s1仍可用Q^0=1，右边为非负；没有除以Q。
这是actual Q的joint moment，rank/divisor内部相关性全部保留。
一阶drift并未自动给任意lambda下的exponential risk，下面明确
说明允许的moments与对应word law，不撤销386边界。

### 2. §519原word law本身已有八阶TOTAL矩

不改519的temperatures和停止阈值。取A8=2^76，alpha8191/8192，
精确有alpha^(2s)>=1-delta+B0/A8，对s1..4均成立。
由520.1对s逐级归纳，E Q_j^s<=A8^s*n^s*h_j^(2s)。
同一完整pass的W<=2sqrt(nQ)/h，Minkowski跨pass不要求独立。
逐highpass L8 norm<=2^39n，TOTAL norm<=2^40n+2n；末gap1
norm按519真实hlast<2H付费。得到

\[
 \boxed{\quad
 \left(\mathbb E_{w\sim R_N}T(w,x)^8\right)^{1/8}
      \le2^{57}N\operatorname{bitlength}(N),
 \quad T=W+C+B,\quad\text{每个fixed }x.
 \quad}
 \tag{520.2}
\]

smallbase为确定Pratt，有限范围直接满足。这里R_N与519完全相同，
没有悄悄减慢温度后仍称原分布的风险已改善。

### 3. 任意矩阶：在INPUT前确定更慢的word law

给整数q>=1，H_q=16384q，d_q=8192q，A=2^64。
若h0=floor((N-1)/2)<H_q用Pratt<N；否则独立uniform oddg_j
在[h_j,2h_j)，设

\[
 h_{j+1}=\left\lceil\left(1-\frac1{8192q}\right)h_j\right\rceil,
 \qquad R_{N,q}=(g_0,\ldots,g_{L-1},1),\quad
 L\le16384q\operatorname{bitlength}(N).
 \tag{520.3}
\]

q只由预先所需risk决定，不看actual INPUT，q1恰为519law。
h>=H_q时ceil保证严格下降。Bernoulli给所有1<=s<=q：
alpha_q^(2s)>=1-2s/(8192q)>=1-delta/4，而B0/A=delta/8。
520.1对s和j的归纳因此同时得

\[
 \mathbb E_{w\sim R_{N,q}}Q_j^s
      \le A^sN^sh_j^{2s}\qquad(1\le s\le q).
 \tag{520.4}
\]

同一pass的L_(2q) moves norm<=2^33N，TOTAL norm<=2^34N+2N；
hlast<2H_q使最后gap1的TOTAL norm<=2^49qN+2N。
Minkowski保留真实相关passes，所有scans/failed comparisons付款。
smallbase N<=32768q，bitlength(N)<=16+floorlog2q，Pratt的
TOTAL<=3N*b(b+1)/2<=26qNb。于是统一得到

\[
 \boxed{\quad
 \|T(w,x)\|_{L^{2q}(R_{N,q})}
      \le K_q(N):=2^{51}qN\operatorname{bitlength}(N).
 \quad}
 \tag{520.5}
\]

word生成expectedbits O(qlog²N)，integer arithmetic需另计；直接
逐步bigint构造为polynomial(q,logN)，不是免费runtime oracle。
全部支持word对ALL inputs确定排序，moment保证只针对WORD law。

### 4. 真实whole-word tail和任意INPUT prior的共同risk

对每个fixed输入x、任意a>=1，Markov给

\[
 \Pr_{R_{N,q}}\{T(w,x)>aK_q(N)\}\le a^{-2q}.
 \tag{520.6}
\]

对同一个word的任意固定INPUT概率law nu，也有
||E_(x~nu)T(w,x)||_(L2q(WORD))<=K_q(N)，由Minkowski/Fubini，
不要求不同输入、不同ranks或不同cost terms独立。此处prior须
在抽取word之前固定；不能用看到word后的adversary替换nu。

### 5. 指定finite adversary family：得到可精确核验的同一个word

F为M个预先指定的size N输入，q=ceil log2(2M)。所有x∈F
用同一抽取word，union bound不需要这些costs独立：

\[
 \Pr\{\max_{x\in F}T(w,x)>2K_q(N)\}
     \le M2^{-2q}\le1/4.
 \tag{520.7}
\]

因此可以离线反复生成word，对F的每个输入真实执行完整word，
只接受全部费用<=2K_q的那个word。输出时word已固定，实际输入
不参与选词；附上每个F输入的W/C/B作为exact有限族证书。
无预算限制的算法a.s.终止，expectedtrials<=4/3。
每trial expectedvalidation fee<=M*K_q，费用可与成功事件相关；
更新方程Etotal=Etrialcost+(1-p_success)Etotal仍给

\[
 \mathbb E\operatorname{ValidationCost}
      \le\frac43 M K_q(N).
 \tag{520.8}
\]

这是validation sorting费用；word生成/复制输入的离线开销另付。
有限trial/pass/evaluation预算到达时UNKNOWN，无部分成功word
冒充证书。不允许对不同F输入选择不同word再合并其cheap费用。

### 6. 回到主ALL-input义务：rankmetric cover的完整付费接口

506的charged distance给同一个完整word的actual W/C各1-Lipschitz。
scans与输入无关，所以T各输入差<=2d_K(x,y)。若F真为S_N的一
个半径R的cover，上述已核验的同一word满足

\[
 \boxed{\quad
 \max_{x\in S_N}T(w,x)\le2K_q(N)+2R.
 \quad}
 \tag{520.9}
\]

cover半径必须对完整S_N证明，不能从sampled universe推定。
这是主方向可检查的充分接口，尚未给具有matching参数的小cover。
取F=S_N时q~NlogN，界远不如Pratt，并不产生新主worst上界；
对大q smallbase本身已退回Pratt，不能把这一点说成突破matching。
因此后续需利用actual rank×residue结构缩减风险所需族，或发展
同一word law更强的增量risk。部分正向结论不完成长期goal。

新核验：8610个conditional scalar moment、2089个exact Bernoulli
tower、268个all-q finitebase参数；69个q1与原519完整law逐项一致、
21个真实risk production边界支持atom、4个巨大N可调word构造。
2880个明确provided-support的精确whole-word moments，保留了
同一WORD下非零INPUT成本covariances。真实排序有限族强制两次
拒绝后取得同一word，全部validation fee437；另3个production
实际INPUT验证。完整S8的40320输入给独立radius19 cover及实际
worst62/证书89，未冒充asymptotic。1003个family概率参数、5个
真UNKNOWN分支均通过。allsize proof由520.1–9承担，旧冻结
verifiers/audits未改/未重跑。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_whole_word_moment_risk.py | 0d0dd3b9016c10fe60a8390306ae0833b5b536271748d6cd3f239a6cfc11bbf5 |
| verify_root_whole_word_moment_risk.py | 38f2e1663957e60bf507382f2c4c9047826c2a391ccabd78b971780422cdfef7 |
| scratch-root-whole-word-moment-risk-audit.json | 0a9b0846d331a74d39e1c7b6bd034c36962f3d33c0f56947bcbe3f16adcbf6e7 |
