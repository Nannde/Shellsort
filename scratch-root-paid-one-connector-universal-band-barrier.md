## 464. 一次不同的小gap不足以便宜取得通用带闭合：含任意大gap穿插/重复的architecture比较最优Theta(N sqrtH)，ONE真实source同时支付全部q；top阶段给Theta(N^(3/2))类障碍

2026-10-16，Root独立继续463，从conditional closure价回到实际获取费用。复用Report01保序、420 primitive必要支持、304半孔洞bound、463全N ascendingbasis费用、Report30精确records比较式，以及经典Pratt构造。整数根优化/倒序block直和/正加法表示工具经典，不claim新的全Shellsort下界或更快算法。新结果明确取得约束的费用、全q/任意穿插顺序与ONE输入相容性；新未Lean。最终ALL合法schedules的matching仍OPEN。

### 一、所审计的完整取得—闭合类，不能缩成“选个好q免费持有”

固定H>=2,N>=2H。初始class C_(N,H)是ALL普通输入，真持有H-order及所有g>=2H（span<2H）。考虑ALL input-independent words w，要求对每个该入口在段末持有全部band[H,2H)，且w中**低于H的不同gap至多一个**。这个q可任意依N/H选择，不要求整除H或互质；允许q多次出现，允许任意数量合法g>=H在q前后穿插，任意顺序和重复。不限制w趟数。没有q的case也包括。

段末的universal band closure是此architecture验收义务；一般Shellsort可以不设这种checkpoint，故不受本节下界约束。允许两种或更多不同small gaps也已超出此类。

若q<H出现，任何这种word都必须在某处执行

\[
 B_{H,q}=[H,H+q)\setminus\langle H,q\rangle
 =[H,H+q)\setminus\{H,\,q\lceil H/q\rceil\},\qquad
 U_{N,H,q}=q(N-H)-\frac{q(q-1)}2-(N-H)
 -\mathbf1_{q\nmid H}(N-q\lceil H/q\rceil).
\tag{464.1}
\]

两个排除点在q|H时重合，故|B|=q−1或q−2。Window<2H内的表示至多含一个H/大gap；一个b∈B若无literal b-pass，任何较小g>=H与b的差都小于q，不能再加positive q倍数，两个大g之和已>=2H。Old>=2H不能表示b。因此Report03/420的ordinary linear-extension witness可同时持有q、H、ALL其他所选large gaps/old，但x0>xb；整个任意穿插word在这个源上全noop，违反闭合。必要性不依q先执行，也不依q后的分布或image被重置。

若q先执行，则其在C_(N,H)上的image恰为C_(N,H)∩Fix(q)：包含关系由保序，反向由所有已q-sorted入口本来就是fixed point。这个exact image事实另独立枚举核验，但穿插情形的必要支持证明不需要假设中途仍有这么大的image。

### 二、ONE输入对所有q同时成立，真实records修正不能省

令R_(N,H)把连续physical blocks长度H（末块不足H）各自倒序，数值范围仍按块递增。例如每块[start,end)放end−1,..,start。它持有EVERYg>=H，所以处在C_(N,H)，并在所有large passes下fixed；这些passes的实际比较仍为N−g。

设N=tH+r,0<=r<H，定义长度ell倒序块的q-chain inversion量I(ell,q)：ell=kq+s时I=q*k(k−1)/2+s*k。不同rank blocks在每条q-chain上按数值递增，任何实际q-insertion都不跨越block边界移动，所以

\[
 W_q(R)=tI(H,q)+I(r,q),\qquad
 C_q(R)=W_q(R)+N-H.
\tag{464.2}
\]

后式是EXACT actual comparison identity：q<=H使每条q-chain根在首个H-block；首block所有H个元素都是各自chain prefix-MIN record，之后blocks所有值更大、无新record，因此total records恰H。不是错误的C=W+(N−q)。Verifier逐输入核records修正；q<H且有moves时后二者确实不同。

无论word如何穿插large gaps，首次q看见的都是同一个R；q后所有g>=H仍被保留，重复q也真noop。若q共出现n_q>=1次，有逐WORD精确式

\[
 W_w(R)=W_q(R),\qquad
 C_w(R)=C_q(R)+(n_q-1)(N-q)+\sum_{g_j\ge H}(N-g_j)
 \ge C_q(R)+U_{N,H,q}.
\tag{464.3}
\]

这已经支付q获取与全部large支持，没有把互不相容的prefix/suffix极值相加。R不依q，不依word，也不依任何随机选择，所以后面的lower同时适用于所有input-independent randomized word mixtures的worst-input expected comparisons；它不是uniform original INPUT平均下界。

### 三、全q的获取—支持tradeoff与统一lower

每个pass至少付N−q，且necessary large scans>=U。对q<=7，N−q>=N/2>=Nq/16。对q>=8，window全部q个scan权重和去掉至多两个最大权重，得到U>=(q−2)(N−H)−q(q−1)/2>=N(q/4−1)>=Nq/8。因此C_w(R)>=Nq/16。

另一方面，q<=H/2时，Cauchy对q-chain长度给I(H,q)>=(H²/q−H)/2>=H²/(4q)，而tH>=N−H>=N/2，故W_q(R)>=NH/(8q)。q>H/2时直接用C_q>=N−q>=N/2>=NH/(8q)。两个lower取max再至少其半和，合法地避免重复计算同一比较，得

\[
 C_w(R)\ge\frac N{32}\left(q+\frac Hq\right)
 \ge\frac{N\sqrt H}{16}.
 \qquad\text{若无small gap: }C_w(R)\ge U_{N,H,H}
 =(H-1)(N-3H/2)\ge\frac{N\sqrt H}{8}.
\tag{464.4}
\]

这不是从单q源各自取max；ONE R在全部q上给同一tradeoff。比较下界使用必要扫描，不能当作move-only matching lower。输入R的band本来已闭合，但word必须服务ALL C_(N,H)，所以那些全class必要scans仍在R上逐趟真实支付。这正是支持费与获取费可以在ONE源上合并的理由。

### 四、全输入的已付upper：q无须是H的divisor

现在选一个q，实际先执行q再执行数值递增B_(H,q)。初始retained semigroup是{0,H}∪[2H,infty)。沿q-chain，quotient holes恰正k满足kq<2H且kq≠H，genus

\[
 G_{H,q}=\left\lfloor\frac{2H-1}{q}\right\rfloor-\mathbf1_{q\mid H},\qquad
 W_q(x)\le\lfloor NG_{H,q}/2\rfloor<NH/q,
 \qquad C_{q,\mathrm{ASC}B}(x)
 \le\lfloor NG_{H,q}/2\rfloor+(N-q)+U+\tau
 \le N(1+H/q+4q).
\tag{464.5}
\]

Moves bound是304对同一实际q-chain的半孔洞结果，不是用poset单点max相加当成exact；比较另按Report30付scan。q-pass后q/H/全部oldorders真持有，basis的U/tau取463联合S=<q,H>，N2H时basis CexactU，可更紧。所有费用沿ONE原始输入执行，获取q没有省掉。

选q=floor sqrtH（H>=2时1<=q<H），有q>=sqrtH/2、q<=sqrtH，于是C<=7N sqrtH，W<=5N sqrtH。结合464.4，令OPT_1为本节允许任意large-gap穿插/重复且至多一种small gap的universal closure类比较minimax，则

\[
 \frac1{16}N\sqrt H\le\operatorname{OPT}_1(N,H)\le7N\sqrt H,
 \qquad\operatorname{OPT}_1(N,H)=\Theta(N\sqrt H)
 \quad\text{uniformly for ALL }N\ge2H\ge4.
\tag{464.6}
\]

不是“固定比例H/q”的有限拟合，prime H、q不整除、gcd不为1、非整除N均包含。无small gap的子类单独lower已处理。q重复可点态删去只减scan；largegap重排/重复不影响R上的获取费，也不能绕过必要B。

### 五、对完整schedule设计的实际后果

在任意N>=4取H=floor(N/2)。真实首个H-pass建立C_(N,H)：N2H时old barrier vacuous；N2H+1时唯一oldgap2H是H的倍数，已由H-order持有。其image恰ALL H-sorted inputs，因此若接下来要求一个“至多一种small gap”的段对所有可能入口先完成宏带闭合，464.6就是实际wholeprefix成本下界。R上首H本来fixed但比较也支付；任何后来sorting suffix不能删除已付比较。

反向，给明确完整word：H；q=floor sqrtH；ASC basis；再接全部2^a3^b<N按descending的经典Pratt全sorter。Pratt每pass有2g/3g已持，moves<=N/2、comparisons<=N/2+(N−g)，所有O(log²N)passes的scan也实际相加。首H在N2H/2H+1的comparison cap为O(N)，由真实chain length inversion上界和Report30计。故

\[
 \text{该top-stage architecture的最优完整sorting比较阶数}
 =\Theta(N^{3/2});\quad
 \text{every allowed prefix lower persists under ANY later suffix,}
 \quad\text{an explicit Pratt completion attains the upper.}
\tag{464.7}
\]

这排除的是“一种小connector就generic close top band”的近最优架构，并没有排除所有Shellsort schedules。多种不同small gaps的真实互补、提前更强retained约束、跨带交通而不做这种generic checkpoint，都在本节lower之外；Pratt本身也不受该类lower限制。Main目标仍需要研究这些自由，而非把本节多项式lower升级成全局结论。也未证明同类move-only optimum是N sqrtH。

### 六、独立复现与当前边界

新puremodule保存全q精确S窗口、实际acquisition quotient genus、ONE reverse-block源与精确comparison signature、整数根package，以及带全部费用的完整sorting示例。独立verifier使用普通array标准insertion：12834 ALLtiny实际取得+closure histories、14个exact postq image集合；411个遗漏primitive的ordinary拓扑源及任意穿插fixedpoint；2376同源全q精确signature与2376非单调acquisition穿插，132个零small-connector scan barrier。

另4884真large-prefix fixed passes付158411比较；39476全q/全N tradeoff不等式和556不要求divisor的整数根选择；46224 ALLtiny完整sorting words、288多长度完整例与72同源top-prefix lower，3资源UNKNOWN无word/price/input全过。全尺寸证明来自464.1–7，不从有限optima外推。无旧frozen driver/source修改或旧mutating rerun，新未Lean。

主ALL合法固定word worst moves/comparisons matching与次uniform ORIGINAL INPUT expected TOTAL保持OPEN/ACTIVE。下一应支付多connector联合获得的约束，或寻找真正跨checkpoint的occupation预算；不能再把one-connector取得当作线性小开销。
