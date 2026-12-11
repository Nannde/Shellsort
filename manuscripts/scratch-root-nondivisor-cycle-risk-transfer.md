# 非整除风险转移的环形矩阵：短新链的精确fiber压缩及其扩展边界

2026-10-11。Root 独立接 §§270、271、306–309。Report29已经定义非整除第二趟
weighted fiber G_(h,q,y)，并在其末尾提出transfer matrix方向；§271精确完成divisor
scalar risk closure并给nondivisor失败例。本文实现一个具体的positive转移：任何
scalar Fix(h)风险入口，经任意q-pass后的固定输出风险，可以由gcd分块的环形矩阵计算。
短q-chain时局部维数固定，初始h可以随N很大；不再要求h条已知链的数量固定。

新增未Lean验证，无首创声明。没有证明候选长word的small risk预算；cycle结构只
对应一个old gap的约束，额外old gaps可形成大treewidth图。本文给出具体exp-density
族与grid图边界，避免把局部压缩直接推广成最终算法。

## 1. 精确入口与固定输出

设前缀word P在每个h-sorted普通排列z上的累计费用多项式恒为A(X,Y)，其它输出为0。
X计moves，Y计actual key comparisons；也可用per-pass独立变量。
首趟P=(h)满足此条件，divisor/gcd-barrier的§271入口也满足，A具体取其既有polynomial。
不要求P只有一趟，但必须真有这个scalar density条件；一般多gap common-fixed入口
不自动满足。

下一gap为q。对一个固定q-sorted排列y，定义

    G_(h,q,y)(X,Y)=sum_(z h-sorted,F_q z=y) X^Wq(z) Y^Cq(z).

其实际累计risk为

    R_(P,q)(y;X,Y)=A(X,Y) G_(h,q,y)(X,Y).               (CT1)

y不同时h/q-sorted时没有前像；反之y本身就是前像。因此该转移的输出集合恰为
Fix(h) intersect Fix(q)，所有本节的非零fiber都是真实输出。
q>=N时pass是identity，G为1或0，无需构造N以上的空residues。
以下设1<=q<N，q-chain最长L=ceil(N/q)。

## 2. q-chain内部permutations是局部状态

输出y在q-chain r上的递增rank列表记Y_r，长度l_r<=L。
一个前像z恰由每个r选一个permutation sigma_r of Y_r决定，状态集大小D_r=l_r!。
其q-pass moves/comparisons是各chain的标准gap1 insertion费用，分别w_r(s)、c_r(s)，
只依赖局部相对permutation。令local weight

    a_r(s)=X^w_r(s) Y^c_r(s).

没有把C=W+(l_r-1)当恒等式；代码实际执行互异rank insertion，包含record correction。

旧h-sorted约束i->i+h连接的q-residues只有

    r=i mod q, r'=(r+h) mod q.                          (CT2)

令B_r(s,t)为所有starting residue为r的旧h-arcs在局部assignments s,t下均成立的
0/1 indicator。它使用所有有限物理arcs i+h<N，包括可能跨多个q-chain层的arcs。
所有old constraints因此构成平移r->r+h modq的cyclic因子图，分成d=gcd(h,q)个循环，
各循环长度q/d。不是只检查某一层或保护interior。

令D_r by D_r'矩阵

    K_r(s,t)=a_r(s) B_r(s,t).                           (CT3)

对每个有向residue cycle C=(r0,...,r_(ell-1))，有

    G_(h,q,y)=prod_(cycles C) tr(K_r0 K_r1 ... K_r_(ell-1)). (CT4)

这是ordinary sum-product semiring上的系数级等式。矩阵product中间维数可以不同，
沿cycle一圈后是方阵。trace确保最后回到同一个起始局部state；不能用所有entries之和。

cycle长1时，必须sum_s a_r(s)B_r(s,s)，只用同一个chain state，不混两个不一致assignments。
cycle长2时两个方向的B都必须保留，因为它们对应不同starting residue的真实old arcs；
无向化后只留一条factor会丢约束。所有这些边界均被独立核查。

CT4证明直接：将每个trace展开，得到该cycle上每个局部state选择恰一次，
乘所有local weights与全部相容indicators；所有cycle独立，对其乘积即全部真实前像。

当q|h时每个cycle长1，oldh约束成为单个q-chain内stride h/q的sortedness，
CT4精确退化为§271 interleaved E-polynomial乘积。该E不是Gaussian multinomial，
本节没有错误替代。真正新增的是任意非整除r->r+h循环的joint fiber coupling。

## 3. 复杂度、max-plus版本与小型可核dual

设D=L!。列出全部local states和其费用后，compatibility构造可在O(N D^2)
比较操作内完成（每条old arc在相应statepair上测试）；矩阵乘积需O(q D^3)
次semiring算术。固定L时，输入N,h,q,y规模上为多项式，h无需固定。
取coefficient polynomials时每次算术还需按实际degree/系数bit长度计费；不能将
polynomial乘法看成固定bit成本。固定两个cost变量，degree=O(N^2)、系数<=N!，
所以固定L仍poly。数值正X,Y时直接scalar矩阵；max-plus时不需polynomial系数。

将local weight替换为alpha*w+beta*c（nonnegative weights），allowed compatibility取0，
forbidden取minus infinity，trace替换为max对角，cycles之间求和，即得到该固定y的
真实max q-pass费用，并与scalar A的同一加权degree相加给完整前缀cost conditional max。
这是固定输出上的exact值，不默认能与任意suffix的另一个最坏y相加。

为每个residue选正向量u_r，每条cycle上的矩阵若满足componentwise

    K_r u_r' <= b_r u_r, b_r>=0,                      (CT5)

其中K取正X,Y数值，则对cycle相乘得M_C u_r0 <= (prod_C b_r)u_r0。
M_C非负，因而每个diagonal entry<=prod_C b_r（用对应分量及u>0），所以

    G_(h,q,y)(X,Y) <= prod_C [D_r0 prod_(r in C)b_r].   (CT6)

可选每cycle最小D的起点收紧前因子。CT5是局部state-size的显式证书；取任意正u并
令b为最大row-ratio即可合法，但未证明此粗选择给足够小的全word预算。
在max-plus版本也可用additive messages：
cost_r(s)+p_r'(t)-p_r(s)<=b_r对每个allowed pair成立，则每cycle最大cost<=sum_C b_r。
这就是cycle上的telescoping，全部旧物理arc兼容条件仍在allowed pairs中。

## 4. 每条新链只有两个元素，输出density也可相差指数因子

§271的N4非均匀例可明确放大。先取N4、h3、q2。
令y_high=(0,2,1,3)，y_low=(1,0,3,2)。二者均h/q-sorted。
high允许两条q-chain的全部四种inverse swap choices，low只允许identity。
每条q-chain长度2，swap或不swap都作一次key comparison，所以

    G_high(X,Y)=Y^2(1+X)^2, G_low(X,Y)=Y^2.

首趟只有一条长度2的h-chain，A=Y(1+X)。因此完整累计risk为

    R_high=Y^3(1+X)^3, R_low=Y^3(1+X).                 (CT7)

现在任取d>=1，N=4d、h=3d、q=2d，在各physical residue mod d里放一个独立
N4副本，rank intervals在不同classes间不交；用

    y_(r+kd)=4r+y_local(k), 0<=r<d,0<=k<4.

两passes不混physical dclasses，每个class的条件preimages也独立，所以

    R_high,d=Y^(3d)(1+X)^(3d),
    R_low,d=Y^(3d)(1+X)^d,
    R_high,d/R_low,d=(1+X)^(2d).                       (CT8)

raw fibers相差4^d；moves tilt X=e^theta>1相对raw的density比额外放大
[((1+e^theta)/2)^2]^d。对固定theta>0是exp(Theta(N))，尽管新链L=2。
两固定outputs的真实prefix最大moves也分别3d与d。

此例comparisons恒为3d，Y因子完全相同。因此它不是actual comparison tilt另外
产生exp差的例子；comparisons风险density的差在此仅来自raw fiber不同。
proxy W+B若作为§270成本，则move tilt同样适用。避免将这三种费用混为一谈。

CT8排除“short chains因此输出risk近似均匀”的一般假设，也排除任意subexponential
uniform outputdensity ratio保证。它不排small totalrisk budget，log ratio只有Theta(N)，
可能被有用的整体预算支付；更不排后续pass重新恢复closure。

## 5. 多一个独立old gap后，cycle结构不再保留

若已知输入同时h1/h2-sorted，固定q输出的同样local variables被两个translations
r->r+h1、r->r+h2耦合，不能默认仍是独立cycles。具体取s>=2，

    q=s^2, N=3q, h1=q+1, h2=q+s.

旧anchors可按h2,h1先合法执行，目标q更小；新q-chain长度固定3。
所有r<q的旧forward arcs r->r+h_j都在数组内，因此natural interaction graph
含全部mod-q translation1和s。以r=a+bs编号，0<=a,b<s，它包含s by s普通方格：
行内a->a+1、列内b->b+1，忽略wrap edges即可。

故natural interaction graph的treewidth至少s-1。一个直接证法是row/column crosses
bramble：每个row∪column连通，任意两cross相交，击中全部cross须至少s个vertices，
因为若有一整row与一整column未击中，其cross就未击中。任一tree decomposition
中connected crosses对应pairwise-intersecting子树，tree Helly迫使一个bag击中
全部cross，所以bag大小至少s。

这些grid factors在identity q-sorted输出上也非自动恒1：source chain把level2的
rank放在level0，target保持level1，旧h arc可被违反；两者identity state又满足。
因此不是仅因写入无约束placeholder edges形成的假图。

这个边界只针对直接local permutation因子图的bounded-width扩展策略。
大syntactic treewidth不证明所有其他symbolic压缩或专门不等式都难，也不证明
具体risk值需要指数计算。额外old sortedness仍可能使allowed states强烈简化，
只是不能不加证明地维持CT4一维循环。

## 6. 独立verification与下一步

`verify_root_nondivisor_cycle_risk_transfer.py` 不导入任何旧verifier。
N2至7的199组任意正h/q（含q>=N）、362874个原始普通输入，实际执行两趟并
按output收集joint W/C多项式。56892个output risks与CT1–4逐系数一致。
其中52482个residue cycles包括31765个self cycles、3068个two cycles。
24个scaled CT8族逐系数核；200组正rational-vector message certificates核CT5–6，
29个growing grid实例核所有物理arcs和非trivial compatibility。全部通过。

下一步有一个具体可检查的positive目标：在实际候选word的nondivisor步骤上找到
CT5一类可压缩message价格，并结合后续rank/threshold耦合给§270整体风险界。
不能只用CT4固定output精确计算代替uniform控制，也不能把不同y的好messages或
不同候选gap的好sources分别拼成一个共同word。最终Poonen–Pratt匹配仍未解决。
