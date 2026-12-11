# Root continuation through §519

2026-10-16。本goal turn为PROGRESS：518自含restricted大筛消去
517的log损失，519完成完整ordinary sorting与固定word均值选择。
在本项目允许nonmonotone/repeated合法words模型内，次方向有
all-N原始uniform INPUT平均TOTAL Theta(NlogN)的项目内证明。
主ALL-schedule deterministic worst moves/comparisons匹配仍OPEN，
完整goal ACTIVE，不调用complete/paused/blocked。新增未Lean、
未外部独立同行审阅，不主张文献首创。Root独立，无agents，不读
具体Lean源码/高中生导读。用户negative不得单独结束回合规则保持。

## 权威状态与冻结

- Main through519，ledger370，README/roadmap同步519；goal附录
  记录次方向新状态，但未改goal API objective（API无编辑接口）。
- scratch-root-sections-174-519-audit.json：1533 pairedunique tags，
  1234 matchinghashes，zero controls/mismatches。
- through519 registration全部成功，NEVER重跑。Registerednotes/
  modules/verifiers/audits冻结。Standalone verifier覆写audit，不
  常规重跑。safeaggregate python verify_registered_sections_root.py。
- 518stem binary_large_sieve_drift，519stem logarithmic_mean_shellsort；
  note/audit用hyphen，Python用underscore；register为
  scratch-root-register-518.py、scratch-root-register-519.py。
- scratch-root-518-519-proof-audit.md已作为519资源hash冻结。
- 518最终verifier exit0（exec session40867已terminal），519最终
  verifier exit0，registration518/519与aggregate均exit0。无live process。
- 517旧证明详细见through517；516/515更早边界分别见其checkpoint。

## 最重要的新量词，不可混淆

519证明 sup_x E_WORD TOTAL(w,x)=O(NlogN)，其中WORD独立于INPUT。
然后有限exact original-INPUT mean最小化得到一个只依N的固定
word Q_N，使 E_original uniform INPUT TOTAL(Q_N,X)=Theta(NlogN)。
没有证明 sup_x TOTAL(Q_N,x)=O(NlogN)，不撤销Poonen固定word
worst comparison lower，不解决原主目标，不mark goal complete。
非单调、重复均允许；不声称strictly decreasing family，不能把
抽到的gaps数值重排。exact确定family合成可极慢，离线synthesis
不计入fixed-schedule执行成本；直接随机算法生成仅polylog费用。

## §518数学主链：同binary f、primitive能量、低高分母吸收

binary LOW0，tau=#LOW。f_i=actualLOW-packedprefix（坐标平移tau），
finite support，负半轴-1/正半轴+1，sumf0，particle countm。
M=I1=sum|i||f_i|>=m²。所有频率共用同一个f。
F(theta)=sum f_i e(i theta)。g-pass后moment：
 M_g=1/2 sum_(a1..g-1)|F(a/g)|²+ell_g，|ell_g|<=g*m。
精确线性系数由packedprefix residuecounts给，范围[-g/2,g/2)。

自含Fejér大筛：Theta 1/L-separated，length N interval I，
 sumTheta |sumI a_i e(i theta)|²<=8(N+L)sumI|a_i|²。
证明triangular timeweight A=max(2N,L)，I上>=1/2，Fejér行和
<=A+L²/A<=2A，finite duality。不引用未证large-sieve黑盒。

Restricted版本（关键！只用binary +/-1密度，不是任意小实数coeff）：
 sumTheta |F|²<=16384[log2(2L)*M+L*m]。
core |i|<=L一次large-sieve norm<=8sqrt(Lm)；其余dyadicshell
R=L2^j，a_R<=2R,M_R>=Ra_R，s=ceil sqrtM。
near R<=s norm和<=40sqrtM；middle s<R<=Ls只有O(logL)个，
Cauchy；far R>Ls用#Theta<=L和totalmass<=M/(Ls)。
Minkowski得128Lm+4608JM，J<=2log2(2L)。没有log(array span)。

Phi_d为primitive denom d频率总能量，>=0；g Parseval=sum_(d|g)Phi_d。
G_h=odd[h,2h)，w_h(d)=#multiples/|G_h|，odd d>=3，w_h<=5/d。
High d>D=2^b按R=2^j的Fareyblocks，separation1/(4R²)，得到
 A_high<=[40960(4b+10)/2^b]M+655360*h*m。

固定b64,D2^64,T=D²2^128。h>=T且ordinary n>=2h，故T的全部
gaps也合法。low oddd<=D有w_h<=(1+10/D)w_T。用517.9对同一
binary INPUT在T的mean，t_T129、delta_T1/393、noise delta*(154T)²。
加currentlinear<=2hm、lowlinear<=4hm，高part精确655360hm，
总655366<2^20；low noise<=128h²。于是
 E M_h<=(1-delta+epsilon+a)M+128h²+2^20h sqrtM。
epsilon+a<=delta/4；Young再吸delta/4；delta/2>=1/1024，
128+393*2^40<2^50。h<T直接用517，t_h<=129、noise<2048h²。
结论全finite binary普通input、所有h>=3且全部pass合法：
 E_g M(F_gx)<=1023M/1024+2^50h²。

Numeric coarea用b_tau=1_(x>=tau)（LOW0/HIGH1，不要反编码）。
Q=2sumtau M_tau；thresholdprojection与完整g-sort交换。
同一随机g作用全部rank，线性期望给：
 E_g Q(F_gx)<=1023Q/1024+2^51*n*h²，普通n>=2h。
该断言conditional于任意真实prefix，不重置uniform law。
518直接证明ordinary arrays；未声称一般无限affine周期也已由
同一coarea量词自动覆盖。519不需要周期近似或493/494 transfer。

## §519全N算法与actual费用

H2^14，A2^64，alpha8191/8192，h0=floor((N-1)/2)。
若h0<H用Pratt<N；否则每h>=H独立uniform oddg∈[h,2h)，
hnext=ceil8191h/8192，最后接1。word在INPUT前确定，每支持word
对ALL distinctinputs确定排序，g<N，N1空word。

初始Q<=N(N-1)²<=A*N*h0²；exact rational
A[alpha²-(1-1/1024)]>=2^51，故 E_WORD Q_j<=A*N*h_j²。
actual fullpass W_g<=2sqrt(NQ)/g，Jensen给每highpass E W<=2^33N；
0<=C-W<=B，B=N-g，故 E TOTALhigh<=(2^34+2)N。
ceil hnext<=16383h/16384<h，L<=2^14 bitlength(N)。
最后hlast<H/alpha<2H，actual末gap1 E W<2^48N，TOTAL<=(2^49+2)N。
smallbasePratt每passW<=N/2/TOTAL<=3N，N<=2H有限范围全部支付。
整个任意fixed INPUT x：E_WORD TOTAL<=2^51*N*bitlength(N)。
wordgeneration精确拒绝采样，expectedbits<=2bL，bit工作O(log²N)，
连同sorting仍O(NlogN)。不把seededPRNG当独立无偏bit证明。

固定family：Omega_N为完整有限支持，mu_N(w)=N!原始INPUT平均TOTAL。
Q_N=lexfirstargmin_(w∈Omega_N)mu_N(w)，有限可计算且只依N。
有限Fubini E_WORDmu<=2^51Nb，故mu(Q_N)<=该值。大N时L=Theta(logN)，
h<=N/4后仍Omega(logN)passes，每个scan>=N/2，所以每支持word
B=Theta(NlogN)；actualC>=B。固定word原始INPUT mean TOTAL/C
都是Theta(NlogN)。未声称每个input moves也有同阶lower。
提供的bounded exactselector只对provided finite supports，超限UNKNOWN，
未运行巨大production全支持的exactmin；理论definition不是sampledseed。

## 新核验（终态通过，冻结不重跑）

518：2046binarymoments、18434modulation/literal、4800binarydrift；
1728Ramanujan primitive独立身份、432Farey、1440highsplits、114
稀疏远距离blocks，1004000exactweights、984lowtransfer、3000
shellcounts、60exactconstantabsorption；6941coarea输入、252023
实际projection交换、7818numericdrift、1691descriptor/literal、
3个strict巨大ordinarybinarysource、1UNKNOWN。

519：1005allN参数、10013exactceil能量步；5个16..64bit巨大N
真实生成（6828..280434passes）；真实production边界8192全support
atoms、12条ordinaryliteralboundary histories。6provided-support
exactselectors，46825originalinputs、175705fullhistories，Fubini/
min/lex tie核；5UNKNOWN真触发。全部新tests通过，无旧verifier重跑。
数学allsize由518/519正文证明，不是finite green checks外推。

## 下一研究重心：原主worst matching仍完整

- 次方向项目内证明已给，需保持可独立审查，不把未Lean/未同行
  审阅隐藏掉，不主张文献优先权。新主接口是constant one-pass
  energy drift + exact rank-residue Fourier decomposition。
- 主要未完成：如何从sup_INPUT E_WORD转为一条合法fixedword的
  matching worstW/C。E max与max E不同，386risk边界仍要处理。
  不可用519平均fixedword选择代替main worst选词。
- 518的high-frequency restricted bound只有first quadratic moment；
  可探索更强arithmetic resonance tails/wholeword risk，必须保留
  源于同一INPUT的rank×residue耦合与每个scan。
- 主比较lower Poonen、Pratt worst upper之间gap仍在；187 moves
  lower及main allword要求不改变。完成主goal才可update_goal complete。
- 515跨gap repair budget、503–505共享clock/lcm refunds继续可用，
  但别把其exact bookkeeping当已获matching大小。固定nonmonotone
  sequence的真正worstupper/反向matching仍待研究。
- 无blocker。继续独立研究，不使用子代理。
