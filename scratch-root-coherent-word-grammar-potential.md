# §508 整词一致的逆匹配语法势：跨尺度只买一次距离，贪心根消除方向枚举

2026-10-16。Root独立续507，直接处理跨尺度入场预算。新增的参考
语法对任意固定完整gap word定义，参考始终是同一原始ordinary输入
沿同一word的真实轨道。证明自由rank-separated分裂、逆匹配根与
后续actual pushforward闭合；其最优匹配方向可贪心确定。得到逐趟
Bellman付款的整词势，不在不同band重新买距离。一个专门化的完整
全N word还给出O(NlogN)可算势及指数规模相容reference family。
未Lean，不作metric envelope/排序网络/语法DP的一般首创声明。
最终ALL-schedule worst matching与原始uniform INPUT TOTAL目标未解。

### 1. 按同一word递归的参考库，不独立挑选各层输入

令Q=(g,Q')为任意有限正gap word，允许任意顺序、重复、对局部块
vacuous的gaps。R(n,Q)为下面有限生成规则得到的ordinary rank
permutations，并给每个reference其真实whole-word成功移动费r_Q。

* terminal：Q空或n=1时只含identity，费用0。
* vacuous：g>=n时R(n,Q)=R(n,Q')，费用不变。
* free split：任意1<=h<n，若a∈R(h,Q)、b∈R(n-h,Q)，则
  a⊕b∈R(n,Q)，费用r_Q(a)+r_Q(b)。两块physical与rank intervals
  同序分离，所以整个word真正逐块作用，复用486的actual stitching。
* matching root：n/2<=g<n，取n-g<=h<=g。令a∈R(h,Q')、
  b∈R(n-h,Q')，z=a⊕b。当前g的全部n-g个gates均跨两rank blocks。
  任意mask S选择部分gates，把z这些端点反向交换成y。实际g-pass
  恰好交换这些gates，输出z；于是y费用|S|+r_Q'(a)+r_Q'(b)。

每次free split缩n、每次root/vacuous缩word，故生成有限。identity
始终可用；不同生成树若给同一个y，其费用都等于同一actual W_Q(y)，
没有表示相关的虚构费用。所有reference经Q真正排序，proof由同样
的递归归纳。特别一个长chain pass不能冒充matching root：若2g<n，
只能通过真正的free split进入较小块。

关键的同词pushforward闭合是

\[
 F_gR(n,gQ')\subseteq R(n,Q'),\qquad
 r_{gQ'}(y)=W_g(y)+r_{Q'}(F_gy),\qquad
 F_Qy=\operatorname{id}_n\quad(y\in R(n,Q)).
 \tag{508.1}
\]

对root/vacuous规则直接成立；free split用486逐块恒等式和对子块
的归纳。此处完成的是参考轨道跨scale的真实闭合，不是把不同层
分别最优reference重新拼接成一个没有运行过的输入。

### 2. 根方向可贪心：所有mask的exact minimum

用506的numeric-rank Cayley距离d。当前matching root的postreference
z=a⊕b使每个gate(i,i+g)上z_i<z_(i+g)，与a/b内部顺序无关。给
当前actual x，令S_x={i:x_i>x_(i+g)}，x'=F_gx，w=|S_x|。
对任意这种z，严格有

\[
 \boxed{\qquad
 \min_{S\subseteq[0,n-g)}\{|S|+d(x,Sz)\}
       =w+d(x',z).
 \qquad}
 \tag{508.2}
\]

证明：d(x,Sz)=d(Sx,z)，因为同时置换两数组的physical sites不改变
pair关系分歧数。按z的numeric rank顺序读Sx，距离就是该序列Inv。
gate endpoints在z中升序；其他disjointgates的mask不改变这两个
site上的x值。若x_i<x_(i+g)，对它们作swap使Inv增1+2k，且mask
费增1，故不选优。若x_i>x_(i+g)，作swap使Inv降1+2k，同时mask
费仅增1，故选择不会更坏。k是z-rank顺序两端之间、x值也在两端
之间的site数，非负。逐个gate把任意mask变成S_x，费用不增。
因此贪心虽可能与别的mask打平，却必给global exact minimum。
方向选择无需枚举2^(n-g)；第三rank影响被1+2k精确保留。

### 3. arbitrary-word整词势与实际逐趟付款

定义一个共同库上的envelope

\[
 G_Q(x)=\min_{y\in R(n,Q)}\{r_Q(y)+d(x,y)\},\qquad
 G_{\varnothing}(x)=\operatorname{Inv}(x).
 \tag{508.3}
\]

这不是用W_Q(x)本身定义的未知势。库由有限语法结构生成，reference
费用由matching roots显式付款；下面DP独立计算该minimum并返回
一个普通输入witness。对current minimizer y，用506.1的带费收缩
W_g(x)+d(F_gx,F_gy)<=W_g(y)+d(x,y)，再用508.1，得

\[
 \boxed{\quad
 W_g(x)+G_{Q'}(F_gx)\le G_{gQ'}(x),\qquad
 W_Q(x)+\operatorname{Inv}(F_Qx)\le G_Q(x)
                                  \le\operatorname{Inv}(x).
 \quad}
 \tag{508.4}
\]

最后upper用identity reference。minimum可以沿actual checkpoints
重新选reference：508.1保证原reference的真实poststate仍可用，
所以reoptimization只会省钱。跨全部scales只买一次共同rank距离，
terminal还有Inv(F_Qx)未用预算，不能把它也当实际moves领走。

对任意actualprefixP、entryu=F_Px，要先付W_P/C_P/B_P，接着引用
G_Q(u)；没有按新图像重置uniform law。令B_Q=sum_g(n-g)_+，30的
actual comparisontransfer给整条word的同源TOTAL预算

\[
 W_Q+C_Q+B_Q\le2[G_Q(x)-\operatorname{Inv}(F_Qx)]+2B_Q,
 \qquad
 W_{PQ}(x)\le W_P(x)+G_Q(F_Px)-\operatorname{Inv}(F_{PQ}x).
 \tag{508.5}
\]

比较/scan付款保留；不声称reference comparison费用和moves简单
可加，486的跨blockrecords仍由C<=W+B覆盖。对于完整sorting Q，
terminalInv=0；对于不完整prefix它可正且必须保留。

### 4. 一般语法势的exact递归与明确资源边界

对当前permutation x和cut h，令std为relative rank compression，
Cross_h(x)=#{i<h<=j:x_i>x_j}=sum_(i<h)x_i-h(h-1)/2。任意directsum
reference的距离精确等于Cross_h加左右各自距离。当前g<n时：

\[
 \begin{split}
 G_{gQ'}(x)=\min\bigg\{&\operatorname{Inv}(x),\\
 &\min_{1\le h<n}\big[
    \mathrm{Cross}_h(x)+G_{gQ'}(\mathrm{std}(x[:h]))
                          +G_{gQ'}(\mathrm{std}(x[h:]))\big],\\
 &\min_{n-g\le h\le g}\big[
    W_g(x)+\mathrm{Cross}_h(F_gx)
       +G_{Q'}(\mathrm{std}((F_gx)[:h]))
       +G_{Q'}(\mathrm{std}((F_gx)[h:]))\big]\bigg\}.
 \end{split}
 \tag{508.6}
\]

第三行只在2g>=n时存在。terminal/vacuous按第1节。free split分支
保留当前pass，root分支消费当前pass，不能误用同一time index。
508.2使root中W_g(x)只通过最多n-g个disjoint comparisons求得，
不运行x的整个word，也不将fullword未知费用放入DP。所有states
按(n,remaining time)下降，所以递归精确终止；还可返回完整reference。

一般word的reachable normalized states可能极多，本节**没有**一般
多项式求值定理。module有state budget，超限或Python recursion
超限返回UNKNOWN、value/reference均None，不拿heuristic作certificate。
它也不把语法库等同全部permutations；完整主目标仍需证明某族Q
对ALL actualx的G_Q有足够小的上界，或扩充结构保持可付款。

### 5. 跨所有尺度的一族完整reference words，可快速精确求势

给一个非emptydyadic block n=2^r：n1无操作；n2 rootgap1；n>=4
rootgap3n/4，然后分成两physical半块各递归。参考是从任意两个
childreferences的rank-separateddirectsum出发，在root的n/4个
disjoint gates上任意反向swap。所有mask与所有children共同自由选择。
执行完整ordinaryrootpass恰好消掉mask，得到两个rank-separated
children。后面较小gaps的completepasses按486同时在它们运行。

全部root/children在同一globalword

\[
 Q_n=(3\cdot2^{r-2},3\cdot2^{r-3},\ldots,3,1)
       \quad(n=2^r,r\ge2),\qquad Q_2=(1),\quad Q_1=\varnothing.
 \tag{508.7}
\]

referenceclass记C_n；每个y∈C_n由一组独立node-mask bits唯一编码。
第一趟输出恢复两children，成功gates恢复rootmask，递归恢复全部
bits，故编码injective。每bit只付一次actualmove，精确有

\[
 b_1=0,\quad b_2=1,\quad b_n=2b_{n/2}+n/4\ (n\ge4),\qquad
 b_n=\frac{n(r+1)}4\ (n\ge2),\qquad
 |C_n|=2^{b_n},\quad \max_{y\in C_n}W_{Q_n}(y)=b_n.
 \tag{508.8}
\]

每个code真对应ONEoriginalinput，所有levels共同实现；不是把各
node独立最大费假设成compatible。全部bits1同时达到max。均匀
code测度下W的精确分布是Binom(b_n,1/2)，这是reference measure，
**不是**原始S_n均匀INPUT，也不是随机word平均，不能替代次目标。

对任意actualx，定义分析network：root只执行上述matching，然后
分别递归处理两个physical halves；令c(x)为其swap数、A(x)为其
output。该network一般不排序x；它只用于求值reference envelope。
每个node用508.2，terminal用identity距离，逐层消去min得到

\[
 \boxed{\quad
 \Gamma_n(x):=\min_{y\in C_n}\{W_{Q_n}(y)+d(x,y)\}
       =c(x)+\operatorname{Inv}(A(x)).
 \quad}
 \tag{508.9}
\]

跨childdistance就是Cross_h，不因为children的reference排序而
丢失；A的inversion精确包含所有残留cross项。greedyroot方向按
actual x选择，children输入必须保留root后的同一actualvalues。
同时构造referencewitness：递归返回两child参考，恢复各自连续
rankinterval，再逆向施加actualrootmask。于是
d(x,witness)=Inv(A(x))，reference实际W=c(x)，可由完整Shellsort
独立重放验证。network有O(nlogn)个gate/entry工作，最终mergeInv
O(nlogn)，所以Gamma可在O(nlog(n+1))普通算术求值，空间O(n)加
递归存储；不需要枚举2^(Theta(nlogn))个参考。

该analysisnetwork与completeShellsort不同：后者的小gap会比较
不同physicalchildren之间的keys，可能改变x的更多位置。因此不能
把c(x)当actualShellsortmoves。正确upper始终是508.9的两项总和，
并由同一reference的actualwholeword推得；不是给network假排序性质。

### 6. 全N、所有checkpoints与全部comparison scans付款

对任意N，用其binary expansion将physicalarray分成降序dyadic
block sizes，rankinterval同序。参考forest是各C_m的directsum。
记L=floorlog2N。对N>=2统一全word取
Q_N=(3*2^(L-2),...,3,1)；更小forestblock先遇到的较大gaps都
vacuous，然后恰好遇到自己的root和children。全部gaps合法，末1
保证Q_N对任意ordinaryinput排序。referencefamily在每个checkpoint
按真实已完成root分成更小components，rankseparation持续存在。

在stagej，将其剩余components分别跑上述分析network，再拼接，
让c_j为分析swaps总数、A_j为保留实际values的拼接output。则同样
的exactenvelope为Gamma_j(x)=c_j+Inv(A_j)。所有当前root输出
仍在下一referenceforest，因而逐actualcompletepass满足

\[
 W_g(x)+\Gamma_{j+1}(F_gx)\le\Gamma_j(x),\qquad
 \Gamma_{\rm final}(x)=\operatorname{Inv}(x),\qquad
 W_{Q_N}(x)\le\Gamma_0(x),\qquad
 W_{Q_N}+C_{Q_N}+B_{Q_N}\le2\Gamma_0(x)+2B_{Q_N}.
 \tag{508.10}
\]

这里跨scale的参考库是最初ONEforest的实际pushforward，原始
rank-distance没有因新的尺度重新购买。Gamma_j可以O(NlogN)精确
计算且返回当前完整reference。这是全wordsameinput付款，不只对
topmacro作结论。

referenceforest本身的bit总数b_F=sum_blocks b_m<=N(L+1)/4，
word有L趟且实际scans精确为（N1单独B0）

\[
 B_{Q_N}=LN-3\cdot2^{L-1}+2,
 \qquad
 W_{Q_N}(y)\le b_F,\quad
 W_{Q_N}(y)+C_{Q_N}(y)+B_{Q_N}\le2b_F+2B_{Q_N}=O(N\log(N+1))
       \quad(y\text{为该同一forest参考输入}).
 \tag{508.11}
\]

这证明一族完整全N word在一个跨scale相容的指数referenceclass上
有实付TOTAL O(NlogN)，并给ALLx可计算的Gamma upper。未证明
Gamma对ALLx或原始uniformINPUT的平均也为O(NlogN)，所以不是
unrestrictedShellsort O(NlogN)定理。

### 7. 全排序无限族上的非空正向改善与剩余目标

令N=2^r,r>=2，从identity只反向交换第一层全部N/4个rootgates，
children的所有bits0。输入是三个连续physical段：高N/4段、中间
N/2段、低N/4段，各段内部升序。它属于同一个C_N；完整Q_N第一
趟就排序，后续passes真实扫描但0-move。因此

\[
 \operatorname{Inv}(y)=5N^2/16,\qquad
 \Gamma_0(y)=W_{Q_N}(y)=N/4,
 \qquad W+C+B=N/4+2B_{Q_N}.
 \tag{508.12}
\]

所有referencey都有Gamma0(y)=actualW，证明同506/507用自身upper
与508.10夹逼。故新势既处理完整跨scaleclass，也在无限族上把
quadraticInv压到精确linear费用；不是只声明恒等式或有限常数改善。

主缺口：本语法仍以真正rank-separatedchildren为输出条件，任意
rankinterleaving的跨层拥塞可能保留在Inv(A(x))或一般G_Q中。
必须用已付prefix、503–505共享clock/atomoccupation或更广可付款
语法，证明这些remainingterms的matching阶。不能把Gamma的
O(NlogN)求值复杂度当成其数值上界，也不能把referencecode平均
变成原始INPUT平均。原ALL-schedule目标、全部divisor/rank×residue
义务保留，496平均TOTAL Nlog^(3/2)N保持，goalACTIVE。

### 8. 可复现核验

119条完整smallgrammarwords，1560个全部reference的ordinarywholeword
重放及postpassclosure；1330项对全部mask/全部split枚举的exact
minimum、1255项actualBellman、576个独立全mask贪心最优核。
267个templatecodes的injectivity/真实费/精确binomial分布，348项
所有forestcheckpointminima与全库穷举一致。129个任意Nforests，
516条完整refund账和reference重放，2624个actualstageBellman、
128条任意已付prefix、672个正terminalrefund。11个infinitefamily
参数N4..4096，全词费用/Inv/实际比较scans均exact核；资源超限
返回UNKNOWN被实际触发。一般statebudget不是渐近复杂度证书。

有一次新脚本误用bashheredoc导致PowerShell语法失败，随后以原生
here-string修正；新networkleaf初版返回实际label导致reference越界，
已改为normalizedrank0并独立重放。未修改已冻结旧源，最终核验通过。
无限量词由508.1–12的语法、贪心mask、metric及同词stitching证明，
不由这些finitechecks外推。新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_coherent_word_grammar_potential.py | 55093ec80b8709f4ef70a3896b6eacbfdccd4f352972c4e58351773f833b4d39 |
| verify_root_coherent_word_grammar_potential.py | f1313c6edf561c434f8d43f7369eae82b1ed521fe1200627bf1af0e729082558 |
| scratch-root-coherent-word-grammar-potential-audit.json | 8d2f9f7b72aaa7923a5a7849776d749f524b50875094da32d53ef806de52e736 |
