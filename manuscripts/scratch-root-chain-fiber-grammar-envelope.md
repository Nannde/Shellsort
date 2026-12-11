# §509 任意完整长链 pass 的等费用等距前像，与多子块整词付款势

2026-10-16。Root独立续508。新增的single-pass lift适用于任意N、
任意g和任意链长，保持ordinary insertion的actual W与actual C，
并精确保留rankdistance。由此全chain前像的factorial最小化可消去，
得到包含508的多子块参考语法、actualpushforward闭合和exact分段
DP。在无限四行反序族上新势精确ThetaN，旧508势至少OmegaN²。
未Lean，不作排序fiber/min-plus/DP的一般首创声明。主ALL-schedule
worst matching、次uniform ORIGINAL INPUT TOTAL NlogN仍OPEN/ACTIVE。

### 1. 完整g-pass的源模式前像：W、C与距离同时精确

令x,z为长度n普通rank permutations，g>=1，且z真正g-sorted。
对每个physical g-chain，sites i_0<i_1<...，按x的数值将这些sites
重排为a_0,a_1,...，即x_(a_0)<x_(a_1)<...。定义ordinary permutation

\[
 \mathcal L_g(x,z)_{a_j}=z_{i_j}.
 \tag{509.1}
\]

z在该chain上严格升序，所以y=L_g(x,z)的chain内relative pattern
与x完全相同。实际insertion轨道的chain inversions、prefix records
及每个success/failure比较模式因此相同，严格有

\[
 \boxed{\quad
 F_gy=z,\qquad W_g(y)=W_g(x),\qquad C_g(y)=C_g(x),\qquad
 d_K(x,y)=d_K(F_gx,z).
 \quad}
 \tag{509.2}
\]

最后一式：令pi为在每个chain内排序x的同一个site permutation，
则pi x=F_gx、pi y=z；同时重排两数组sites不改变unordered site
pairs上的relative-order分歧数。此处d_K是相邻NUMERICrank relabel
的Cayley距离，绝非ordinaryphysicalinversion差。所有chain lengths
不齐、g>=n的vacuouspass、重复gap均包含；g>=n时y=z。
该构造用真实distinct keys，不用dummy INPUT或周期近似。

### 2. 全前像的weighted min-plus transport等式

固定非空目标集合A⊆Fix(g)、任意finite实数price p(z)。令
J_g(x)=alpha W_g(x)+beta C_g(x)，alpha,beta>=0；距离价格
lambda>=alpha+beta。所有实际前像permutations均可参与，则

\[
 \boxed{\quad
 \min_{y:\,F_gy\in A}\{J_g(y)+p(F_gy)+\lambda d_K(x,y)\}
   =J_g(x)+\min_{z\in A}\{p(z)+\lambda d_K(F_gx,z)\}.
 \quad}
 \tag{509.3}
\]

lower：506.1分别给W和C的带距离收缩，按alpha/beta加总；多余的
lambda-alpha-beta用output非扩张补足。对每个y得对应z的lower。
upper：任意z使用509.1，509.2使费用和距离同时取等，最后min z。
因此不是只给两个单独可达而不相容的界。尤其W用lambda1、C用
lambda1、W+C用lambda2；deterministic scans可以两侧同加。
阈值lambda>=alpha+beta不能任意删除：n3/g1、x=(0,2,1)、z=id时，
W=1、C=3；选y=id则W=0、C=2、d=1。若lambda<alpha+beta，
左侧<=2beta+lambda<alpha+3beta=右侧。前导小键使成功交换后有
真实失败比较；两元素例子的C不变，不能证明含C的sharp阈值。

有限全chainfibers的最小化因此不需要枚举prod(chainlength!)个
permutations，也不把新增pass当免费。509.3是single完整pass的
精确原像transport，并非声称任意多pass前像可无条件逐次lift：
中间lift若不在较早prefix的真实image中，就不能继续引用。

### 3. 明确的retained-order边界

canonical lift一般不保额外已持sortedness。例如x=(2,0,3,1)、
z=(1,0,2,3)均2-sorted，z也3-sorted；但L_3(x,z)=(3,0,2,1)
不是2-sorted。因而509.3中的left domain确实是全部ordinary
preimages，不能无证改成Fix(S)内的preimages，哪怕x,z都持S。
后面的reference语法从无免费初始约束的ordinaryinputs构造，使用
真正rank-separatedpostchildren保证actual闭合，不作这个误推。

### 4. 允许任意链长的多子块参考语法

扩张508的R为R^+(n,Q)，Q=(g,Q')。terminal identity、vacuous skip、
free rank-separated split保持不变。新增root允许所有g<n：

选任意composition n=l_1+...+l_k，其中1<=l_b<=g；每个child选
z_b∈R^+(l_b,Q')，令z为它们的physical/rank同序directsum。
因为每个child长度<=g，任意g-edge跨不同children，所以z真正
g-sorted。现在允许y遍历z的**全部**chain-permutation前像，并给
它实际rootfee W_g(y)+sum_b r_Q'(z_b)。

同一个y通过root的真实output就是这个z，后面同一word在children
上按486独立运行，故referencecost是actual W_Q(y)，Q真正排序y。
所有初始rank interleavings都是wholechainpreimages产生的真实
排列，不把一个长chain当多个互相独立的匹配事件。

matchingcase508的两个children长度都<=g且mask前像包含在新fiber
中；其余规则相同，归纳给严格的库包含关系与actualclosure：

\[
 R(n,Q)\subseteq R^+(n,Q),\qquad
 F_gR^+(n,gQ')\subseteq R^+(n,Q'),\qquad
 r_{gQ'}(y)=W_g(y)+r_{Q'}(F_gy),\qquad
 F_Qy=\operatorname{id}_n\quad(y\in R^+(n,Q)).
 \tag{509.4}
\]

free split的currentpass保留在两个children，root消费该pass；
vacuous照真执行。closure证明与508同：root直接进入postchildren，
free split用486及更小n归纳。新增root后children已rankseparated，
这仍是明确结构义务，不等于任意g-sortedoutput都在库中。

### 5. ALL-input整词势、跨scale一次付款与比较转移

定义

\[
 G_Q^+(x)=\min_{y\in R^+(n,Q)}[r_Q(y)+d_K(x,y)].
 \tag{509.5}
\]

actualpushforwardclosure与506带费收缩给同一actualorbit上的

\[
 \boxed{\quad
 W_g(x)+G_{Q'}^+(F_gx)\le G_{gQ'}^+(x),\qquad
 W_Q(x)+\operatorname{Inv}(F_Qx)\le G_Q^+(x)
                  \le G_Q(x)\le\operatorname{Inv}(x).
 \quad}
 \tag{509.6}
\]

库由word预先确定，依x选择reference仅用于证明势，不改actual
gap schedule。不同time的reference重优化仍只下降，因为旧reference
的同一真实output保留于next库。所有scales共用initialdistance；
没有独立stage极值/独立输入假设，且terminal剩余Inv保留。
TOTAL_Q<=2[G_Q^+(x)-Inv(F_Qx)]+2B_Q，B_Q=sum(n-g)+；
arbitrarypaidprefixP先付其实际W/C/B，再在entry F_Px引用该界。
comparisonrecords没有误按block纯相加，由C<=W+B实际支付。

### 6. exact分段DP消去全部factorial前像

当g<n，令u=F_gx，w=W_g(x)。给每个candidatepostblock[s,t)，
定义c(s,t)=#{i<s,j∈[s,t):u_i>u_j}。它只依actualpoststateu及
两个cut，不依更早prefix怎样分段。对局部children的next-word势
已递归可得时，root最小值是以下shortest-path DP：

\[
 D[0]=0,\qquad
 D[t]=\min_{\max(0,t-g)\le s<t}
       \{D[s]+c(s,t)+G_{Q'}^+(\mathrm{std}(u[s:t]))\},
 \qquad\text{root minimum}=w+D[n].
 \tag{509.7}
\]

这是等式：给定composition，postdirectsumreference的distance
exactly是跨blockinversions加各blockdistance；suffixreferencefee
则由486是childmoves之和。509.3(W/lambda1)把整个前像fiber的
min变成actualw+该postminimum。因此root中没有省略unknown
permutationmin，也没有将n-g个matchingmask套到长chain。

G^+总体取508的identity/free-splitbranches与该rootbranch之min；
root当前g已消费，child只能用Q'。n=1或Q空返Inv/identity；g>=n
跳过actualvacuouspass。backpointers先恢复postz，再用canonical
lift返回一个完整ordinarypreimagey，值严格为actualreferenceW+d。

表c可O(n²)预处理；root有O(ng)个segmentedges，给定子问题值后
polynomial。**整体reachable子问题数未证polynomial**，不得把root
优化阶当一般求势复杂度。新exactmodule支持statebudget，超限或
recursionlimit均返回UNKNOWN,value/refNone，不拿近似当证明。
actualonepass由chaininversions与prefixrecords计算，在O(nlogn)
ordinaryarithmetic内给同样output/W/C/B；独立verifier用literal
insertion重放，不由待核算法自己断言费用。

### 7. 原始INPUT的一次前缀exact mean接口，不作图像law重置

对X~Unif(S_n)，令ell_r为实际g-chainlengths，P_g=sum_r binom(ell_r,2)。
F_gX均匀于Fix(g)，因为每个output有同样prod ell_r!个原像。509.3
取alpha1/beta0/lambda1，严格给

\[
 \begin{split}
 \mathbb E_X\min_{y:F_gy\in A}
       [W_g(y)+p(F_gy)+d_K(X,y)]
  =\frac{P_g}{2}
       +\mathbb E_{U\sim\mathrm{Unif}(\mathrm{Fix}(g))}
                  \min_{z\in A}[p(z)+d_K(U,z)].
 \end{split}
 \tag{509.8}
\]

paidfirstpass在原始INPUT上付款，然后确切pushforward到一次完整
g-sort的uniform image。这里只对该真实一次pushforward成立，
不能在一般多passprefix后假定同样uniform。actual comparisons均值
也可由chainrecords精确求为P_g/2+n-sum_r H_(ell_r)；deterministic
scans为(n-g)+，故未忽略TOTAL中的其他费用。该接口未解决其后
min距离的统一小mean预算，不宣称提高496的全排序平均复杂度阶。

### 8. 新root严格改变旧508势的无限族渐近阶

取任意g>=1，n=4g，Q=(g,1)，真实输入由四行连续rankinterval
反序排列，各行内部递增：

\[
 x_{ug+r}=(3-u)g+r\quad(0\le u<4,0\le r<g),\qquad
 \operatorname{Inv}(x)=6g^2.
 \tag{509.9}
\]

每条g-chain是长度4的reverse，第一pass真实排序整array。费用为
W_g=6g、C_g=6g、B_g=3g；随后gap1已sorted但真扫描4g-1。因此

\[
 \boxed{\quad
 G^+_{(g,1)}(x)=W_{(g,1)}(x)=6g,\qquad
 C_{(g,1)}(x)=10g-1,\quad B_{(g,1)}=7g-1,\quad
 W+C+B=23g-2.
 \quad}
 \tag{509.10}
\]

新root选4个lengthg的identitychildren，x在完整fiber内，upper6g；
509.6用actualW6g给lower，故exactsharp。若只使用508旧库：在首
gapg上每个matchingroot都被限制在length<=2g的physicalblock；
free-splits之间rankinterval有序。identity大块可继续细分而不改
reference。因此任何旧reference都可分成length<=2g的有序rank
blocks。对x，其跨这些blocks的initialinversions全是与reference
的大小关系分歧；内部最多sum binom(l_b,2)<=n(2g-1)/2。故

\[
 G_{(g,1)}(x)\ge d_K(x,R(n,(g,1)))
       \ge6g^2-\frac{4g(2g-1)}2=2g^2+2g
       =\frac{n^2}{8}+\frac n2,
 \qquad G^+_{(g,1)}(x)=\frac{3n}{2}.
 \tag{509.11}
\]

这证明对同一个固定完整word和同一输入族，扩张root后旧OmegaN²
付款势降到exactThetaN；实际W/C/scans也全部线性付过。不是仅
finiteconstant改进。n64/g16：旧势1056、新势96，实际W96/C159/
scans111。该word对任意input排序，但其全输入worst或原始INPUT
均值没有被上述sourceclass定理界成线性；不能据此声称最优已解。

### 9. 复现与全目标边界

5912个ordinarypass与独立literal一致、5571个canonical费用/距离
相容性；22284个完整fiber的weighted min值（其中16713项含C）、
14个原始uniformpushforward/paidmean恒等式、27个exact原始INPUT
comparison均值、3个实际距离价格sharp边界。70个smallgrammarwords，
4695个全部reference整词重放/closure，636项对全部compositions/
全部factorialfiber枚举的exactminimum；772个actualBellman、816项
旧库domination、180条任意实付prefix、299个正terminalrefund。
8个四行infinitefamily参数、资源UNKNOWN及retained-order边界均核过。
初版新增sharp例子误用n2检查含C的阈值，检查实际失败后已改为
n3前导小键例子，并重新完整核验；主transport及语法递推未改变。
所有最终有限计算通过；allsize结论由509.1–11的构造/带费metric/
真实stitching/DP证明承担，不由sample extrapolation承担。

仍需解决：postroot任意rankinterleaving不一定有小的rank-separated
partitionprice，g-sorted目标的retained-order相容性也不能免费取得。
新的root已经覆盖全部chainlengths，但不等于完成全部divisoratoms/
rank×residue多层拥塞。下一步应对同一actualprefix给rootsegmentation
price或更广目标库的quantitative bound，同时保input-independent
schedule选择、所有scans与arbitraryN。不得把新局部min公式当完整
matchingupper。主次目标ACTIVE，496平均TOTAL Nlog^(3/2)N保持。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_chain_fiber_grammar_envelope.py | f91750c34ec1fa9c03af3827c37471bf7a675d23410870c38cd8b99ebd365dd9 |
| verify_root_chain_fiber_grammar_envelope.py | 47e4a00202841436a586ae99a87d1b113411cb29b55662a9d6e077a9b25c6003 |
| scratch-root-chain-fiber-grammar-envelope-audit.json | f34966d08472fa6249ce00657a71bbc22400da679b5d57b0f962c63b0126650e |
