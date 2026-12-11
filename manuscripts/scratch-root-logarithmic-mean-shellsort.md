# §519 任意N的完整Shellsort：随机word逐输入期望及固定word原始平均Theta(NlogN)

2026-10-16。Root独立续518，完成其全排序付款。所有primitive仍是
标准complete insertion Shellsort；gap word可非单调、允许重复，
符合本项目ALL legal fixed schedules的定义。完整word在INPUT前
确定，最后gap1保证每条word均排序全部互异keys。新增未Lean，
不作文献首创声明。此节关闭项目次方向的存在性上界，主确定性
worst-case matching仍未解决，goal保持ACTIVE。

### 1. 两个不同量词的结论

存在输入无关的有限word分布R_N，对每个固定ordinary input x都有

\[
 \boxed{\quad
 \sup_{x\in S_N}\mathbb E_{w\sim R_N}
       [W(w,x)+C(w,x)+B(w)]
       =O(N\log(N+1)),\qquad |w|=O(\log(N+1)).
 \quad}
 \tag{519.1}
\]

该随机算法的word生成期望bit工作O(log²(N+1))，也可计入同阶
sorting TOTAL。随机性只在gap word，不是随机比较配对或region
操作。更有一个可计算的、只依N的确定word family Q_N满足

\[
 \boxed{\quad
 \mathbb E_{X\sim Unif(S_N)}
        [W(Q_N,X)+C(Q_N,X)+B(Q_N)]
       =\Theta(N\log(N+1)).
 \quad}
 \tag{519.2}
\]

519.1是每个fixed input上的WORD期望；519.2的word先固定，期望
只来自原始INPUT。它们都不是某条固定word的ALL-input worst
O(NlogN)定理，不与主comparison lower冲突。

### 2. 完全指定的任意N构造

设H=2^14、A=2^64、alpha=8191/8192。N1取空word。
令h0=floor((N-1)/2)。若h0<H，用全部2^a3^b<N的降序Pratt word。
否则，只要h_j>=H，独立均匀取odd g_j∈[h_j,2h_j)，然后令

\[
 h_{j+1}=\lceil8191h_j/8192\rceil,
 \qquad R_N=(g_0,\ldots,g_{L-1},1).
 \tag{519.3}
\]

temperatures和L完全由N确定，每个g可在INPUT出现前一次抽取。
所有g<2h0<=N-1，故每个pass合法；最后gap1真实完成sorting。
不对抽到的word重排gaps，实际顺序是证明的一部分。
不把某个已见INPUT用于选择后续gap，不在passes间重置分布。
所有原始N直接在原array排序，无padding、无未付children条件。

### 3. 完整实际轨道的能量归纳

518给每个当前普通state的条件drift，delta=1/1024、noise2^51。
初始rank permutation Q0<=N(N-1)²，且high phase开始时h0>=H，
故Q0<=A*N*h0²。完全有理的参数不等式为

\[
 A\left[\left(\frac{8191}{8192}\right)^2
              -\left(1-\frac1{1024}\right)\right]\ge2^{51},
 \qquad \mathbb E_w Q(x_j)\le A N h_j^2.
 \tag{519.4}
\]

归纳先在同一真实prefix条件化，再取期望，hnext>=alpha*h使式
成立。输入x任意固定，整条history可以高度相关，未用uniform
INPUT或辅助σ law。所有divisor/nondivisor gaps均在518中覆盖。

### 4. successful moves和actual comparisons/scans逐项付款

每个完整g-pass的chain inversion与footrule满足
W_g<=2sqrt(NQentry)/g。用g>=h和519.4、Jensen，high每pass有

\[
 \mathbb E_w W_{g_j}(x_j)\le2^{33}N,\qquad
 \mathbb E_w(W+C+B)_{g_j}\le(2^{34}+2)N.
 \tag{519.5}
\]

这里C为实际key comparisons，0<=C-W<=B，B=N-g；所以TOTAL
<=2W+2B，未误用C=W+B。每个for-i scan及failed comparisons全付。
g-chain insertion的所有成功移位都计入，没有把只选marked keys
的稀疏子图当真实pass。

H以上ceil不造成停滞：hnext<=16383h/16384<h。因此b=bitlength(N)
时L<=2^14*b。最后执行的temperature hlast满足hlast<H/alpha<2H，
能量不增；末gap1的footrule、comparison和scan预算为

\[
 \mathbb E W_{1,\rm final}<2^{48}N,\qquad
 \mathbb E(W+C+B)_{1,\rm final}\le(2^{49}+2)N.
 \tag{519.6}
\]

末gap1即使发现大量残留也照真实插入执行，其期望由上式支付。
high phase常数和final常数均绝对，不随N增长。
small base N<=2H时每Pratt pass有W<=N/2，TOTAL<=3N，
其P<=O(log²N)，而此finite范围logN<=16，故也有统一O(NlogN)。
合并得到一个直接可核的全N粗界

\[
 \mathbb E_{w\sim R_N}[W(w,x)+C(w,x)+B(w)]
       \le2^{51}N\operatorname{bitlength}(N)
       \quad(N\ge2),\qquad
 |w|\le2^{14}\operatorname{bitlength}(N)+1.
 \tag{519.7}
\]

### 5. word生成和有限资源语义

每temperature的odd gaps数ceil(h/2)，用无偏bits的拒绝采样精确
均匀取index，每次接受概率>1/2。expected random bits<=2bL。
temperature更新仅constant乘法、加法与2-power除法，每步O(b)
bit工作。输出L+1个b-bit gaps，生成期望工作和存储为

\[
 \mathbb E\operatorname{Gen}(R_N)=O(\log^2(N+1)),\qquad
 \mathbb E[\operatorname{Gen}+W+C+B]=O(N\log(N+1)).
 \tag{519.8}
\]

base Pratt生成也在固定finite范围内，统一常数可取其最大值。
理论模型为独立无偏bits；seeded PRNG仅用于重放。所有有限输出
确定排序，拒绝采样a.s.终止。实现工作预算耗尽返回UNKNOWN，
不返回部分word，也不把中断样本伪称完整分布。

### 6. 固定word family：原始uniform INPUT的存在性确切闭合

Omega_N为519.3全部有限支持，base为单元素支持。每条word都
排序所有输入且pass数相同。定义mu_N(w)=1/N! sum_(x∈S_N)
(W+C+B)(w,x)。选择

\[
 Q_N:=\operatorname{lexfirstargmin}_{w\in\Omega_N}\mu_N(w),
 \qquad \mu_N(Q_N)\le\mathbb E_{w\sim R_N}\mu_N(w)
       \le2^{51}N\operatorname{bitlength}(N).
 \tag{519.9}
\]

支持及N!输入均有限，所以该family定义唯一、可计算、只依N，
不依将来实际INPUT。精确离线合成可能极慢，不含在fixed schedule
执行成本中；若要求第一次合成也计入一次确定算法查询，本节不
提供该更强的高效确定性合成保证。直接随机算法没有这个精确枚举。
516的bounded-cost选择另可给多项式期望离线PAC固定化，但其
事前概率保证不得冒充519.9某次word的exact均值证书。

对large N，hnext>=alpha*h给L=Omega(logN)。在h<=N/4后仍有
Omega(logN)个passes，每个g<=N/2、scan>=N/2，故所有支持word
的B=Omega(NlogN)。upper同为O(NlogN)，所以

\[
 B(Q_N)=\Theta(N\log N),\qquad
 \mathbb E_{Unif(S_N)}[W+C+B](Q_N,X)=\Theta(N\log N).
 \tag{519.10}
\]

每个实际scan至少一次key comparison，C>=B；故comparisons也有
同阶uniform INPUT均值。没有声称每个输入moves均Omega(NlogN)。

### 7. 次方向结果及完整主goal边界

在本项目允许非单调、重复、任意趟数的合法input-independent
fixed gap words模型下，519.2给次方向所问存在性的正向答案。
关键新数学为518的binary偏差large-sieve吸收；不是以实验均值
或随机word均值直接冒充固定wordINPUT结论。全N、binary actual
orbit、全部rank共同项、comparisons/scans和完整sorting均已付。

主goal仍要求所有合法fixed schedules上的worst moves/comparisons
匹配界。sup_x E_WORD fee与sup_x fee(Q_N,x)是不同量词；519.9只
最小化原始INPUT平均，不使每个输入同时便宜。Poonen主comparison
lower、Prattdeterministicworstupper及其gap保持，不能把本节
标成原始长期goal完成。此节未证明strictly decreasing schedules
也达到平均NlogN；将抽取word按数值重排没有证明授权。
新增结果未Lean、未经过外部独立同行审阅，不主张文献首创；项目
内allsize证明与可复现核验应保留供进一步审查。goal ACTIVE。

新核验：1005个all-N标量参数、10013个exact ceil能量转移；
5个16至64bit巨大N的真实word构造（6828至280434passes）；
真实production边界8192个完整随机支持atom、12条普通实际
boundary histories。6个明确provided-support的精确固定化与
独立原始INPUT枚举，共46825个输入、175705条ordinary histories，
Fubini/mean minimum/lex tie均一致。5个UNKNOWN资源分支真触发。
严格区分有限calibration与巨大production完整支持，未伪称已
执行519.9的巨大exact minimization。另附518–519逐步证明审计。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_logarithmic_mean_shellsort.py | 09d9ad9c5f3cafab3ad7c88d4f4c3193b47a61070ff5f66dfd7204cb47d976af |
| verify_root_logarithmic_mean_shellsort.py | 664a64a58960b9aa46d84714eb1f21bebbb8b18bde35d925231e19407574689e |
| scratch-root-logarithmic-mean-shellsort-audit.json | 206cb2aa567408c9aa9e6d449f151bab384f921f117ea7dde7e245daf1b6e69a |
| scratch-root-518-519-proof-audit.md | ee38110760a39bcf88b36ca3617f07251e6bd348d2517f55f9c757590c5e88d4 |
