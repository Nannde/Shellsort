# §507 全整数单行 reflection 的共同 word 与严格扩张的可计算付款势

2026-10-16。Root独立续506。保持完整ordinary insertion passes与
同一actual input。新增闭合所有整数宽度的E/D单行轨道，不要求宽度
为2幂；把它们与506的dyadic多行参考库共同拼接，并保留exact DP、
逐趟Bellman付款和terminal退款。在无限odd-width族上，相对506
势值证明从Omega(H²)降到精确floor(H/2)。未Lean；主ALL-schedule
worst matching与次uniform ORIGINAL INPUT TOTAL NlogN仍OPEN/ACTIVE。

### 1. 同一个高侧reflection递推覆盖E与D

对任意整数q>=1，定义普通distinct ranks的两侧数组

\[
 E_q=(2q-2,2q-4,\ldots,0\mid2q-1,2q-3,\ldots,1),\qquad
 D_q=(2q-1,2q-3,\ldots,1\mid2q-2,2q-4,\ldots,0).
 \tag{507.1}
\]

E/D的宏gate为左i与右j、i<=j；物理gap为q+a。令当前唯一残留
child宽k，且在两侧同一坐标区间[s,s+k)，其数值是E_k或D_k加
同一常数。所有child外可用gates已经ordered、左只降/右只升，故
它们永不重新成功。若a>=k，本趟0-move。若k/2<=a<k，本趟所有
成功gates恰为i=s,...,s+k-a-1与右i+a，共k-a次。输出唯一剩余
child的两侧坐标及数值为

\[
 k'=2a-k,\qquad s'=s+k-a,\qquad
 E_k\longmapsto E_{k'}+2(k-a),\quad
 D_k\longmapsto D_{k'}+2(k-a),\qquad
 W_{q+a}=k-a=(k-k')/2.
 \tag{507.2}
\]

这里child interval[s',s'+k')嵌入原两侧；并非将整个输出数组替成
一个新小输入。E_0/D_0为空，E_1本身已无macroinversion，D_1只剩
同位置diagonal。507.2的D部分复用399高侧分支，E部分可由413的
E_q→D_(q-1)关系导出；以下直接计算确保全坐标和rank offset一致。

在s=0、value offset0的E_k上，pass后
L_i=2(k-1-i-a)+1(i<k-a)，否则L_i=2(k-1-i)；
R_j=2(k-1-j)+1(j<a)，否则R_j=2(k-1-j+a)。
对D_k则L前式去掉+1、后式加1；R前式去掉+1、后式加1。
在i<=j上比较四种prefix/tail组合，所有剩余逆序恰在
[k-a,a)两侧：E中条件i<j，D中条件i<=j。代入i=k-a+r给
对应E_(2a-k)/D_(2a-k)加2(k-a)。故单child归纳保持实际背景。

### 2. 不知道q也可线性清空：同一个固定V_H

固定H>=q，p=ceil(log_2H)。令

\[
 V_H=(H+2^{p-1},H+2^{p-2},\ldots,H+1,H)=U_H\Vert(H).
 \tag{507.3}
\]

所有gaps预先确定。当前k>=2时，在降序2幂中第一个a<k一定是
largest power<k，满足k/2<=a<k；507.2后k'<a，继续同一逻辑。
先前a>=k的passes是实际0-move，不删除背景。每个positive-offset
有效事件把k变为2a-k，保持其parity。所有powers处理后k为0或1；
E_1有序，D_1由最后offset0交换一次。因而精确望远镜给

\[
 W_{V_H}(E_q)=\lfloor q/2\rfloor,\qquad
 W_{V_H}(D_q)=\lceil q/2\rceil,\qquad
 R_j(E_q)=\lfloor k_j/2\rfloor,\qquad
 R_j(D_q)=\lceil k_j/2\rceil.
 \tag{507.4}
\]

物理single block实际halfwidth为q；在全H-block拼接中gate偏移a
相同，物理gap用H+a，局部读作q+a。所有结论由同一ordinary
gate过程给出，不能把numeric gapH+a直接当作孤立2q数组的gap。
本节代码和verifier显式保持该区别。

### 3. 旧库真正被包含：异质E/D与dyadic多行共同付款

两侧physical半宽H按同一连续block partition划分，块长度n。
每块可选：①原506全部q为2幂、t=n/q的E型多行块；②所有整数
q=n,t=1的E_q；③所有整数q=n,t=1的D_q。若q=2幂、t=1则E只
保留一次。块使用按block序递增的disjoint consecutive rank intervals。
N>=2H时附加高序tail[2H,N)。扩张库记Z_H，包含全部Y_H与identity。

同506：可用cross-block gates只从早block指向晚block，因rank
interval顺序始终ordered；不能到达更早block。所有真实成功事件
发生在同block，同一V_H对它们共同工作。source总费为

\[
 A(z)=\sum_{\substack{\text{dyadic multirow}\q\ge2}}n/2
       +\sum_{\text{single }E_q}\lfloor q/2\rfloor
       +\sum_{\text{single }D_q}\lceil q/2\rceil\le H,
 \qquad
 W_{V_H}(z)=A(z),\qquad
 C_{V_H}(z)=B_{V_H}=(p+1)(N-H)-(2^p-1).
 \tag{507.5}
\]

q1多行E块费用0。公式中的single/dyadic multirow两类不重计。
每次成功只在前2H的left/root与right/sink间交换，所有较高tail
keys原位不动；因此成功插入后到达真实chain root，其他扫描各
一次失败比较，实际C=B，即使N>2H全chain更长也成立。
V_H后ALL macroorders[H,2H)已持有；任意固定macro suffix Z的
所有比较照付，moves0。所有g>=2H在参考上也确为no-op。

新增D来源一般不持H-order，**不继承506的free-reference H-prefix**。
若前接H-pass，必须算其参考真实变化/费用，或使用下面任意paid
prefix的entry接口。不能把扩大参考库与原prefix条件混用。

### 4. 所有actual INPUT上的动态势与比较转移仍成立

令z_j=F_(V_H前j趟)z，A_j(z)为该同一reference剩余真实moves。
多行dyadic块由506中央事件给出，single E/D由507.4给出；总和
严格相加。macro suffix期间z_j=z_final、A_j=0。定义

\[
 \widehat\Phi_j^{\alpha,\beta}(x)
       =\min_{z\in Z_H}\{\alpha d_K(x,z_j)+\beta A_j(z)\},\qquad
 \widehat\Psi=\widehat\Phi^{1,1},\quad
 \widehat\eta=\widehat\Phi^{1,0},\quad
 \widehat T=\widehat\Phi^{2,1}.
 \tag{507.6}
\]

506.1的带费用metric收缩对任意fixedword成立，不要求2幂source。
每个reference当前actual C=N-g，且A_j=w_ref+A_(j+1)。固定当前
minimizer，再允许下一步重新minimize，精确给

\[
 w+\widehat\Psi_{j+1}(F_gx)\le\widehat\Psi_j(x),\quad
 c+\widehat\eta_{j+1}(F_gx)\le(N-g)+\widehat\eta_j(x),\quad
 w+c+(N-g)+\widehat T_{j+1}(F_gx)
            \le2(N-g)+\widehat T_j(x).
 \tag{507.7}
\]

因此对w=V_HZ，所有actual ordinary inputs、任意macro suffix均有

\[
 \begin{split}
 W_w(x)&\le\widehat\Psi_0(x)-\widehat\eta_{\rm final}(F_wx),\\
 C_w(x)&\le B_w+\widehat\eta_0(x)-\widehat\eta_{\rm final}(F_wx),\\
 W_w+C_w+B_w&\le\widehat T_0(x)+2B_w
                       -2\widehat\eta_{\rm final}(F_wx).
 \end{split}
 \tag{507.8}
\]

已付款arbitrary prefix P需先得到同一actual entry u=F_Px，再将
上述右侧应用u并加W_P/C_P/B_P。entry不是uniform重置，未给各
stage挑不同originalinput。旧库在新增最后H-pass上0-move，故在
同一stage（末尾加H后旧库不变）与任意alpha,beta>=0时，新势
逐点<=旧506势。旧证明未修改，新的改善不是删除旧候选造成的。

### 5. 精确DP继续含全部块划分，渐近计算阶不变

沿用506 row-pair Cross(s,t)，tail恒定项，以及local reference
rank order下当前x的inside inversion count I_j(s,t,choice)。每个
length n候选是所有dyadic q|n的E多行，外加E_n、D_n单行。
使用507.2显式构造single-row当前reference；不调用要证明费用
上界的sorter来构造参考值。DP等式为

\[
 D[0]=0,\qquad
 D[t]=\min_{s<t,\,\chi\in\mathcal C(t-s)}
   \{D[s]+\alpha[\mathrm{Cross}(s,t)+I_j(s,t,\chi)]
                         +\beta A_j(\chi)\},\qquad
 \widehat\Phi_j^{\alpha,\beta}(x)
      =D[H]+\alpha[\operatorname{Inv}(x)-\operatorname{Inv}(x[0:2H])].
 \tag{507.9}
\]

旧候选至多2H²，新增两个single-choice每interval至多H(H+1)，
总数<=4H²。按n/q/kind预先cache local reference rank order与剩余
fee，total states O(HlogH)、total stored local entries O(H²)。
每DP transition只读至多2H个values并merge-count inversions，
故总普通算术O(H³log(N+1)+Nlog(N+1))，空间O(H²+N)，与506相同。
cache初构single profile可O(nlogH)完成，总O(H²logH)被该界包含。
这仍是proof-potential计算代价，不是新Shellsort runtime宣称。

### 6. 无限非dyadic族上严格改变旧付款势的阶

对于任何reference z，新势在自身上精确sharp：
widehatPsi_0(z)=A(z)，因为用自身给upper，507.8加terminal>=0
和实际W=A给lower。特别所有整数H的E_H/D_H都有507.4的精确值。

取H=2^m-1,m>=2，与506原势Psi_old比较。E_H的每个row-pair i
的两值均大于任意更晚row-pair j>i的两值。任意old reference
各block lengths n_b按rankinterval升序，所以所有crossblock的
4个pair关系均反向，距离至少2(H²-sum n_b²)。若max n_b<=3H/4，
该项>=H²/2。否则有一个n>3H/4的大块；因dyadic q<=2^(m-1)
=(H+1)/2<=3H/4，其rowcount t>=2。只看该块左半内u<v两行，
旧reference在r>=s时为升序，而E_H按physical顺序完全降序。故
反向对至少binom(t,2)*q(q+1)/2>=n²/8>9H²/128。两种情况给

\[
 \boxed{\quad
 \Psi_{\rm old}(E_H)\ge9H^2/128,\qquad
 \widehat\Psi_0(E_H)=\lfloor H/2\rfloor,
 \qquad H=2^m-1,\ m\ge2.
 \quad}
 \tag{507.10}
\]

因此新的非dyadic参考确实在无限族上把原势Omega(H²)降为Theta(H)，
不是只优化一个finitefixture或常数。部分exact数值：H7旧57/新3，
H31旧1115/新15，H127旧17757/新63。actual moves恰等于新值。
这个正向改进针对真实固定word的可审计势，而非全排序复杂度阶。

### 7. 多行非dyadic的真实边界与复现

没有把q任意的单行递推推广成任意q,t的多行定理。q=6,t=3,H18
的普通q-major数组在同一V_H后仍有5个macro inversions：较大
power offsets不是q倍数，会跨行改变参考；其状态不能由上面的
唯一child模拟。新API明确拒绝该multirow profile，不输出伪upper。
这个边界只是限制输入库，不推翻single-row定理；不能用negative
诊断代替本节的正向定理。

新verifier：720个所有整数single sources、1150660个checkpoint
slots、9190个独立complete-pass输出/chaininversion费、960个完整
残留child inversiongraph。423个异质来源、315个混parity来源、
19299个全macroorders、7728个suffixpasses；483项DP对全参考库
穷举minimum，930个actualBellman steps、283次重新选reference。
746条smallN全部originalinputs、390项初始/2010项所有stage旧库
domination、160条任意实付prefix和整词带费收缩、127个positive
terminal refunds；70个真正长chain source passes与2357个实际
执行、比较费非零的older no-op passes。
六个odd-width strict-improvement参数；全部通过。allsize量词由
507.1–10的reflection/同轨道/DP证明承担，非finite extrapolation。

主目标仍需为完整schedule证明跨scale actual entry势的统一小预算，
覆盖全部divisor atoms/rank interleaving，并支付所有scans。新库
只是更大的可付费参考族，不等于全部retained semigroup图像类；
419/420genericclosure义务仍有效。496平均TOTAL Nlog^(3/2)N保持，
没有宣称任意INPUT或平均INPUT复杂度阶已改善，goal继续ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_all_integer_reflection_envelope.py | a4e77de470f7d64182a489b7bbea4bc4e42dbeb2dce88fa82b8985d03dfec5be |
| verify_root_all_integer_reflection_envelope.py | bdba040a50d0a1c79390dfae4988b4b9112e5b9f143cc023c0af3f92e9442d03 |
| scratch-root-all-integer-reflection-envelope-audit.json | 1e26da3028cb948f69e051c8e859e4d22703ad89c40ce07f7f2eaf0ce86f56d4 |
