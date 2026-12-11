# §538 binary 实际轨道上的全部局部能量与带符号退款：共同原始输入的有限精确最大值

2026-10-16，root 独立续537。这里不再逐 checkpoint 或逐 key 分别
最大化，而是把同一实际 binary rank path 上的 moves、任意 frame 的
local-rank energies、旧能量负项和终端退款合成一个 signed profile。
得到任意有限 N、乱序/重复完整 word 的精确共同最大值与普通 attainer，
并能沿任意物理 divisor H 做不等长 residue lift、付回首趟取得费用。

§273 已经证明两链入口的真实 fold、gross moves action 和纯 moves
最大值；本节不把它们重新声明为新发现。新增的是所有 local-energy
checkpoints 的 lossless joint profile、signed 最大值、逐 frame 的
非负实际 rank-excess、以及它们与同源取得/不等长 divisor 的共同计费。
普通平方能量、walk occupation 与有限最大值方法不作优先权声明。
新增未 Lean/外部独立审阅，主 ALL-schedule 渐近 matching仍 OPEN。

### 1. 同一个真实 key 的局部秩恰为 centered quotient

x 已经2-sorted。按 numeric rank递增读物理位置，偶数位记A、
奇数位记B。旧273的 height path H_tau 从0走到N mod2；未向别的
input重置。定义 centered quotient r_d(k)=floor((k+(d-1)/2)/d)，d奇。

若当前 rank step 是 A、从 height k 到k+1，则该 key 在实际 d-chain
中的 local row displacement u_d=r_d(k)；若是 B、从k+1到k，则
u_d=-r_d(k)。d偶时由于2-order，u_d恒0。

可用有限 counts直接证明，不需无限近似：A之前有a个A、b个B，
k=a-b，它的物理位置2a。own parity chain中比它小且同模d的keys数
为floor(a/d)，另一parity chain的同模counts按j=a-(d+1)/2 mod d采样。
把这两数从floor(2a/d)减去，整理得
-floor((-k+(d-1)/2)/d)=r_d(k)。B方向互换parity得到上式。
所有counts都是实际有限chain prefixes，截断链和奇数N无需padding。

记n_k为原始 path 在无向edge[k,k+1]上的成对traversal数。
唯一可能的未配对 traversal 是奇N时edge0的A-step，其全部局部能量
都为0。因此

\[
 E_d(x)=d\sum_{k\in\mathbb Z}n_k\,r_d(k)^2\quad(d\text{ odd}),
 \qquad E_d(x)=0\quad(d\text{ even}),\qquad
 \sum_kn_k=\lfloor N/2\rfloor.
 \tag{538.1}
\]

两种方向的真实 key 使用相反 u_d；平方相同，故这里每paired edge
恰计两份key能量，不是替换为 independently attained rank maxima。

### 2. 全 word、全部 checkpoints 使用同一 occupation

对奇gap g，复用273的 exact actual edge fold
T_g(k)=(-1)^r(k-gr)，r=r_g(k)，paired moves fee=|r|。
偶gap因2-order为identity、fee0。任意固定word w=(g_1,...,g_T)，
定义 k_t=T_(g_t)(k_(t-1))，k_0=k，A_w(k)=sum_t|r_(g_t)(k_(t-1))|，
其中偶gap不贡献moves。

给任意 exact signed coefficients lambda_(t,d)，checkpoint可为
t=0,...,T、frame可为任意正整数；再给任意signed alpha。定义

\[
 \begin{aligned}
 J_w(x)&=\alpha W_w(x)+\sum_{t,d}\lambda_{t,d}E_d(x_t),\\
 P_w(k)&=\alpha A_w(k)+
          \sum_{\substack{t,d\\d\ {\rm odd}}}
               \lambda_{t,d}\,d\,r_d(k_t)^2,\\
 J_w(x)&=\sum_kn_kP_w(k),\qquad P_w(-k)=P_w(k),\quad P_w(0)=0.
 \end{aligned}
 \tag{538.2}
\]

这里x_t是真正完整g-pass的输出，energy既不冻结在初始输入，也不把
word中的不同阶段独立选择。fold可能反转rank step方向，但paired
occupation两方向一起反转，平方energy和gross paired fee都保持上述
transport。coefficients可以为负，初始、内部switch、terminal terms
都在同一个P中保留。纯moves alpha1/lambda0恢复旧273，非本节新record。

### 3. Signed profile的全部 finite-N最大值与普通共同来源

入口可额外真持有奇gap r=2s+1。沿旧273的binary criterion，这等价于
整条 rank path 位于[-s,s+1]；若没有该order，取radius=m=floor(N/2)。
令R=min(m,s)（无额外odd order时R=m）。则精确有

\[
 \boxed{\quad
 \max_{x\in{\rm Fix}(2,r)\cap\mathfrak S_N}J_w(x)
  =\max\left\{0,\ 
       \max_{1\le j\le R}
       \left[\sum_{k=1}^jP_w(k)+(m-j)P_w(j)\right]\right\}.
 \quad}
 \tag{538.3}
\]

有r1时R0，入口已经sorted。w可非terminal、乱序、重复；假如某gap
大于某个局部chain长度，它就是实际vacuous pass，并非省略有动作的gap。

Signed情形必须单独说明。若某条path的全部used profiles非正，则
它的费用<=0，identity input取0。否则选used positive最大fee edge
的绝对编号j；使用它必先穿过1,...,j，各至少一个paired traversal，
这些必要fees保留各自符号。其余至多m-j对的fee不大于P(j)，所以
上式给upper。相反，rank word
B^j(AB)^(m-j)A^j，再在奇N末尾接一个A，始终在[-j,1]，恰好实现
括号内的值。按该rank word给实际偶/奇位置递增赋秩，是一份真正
ordinary 2/r-sorted输入。j0对应identity。

因此这里不只是一个upper relaxation；任意signed coefficients都给
同一条ordinary输入达到的精确maximum。计算P和一次prefix sum需
O((R+1)(|w|+#terms+1)) arithmetic，witness另O(N)；精确rational
bit complexity另计。它是给定word的评价器，不是已求解ALL-word优化。

### 4. 全N齐次共同support与显式finite bridge loss

当r固定，令M=max_(0<=k<=s)P_w(k)>=0、选critical k_*取到M。
每个finite输入J<=N M/2。若N>=2k_*，上述同一个critical source给

\[
 \rho_w=\sup_{N,x}\frac{J_w(x)}N=\frac M2,\qquad
 N\rho_w-J_w(x_{N,k_*})
  =\sum_{j=1}^{k_*}[M-P_w(j)]
          +\frac{N\bmod2}{2}M.
 \tag{538.4}
\]

sup中的有限小N按实际删除vacuous gaps并同步checkpoint；不允许把
原数组上的非法pass当作真实算法。bridge loss显式、各项非负，不藏
随word/参数增长的端点常数。r可随目标N增长时应使用538.3完整finite式，
不能把fixed-r极限的bridge免费抹去。

同一conclusion也描述全部moves/energies历史向量的共同support
function：每个k的实际轨道给一个vector，signed objective先组合该
vector再取max。不是分别求各坐标最大后声称它们由同一输入达到。

### 5. 每个 proof frame 的实际 rank-excess 也有lossless profile

本趟实际gap g、proof frame d|g，记k'=T_g(k)。由538.1和273moves，
paired energy bill与paired rank-excess为

\[
 b_{g,d}(k)=\frac{d}{g}[r_d(k)^2-r_d(k')^2],
 \qquad
 x_{g,d}(k)=b_{g,d}(k)-|r_g(k)|\ge0.
 \tag{538.5}
\]

偶gap/frame按真实2-order为零。非负性和integrality有直接整数证明：
奇d|g时令m=g/d奇、D=r_d(k)、z=r_g(k)。odd centered division满足
r_d(k')=(-1)^z(D-mz)，且z=round(D/m)。所以
b=2Dz-mz²；若z非零，
b-|z|=|z|[2 sign(z)D-m|z|-1]
>=m|z|(|z|-1)>=0，z0平凡。故不是把future oracle假设为正。

在真实输入上，sum_k n_k x_(g,d)(k)恰等于532/533的local rank-span
excess；同一history的能量下降等式逐edge成立。特别d=g时退款是
r_g(k)^2-|r_g(k)|，长insertion chains中高次quotient没有丢掉。

给任意e_t|g_t，对整条actual word完整保留各checkpoint：

\[
 \begin{aligned}
 {\cal B}_w(x)
 &=\sum_{t=1}^T
       \frac{E_{e_t}(x_{t-1})-E_{e_t}(x_t)}{g_t}
   =W_w(x)+\sum_kn_k\sum_tx_{g_t,e_t}(k_{t-1}),\\
 W_w(x)&={\cal B}_w(x)-{\cal X}_w(x).
 \end{aligned}
 \tag{538.6}
\]

把相同checkpoint的正负项合并就是532的Abel账。538.2–3可以在同一
original input上精确最大化整个signed账，故不能再用
max(B)-max(X)代替max(B-X)。这一步把537的单切换共同付款接到整个
binary actual orbit，而不逐步重新购买N D²。

### 6. 全部物理divisor H的exact lift，端点不等长也保留

入口真2H-sorted，后续每个actualgap为H*g_t，energyframes为H*d。
各H-chain独立是2-sorted ordinary ranks。真实关系
E_(Hd)=H sum_(H-chains)E_d、moves按各H-chain相加。
令N=HL+t，0<=t<H；B_n(w,lambda)表示538.3的local exact maximum。
则对global signed objective W+sum lambda_(t,d)E_(Hd)(checkpoint)，

\[
 \max J^{(H)}=
       t\,B_{L+1}(w,H\lambda)
           +(H-t)\,B_L(w,H\lambda).
 \tag{538.7}
\]

空chains贡献0。某quotientgap对短chain vacuous时，实际删除该局部
pass，并按原history remap checkpoints。给每条H-chain放相应普通
maximizer，再给不同H-chains分离的numeric rank intervals，得到ONE
global普通attainer；不存在跨chain的额外entry约束时两边精确相等。
若实际prefix还有其它cross-H旧序，较大entryclass的此值仍是upper，
不可把attainer强说成该更强prefix的像。

所有真实comparisons/scans继续完整付。纯moves upper M时，
C<=M+sum_t(N-Hg_t)，TOTAL<=2M+2sum_t(N-Hg_t)。
这不把contiguous rank blocks的failed-comparison boundaries错误忽略。
这里physical residue decomposition的各实际调用也可直接相加核验。

### 7. 取得2H的首趟费用可在ONE original input上精确付回

若具体phase是先实际2H-pass，再执行任意H-multiple suffix w，
入口为所有ordinary inputs，不假设2H-order免费。记M为538.7纯moves
maximum、不额外要求未取得的odd order。写N=2H*a+b，0<=b<2H：

\[
 \begin{aligned}
 U_{2H}&=b\binom{a+1}{2}+(2H-b)\binom a2,\\
 \max_{x\in\mathfrak S_N}W_{(2H,Hw)}(x)&=U_{2H}+M=:W^*,\\
 W^*&\le \max C\le W^*+B_{\rm suffix},\\
 2W^*+B_{\rm prefix}+B_{\rm suffix}
 &\le\max{\rm TOTAL}
       \le2W^*+B_{\rm prefix}+2B_{\rm suffix}.
 \end{aligned}
 \tag{538.8}
\]

若2H>=N则首pass实际不执行、U和Bprefix都为0。证明upper是首趟
链insertion最大U加conditional suffix maximum。证明lower不是拼
两个不同inputs：先取suffix普通attainer y，再将y的每条2H-chain
分别逆序得到ONE original x。首pass恰付U moves、U keycomparisons，
输出恰是y，后续全word实现M。首pass比较最多U，故比较upper不必再
错误加一份Bprefix；TOTAL的actualscan仍完整保留。

这个phase只在H1且suffix包含1时自动是完整sorter；H>1时一般只
完成相应residue工作，后续cross-H mixing还需实付。它不是新的全局
渐近schedule。额外heldodd条件不能在本节首趟only2H取得中免费加入。

### 8. 明确量化same-input相容性收益，不把独立maxima相减

N60、入口Fix(2,21)、word(9,5,3,1)、proof frames全1。逐趟在各自
真实entry image分别最大化其energy drop/g并相加，得到397。
对538.6同一原始输入联合最大化能量账单，精确为297。
实际joint refund和moves的有限最大值为

\[
 \max{\cal B}=297,\qquad \max{\cal X}=234,\qquad
 \max({\cal B}-{\cal X})=\max W=111\ne297-234=63.
 \tag{538.9}
\]

账单/退款最大值都在excursion10，moves最大值在excursion6；按两者
独立最大值相减反而给错误upper。这是同一完整word的实际相容性，
不是用不同inputs相加宣称新cost。这一计算只比较明确conditional
entry，不把其取得prefix计作免费。

另一个实际ORIGINAL例子：N40、phase(2,17,7,3,1)，首2-pass maximum380、
whole suffix maximum58，ONE original attains总moves438；比较upper570。
该word因首gap2而有二次取得费，不以这个数值宣称nearlinear算法。

### 9. 新复现、边界和下一主目标

纯模块提供shared signed profile、exact finite/intrinsic support、
普通attainer、exact非负refund、不等长divisorlift及首趟paid phase。
resources超限UNKNOWN无partial maximum/input；word和frame合法性
明确检查。old frozen verifiers未重跑，新增未Lean。

最终独立new538 verifier terminalexit0：1911个全部two-sorted小输入、
294172个真实localrank位移、26570个同一路径energy；65919个全部
dividing-frame refund；162个完整signed最大值/7913条actualhistory
objectives/162个ordinary attainers/1962个实际refund；20个intrinsic
finitebridge、25个不等长lift/3个ALLordinary physical-image maxima、
75个真paidprefixconditional histories；5个首phase同源attainers、
21个ALLoriginal exactphase maxima；397/297/111 calibration；
5个UNKNOWN/5个非法拒绝。一次verifier括号syntax typo在执行前修复，
最终全部通过。数学无限量词由rankcounts/finitepath证明负责。

主goal并未缩成two-chain merger：本节精确接口必须接回真实不断
mixing的divisor atoms、全部retained constraints和跨阶段取得费用。
不同H阶段的最坏attainers不能机械拼成原word的一个global worstinput。
纯binary fold word的渐近优化、general-q/跨H的joint signed预算、
ALL-N完整schedule和comparisons matching仍缺，goal保持ACTIVE。
次方向原始uniform INPUT与随机WORD继续分别处理。

| Frozen implementation / verifier / audit | SHA256 |
| --- | --- |
| scratch_root_binary_signed_energy_profile.py | fed94ae854896c24097afb56815f63adc0a1183b818b8311973c1d804638acf5 |
| verify_root_binary_signed_energy_profile.py | 7aa2bdd1eadc52051d634ae9fb10123a559f2467d5f955d4af24d4f37fe72a7a |
| scratch-root-binary-signed-energy-profile-audit.json | 188d6d69a30c91a44bb22690933edbf5a21e5284c5d9e0d933276f42db9ec372 |
