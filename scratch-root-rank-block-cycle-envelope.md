# §524 真实rank-separated拼接消除周期价的端点损失：ALL-N moves/能量齐次界与modulus无关的内在预算

2026-10-16。Root独立续523。正向推进：利用真实普通输入的块
拼接闭包，将430完整word moves与523整输入能量的cycle价上界
提升为全部有限N的严格齐次界，不再带endpoint/dual振幅项；
证明这些最优价格等于全部有限真实入口的单位长度费用上确界，
从而不依选择哪个已保留modulus。所得内在能量预算可沿实际
prefix直接换表示并接入Abel账。不是主最优复杂度的最终解，
新未Lean、无一般max-plus/块拼接方法首创声明。

### 1. 完整word的真实块自治：moves与能量相加，比较另付

普通rank permutations x^(1),...,x^(b)，各长n_j。令它们在
物理位置上连续放置，给第j块所有keys加前面块长度之和，得到
rank-separated direct sum X。对任意正gap g，一条全局g-chain
在各块中的交集恰为该块的一条局部g-chain片段，块间keys按
numeric秩严格递增。标准insertion在该全链上不可能成功移动
跨块keys；达到前一块时必停止。因此逐pass、逐prefix有

\[
 F_g\Big(\bigoplus_jx^{(j)}\Big)=\bigoplus_jF_gx^{(j)},\qquad
 W_w\Big(\bigoplus_jx^{(j)}\Big)=\sum_jW_w(x^{(j)}),\qquad
 Q\Big(\bigoplus_jx^{(j)}\Big)=\sum_jQ(x^{(j)}).
 \tag{524.1}
\]

w可任意顺序、重复、非terminal；gap超过某个块长时该块局部
pass为vacuous，恒等仍成立。任意相同retained orders S若在
每块内成立，则全局也成立：同块用原order，跨块由numeric秩
区间严格分离得到。所有真实prefix保持块自治。

这里不声称C或scans相加。后面块局部链的每个新MIN record，
在全局链中可能需要一次额外失败比较，不能仅按每个块/g计1。
新验证直接记录这些真实cross-block failed comparisons。
沿用C<=W+B、B=sum_g(N-g)_+，全部比较与扫描仍按原数组付。

### 2. q个实际副本构成闭合秩路径，dual端点项恰消掉

固定cofinite retained S、q in S，使用430完整normalized q-rank
图，带任意固定整word w的moves edgeweight。对任意S-held
普通输入x，长N；取X为q个x的rank-separated direct sum。
它真持S，长qN，按真实numeric秩揭示其物理位置。初始counts0，
最终每个q-residue恰N个positions，所以normalized终态也0。
这是一条真实的0到0闭合walk，不需要另买bridge或假想输入。
由524.1和430逐小端点的精确费用有

\[
 |\operatorname{walk}(X)|=qN,\qquad
 \operatorname{fee}_w(\operatorname{walk}(X))=qW_w(x),\qquad
 \operatorname{fee}_E(\operatorname{walk}(X))=qQ(x)/2.
 \tag{524.2}
\]

第二种weight为523的到达state moment M(v)。任何闭合walk都
可分为真实cycles，故其平均不超过对应maximum cycle mean。
更一般，只要某有理price lambda和exact all-edge potential H
满足edgeweight<=lambda+H(v)-H(u)，沿这个实际closed walk相加
便恰好消去H，而不使用其振幅。因此全部有限N都有

\[
 \boxed{W_w(x)\le\lambda_W N,\qquad Q(x)\le2\lambda_E N,}
 \qquad
 C_w(x)\le\lambda_WN+B_w(N),\quad
 T_w(x)\le2\lambda_WN+2B_w(N).
 \tag{524.3}
\]

不要求lambda最优；全边dual验证通过便给齐次upper。其值可以
依N、S、w、q变化，结论没有隐藏的endpoint常数。因此即便
state graph和potential振幅随目标N快速增长，上界本身仍有效。
计算/验证整个graph和dual的资源费没有被免除。

### 3. 最优价是原问题中的内在单位费用，不依图的表示

令rho_W(S,w)与rho_E(S)为对应exact maximum cycle means。
524.3已经证明下列sup不超过rho。反向取一个真实tightcycle，
其初始state a由physical递增填B(a)到达；重复cycle k次，
每条residue链都增加k*cyclelength/q个LOW位置；最后递增填
余下positions到共同高度。所得普通输入真持S，费用至少
k*cyclefee，长度=k*cyclelength+固定bridge长度。k→infty得到

\[
 \rho_W(S,w)=\sup_{n\ge1}\sup_{x\in\operatorname{Fix}(S)\cap S_n}
                    \frac{W_w(x)}n,\qquad
 2\rho_E(S)=\sup_{n\ge1}\sup_{x\in\operatorname{Fix}(S)\cap S_n}
                    \frac{Q(x)}n=:K(S).
 \tag{524.4}
\]

这是upper取sup_n与tightcycle实际lower的等式，没有将有限
目标长度N的lower替换成别的长度。sup可能仅渐近逼近，不保证
某个小N实际取到。原430/523的bridge常数对finite-N lower/
收敛速度仍有意义，但不再是齐次upper必须付的项。

右端只谈真实ordinary输入和同一实际word，未含q。因此换用
任意q' in S所得精确cycle价完全相同。又由held类包含关系及
同一input费用分解，有

\[
 q,q'\in S\Rightarrow\rho_W^{(q)}(S,w)=\rho_W^{(q')}(S,w),\quad
 \rho_E^{(q)}(S)=\rho_E^{(q')}(S),\qquad
 S\subset S'\Rightarrow K(S')\le K(S),\quad
 \rho_W(S',w)\le\rho_W(S,w),\qquad
 \rho_W(S,uv)\le\rho_W(S,u)+
                \rho_W(\langle S,\operatorname{supp}u\rangle,v).
 \tag{524.5}
\]

最后一式为upper：真实prefix输出持扩展orders，对同一input
分别用524.3再取sup。没有声称两个最坏入口相容或存在equality。
由于cofinite，所有量有限；gcd>1、无其它cofinite held constraints
的入口没有被本节finite graph接口自动覆盖。

### 4. 真正跨表示的能量储备及完整actual Abel付款

沿预先固定word的真实retained classes S_t，取K_t=K(S_t)。
它仅由class决定且非增，可以每阶段用不同q_t in S_t来计算
同一price；不同q不改变价格，不产生额外的表示重定价。
定义同一ordinary actual input上的R_t=N K_t-Q(x_t)，则

\[
 R_t\ge0,\qquad Q_t-Q_{t+1}=N(K_t-K_{t+1})+R_{t+1}-R_t,
 \qquad K(S)\le\mathcal E_q(S)=2\mathcal G_q(S)-\gamma(S).
 \tag{524.6}
\]

最后式用523.4再取全部长度sup。R不是逐rank product势本身，
但524.4保证其完整ordinary域上的非负；可以用N K-Q直接算。
522/523固定q的G/E依表示而变，与本节内在K不同，不能把其中
某个上界也未经证明宣称modulus invariant。

令a_t=max_(u<=t)1/g_u，J=sum(a_t-1/g_t)(Q_t-Q_(t+1))/2，
X_t为504实际rank-span excess。与523相同的逐项Abel恒等给

\[
 W_w(x)=\frac N2\sum_{t<T}a_t(K_t-K_{t+1})
      +\frac{a_{T-1}}2R_T-\frac{a_0}2R_0
      -\frac12\sum_{t=1}^{T-1}(a_t-a_{t-1})R_t
      -J-\sum_{t<T}X_t.
 \tag{524.7}
\]

全部退款来自同一actual历史，终态未持1时保留terminal项。
持1则K_T=Q_T=R_T0。新实现实际跨q_t变化核这条账：
S0=<4,5>，word(3,2,1)，可用moduli(8,5,3,2)，K恰为
(20,8/3,1,0)，与固定q4逐阶段计算的价格完全相同。

例如实际x=(2,3,0,1,4)持S0，费用W4；结构项685/36，
初始R退款14，涨价release退款37/36，其余0，精确相减得4。
这个例子仅核价格/实际账，未从有限数值猜一般rho闭式。

### 5. 全N、实付prefix与主matching接口

任意真实prefix P从原始input取得S，后缀w保持预定顺序，
直接由524.3对同一F_Px给

\[
 W_{Pw}(x)\le W_P(x)+N\rho_W(S,w),\qquad
 T_{Pw}(x)\le T_P(x)+2N\rho_W(S,w)+2B_w(N).
 \tag{524.8}
\]

不存在免费入口；也不把两个worst输入的费用当共同可达lower。
若S与w随目标N增长，这些upper仍不需要graph endpoint振幅。
每阶段取得/计算/执行的真实工作在其所属账中保留。

还有无需取得prefix的直接全输入接口：对目标N，令
S_N={0}union[N,infty)，生成元N,...,2N-1，原N上的任意输入
均真持S_N。若w_N为预先固定、合法且完成排序的word，则

\[
 \sup_{x\in S_N^{\rm perm}}W_{w_N}(x)
       \le N\rho_W(S_N,w_N),\qquad
 \sup_xT_{w_N}(x)\le2N\rho_W(S_N,w_N)+2B_{w_N}(N).
 \tag{524.9}
\]

这里S_N^perm仅表示全部长度N的普通rank permutations，不与
retained半群混用。选择w_N后，rho使用全部长度的held类作
上包络，可能高于目标长度本身的worst/N；不能声称它等于
目标N的精确minimax。通过另一长度的tightcycle所得lower同样
不能直接约束该目标N。这仍是合法、现已无端点损失的充分接口。

### 6. 对旧边界的明确加强与未完成事项

430的moves upper rho(N+q-1)、523能量upper2rho_E(N-1)+2osc(H)
仍为正确较松界，本节分别加强为rho N、2rho_E N。因而旧说明
中“cycle price alone在growing参数下必须另付upper端点常数”
对这两个block-additive费用已被524.2–3的真实副本论证取代。
旧冻结文件不修改。早期comparison record的有限精确值、fixedS
lower的bridge长度、graph构造成本，以及不能把独立worst
lower相加的边界均保持；比较次数没有假定block-additive。

例S=<4,5>、w(3,2,1)，rho_W=7/5，所有N均W<=7N/5；
q4的criticalcycle20步，换q5可用5步，价格仍7/5。该类能量
rho_E10，所有N均Q<=20N；q4/5/8/9的价格都相同。另
S=<5,7,18>的energy criticalcycle35步、rho_E165/7，
S=<4,7,13,15>的28步、rho_E83/7；新论证没有限制一圈q步。

主目标仍为全部合法words上的moves/comparisons matching。
本节没有找到使rho_W与scans共同达到最终匹配阶的w_N，亦未
给跨scale Abel退款的uniform小界。消去endpoint缺口是正向
进展，不能把一个仍待估计的intrinsic price改名为已解复杂度。
次519项目内结论保持，原始INPUT随机与WORD随机继续区分。

### 7. 独立实现与验证

新算法允许任意已held q，先确认q in S，以真实ideals建完整
rank图；all-edge有理dual先逐边验证再返回ALL-N齐次upper。
最优price另要求tightcycle证书。资源耗尽UNKNOWN，无partial
price或partial history。提供的伪dual和非held modulus明确拒绝。

500个异长rank-separated block histories、1963真实完整passes，
cross-block moves全0，真实新增cross-block failed C共11099，
逐pass核输出和W相加、C差恰这些failed比较。16个完整cycle
dual，348真实q副本闭合rankwalk，10810普通入口界，56独立
finite energy maxima，48个重复tightcycle的真实ordinary来源。

32个不同modulus图/price一致性证书，包含相同price不同critical
cycle长度；112个齐次price检查含N=10^100。12个跨modulus
history stages与12条实际整word退款账，5真UNKNOWN，2伪证书/
非法modulus拒绝。最终verifier exit0。全尺寸结论由上述
真实block自治/闭合walk/tightcycle证明，有限检查不替代证明。
旧冻结mutating verifiers/audits未运行/修改，新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_rank_block_cycle_envelope.py | 1907a21987a98ff889bcce936b02690d2ad837fc620d3ab99f53bf1a21b050ae |
| verify_root_rank_block_cycle_envelope.py | 857df51ac8039c88b6c05264e7574d26394b7146f012645152ecab9c3d3b88dd |
| scratch-root-rank-block-cycle-envelope-audit.json | 56089e01261b136a7bdb905b774306dee8aba2e8df16867ccbf7bb243474665e |
