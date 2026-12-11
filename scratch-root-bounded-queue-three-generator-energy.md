# §527 增长三生成元的能量leading匹配：真实容量秩周期、O(q²)桥接与全N普通来源

2026-10-16。Root独立续526。本节为上一节只有upper的增长入口
补上同首项的真实来源，并扩展到<q,aq-1,bq+1>全部固定a/b族。
得到精确有限scalar上下夹界、真实合法rankcycle，以及任意N的
ordinary rank permutation和显式桥接损失。没有以无限cycle
代替有限N输入，也没有将能量matching改称完整Shellsort运行
matching。主goal ACTIVE；新增未Lean/未外部审阅/无priority声明。

### 1. 主结论和参数范围

q>=2、整数a>=2、b>=1，设C=a+b、r=aq-1、g=bq+1，
S_(q;a,b)=<q,r,g>。K为524定义的真实单位能量sup，Q=sum(i-x_i)²。
有全部参数有效的显式有限夹界L(q,a,b)<=K<=U(q,a,b)，
其scalar求值只用O(1)整数/有理数运算，不枚举rank graph。
当a,b固定且q→infinity，严格有

\[
 \boxed{K(S_{q;a,b})=
       \frac{a^2b^2}{12(a+b)^2}\,q^4+O_{a,b}(q^3).}
 \tag{527.1}
\]

这是整个真实入口类的leading matching，不要求q固定。若a或b
也变化，下面finite formulas仍逐参数成立，但不能将O_(a,b)
常数免费当统一常数。取得入口的真实prefix和比较/scans仍须付。

### 2. 此处全部joint约束恰等于容量约束

525 queue按r-step排列physical residues。因为r≡-1 modq、
g≡1 modq，一个incoming queue对就是反向physical邻居。
因此q/r/g-held类的完整normalized states精确对应

\[
 z\in\{0,\ldots,C\}^q,\qquad \sum_jz_j=r,
 \qquad z\mapsto z-e_j+e_{j+1}\text{合法}
          \Longleftrightarrow z_j\ge1,\ z_{j+1}<C.
 \tag{527.2}
\]

具体由r-order得z>=0，由g-order的反向前沿差上界得
z_j<=(r+g)/q=C；反之这两个界恢复全部r/g inequalities，
q-prefix本就q-sorted。没有其它未保留的window义务被删除。
semigroup闭包由真实orders的加法传递获得，不额外免费取得。

### 3. 任意参数的O(1)上界，来自526完整容量松弛

记R=r-1、A=qR，R=mC+d，0<=d<C，p=m+1_(d>0)<=q。
取pair价格P=(q²-1)(r-1)²/12，并定义

\[
 T_0=\frac{p(p^2-1)(2A-rp)}{12},\quad
 T_{\min}=T_0-q(q-p)\lfloor p^2/4\rfloor,\quad
 E_{\rm part}=1_{d>0}\frac{C(C-d)(p-1)A^2}{4r},\qquad
 U:=\min\left\{P,\ P-
             \frac{C^2T_{\min}-E_{\rm part}}{r-2}\right\}.
 \tag{527.3}
\]

526的两端support公式给T_k=T0-q(q-p)k(p-k)，故全部k的
最小值恰Tmin；partial row上界为(p-1)A²/(4r)。这给共同
defect下界，再由525三次dual和524闭合副本得K<=U。粗defect
可能为负，此时取旧pair upper P。p1时公式自动返回P。
这个upper对所有有限N仍有Q(x)<=NU，未忽略endpoint常数。

### 4. 填充容量的实际q步周期

将r=fC+t，0<=t<C，0<=f<q。初始z按physical queue顺序为
f个C、若t>0再一个t、其余0。初始normalized counts由525的
精确queue逆变换恢复，记为a0。选择queue次序

\[
 \pi=(f-1,f-2,\ldots,0,\ f,f+1,\ldots,q-1),\qquad
 L:=\frac2q\sum_{k=1}^q M(a_k),\quad a_q=a_0,
 \qquad L\le K(S_{q;a,b})\le U.
 \tag{527.4}
\]

合法性直接检查：满queue必须先outgoing再incoming，零queue
必须先incoming再outgoing；该顺序让满块反向清出一个位置，
再让unit沿剩余queues正向通过，最后回到已释放的queue0。
partial queue可先收后发或先发后收。t0时同一顺序仍合法。
每个queue恰执行一次，故每个physical residue也恰加入一次
新rank，q步回同一normalized state。每条edge都真持全部旧序。

这是一个实际周期lower证书，**不声称它对每个有限q最优**。
例如S=<4,7,13>本周期L21，完整图的K166/7由28步cycle给出；
本节没有恢复“只查q步cycle即可”的已失效假设。

### 5. 周期费用也有精确有限scalar公式

令G=(q²-1)(r²-1)/24。初始packed queue的moment由525
circular Green二次式直接展开得

\[
 M_0=G-\frac12\left[
      \frac{C^2f(f^2-1)(2q-f)}{12}
       +\frac{Ct\,f(f+1)(3q-2f-1)}6\right].
 \tag{527.5}
\]

令P1(n)=n(n-1)/2、P2(n)=n(n-1)(2n-1)/6。f>=1时取
Bsum=(r-qC)P1(f)+r[P1(q)-P1(f)]-q(r-C)(q-f)，以及
Wsum=(r-qC)[(q-f+1)P1(f)+P2(f)]
+r{q[P1(q)-P1(f)]-[P2(q)-P2(f)]}
-q(r-C){q(q-f)-[P1(q)-P1(f)]}。则
L=2M0+[2Wsum-(q+1)Bsum]/q+(q²-1)/6。
f0时只有一个非空queue，得到525的pair周期，L=P。

推导只需给初始r-step边界取b0=0：j<f时b_j=(r-qC)j，
j>=f时b_j=rj-q(r-C)。周期中每个坐标仅加一次，若前k个
physical residues为I_k、tau0=sum a0，则
M_k=M0+sum_(s in I_k)(b_s-tau0)-k(k-1)/2。
将其按上述pi逐步求和，边界b_j的权重分别q-f+j+1（j<f）
和q-j（j>=f），恰得Bsum/Wsum。共同LOW行平移在该式抵消。

### 6. 全参数首项从scalar夹界中解析推出

对固定a,b，设alpha=a/C。r=aq+O(1)，f=alpha q+O(1)，
p=alpha q+O(1)。527.5的partial项为O_(a,b)(q³)，主二次项
给M0=[a²-C²alpha³(2-alpha)]q⁴/24+O_(a,b)(q³)。
周期内每个前沿仅增加0或q、center改变至多q，初始边界振幅
至多Cq²，所以整个周期的M与M0相差O_(a,b)(q³)。于是L的
主项同样是2M0。527.3的Tmin修正和partial修正也只影响O(q³)
的最终energy upper；其主要T0项给相同消去式：

\[
 L=\frac{a^2-C^2\alpha^3(2-\alpha)}{12}q^4+O_{a,b}(q^3),\qquad
 U=\frac{a^2-C^2\alpha^3(2-\alpha)}{12}q^4+O_{a,b}(q^3),\qquad
 a^2-C^2\alpha^3(2-\alpha)=\frac{a^2b^2}{C^2}.
 \tag{527.6}
\]

这证明527.1，不是用scalar数值做拟合。精确finite L/U仍是
527.3–5，允许任意参数逐点验证，不靠O常数代替实际界。

### 7. 任意N的ordinary来源与实际桥接损失

初始normalized state a0的height T=max a0<=Cq：相邻r-step
边界差r-qz介于-Cq与Cq之间，遍历q个residues后其counts
范围至多Cq。对长度N，令ell=(floor(N/q)-T)_+。
若N<qT取ascending来源即可；否则先按physical递增揭示B(a0)，
然后沿上述q步cycle真实重复ell次，最后按physical递增填剩余
sites到目标N。cycles结束后的counts是a0+ell<=T+ell<=floorN/q，
故所有positions都在原N内，任意N modq的tail也合法。

每个揭秩prefix都是真S-ideal，得到一个普通互异rank输入X_N。
能量由同一rankpath累积，prefix/tail moments非负，所以

\[
 \boxed{(N-q(T+1))_+L\le Q(X_N)\le
       \max_{x\in\operatorname{Fix}(S_{q;a,b})\cap S_N}Q(x)\le NU,}
 \qquad
 \max_xQ(x)=\frac{a^2b^2}{12C^2}Nq^4
                    +O_{a,b}(Nq^3+q^6).
 \tag{527.7}
\]

bridge长qT=O_(a,b)(q²)，不是免费fixed-q常数。q→infinity且
q²=o(N)时，相对误差趋0。短N的lower可能0，必须照实保留；
不得用另一个长数组的cycle价直接声称目标N达到相同密度。
构造直接赋numeric ranks，无需用排序子程序产生主排序输出。

### 8. 对称族的明确式与实际校准

a=b2、q偶且q>=4时，本周期的exact lower化为

\[
 L(q,2,2)=\frac{2q^4-2q^3+5q^2-10q+8}{24},\qquad
 K(\langle q,2q-1,2q+1\rangle)=\frac1{12}q^4+O(q^3).
 \tag{527.8}
\]

上一节upper的首项现在有同一真实入口中的matching来源。
一般a,b也同样匹配，不局限q为4倍数；q奇时用527.3–5即可。
例如q8、N203，T8、17个真实cycles，ordinary来源Q46648，
其中cycle贡献lower42024，bridge64sites全部明确保留。
q6对称族本周期L286/3，恰与该有限入口的完整cycle oracle
一致；这只是核验点，不作为任意q有限精确最优的依据。

### 9. 接回主问题与比较付款

任意预先固定actual prefix P若取得这些三个orders，全部原始
inputs的y=F_Px有Q(y)<=NU，后续actual g-pass可按既有
endpoint/footrule界支付，且所有比较/scans继续实付：

\[
 W_g(y)\le\frac{2N\sqrt U}{g},\qquad
 T_{P(g)}(x)\le T_P(x)+\frac{4N\sqrt U}{g}+2(N-g)_+.
 \tag{527.9}
\]

式子对合法实际g使用，vacuous pass直接0。跨多stage应用仍
必须沿同一个预定word的actual history保留524/525的Abel
slack/excess/reorder/terminal账，不能把本节各入口的不同worst
当共同可达。获取入口的prefix不能免费，cycle lower也不是
所有合法完整schedules的moves/comparisons lower。

本节是“真实多生成元入口的联合能量及有限拼接”正向matching，
完整Shellsort最优渐近仍未解决。它给出可解析、可构造的联合
尺度，下一步应将其接入真正的paid-prefix层级或继续利用更强
retained约束减小whole-word预算，不能停在独立局部能量定理。

### 10. 独立验证与资源边界

新pure模块scalar L/U为O(1)大整数/有理数算术，无state graph。
compact q步cycle可O(q²)构造，任意N的rank赋值来源O(N+q²)，
均不展开巨大counts高度；bit费用另计。资源不足UNKNOWN，无
partial输入或price。只有验证器额外使用独立排序/图来核对。

234个真实packed cycles、4914个独立LOW set moments，234次
scalar/cap upper比较；150个变化a/b参数、5个100bit height
compact cycles。21个完整bounded-queue模型与4177个独立
capacity compositions逐个一致，21个独立cycle最优价落在夹界内。

318个实际有限来源，含250个N非q倍数，64个非空重复cycle来源；
17646 ordinary入口、24已付任意prefix/suffix轨道、6个held来源
上的真实获取pass，moves0但所有comparisons/scans照付。
499个对称closed式、20个增长参数leading核对、4个scalar到
q=2^10000无graph；3真UNKNOWN、3非法参数拒绝。最终verifier
exit0，旧冻结verifiers/audits未运行/改写。新增未Lean/外部审阅。

主ALL合法fixed schedule匹配目标保持ACTIVE，次519项目内
uniform ORIGINAL INPUT平均结论保持，不混同WORD随机。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_bounded_queue_three_generator_energy.py | 53355d45d2e1462a86164f2610fbf3dcf12c5e3b8cc3e434417be64aefdcbc29 |
| verify_root_bounded_queue_three_generator_energy.py | cc9416c3059d8b6512e2ad48ab75929b3a907589589fc2e8d15671f67e72c2ba |
| scratch-root-bounded-queue-three-generator-energy-audit.json | fc467630bbeb3b10531f18fec22326a75acd08662df2578bd3aebc6883427912 |
