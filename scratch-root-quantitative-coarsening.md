# §534 定量 coarsening 与旧负储备吸收：联合 CRT 包络、一次尾部预算及完整 all-N 接口

2026-10-16，root 独立续推533。主要正向定理是一个 uniform、无需
状态枚举的严格 coarsening 系数，并给出 exact nonnegative remainder。
它使旧储备负项的一部分可以保留在切换上界中；同时将530的联合
CRT class 接到所有 proof frames、取得前缀和共同未来 word。
新增未 Lean/外部独立审阅，不主张 Cauchy、直交分解、DP 或经典
Pratt 构造的优先权。主 ALL-schedule 最优 matching 仍未完成。

### 1. 任意有限输入的定量 coarsening

沿532，E_d=(d/2)sum Q_local，各 d-chain 单独按 numeric rank压缩。
对任意 e|d，m=d/e，不要求 e,d 整除输入长度 N，有

\[
 E_e(x)\ge\kappa_m E_d(x),\qquad
 \kappa_m=\frac{(m+1)^2}{4m}
       =1+\frac{(m-1)^2}{4m}.
 \tag{534.1}
\]

m>1时严格强于532的 E_e>=E_d。这里未声称 kappa 是最佳常数。

只需在每个 e-atom 的局部普通排列上证明 e1/fine m的版本。对该
atom 内一个 key a，其当前位置 i=r+m j；同 fine-atom 内的局部
numeric rank 为 k，fine-sort 后位置 p=r+m k。定义按同一 keys索引的
向量 u_a=j-k、v_a=p-a，则

\[
 i-a=mu_a+v_a,\quad
 E_1^{\rm atom}=\tfrac12\|mu+v\|^2,\quad
 E_m^{\rm atom}=\tfrac m2\|u\|^2.
 \tag{534.2}
\]

令 A_m 为所有 fine-chain inversion 的 fine-local rank span和，
A_1 为同一对 keys 的 coarse-local rank span和。局部 ranks 是同一
实际 key sets 的 ranks，故 F=A_1-A_m>=0。每条链的 inversion
imbalance identity 给 A_m=||u||^2/2、A_1=-sum a*u_a，且各链
sumu=0。由 v=r+mk-a 得

\[
 \langle u,v\rangle=A_1-mA_m
      =F-\frac{m-1}{2}\|u\|^2.
 \tag{534.3}
\]

U=||u||^2>0时令 b=<u,v>/U。将 v正交分解为bu和v-bu，
m+b=(m+1)/2+F/U，直接展开得到 exact positive remainder

\[
 E_1^{\rm atom}-\kappa_m E_m^{\rm atom}
   =\frac12\|v-bu\|^2+\frac{m+1}{2}F+\frac{F^2}{2U}\ge0.
 \tag{534.4}
\]

U=0时fineenergy0，remainder=||v||^2/2。乘e、对全部真实coarse atoms
求和即证534.1；不等长与singleton atoms都包含。F是同一 entry
inversion pairs 的foreign-rank count，不是独立 maximizers。

这个 stronger remainder 只声明 pointwise positivity，不声明以后
pass单调！例如x=(1,2,0)，e1/d2/g2使 E1-kappa2 E2从3/4增到1。
532原来 R=E_e-E_d 的内部pass单调性继续成立，不可混用这两个储备。

### 2. 旧负储备的一部分现在可以保留

533切换 oldframe e到newframe f，alpha=1/g_old、beta=1/g_new，
l=lcm(e,f)。其exact identity是 betaEf-alphaEe
=(beta-alpha)El+betaR_(f,l)-alphaR_(e,l)。由534.1，
R_(e,l)>=(kappa_(l/e)-1)El，所以改进为

\[
 \beta E_f-\alpha E_e
  \le\beta R_{f,l}+(\beta-\alpha\kappa_{l/e})E_l
  \le\min\{\beta\overline E_f,
       (\beta-\alpha\kappa_{l/e})_+\overline E_l
         +\beta\min(C_f-C_l,\overline E_f)\}.
 \tag{534.5}
\]

C是532 universal cap，barE可用任意已证明的同一checkpoint class
upper；shared lcm intersection只计价一次。比533直接丢旧负R的
coefficient (beta-alpha)_+ 更小，所有参数uniform，不靠有限拟合。

具体地 oldframe1/price1/4 ->newframe3/price1/3 时
kappa3=4/3，R_(3,3)=0，整个switch对全部输入<=0。
这不免除下一实际gap3的moves或scans；它只说明分析坐标的上调价格
可由旧负能量项支付。每趟实际action仍由533.6精确计入。

### 3. 全局已持包络能传到不整除 anchor 的 frames

对任何d，1|d，534.1给 E_d<=E1/kappa_d。因此只要某真实prefix
已经给出 E1(x_t)<=B0(t)，就同时有

\[
 E_d(x_t)\le\frac{B_0(t)}{\kappa_d}.
 \tag{534.6}
\]

不再要求 d 整除用来证明 B0 的 held anchor。B0可以取533的任何
held q 的 exact Q_q^*(N)/2，也可以用530的联合CRT energy。
所有premises来自真实prefix additive closure，gcd1不删除旧orders。

配置一个静态、与输入无关的 pairwise-coprime radix template m_i，
令q=productm_i，h_i=q+q/m_i，K=530的energy_density_upper、U为其
actual insertion density upper。若 e*q,e*h_i 全部真held，则每条
e-chain的局部秩满足这个联合class，给

\[
 E_e\le\frac{eN}{2}K,\qquad
 W_e\le NU.
 \tag{534.7}
\]

如果global q,h_i真held，则E1<=NK/2，进一步用534.6传给全部d。
实现把 universal caps、单heldanchor sharp caps、global传播与scaled
joint CRT cap取minimum。>=N的orders是vacuous，不真的执行越界gap；
这些条件只在真实已付prefix之后使用，不能凭gcd1假装CRT已取得。

### 4. 全部未来 moves 只买一次，不逐趟重购

普通Inv在任意实际inverted gap-chain exchange下降至少1，故任意
真实cut j后 W_future<=Inv(x_j)。该pointwise reserve可由531单held
anchor精确Inv cap或530globalCRT的NU控制。对固定完整word，若
P_j是已证的前j趟 all-input upper，Ibar_j是其真实输出class的安全
Inv upper，则

\[
 W_{\rm whole}\le\min_j(P_j+\overline I_j),
 \qquad\overline I_T=0\text{ 用于空未来段。}
 \tag{534.8}
\]

这是同一input的safeupper相加，不声称prefixmax与residualmax共同
达到。所有cut和templates只依固定word/N；没有观察input改变gap。
未来comparisons/scans仍按完整原word支付，不能因早买Invreserve
而删除后续扫描。实现还用普通globalInv初值与533的held m-sorted
pass caps取小。

### 5. 可复现有限证书与all-N经典校准

新的 finite frame DP沿533 proofstates e|g_t，使用534.5转换，
534.6/534.7的retained包络，534.8共同未来预算。实际执行的word
不变；DP只优化有证明的upper relaxations，不是exactworstcostoracle。
N/pass/work预算不足UNKNOWN，无partialproof。templates由静态参数
给出，未声称自动覆盖所有可能联合半群。

N40、word(12,18,16,6,9,8,3,2,1)：533的combined movesupper605；
本节不用jointCRTtemplates为468，加入jointtemplates为265；rawframe
upper由23383/6收紧为535。scan精确285，故新Cupper550、TOTALupper1100。
这些是all-input certificate数值，不声称actualworst=265，或新渐近阶。

同时给出框架的uniform成长word校准。经典descending Pratt support
为所有2^a3^b<N；每次g前2g/3g已经held或>=N vacuous，因此在g-chain
scaled template(2,)的<2,3>前提已真实取得，530的moveprice<=1/2。
按tower b=3^j，P=sum bitlength(floor((N-1)/b))、sum gaps用几何和，
不用展开巨大word就可exact计scan B=NP-sumg。于是任意N

\[
 W\le NP/2,\quad C\le NP/2+B,\quad
 \mathrm{TOTAL}\le NP+2B\le3NP=O(N\log^2N).
 \tag{534.9}
\]

N1取空word。此处是已知Pratt阶在共同jointtemplate接口中的完整
取得/扫描复现，不主张改进其阶。证明由先持2g/3g的全参数归纳，
大N scalar实验不是无限证明。主问题仍需用额外signed refunds使
成长schedule的总费用达到最终matching阶，尚未完成。

### 6. 复现与证明边界

pure module scratch_root_quantitative_coarsening.py：factor/remainder、
negative-reserve absorption、全frame global传播、jointCRT retained
premise检查、once-tail预算和finiteword certificate；Pratt tower
scalar独立支持大N。所有新分析是deterministic同源cost，没有WORD/
INPUT随机性换用，没有读取Lean或外部消息。

新 verifier 独立numericrank重算/普通saved-key insertion核验。
114301个quantitative inequalities、1981个exact orthogonal/foreign
remainders与独立foreigncounts、160个variednonmultiplecases；
6984个oldnegative absorption checks、873个4->3 zerocharge；
stronggap非monotone校准1例；17101个anchor传播（10113个nondivisor）；
240个fixedword certificates/960实际histories、12403个实际已持CRT
template occurrences、81个已付CRT allframe interfaces；strictfinite
265<468<605；100个Prattsizes与全费实际histories；3个analytic
Pratt N到2^10000；4个UNKNOWN无partialproof、4个非法拒绝。
最终verifier terminalexit0。全参数证明依534.2--534.4，不从小值外推。

| frozen file | sha256 |
|---|---|
| scratch_root_quantitative_coarsening.py | 56eae6184da13edbc5a8b9e9f74a93bc9ff84d011feb6602c2178891dc7d9236 |
| verify_root_quantitative_coarsening.py | 98b4b2b88b2f9be354bfef4593cf464d3ac352ee618cee53824e54910a5c790e |
| scratch-root-quantitative-coarsening-audit.json | 5a5410f42a74901c797feff479c883d848f56de1638f13b306c0d34097389ab6 |
