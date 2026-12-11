# 联合秩 Haar 的完整趟端点能量：等于归一化位移，常数因子控制真实moves

2026-10-11。Root 独立接 §324 的signedrankendpoint与早期
scratch-rank-residue-haar-carleson.md vector-valuedpass目标。
旧 actual-birth-traffic-ledger 已证明D/q与moves的经典footrule夹逼；本节明确复用，
不宣称新的perpass移动数定理。新增是把它写成所有rankHaar与physical q-grid的
jointendpoint square function，证明三threshold必须联合，以及时间压缩的边界。
未Lean验证，无首创声明；最终globaltemporalenergybudget尚未闭合。

## 1. 真实前后位置与两种prefix导数

取N互异ranks，一个标准完整q-pass从x到y=F_qx。每rank t前后positions为p_t,p'_t。
对physicalcut h=1,...,N-1，定义完整prefix数值秩membership差向量

    d_h(t)=1{p'_t<h}-1{p_t<h}, t=0,...,N-1。

sum_t d_h(t)=0、d_h(t)∈{-1,0,1}。令低秩进口field

    f_h(a)=# {i<h:y_i<a}-# {i<h:x_i<a}, a=0,...,N。

§324给f>=0、f0=fN0，signedrank差分d_h(t)=f_h(t+1)-f_h(t)。
这些是实际completepass前后值，不是shadow辅助数组、也不是各threshold独立max。

## 2. gap-grid quadrature：任意固定phase的能量完全一致

选任意phase rho∈{0,...,q-1}，cuts G_(q,rho)={1<=h<N:h congruent rho modq}。
每rank在同一q-chain排序，所以p'_t-p_t是q的整数倍。其membership变动的cut区间
是(min(p,p'),max(p,p')]，长度|p'-p|，恰有|p'-p|/q个cuts属于任意这个phase。
因此精确identity是

    E_q(x;rho)=sum_(h in Gq) sum_t |d_h(t)|
               =sum_t |p'_t-p_t|/q=:D_q(x)/q，          (JE1)

与rho无关。Vacuousq>=N时各rank不动，所有energy0；没有人为选择最好的phase。
因为d取{-1,0,1}，可以把|d|换成d²。这一点非常具体：若把多个passes净endpoint
先相加，则仍有d±1但丢了temporalaction，下面whole-history energy不能被它替代。

在每条q-chain上，W_q就是原relative permutation的Kendall inversion数，而D_q/q
是它相对sortedorder的Spearmanfootrule。经典Inv<=Footrule<=2Inv逐chain相加，得

    W_q(x)<=E_q(x;rho)<=2W_q(x)。                      (JE2)

这是旧actual-birth-traffic-ledger BT3/BT5的复用，新增JE1的physicalprefix-signedrank
表达。它解决perpassendpoint是否足够以constantfactor控制moves的问题，但不证明
schedule下所有这些endpoint能量可被小的uniforminitialpotential支付。

## 3. 任意不齐秩树的joint Haar平方，三threshold cancellation不可拆

取任意orderedbinaryrankintervaltree，leaves0,...,N-1，不要求N是2的幂或equal halves。
每node I=[a,b)，splitm，leftlengthu=m-a、rightlengthv=b-m，normalizedHaar

    phi_I(t)=sqrt(v/[u(u+v)]) on[a,m),
             -sqrt(u/[v(u+v)]) on[m,b), else0。

这些phi加constant1/sqrtN构成countinginnerproduct的orthonormalbasis。
constantcoordinate对d_h恒0。Define

    Delta_(h,I)=sum_(i<h)[phi_I(y_i)-phi_I(x_i)]
                =sum_t phi_I(t)d_h(t)。

在同一个actualcut上Parseval给

    sum_I |Delta_(h,I)|²=||d_h||²=||d_h||1。

和JE1共同给完整vector-valuedendpointidentity

    E_q(x;rho)=sum_I sum_(h in Gq) |Delta_(h,I)|²=D_q/q。 (JE3)

这不是按coordinate取supremum，不依赖Haarprofile排序是否自治，不假定rankinterval
支持是固定mask。每个Delta都直接使用actual x,y关联rankallocation，整个rankbasis
一起Parseval。原rank-Haar actualswapaction A_I=sum_swaps(phi_I(A)-phi_I(B))²
已有旧exactsum_I A_I=2W，故

    (1/2)sum_I A_I <=sum_I sum_h |Delta_(h,I)|² <=sum_I A_I。 (JE4)

JE4是jointbound，不自动逐I成立。Grossmicroswapaction与endpointenergy的跨event
interference被全rankParseval与chainfootrule夹逼控制；不是假设各coordinate没有抵消。

设cL=Haarpositive系数、cR=negative系数，用同一个signed进口f精确写

    Delta_(h,I)=cL[f_h(m)-f_h(a)]+cR[f_h(b)-f_h(m)]。

等长node lengthL时即

    |Delta_(h,I)|²=[2f_h(m)-f_h(a)-f_h(b)]²/L。         (JE5)

因此这确实是原三jump/Haar接口需要的completepass square expression。必须先把
同input三threshold组合再平方；逐threshold取绝对值/最大值，会重新引入rankspan
与crosscoordinate丢失。不齐node可用无根号形式

    |Delta|²=[v(f_m-f_a)-u(f_b-f_m)]²/[uv(u+v)]，

可做rationalindependent核验。后续physicaldivisoratom/Abel weights若加入，需要
再证明它们保持共同actualcut与temporal同源预算，JE3没有自动给Carleson小值。

## 4. proper Haar coordinate能全抵消，但joint支付仍正确

普通N8inputx=(4,5,1,3,0,2,6,7)，q4pass只有两个actualswaps(4,0)、(5,2)。
选择balancedproperranknodeI=[0,4)，split2，phi0,1=+1/2、phi2,3=-1/2，others0。
rho0的唯一cut h4，第一actualswap使prefixphi增加1/2，第二使它减少1/2。
所以

    E_(q,I)=0，A_I=(1/2)²+(-1/2)²=1/2，W_q=2。       (JE6)

这排除任何universalscalarcoordinate A_I<=C E_(q,I)（finiteC均不行）。
其它rankcoordinates在同一cut上承担剩余endpoint能量，jointJE4仍成立。
不能先对每I推出支付不等式再拼起来，特别不能按I分别选worstsource/nextgap。

## 5. 整个fixedword的常数因子certificate与comparisons transfer

取任意finitewordQ，sameactualorbit x_j=F_(q_j)x_(j-1)，每pass可任选固定phase rho_j。
Define common-history jointendpointenergy

    E_Q(x)=sum_j sum_I sum_(h in G_(q_j,rho_j))
             |sum_(i<h)[phi_I(x_j,i)-phi_I(x_(j-1),i)]|²。

没有把pass各自最大值相加，必须始终同一个initialx轨道。JE2逐pass给

    W_Q(x)<=E_Q(x)<=2W_Q(x)。                          (JE7)

令mandatoryscanB_Q=Σ_j(N-q_j)_+。Standardinsertion每非root插入至少一次比较，
每成功移动一次comparison、额外failed最多一个，故 C>=W、C>=B、C<=W+B。
因此完整comparisoncertificate有

    C_Q(x)<=E_Q(x)+B_Q<=3C_Q(x)。                      (JE8)

这里E+B是safeproxy、非exactC，record项没有伪造。Wordarbitraryorder/repeats/
vacuous/nonterminal包含。Nonnegativepassweights的movesJE7也逐pass成立；comparison
nonuniformweights可直接用correspondingW+Bproxy，但不混入同一simple三因子表达。

因此若能对某一个fixedlegalQ_N证明 max_xE_Q<=A_N，并让B_Q<=A_N，则得到
uniformactualcomparisonO(A_N)；反向actualworstC小会强迫E_Q+B同阶小。
就渐近order而言，comparisonminimax等价于最小化这个common-word endpointenergy+scan
certificate，factor3。这个逻辑等价不是已构造word或smallbudget，不把难题改成较小目标。

与§323连接：signedresidualsum=Cost−identityscans是sameactualfullcost，JE7/8给
它aggregate上的endpoint支付，不声称每个r(I,v)分别由一个actualcutDelta支付。
其条件gauge在auxiliarycompletions上，localoscillation/reuse仍需要桥梁；aggregate
jointendpointroute是另一条明确可用的smallenergy目标，不继承falseoutputfiberL1。

## 6. 时间不能压到最终端点；和homebirth ledger的精确连接

取N2k、同一个halfrotation x=(k,...,2k-1,0,...,k-1)。WordQfast=(k,1) actualW=k，
wordQslow=(1) actualW=k²，两者最终都是identity。
所以对所有physicalcuts、rankthresholds、Haarcomponents，initial-to-final endpoint
fields完全相同，却actualmoves差k因子。若只用initial/final且q1grid，能量都2k²。
Fastword逐passcorrectgapgrid E=2k，slowword E=2k²，JE7保精确scale。

这明确要求保留perpass的gap和中间endpoint，不能用wholewordnetd_h替代E_Q。
下面不属于最终uniformworstcomparisonlower，也不假设fastword对所有inputs便宜。

旧actual-birth-traffic-ledger有homefootruleF_j及positivewrong-way/overshootbirth

    beta_j=(F_j+D_j-F_(j-1))/2>=0。

所以同一个actualorbit上这里的newexpression exact等于旧transport能量

    E_Q=sum_j (F_(j-1)-F_j)/q_j+2sum_j beta_j/q_j。    (JE9)

仍然缺少的预算可定位到相同的farbirth/temporalrank-residueoccupation；JE3解决它
如何以jointHaarendpoint字段计算和支付，但没有证明beta总量nearlinear或任何更小阶。
不能把classicfootrule改写后的值当新asymptoticimprovement。

## 7. 验证与下一实质gate

verify_root_joint_rank_endpoint_energy.py 独立finiteinsertion记actualswaps，
另由rankpositions计算D，由actualprefixmembership计算d/f，再生成任意不齐
binaryrankHaarbasis rationalprojection计算JE3–5。7682actualpasses、34394全部q-grid
phase核、191264linkedthresholdcomponents、7682grossParseval核全过。
同7682actualpasses另独立核homefootrule/positivebirth与jointendpointenergy恒等JE9。
300sameoriginalinput多趟histories/2563literalpasses核JE7/8，propercoordinate
zeroenergycounter及N4..128相同finalendpoint/不同cost例核通过。

新版接口将rank-Haar单位收费接到completepass观测值，保全rank、全pass、sameinput。
下一实际研究必须给候选gapword的E_Q temporal预算，或证明任何word有输入使此energy
大；再做独立coordinate/静态endpoint能量都不够。Finalmatching仍开放、goalactive。
