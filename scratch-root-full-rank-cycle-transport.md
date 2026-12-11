# §494 全rank正向周期upper transfer：实付端点与坏状态，增长arity的all-N拼接

2026-10-16。Root独立续§493。将bulk core/rest接口推进成整条word的
正向upper：低/高ranks用初始binary moments支付，偏离典型计数的
费用用INPUT tail支付。word与pass count任意；无uniform image reset。
给出一个无额外parameter-loss的平均TOTAL充分接口及coherent-cap
全N拼接，**未证明**该接口中的small cycle bound已实现。未Lean。

### 1. 任意输入上的逐key moment支付

ordinary permutation X，令I_tau为初始ranks<tau的sites，定义

\[
 M_\tau(X)=\sum_{i\in I_\tau}i-\frac{\tau(\tau-1)}2\ge0,
 \qquad M_0=M_N=0.
 \tag{494.1}
\]

conceptual inverted g-swap在且仅在两个keys跨该threshold时将M_tau
减少g，其他情况下不变。因而对任意fixed finite word（不必排序），
key rank r作为较小endpoint的实际successful shifts累计W_r，及
该key整段joint endpoint贡献E_r，严格有

\[
 W_r\le M_{r+1}(X),\qquad
 E_r\le M_r(X)+M_{r+1}(X).
 \tag{494.2}
\]

第一式：key r的每个left swap都跨threshold r+1，支付至少1。
第二式：其right swaps跨threshold r，left swaps跨r+1；每pass的
absolute net steps不超过该key左右gross steps。所有g>=1，故由
两个initial moments支付。不能把第二式错误替换成逐key E_r<=2W_r。
全word另有W<=Inv(X)<=N(N-1)/2、E<=2W；两式皆不限pass count。

### 2. uniform Fix(k)的exact initial moment mean

令ell_r为实际physical k-chain lengths，定义平均physical residue
A_(N,k)=sum_r r ell_r/N。对U_(k,N)入口，超几何一、二阶moments给

\[
 \boxed{\quad
 \mathbb E M_\tau
    =A_{N,k}\frac{\tau(N-\tau)}{N-1},\qquad
 0\le A_{N,k}\le\frac{k-1}{2}.
 \quad}
 \tag{494.3}
\]

证明若LOW counts为a，则M_tau=sum_r[r a_r+k a_r(a_r-1)/2]-tau(tau-1)/2。
E a_r=tau ell_r/N，E a_r(a_r-1)=tau(tau-1)ell_r(ell_r-1)/(N(N-1))。
再用physical位置求和恒等式
`sum_r r ell_r+(k/2)sum_r ell_r(ell_r-1)=N(N-1)/2`即得494.3。
ell_r按r非增，所以A<=平均residue (k-1)/2。不要求N整除k。

取两端各H个numeric ranks、2H<=N，由494.2–3精确给rank-tail预算

\[
 \mathbb E\sum_{r<H\ \text{or}\ r\ge N-H}W_r
    \le T_H:=\sum_{\tau=1}^H\mathbb E M_\tau
                 +\sum_{\tau=0}^{H-1}\mathbb E M_\tau
       \le(k-1)H^2,\qquad
 \mathbb E\sum_{r<H\ \text{or}\ r\ge N-H}E_r\le2T_H.
 \tag{494.4}
\]

不依赖word、趟数和所选gaps；没有按每pass重新付一次。

### 3. 全quantiles的cycle flow与Harnack常数

令B=ceil(log_2(N+1))=bit_length(N)，并设

\[
 M=73728 k^3 B,\qquad H=M+k,\qquad N\ge8H.
 \tag{494.5}
\]

辅助cycle起点T_M为[M,N-M]内全部整数。good counts改为relative
条件`|a_i-(tau/N)ell_i| <= min(tau,N-tau)ell_i/(16kN)`；strong good
用32k。定义S_w^M与493.4相同，只有起点及good条件改变。

493.6的exact ratio在这些quantiles仍有1/2与3的统一夹逼：
记rho=tau/N，relative误差<=min(rho,1-rho)/(16k)，且
`ell_i*rho, ell_i*(1-rho)>=M/(2k)`；local ratios相对rho/(1-rho)
的上误差<=1+1/k，下误差>=1-1/(8k)。global product的相对下界
>=1-k²/M。所有这些只需M>=1024k²，已由494.5保证。

同样的edge系数总权为1，actual next-color概率在[1/(8k),4/k]内。
对于strongly-good actual edge，t∈[M+k-1,N-M]时，所有前驱sets
a=b-1_S都good并在T_M，故得到全quantile版本

\[
 S_w^M\le24k\,\mathbb E\operatorname{cost}_w,
 \qquad
 \mathbb E\operatorname{cost}_w^{\rm core,strong}
           \le\frac8k S_w^M.
 \tag{494.6}
\]

cost可取ordinary W或全rank joint E，各有自己的S。任意σ的cycle
仍是493.9的实际periodic whole-word fee。辅助重叠已按edge flow支付，
不是随机WORD，也不把S解释成不同gaps上的独立worst costs。

### 4. 同一个INPUT law上的全rank坏状态概率

对hypergeometric X=a_i，sample-without-replacement mgf满足
`E exp(lambda X) <= (1-rho+rho exp(lambda))^ell_i`，lambda可正可负。
证明：mgf是ell_i阶elementary symmetric mean，变量为tau个exp(lambda)
和N-tau个1；positive symmetric mean不超过arithmetic mean的ell_i次方。
这可由逐对equalization证明，不使用独立samples假设。

对rho或其complement中较小者使用该mgf与Chernoff优化，得到
`P(|X-mean|>epsilon*min(mean,ell_i-mean))
 <=2 exp(-epsilon²*min(mean,ell_i-mean)/3)`，0<epsilon<=1。
取epsilon=1/(32k)、ell_i>=N/(2k)，对任何t∈[M,N-M]有

\[
 \Pr\{\text{counts在rank }t\text{不strongly good}\}
       \le2k\exp\left(-\frac{M}{6144k^3}\right),\qquad
 \Pr\{\text{有任一core bad rank}\}
       \le\frac{2kN}{(N+1)^{12}}.
 \tag{494.7}
\]

第二式用union bound，rank states可以相关。B>=ln(N+1)，所以494.5
的M给指数至少12ln(N+1)。坏事件是原始INPUT的rank-allocation事件，
不随选择哪个word而改变。全输入bound W<=N(N-1)/2支付其所有fees，
无需给每个bad rank选新的worst input。

### 5. 全rank、全word的正向upper与scans transfer

设R_N=[N(N-1)/2]*[2kN/(N+1)^12]<=N^(-8)。core之外的rank indices
包含在两端各H个ranks中，用494.4；core bad则用494.7。得

\[
 \boxed{\begin{split}
 \mathbb E W_w&\le\frac8k S_{W,w}^M+T_H+R_N,\\
 \mathbb E E_w&\le\frac8k S_{E,w}^M+2T_H+2R_N,\\
 \mathbb E C_w&\le\frac8k S_{W,w}^M+T_H+R_N
                     +\sum_{g\in w}(N-g)_+.
 \end{split}}
 \tag{494.8}
\]

E-tail是独立的initial moment支付，不错误使用逐key E<=2W。
comparison upper把所有真实failed comparisons用deterministic scans
显式支付；未假定C=W+scan。原先没有控制的rest已被具体项替代。

特别统一对2<=k<=N^(1/8)，large N下494.5成立，且

\[
 T_H+R_N=O\bigl(k^7(\log N)^2\bigr)
      =O\bigl(N^{7/8}(\log N)^2\bigr)=o(N).
 \tag{494.9}
\]

常数绝对，不依w或pass count。结合494.6，真实uniform Fix(k)的
whole-word mean W/jointE与显式periodic ensemble由线性k归一化
相连，误差o(N)；这是带加法误差的比较，不在零费用时宣称纯乘法等价。

### 6. 接近次方向目标的明确充分接口

对cap n取k(n)=max(2,floor((n-1)^(1/8)))，足够小的n用固定basecase。
假设可以为每个large n给预先固定的merger w_(n,k)，满足：

1. 排序全部Fix(k)入口，且同一word对length m=n和m=n-1都适用；
2. pass count<=A logn；
3. 对这两个真实sizes，以各自law和494.5参数计算的periodic ensemble
   有统一bound S_(W,w)^M(m,k)<=D k m logn。

这是未证明的small-cycle antecedent，不能用samples替代。493.15说明
在该pass budget下actual mean moves至少同阶nlogn，所以目标没有
误设为一个已被排除的nlogn/loglogn merger。

若以上成立，494.8–9严格给两个sizes上的actual merger mean moves/
comparisons/scans均为O(m logn)。这是从周期mean到真实mean的正向
transfer，含所有ranks，未遗漏rare states和endpoint fees。

### 7. 任意N的coherent-cap拼接，不用概率padding

设Q_n为如下固定全word：n在固定basecase内直接排序；否则令
c=ceil(n/k(n))，执行scaled child word k(n)Q_c，然后执行w_(n,k(n))：

\[
 Q_n=k(n)Q_{\lceil n/k(n)\rceil}\ \Vert\ w_{n,k(n)}.
 \tag{494.10}
\]

同一Q_n同时为actual size n与n-1工作；其children的actual sizes均
为c或c-1（对n=qk+r逐情形检验），所以归纳可以使用同一个Q_c。
当local gap>=actual child length，它是真正vacuous；global Q_N在
cap N上的gaps仍<N。只有实际length-N输入，无dummy random keys。

每个actual node只条件于自己的key set，uniform-original的内部
排列均匀；completed children的factorial fibers给uniform Fix(k)。
节点之间费用可相关，线性期望足够；所有prefix费用归入真实nodes。
large caps满足log c<=(15/16)logn，所以整个固定cap path有

\[
 \sum_{j\ge0}\log n_j=O(\log N),\qquad
 \mathbb E_{\mathrm{uniform}\ S_N}
       (W_{Q_N}+C_{Q_N}+B_{Q_N})=O(N\log N)
 \quad\text{若第6节antecedent成立}.
 \tag{494.11}
\]

每depth全部node sizes之和为N，费用<=constant*N logcap，几何求和
支付所有levels；finite basecases总O(N)。同理global pass数O(logN)。
代码给出了coherent-cap的实际组合器，校准builder可以用最后gap1
保证sorting，但那**不**自动满足small-cycle mean条件。

这个条件化构造适用于增长arity n^(1/8)，不与493的polylog-arity
completed-barrier lower矛盾。它没有解决worst-case matching：
INPUT-mean ensemble不能无证变成ALL-input word风险界。

### 8. 独立核验与缺口

verifier核161272个任意ordinary input的逐key W/E moment domination、
23648条whole-word histories；42020个literal count-grid moments，
52个uniform moment均值、28个exact tail budgets。另2295个exact
hypergeometric mgf inequalities（含lambda<0）、2080个跨quantiles
exact Harnack ratios；12个巨大整数full-rank upper参数，1280条cap
与cap-1实际sorting拼接，1141个integer arity constructor checks。
全部通过；完整all-size upper由494.1–9的证明，而非有限样本外推。

程序`conditional_upper`明确要求cycle integral为已证明的upper，
只输出CONDITIONAL_UPPER，不把样本均值当证书。N未达到8H时返回
NOT_APPLICABLE，不隐藏这一有限条件。旧冻结verifiers/audits未修改。

本节关闭的是493正向接口的未付rank tails和bad states，并完成了
小cycle条件下真实INPUT、comparisons/scans、全N拼接的逻辑付款。
剩余核心是为一个实际输入无关merger family证明第6节的uniform
small cycle bound；目前没有该证明。主ALL-schedule matching也仍
未解。goal继续ACTIVE，新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_full_rank_cycle_transport.py | 105a38dea56a489ba7ce7b3567b87f9e43ff55407e6250d7380b203949f7aa01 |
| verify_root_full_rank_cycle_transport.py | 1ffb5f43af2ee75fc8437c9e7e30cee68efbbd9d081329148b0a568fa6b12d63 |
| scratch-root-full-rank-cycle-transport-audit.json | 95ec223935990c5697b71bb705ec8d59810941cb5628c91375a277ca39fa968d |
