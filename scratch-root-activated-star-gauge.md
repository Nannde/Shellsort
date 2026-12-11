# 明确基准完成的势变换：只剩新秩参与的有向 star，保留完整费用抵消

2026-10-11。Root 独立续推 §§306、307、321、322。
§322 全部树重排的无符号总量会在identity上达到Theta(N³)，不能当费用。
本文给一个exact positive reduction：用显式canonical completion作为node gauge，
把wholeword rank-edge field的非梯度部分写成仅当前rank参与的stars。
这不是新的Inv=W+2T定理；该等式已在§307成立。新增为显式势分拆、
protected-prefix tail reduction、系数级risk转移，以及丢弃负项的具体失败界。
未 Lean 验证，无首创声明；标准离散path/gauge变换不宣称新一般数学定理。

## 1. 固定word、真实rank费用与明确canonical completion

取任意N、finiteQ，order/repeats/vacuous/nonterminal均可，非负per-pass weights
alpha_j moves、beta_j actual key comparisons。§306 给每个rankedge
I->I+v的actual weighted费用 omega_Q(I,v)。所有rank路径共享同一个Q。
对selected lowset I，把剩余initial physical sites按递增次序补为后续numericranks。
令该明确completion的剩余rank费用为

    B_Q(I)=sum_(canonical remaining rankedges) omega_Q.

它不取future maximum、不用futurevalueoracle；可直接给I内部ranks任选一个固定
顺序（如physical ascending），remaining ranks physicalascending，再运行真实Q，
仅累加未知ranks的insertioncredits。§306保证结果不依赖I内部numericorder。
B>=0、B(full)=0。Empty时是identity的完整费用：

    B_Q(empty)=sum_j beta_j(N-q_j)_+.                 (AS1)

因此 moves-only gauge初始恰0，而 comparisons的mandatory identity scan明确保留。
不能省掉它去宣称近线性比较upper。

定义经过这个显式node势变换的 residual edge为

    r_Q(I,v)=omega_Q(I,v)+B_Q(I+v)-B_Q(I).            (AS2)

omega非负，r可以正负。本节并未假设r逐步是需要actualmoves支付的birth。

## 2. Exact activated star formula，不计全部tree regeneration

将remaining sites列为u1<...<uM，v=u_k。比较两条明确completions：

    A: u1,u2,...,u_(k-1),v,u_(k+1),...;
    B: v,u1,u2,...,u_(k-1),u_(k+1),... .

它们的剩余actual费用差恰AS2，因为B先走omega(I,v)，随后canonicalcomplete I+v。
把v从A的第k位置逐次bubble至首，每次与某个u<v交换相邻numericranks。
该pair前的lowset恰

    L_(I,u)=I union {remaining sites <u}=I union [0,u).

无论bubble已交换了哪些较大u，这个lowset都相同；pair后remaining rank顺序
不影响§307 firstcollision差。因此AS2有explicit activated-star表达：

    r_Q(I,v)=sum_(u<v,u notinI) s_Q(L_(I,u);u,v)
                    [alpha_(j*)+beta_(j*) chi_Q(L_(I,u);u,v)]. (AS3)

j*是该protectedlowset上two singletonmarkers的firstcommonchain；s为u先于v时
firstcollisionphysicalorientation±1，无相遇s0。它由§322 orderedtree的pairquery给出。
该sum只有和当前新rank v incident的star，不包含所有remainingpairs tree变化。
定理覆盖weightedmoves/comparisons，recordflagchi不能删。

AS3中的lowsets是辅助路径上的实际threshold输入，不伪称它们全是originalx
轨道中的同一个threshold；exact相容性来自明确completion差的adjacent-rank变换。
与§307“任取最短原始rank修正路径得到F”不同，这里给每个node一个固定显式gauge，
使残差、剩余风险与势不等式都能逐edge使用。

## 3. Protected-prefix shield：star完全归约到initial physical tail

L_(I,u)含全部[0,u)。完整binaryq-sort不能把high放进这一prefix：每qchain该prefix
已有的low数足够覆盖其prefixslots，sort只可能再从右侧进口low，不能减少prefixlow。
因此Q任意length下，prefix[0,u)一直low，两个markers永远在[u,N)。

删除这些orderedlowprefixslots，平移tail到[0,N-u)，binarycompleteq-pass在tail
精确执行同一q。Chain starts截断/相位平移正确，低prefix已是eachchain最左ordered
padding，不参与tail移动。两个markers的wholetrajectory同样平移，故

    j*_global=j*_tail, s_global=s_tail,
    tail initiallowset=(I intersect[u,N))-u,
    tail markers=0,v-u.                              (AS4)

这处理ordinarymoves的firstcollision符号，不把globalcomparisonrecords无条件抄成tail。
如果firstcollisionq<=u，global每个qchain都有一个prefixlow site（其root r<q<=u），
于是该star的chi必为1。否则chi仍需globalprefix/lowmask记录。
因此comparison与moves的star差异仅可能发生在u<q_(j*)的左boundary区域。
未据此宣称这个区域总量O(sumq)，多个v可共用同u，需要额外真实budget。

AS4把activatedpair放在physicaltail端点0上，是rank×physicalprefix矩形界面的
two-marker交通，适合继续检查Abel/Carleson的actualactivation，不是一个freshsource reset。

## 4. Whole-input signed ledger与明确node supersolution目标

对普通input x，其真实initialrankpath I_t、nextsite v_t。AS2 telescoping给

    Cost_Q(x)=B_Q(empty)+sum_t r_Q(I_t,v_t).           (AS5)

identitypath每一步v都是remaining最小physicalsite，star为空，所以r全0。
§322 identity上的ThetaN³ abstracttree变化在AS5中完全消掉，没有留下伪费用。

完整排序word、unweightedmoves时，每个initial inversionpair u<v、x_u>x_v
恰在rank t=x_v的star中出现一次；其它initialpairs完全不出现。每pair s=±1，
故activated正/负pair计数P_+,P_-满足

    P_++P_-=Inv(x), W_Q(x)=P_+-P_-, P_-=T_Q(x).       (AS6)

最后一个等式与旧§307 actualswap tripletraffic一致，是新fixed-starpartition对旧
交通不变量的具体实现，不另称新的universal lower。
非完整Q允许star pair从不firstcollide，AS5仍exact但不把paircount强作Inv。

寻找真正全局rank势可以改写为signedresidual势：若显式R(I)满足R(full)=0及

    R(I)-R(I+v)>=r_Q(I,v),                            (AS7)

则V(I)=B_Q(I)+R(I)满足§306要求的V(I)-V(I+v)>=omega_Q(I,v)，从empty
给Cost_Q<=mandatoryscan+R(empty)。R中间可为负；总V按edge至sink强制非负。
不是把R定义为未来最大值，也不声称已有smallR；AS7的rightside现为明确protected
tail star，而非全部tree unsignedvariation。候选budget必须保留正负抵消。

## 5. Halfrotation真实cheapinput：仅丢弃activated负项也会漏二次抵消

取N2k、fixedwordQ=(k,1)，input

    x=(k,k+1,...,2k-1,0,1,...,k-1).

Gapk恰交换k对，输出identity，gap1 moves0，所以actualW=k。InitialInv=k²。
前k个rank sites依次v_j=k+j、I_j={k,...,k+j-1}。直接从AS3 protectedstar计算：
每star的earlierunknown sites都是u=0,...,k-1，u<j时s−1，u>=j时s+1，故

    r_Q(I_j,k+j)=k-2j,
    B_Q(I_j)=j(k-j),
    P_+=k(k+1)/2, P_-=k(k-1)/2.                      (AS8)

后k个r都是0，B回到0。Baseline先升到floor(k²/4)，随后其势差把正/负 residual
成分精确抵消，AS5仍给W=k。它不是一个新的halfrotationcost定理，新增是explicit
activatedstar/gauge的整个node走势和两个符号的partition。

因此就算只计currentrank incident的activatedstars，放弃负项仍有Theta(N²)费用，
而actualW仅ThetaN。按allpositivecurl或activatedunsignedcount支付仍不足。
这个Q的全部inputworst本来可quadratic，本节不把该source当uniformcheapword；
它精确限制“signedledger丢负项后仍同阶actualcost”这一摊还步骤。

## 6. Risk transfer的精确系数势变换

令Z_Q(I;theta)是remainingranks所有M!completion的unnormalizedactualcostmoment。
同时令G_Q(I;theta)对同一completions的residual sum计moment。
由AS2逐pathtelecope，全部finiteI有

    Z_Q(I;theta)=exp(theta B_Q(I)) G_Q(I;theta),
    G_Q(I;theta)=sum_(v notinI) exp(theta r_Q(I,v)) G_Q(I+v;theta),
    G_Q(full)=1.                                    (AS9)

整数weights时这是Laurent coefficient level equality：G允许负exponents，乘X^B
后恢复全部nonnegativeactualcostpolynomial。它不会改变max/risk本身；新用途是显式
分离canonicalgradient与activatedsigneddefect，禁止用unsignedrisk替代后错误改价。

按所有completions均匀归一化，g=G/M!的recurrence是(1/M)sum exp(theta r)g_next。
这是对input ranks的sampling，Q仍一个fixedword；不能将它解释成每input选择不同gaps。
一个实际可用但尚未构造的风险证书为

    (1/M)sum_(v notinI) exp(theta[r_Q(I,v)+Psi(I+v)-Psi(I)])<=1,
    Psi(full)>=0.                                   (AS10)

它给normalizedmoment<=exp(theta Psi(empty))，再接§314 provenMahonian
volume correction，uniformwhole-inputcost upper为

    B_Q(empty)+Psi(empty)
      +[ln N!-ln M_N(exp(-theta L))]/theta.            (AS11)

L=max_j(alpha_j+beta_j)是旧§307 whole-word cost的rank-Lipschitz常数。
注意使用cost本身的L，不宣称residualsum或conditionalB/r具有L1；§320仍阻止这种
未经证明的传递。Psi初始small、共同wordQ和mandatoryscan均需实际证明，不把AS10
当最后答案。选择Q或randomcommonword需继续保§270共word量词，不能rankstate选不同Q。

## 7. 独立验证与下一预算

verify_root_activated_star_gauge.py 用actualordinaryinsertion逐numericrankcredits
算B与omega；另一kernel只模拟binarytwo-markerfirstcollision算stars。再独立检查
tailprefixshield与完整conditionalcoefficientgauge law，不导入oldfrozenverifiers。
7680actualgaugeedges、10230explicitactivatedpairs、59120ordinaryrankpaths、
40688actualtripletrafficpartition、2520coefficientconjugations与7个halfrotation
familyexamples全部通过。包含weightedW/C、nonterminal、乱序/重复/超长gaps。
无限证明是explicitbubblecompletion/orderedprefixpadding，不由finite外推。

现在多链wholeword的canonicalgradient被明确剥离，只有next-rank实际参与的signed
tailstars需要控制。AS8表明还必须处理显著的符号抵消；这比§322 unsignedtree变化
更贴近actualpayment，但尚未给uniformsmallR/Psi、候选word或matchingbound。
下一研究是protectedtailstar的signedtransport与真实跨尺度occupation共同预算，
最终allfixedword最优目标继续active。
