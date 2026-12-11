# §490 二路block的真实继承law：边界run fibers与多项式全word W/C/endpoint occupation

2026-10-16。Root独立继续§489的local inherited-law门槛。复用§273的
exact binary fold与§306的LOW+marker原理；使用均匀shuffle和marked
bridge计数。这里把任意物理块的真实继承分布完整接回actual whole-word
费用，既不假设local uniform image，也不枚举所有原始输入。未Lean，
不作一般order-statistics或bridge计数的文献首创声明。

### 1. 同一个原始二色rank allocation及选中的物理block

原始入口X服从U_(2,N)。两个global chains的长度为ell_0=ceil(N/2)、
ell_1=floor(N/2)，rank-color word Z在全部含ell_0个0、ell_1个1的words
中均匀，D=binom(N,ell_0)。取任意非空连续physical block [s,s+n)。
记旧chain c在block之前有a_c个位置、在block内有m_c个位置，余下为
t_c=ell_c-a_c-m_c。按global rank顺序删除各color的前a_c与后t_c个
tokens，所得局部color word为z。global color c对应local parity
(c-s) mod2；这个phase转换不能省略。

以下fiber公式也允许任意ell/a/m，只要a_c,m_c,t_c非负且两种selected
counts都正；若一种selected count为0，唯一local word的fiber为D。

### 2. 完整local law的边界run解析权重

设f=z首color、l=z末color，首run长度r、末run长度v。
若z有至少三个runs，则

\[
 \boxed{\quad
 \#\{Z\mapsto z\}
  =\binom{a_0+a_1+r}{a_{1-f}}
       \binom{t_0+t_1+v}{t_{1-l}},\qquad
 \Pr(z)=\frac{\#\{Z\mapsto z\}}{D}.
 \quad}
 \tag{490.1}
\]

证明：到第一个selected color 1-f出现前，global前缀含a_f+r个f及
a_(1-f)个1-f，最后接一个selected 1-f，前缀可任意shuffle，给第一个
binomial。从这个时刻到最后一个非末color的selected token，两个
colors都位于自己的selected窗口内，不能出现任何被删token；中段
因此由z唯一决定。末段在一方已用完selected tokens后，尾部shuffle
给第二个binomial。至少三个runs保证这两段不重叠。

若z恰为两个runs `f^(m_f) (1-f)^(m_(1-f))`，上述两段会重叠，必须
单独计数。令h=a_f+m_f，则

\[
 \#\{Z\mapsto z\}
  =\sum_{b=0}^{a_{1-f}}
       \binom{h+b-1}{b}\binom{N-h-b}{t_f}.
 \tag{490.2}
\]

这是第h个f之前最多a_(1-f)个另一color的event：若恰b个，global前缀
以f结束，其此前shuffle给第一个binomial，后缀给第二个。不同b互斥。
也可将它写成前h+a_(1-f)个global ranks中的超几何尾。

例如N8、block[0,4)的六种local二色words的fibers为10,10,10,10,15,15，
D70；fresh uniform Fix2(4)会把六种各赋1/6。公式给出了真实倾斜，而非
把它当作模型误差删除。

### 3. 不枚举local words的截断global bridge

若只求某个固定word的实际occupation，无需列出490.1–2的指数多个z。
在global rank bridge的状态(u_0,u_1)处，将每个color计数截断成

\[
 b_c(u_c)=\min\{m_c,\max(0,u_c-a_c)\},\quad
 \tau=b_0+b_1,\quad h=b_p-b_{1-p},\quad p=s\bmod2.
 \tag{490.3}
\]

tau是已经选入block的较小ranks数，h是同一局部输入的真实rank height。
当next global color c满足a_c<=u_c<a_c+m_c，该token被选入局部，
局部step epsilon=+1若c=p，否则-1。global count-state后接这个c的
精确概率为

\[
 \pi_c(u_c,u_{1-c})=
 \frac{\binom{u_c+u_{1-c}}{u_c}
       \binom{N-u_c-u_{1-c}-1}{\ell_c-u_c-1}}{D}.
 \tag{490.4}
\]

第一项数前缀shuffle，next color固定，第二项数后缀。每条global word
的一次实际selected arrival恰由一个状态表示；对所有eligible状态求和，
是在同一INPUT law下数mark，不是把每一pass的输入重新抽样。

### 4. 任意whole word的精确moves occupation系数

令A_w(e)为§273实际paired-edge fold action，取h非零的local upstep
状态（c=p），按abs(h)=e将490.4求和，得到

\[
 \mu_e^{N,s,n}=\sum_{\substack{
 a_p\le u_p<a_p+m_p,\ 0\le u_{1-p}\le\ell_{1-p}\\
 |u_p-a_p-b_{1-p}(u_{1-p})|=e}}
       \pi_p(u_p,u_{1-p}),\qquad
 \mathbb E W_w(X_{[s,s+n)})=
       \sum_{e=1}^{\lfloor n/2\rfloor}\mu_e^{N,s,n}A_w(e).
 \tag{490.5}
\]

X_block在此处按local ranks标准化；color phase已调整。even gaps和
vacuous gaps按实际零moves处理，word不必最终排序，允许任意顺序及
重复。n奇数的唯一unmatched edge0 action恒零，不遗漏实际收费。
所有mu共享同一个global original law。s0,nN时该式精确退化成§482
的closed binomial-tail系数。

490.5只枚举O(nN)个integer states，不枚举binom(n,ceil(n/2))条local
words。它补上了§489不能无证使用的local law，而不是继续假设均匀。

### 5. Linked thresholds给actual marker positions与endpoint能量

令H_j为前j个passes对局部height的确定性映射。H_0(h)=h，odd gap g
使用§273的F_g，even gap对实际2-sorted入口恒等。对490.3的一次selected
arrival，记

\[
 h_j=H_j(h),\quad
 \delta_j=H_j(h+\epsilon)-H_j(h)\in\{-1,1\},\qquad
 P_j=\begin{cases}\tau+h_j,&\delta_j=1,\\
                  \tau-h_j+1,&\delta_j=-1.
       \end{cases}
 \tag{490.6}
\]

P_j是这个同名key在actual local数组第j个complete pass后的site。
证明：LOW域的even/odd counts分别为(tau+h_j)/2、(tau-h_j)/2；在
相邻threshold加入这个key时，delta_j决定增加哪种parity，新增site
恰为该chain第一个未占用位置。不是按endpoint拟合gross动作。

因此同一个selected key对第j个pass联合endpoint能量的贡献精确为

\[
 e_j(u,c)=|P_j-P_{j-1}|/g_j,\qquad
 \mathbb E E_j=\sum_{c,u}\pi_c(u)e_j(u,c).
 \tag{490.7}
\]

所有差都为g_j的整数倍，g_j>=n时为零。这里E是§325的全rank联合
energy，未把单个Haar coordinate的抵消拆开，也未用E=2W的错误等式。

### 6. actual MIN records与逐趟comparisons

在每个actual 2-sorted checkpoint，2g-order已经持有，所以g-chain上
第三个及以后的token一定有更小的同parity predecessor，不可能是
strict prefix MIN。nonroot records只可能出现在g<=P<min(2g,n)。
令当前selected key arrival的tau、h_(j-1)、P_(j-1)由490.3/6确定，
定义LOW membership
`L(i)=[i/2 < (tau+h_(j-1))/2]`（i偶）或
`L(i)=[floor(i/2) < (tau-h_(j-1))/2]`（i奇）。则

\[
 r_j(u,c)=[g_j\le P_{j-1}<2g_j]\,[L(P_{j-1}-g_j)=0],\qquad
 \mathbb E C_j=\mathbb E W_j+(n-g_j)_+
                -\sum_{c,u}\pi_c(u)r_j(u,c).
 \tag{490.8}
\]

这是一份真实records预算，含根边界和unequal chain lengths。W_j亦
可不依赖490.5，直接对same marks使用§273的g_q(h,step)gross局部
公式求和；新程序两种计算给完全相同的moves mean。Comparisons是
实际key comparisons；固定scan component(n-g)_+明确单列。

### 7. 复杂度、实例与可复现边界

预先计算所有O(n)可行h的H_j，再对O(nN)个selected count-states的每个
pass计费，给O(nN|w|)次integer arithmetic的精确W/C/E均值。大整数
位成本另计，非constant-time integer假设下的终极复杂度声明。

pure API的`entrance_law`只用于输出完整local law，超color-word cap返回
UNKNOWN；`occupation_coefficients`和`expected_profile`使用多项式
marked bridge，超work cap返回UNKNOWN且无伪造数值。对于N400、物理
block[101,221)有超过10^34种local color words，直接profile只需要
120600个marked state/pass计费（word为81,27,9,3,1）。

小的exact例子：N8/block[0,4)、word(3,1)的逐趟mean W为3/14、17/14，
mean C为1、26/7，nonroot record mean为3/14、1/2。全moves=10/7，
不能用fresh uniform Fix2(4)的4/3代替。

独立核验364个全部physical block laws，126249次实际global-input块
projection、8432个exact fibers、364个独立paired-edge occupation
vectors；875个固定word的逐趟W/C/E和records均值，120个一般不等长
链窗口/688个color fibers。另119个whole-input closed系数交叉核验，
120个较大parameter的多项式bridge与指数local-law求和比较，及一个
非枚举large local-law实例，3个UNKNOWN资源边界，全部通过。

### 8. 接回主目标的边界与下一门槛

该式真实关闭§489在二路情形的local-law计算缺口，并保留任意N、odd/
even block、同名keys、actual records与joint endpoint能量；它提供
可检验的正向occupation对象。它没有证明这些精确均值被某个新word族
统一小量控制，更没有把average INPUT结论转成worst-case upper。

§489中取得2-order的费用仍需实际付款；其他跨层prefix若不产生uniform
Fix2 law，则不能套用本节。下一主门槛仍是growing arity及真正混合
prefix的同源occupation估计，不能用多项式计算器替代渐近证明。
ALL-schedule matching和次方向TOTAL O(NlogN)继续ACTIVE，新未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_binary_block_inherited_law.py | b03daf998df924363a04c30c9b08161425ca6f6b055c26228cb8adaa04674530 |
| verify_root_binary_block_inherited_law.py | 1be9782b1ae4462cd529f103f6c3d6a1e8678ed9b7c39232f206f0a0363b0f76 |
| scratch-root-binary-block-inherited-law-audit.json | f23452d72757196c2bff9877d4bfe14b7f37727283d40027d3dbbb497a9a7ffe |
