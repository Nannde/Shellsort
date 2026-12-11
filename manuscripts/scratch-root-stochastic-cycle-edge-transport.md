# §493 真实INPUT的周期—边流双向比较：线性拥塞代替稀有颜色事件，增长arity的统一occupation

2026-10-16。Root独立续§492，返回whole-word rank×residue接口。
这里不再优化固定基数常数。将§485的指定canonical颜色块替换为
全部颜色排列的辅助cycle flow，严格计算其与原始rank-edge law的拥塞。
该正向双向比较移除了(12k)^(-k)的稀有事件损失，适用于增长arity。
word始终固定，随机性来自原始uniform INPUT；辅助σ不随机化word。
未Lean，不作一般flow comparison或超几何计数的首创声明。

### 1. 真正的原始rank-edge law与非负whole-word fee

N>=1024k^4、k>=2，入口是uniform U_(k,N)。physical chain lengths为
ell_r=ceil((N-r)/k)。counts b、t=sum b的rank-prefix概率与next color
r的真实edge flow为

\[
 P_t(b)=\frac{\prod_r\binom{\ell_r}{b_r}}{\binom Nt},\qquad
 F(b,r)=P_t(b)\frac{\ell_r-b_r}{N-t},\qquad b_r<\ell_r.
 \tag{493.1}
\]

固定任意finite gap word w，按§306从原始LOW counts b与next marker
r执行整条w，得到whole-word rank-edge fee φ_w(b,r)>=0。ordinary
moves、actual comparisons、每key joint endpoint energy、非负pass
weights均可这样表示，且对同一个原始law严格有

\[
 \mathcal G_w:=\mathbb E\operatorname{cost}_w(X)
       =\sum_{b,r}F(b,r)\varphi_w(b,r).
 \tag{493.2}
\]

这是整条word的实际LOW+marker轨道，不是把每gap的入口重新均匀化。
对于需要两个以上numeric endpoints的其它rank kernels，必须先证明
相应fee确实有该edge表示；不能自动宣称§480全部kernels已由此覆盖。

### 2. 以全部颜色排列建立辅助cycles

令T=[ceil(N/3),floor(N/2)]的全部整数。对sum a=τ，定义good counts

\[
 \left|a_i-\frac{\tau\ell_i}{N}\right|\le\frac{\ell_i}{16k}
       \quad(0\le i<k).
 \tag{493.3}
\]

令σ遍历k个colors的全部排列，cycle从a依次增加各color一次。定义

\[
 \mathcal S_w=
 \sum_{\tau\in T}\sum_{\substack{\sum a=\tau\\a\text{ good}}}
 P_\tau(a)\frac1{k!}\sum_\sigma\sum_{j=0}^{k-1}
   \varphi_w\bigl(a+1_{\{\sigma_0,\ldots,\sigma_{j-1}\}},\sigma_j\bigr).
 \tag{493.4}
\]

这些cycles可以重叠；重用将由实际拥塞计费，不依靠canonical块在
实际rank word中出现的概率。对固定edge(b,r)，若此前colors的集合
为S、不含r、j=|S|，则a=b-1_S、τ=t-j，而该preceding set出现概率
恰为j!(k-1-j)!/k!=1/[k binom(k-1,j)]。因此辅助edge系数是

\[
 A(b,r)=\sum_{j=0}^{k-1}\frac1{k\binom{k-1}{j}}
    \sum_{\substack{S\subset[k]\setminus\{r\},\ |S|=j\\
             a=b-1_S\text{ good},\ t-j\in T}}
              P_{t-j}(b-1_S),\qquad
 \mathcal S_w=\sum_{b,r}A(b,r)\varphi_w(b,r).
 \tag{493.5}
\]

同一LOW set的marker费用只依赖S，不依赖S内部的fine-rank order，
所以这里可以合并factorial项；没有替换实际background。

### 3. 全size的局部概率比与显式拥塞

设a good、τ∈T，b=a+1_S、j=|S|<=k-1。exact probability ratio为

\[
 \frac{P_\tau(a)}{P_{\tau+j}(b)}
  =\frac{(N-\tau)_{\underline j}}{(\tau+1)^{\overline j}}
       \prod_{i\in S}\frac{a_i+1}{\ell_i-a_i},\qquad
 \frac12\le\frac{P_\tau(a)}{P_{\tau+j}(b)}\le3.
 \tag{493.6}
\]

给出uniform常数的理由。写ρ=τ/N∈[1/3,1/2]、η=1/(16k)。由
ell_i>=N/(2k)，有1/ell_i<=1/(32k)。product内每个比值至多
`[ρ/(1-ρ)](1+1/k)`，首个global factor至多`[(1-ρ)/ρ]^j`，相乘
上界<(1+1/k)^k<3。

下界方面，local比值至少`[ρ/(1-ρ)](1-5/(16k))`，全部local correction
乘积至少11/16；global correction相对`[(1-ρ)/ρ]^j`至少
`prod_(q<j)(1-(5q+3)/N)>=1-3k²/N>=61/64`。乘积大于1/2。
这些条件都由N>=1024k^4保证，不用固定k渐近或正态拟合。

在493.5所有系数的无约束总权为1，故A(b,r)<=3P_t(b)。对任何确实
贡献的edge，r不在S，b_r=a_r，remaining count>=N/(8k)，于是
F(b,r)>=P_t(b)/(8k)。得到

\[
 \boxed{\quad\mathcal S_w\le24k\,\mathcal G_w.\quad}
 \tag{493.7}
\]

这支付了跨所有τ、所有S、全部颜色排列的同一actual-edge复用。

### 4. 正向upper transfer：bulk actual fee由周期流支付

定义core edges：t∈[ceil(N/3)+k-1,floor(N/2)]，且b为strongly good，
即493.3的分母16k改为32k。对每个j/S，a=b-1_S都合法、τ=t-j在T，
且a good：
`|a_i-τell_i/N|<=ell_i/(32k)+1+k ell_i/N<=ell_i/(16k)`。
最后一步用ell_i/(32k)>=3。

因此493.5无项被删，每项概率比至少1/2，A(b,r)>=P_t(b)/2；同时
actual next-color probability<=(4/k)。故

\[
 \mathcal G_w^{\rm core}\le\frac8k\mathcal S_w,\qquad
 \mathcal G_w\le\frac8k\mathcal S_w+\mathcal G_w^{\rm rest}.
 \tag{493.8}
\]

rest是其余原始rank-edge上的真实非负费用，不能删去。493.7–8给
双向stochastic occupation接口；upper不要求word排序，也适用于
非负time-weighted moves、C及joint E的whole-word fees。
它未声称rest小，更未把joint E拆成逐Haar坐标的免费支付。

### 5. cycle的真实周期模型：任意σ，无canonical事件

若pos_σ(r)为color r在排列中的位置，定义integer bijection

\[
 Y_{a,\sigma}(r+kz)=\tau+\operatorname{pos}_\sigma(r)+k(z-a_r).
 \tag{493.9}
\]

它满足Y(i+k)=Y(i)+k、zero inverse charge、displacement<=2N。
rank τ,...,τ+k-1分别位于r+k a_r；其LOW域正是count a，此后按σ
依次揭示，所以493.4的cycle ordinary-move fee精确等于该periodic
input的整word每period gross shifts K_w(Y)。同名key的joint E cycle
亦等于相应period的net-displacement energy。对C则保留finite marker
fees，不冒充一个没有finite chain roots的infinite insertion比较数。

Finite bridge：a good保证每color尚有真实slot，选中的k个keys全在
[0,N)。各chain的outside-left全LOW、outside-right全HIGH，完整g-pass
与threshold投影交换，所选markers的全部位置/成功费用与finite
ordinary输入一致。所有background binary updates保留，不能只跑
选中k个keys的诱导子图。

固定τ时(a,σ)->Y为注入：由Y_r-r与τ的mod k余数恢复pos_σ(r)，
再恢复a_r。因此可对全部permutations共同使用§484的periodic容量。

### 6. 无指数小常数的有限uniform-INPUT平均lower

§485 peak bound给Pτ(a)<=C_k N^(-(k-1)/2)，
C_k=2^(k+2)(2k)^ceil(k/2)。令R=R_(k,2N)为§484 first-active容量。
若word完成整个Fix(k)入口，它必含1；periodic zero-charge模型最终
为identity，费用<=h的states数<=R^h。由上述注入

\[
 \Pr_{a\sim P_\tau,\,\sigma\sim\mathrm{uniform}}
          \{K_w(Y_{a,\sigma})\le h\}
 \le\frac{C_kR^h}{k!\,N^{(k-1)/2}}.
 \tag{493.10}
\]

超几何variance<=ell_i/4，Chebyshev加union bound给bad mass
<=128k^4/N<=1/8。若整数h>=0满足

\[
 (4C_kR^h)^2\le(k!)^2N^{k-1},
 \tag{493.11}
\]

则good且K>h的质量至少5/8。493.7对W应用，得到全尺寸finite证书

\[
 \boxed{\quad
 \mathbb E_{U_{k,N}}W_w
    \ge\frac{5|T|(h+1)}{192k}.
 \quad}
 \tag{493.12}
\]

这里没有(12k)^(-k)，也没有把σ当作WORD randomness。它比较的是同一
uniform INPUT下的rank-grid flows，重叠cycle的线性拥塞已经付款。

### 7. 增长arity及logarithmic pass count的统一推论

对于充分大N，统一对2<=k<=N^(1/8)成立N>=1024k^4。
用log C_k<=k log(8k)、(k-1)/2>=k/4可知
`H0=((k-1)/2)logN+log(k!)-log(4C_k)>=c klogN`；又
logR=O(log(k+1)+loglog(N+3))。取493.11的最大h得到

\[
 \mathbb E W_w\ge
 c\,\frac{N\log N}{\log(k+1)+\log\log(N+3)},
 \qquad2\le k\le N^{1/8},
 \tag{493.13}
\]

c是绝对常数，不再仅对固定k有效。特别k<=log^a N时为
Omega_a(NlogN/loglogN)。k=N的原始无约束入口不在该范围，不能用
本式宣称所有Shellsort的uniform-original平均下界已经增强。

若还有p<=AlogN的真实pass budget（A固定），§318的per-key net
displacement code注入到Z^(kp)、l1<=2K。对整数q>=2，cheap states
数至多`q^(2h)((q+1)/(q-1))^(kp)`。故可把493.11替换为

\[
 \left[4C_k q^{2h}(q+1)^{kp}\right]^2
       \le(k!)^2N^{k-1}(q-1)^{2kp}.
 \tag{493.14}
\]

取q>=64A+2，则kp log((q+1)/(q-1))至多H0的一半；h可取
Omega_A(klogN)，得到统一的

\[
 \mathbb E_{U_{k,N}}W_w\ge c_A N\log N,
 \qquad k\le N^{1/8},\quad p\le A\log N.
 \tag{493.15}
\]

固定k,A时该平均moves阶有matching positive upper：选固定
b=tk+1足够大，使logb>2/A，使用descending b-powers。实际entry
保留k和b-order，§290逐chain的cubic界给每pass O_(k,b)(N) moves，
pass数<=AlogN（large N），故worst及mean upper O_(k,A)(NlogN)。
这关闭的是fixed-k/logarithmic-pass子类的mean与worst moves阶，
**不**关闭任意passcount下§481/§485仍有的loglog gap。

### 8. 真实completed barriers上的同源均值后果

在合法的completed-child解析中，仅条件于node key set，children的
完整排序由真实factorial fibers给uniform Fix(k)入口；各node费用
相关仍可线性相加，prefix费也归入相应实际nodes。

若large nodes的arity<=log^a n，493.13和top-path数给mean moves
Omega_a(N(logN)^2/(loglogN)^2)。若每node还有p_n<=Alogn，则493.15
强化为Omega_(a,A)(N(logN)^2/loglogN)。对固定bounded arity、同样
log-pass budget，mean moves为Omega_(K,A)(Nlog²N)，与该类包含的
§491 binary full construction upper O_(K,A)(Nlog²N)匹配。

这些是含奇数arity、growing polylog arity的真实uniform ORIGINAL
INPUT结论；不涵盖children完成前的nonmultiple mixing，也不涵盖
root直接取k=N。不能把completed-barrier的必要条件扩大成所有words。

### 9. 独立验证与剩余主目标

新driver检查42769个ordinary rank-edge W/C/E恒等式、5201条真实
uniform INPUT literal histories、717个exact actual edge flows；
68个辅助aggregate edge flows、10个完整mean integral恒等式（6个
非零），324个fixed-τ状态注入、42个全部order的periodic桥梁，
90个较大的非canonical σ ordinary bridges。

另1072个large-parameter exact Harnack/color ratios，27个完整双向
normalized flows，24个Chebyshev bound参数；25个巨大整数mean lower
证书（19个pass budget严格加强），3个UNKNOWN/小N零bound资源边界。
large-size结论由493.5–15证明，不是这些sample的外推。

API `finite_mean_lower`只输出该明确law/word条件下的lower，word
completeness及p为真实upper bound是调用前提。状态或整数work超限
UNKNOWN，无伪造value；`flow_measure`只在small count grids输出exact
flow，不声称高维计算高效。旧verifiers/audits不变。

本节的正向主接口是493.7–8：全word周期occupation与bulk actual
fees以线性k拥塞相连，并明确保留bad/boundary rest。要得到目标的
新upper，仍须证明某个输入无关schedule对周期ensemble及rest有统一
小预算；尚未证明这一点。主ALL-schedule worst matching和次平均
TOTAL O(NlogN)均继续ACTIVE，未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_stochastic_cycle_edge_transport.py | d149d28213a6e5768218c0a0113bc014602995544100c0503f695a894459c196 |
| verify_root_stochastic_cycle_edge_transport.py | 55cfe81fed63227bc28b49a5c3c9fab24be4bf887eea368de1d130db31970d03 |
| scratch-root-stochastic-cycle-edge-transport-audit.json | 6e669cbaf54081b7d7e089fb8c377d20d7f5d7fb97d4e664c64cf89584a2938a |
