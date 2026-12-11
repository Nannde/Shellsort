# §488 任意交错输入的时间费用测度与联合 endpoint 能量的一次性 block transport

2026-10-16。Root 独立继续。使用§307的首次同链合流和§325的联合
rank-Haar/footrule identity；moves/comparisons部分是已有公式的向量化
推论。新增补足联合endpoint energy的精确合流差分，将block近似误差
在全部时间窗口间共享。没有新全局渐近上界或最终matching声明，未Lean。

### 0. §486–§487的必要勘误及验证覆盖

§486.2的global output须为`A_b+local output`，不能漏掉rank offset。
§486.4的正确边界指标为`[A_b+(i mod q)>=q]`。它检查局部chain root
之前的全局predecessor，不能替换为`[A_b+i>=q]`。
输入`(1,0|2,3,4)`、gap1的实际comparison为4，错误指标会给5。
已修正正文与主文，旧文保存在`*-before-488.txt`；原verifier本来就用正确指标。

§487.5的R加和恒等式无需q-held；但每个R>=0需要入口真实q-sorted且
f为区间包含单调非负核。raw input `(1,3,0,2)`、q1/g2有I1=3、W2=2、
T=2，故R=-1。正文已经补前提。原§487 verifier只直接核了I、无权J、
weighted T和weighted W；它未直接计算V/R/外部flux。新独立verifier
补上了这些直接检查，不能把原10950 cases当作那些检查已执行。

§486–§487的direct-sum主干复用§432/§442；这是接口扩展，不能把它们
称作已经改进全局复杂度阶的突破。本节的作用是把真正交错的输入也接入
时间测度与joint endpoint certificate，而不是只继续研究separated sources。

### 1. 保留整段实际历史的三个费用向量

固定N、任意positive finite word w=(g1,...,gm)，顺序、重复、vacuous
gaps任意，不要求最终排序。对ordinary input x，实际checkpoint为x_t。
令p_t(a)为key a在x_t的位置，定义

\[
 \mathbf W_w(x)=(W_t(x))_{t=1}^m,\quad
 \mathbf C_w(x)=(C_t(x))_{t=1}^m,\quad
 \mathbf E_w(x)=(E_t(x))_{t=1}^m,\qquad
 E_t(x)=\frac1{g_t}\sum_{a=0}^{N-1}|p_t(a)-p_{t-1}(a)|.
 \tag{488.1}
\]

§325逐趟保证W_t<=E_t<=2W_t。E_t是所有rank-Haar坐标在同一
g_t-grid cuts上的平方和；本文始终联合求和，不能将结论推广为逐Haar
坐标或逐atom的绝对差可加预算。

### 2. 一个相邻rank修正恰产生一个时间原子

令y只交换x中相邻数值ranks r,r+1。若它们从未进入同一当前g-chain，
则三个向量完全相同。否则j为第一次同链的pass，输入sites为a,b。
记u=min(a,b)、v=max(a,b)、s=+1若a<b，否则-1。
两个ranks在同一chain的sorted output位置必为c,c+g_j，因为全局没有
介于r,r+1之间的rank。定义

\[
 \chi=\left[\exists i<v:\ i\equiv a\pmod {g_j},\ x_{j-1}[i]<r\right],
 \qquad
 \eta=[u\le c\ \hbox{and}\ c+g_j\le v].
 \tag{488.2}
\]

首次合流之前，交换标签不改变任何第三key的比较结果与物理路由；
该pass后两数组完全合流。因此§307的moves/comparisons差只在j处发生。
E的差同样只在j处发生，且精确为

\[
 \mathbf W_w(y)-\mathbf W_w(x)=s\delta_j,\qquad
 \mathbf C_w(y)-\mathbf C_w(x)=s\chi\delta_j,\qquad
 \mathbf E_w(y)-\mathbf E_w(x)=2s\eta\delta_j.
 \tag{488.3}
\]

E公式证明：其余keys在两输入及共同output中位置相同。对这两个keys，
用u<v比较有序与逆序的assignment，差值分子为
`|v-c|+|u-c-g|-|u-c|-|v-c-g|`。这是区间`[u,v]`与`[c,c+g]`
相交长度的两倍。u,v,c全在同一g格上，交集长度只能0或g，所以除g后
恰为2eta；交换方向给s。它不是把E与moves当作逐趟等号。

### 3. 任意两个原始输入的共同时间测度稳定性

令d_rank(x,y)是相邻数值标签交换的最短步数。沿一条最短rank-edit path
相加488.3，得到

\[
 \|\mathbf W_w(x)-\mathbf W_w(y)\|_1\le d_{\rm rank}(x,y),\quad
 \|\mathbf C_w(x)-\mathbf C_w(y)\|_1\le d_{\rm rank}(x,y),\quad
 \|\mathbf E_w(x)-\mathbf E_w(y)\|_1\le2d_{\rm rank}(x,y).
 \tag{488.4}
\]

这比只估计整段费用之差保留更多信息：任取互不相交的时间集合A_l，
对每个费用向量Z=W,C,E，把其差先在每个A_l求和再取绝对值，总和仍
由488.4的同一预算控制。不能对每个band重新支付d_rank。
即使事后按实际费用选择A_l，该不等式仍逐点成立；这不授权算法按输入
改变word。

三个向量的误差不是独立构造：每个edit贡献同一个j、s、chi、eta。
可将它们保存为signed first-collision事件证书。辅助rank-edit path比较
的是不同原始输入的实际轨道，不能把事件数解释成x单条执行中的物理swap数。

### 4. 任意rank交错输入到不等长block model的一次性传输

将任意x按连续physical blocks分割，lengths=L_b；令y为各block局部
rank compression的direct sum。保留每个block内部相对次序，分配依
block顺序递增的连续rank区间。令

\[
 X_{\mathcal P}(x)=\#\{i<j:\ i,j\text{在不同blocks},\ x_i>x_j\}.
 \tag{488.5}
\]

§442给d_rank(x,y)=X_P(x)：label permutation恰反转这些跨块rank关系。
y的整个实际轨道满足§486/§487，联合位移能量也逐block相加，故

\[
 \begin{split}
 \sum_t\left|W_t(x)-\sum_bW_t(x_b)\right|&\le X_{\mathcal P}(x),\\
 \sum_t\left|E_t(x)-\sum_bE_t(x_b)\right|&\le2X_{\mathcal P}(x),\\
 \sum_t\left|C_t(x)-\sum_bC_t(x_b)-B_t(x_b)\right|&\le X_{\mathcal P}(x).
 \end{split}
 \tag{488.6}
\]

x_b为local rank-compressed original input；B_t是正确的§486.7 actual
boundary-prefix-record修正，在这些local histories上计算。x本身无需
rank separation，word亦可跨层交错。另一方面，B_t不能置零，也不能用
固定scan数替代。

特别对任意固定w，任意输入上的joint endpoint+scan上界可由
`sum local E +2X_P(x)+scan_w(N)`支付；local certificate与cross error
必须针对同一个x，仍未证明这个值对所有输入足够小。

### 5. retained-semigroup的有限共享孔洞容量

如果入口x实际持positive additive S（允许gcd>1），每个initial inverse
lag h都不属于S。lag h总共有N-h个pairs；其中同block的pairs数恰为
sum_b(L_b-h)_+。于是

\[
 X_{\mathcal P}(x)\le H_{\mathcal P}(S;N):=
 \sum_{\substack{1\le h<N\\h\notin S}}
       \left((N-h)-\sum_b(L_b-h)_+\right).
 \tag{488.7}
\]

每个跨越多个cuts的pair只计一次。若S cofinite，得到
`H_P <= (#cuts) sum_(h notin S) h`；488.7还保留有限N、长度不齐和
多个cuts共享pair的节省。把这个共同H代入488.6，可同时控制全部
时间band的joint-energy误差，不乘pass count。

这不把prefix取得S当作免费，也不重置中间输入分布。对于真实uniform
original INPUT，488.6逐点成立后可在实际继承law下取期望；没有
uniform-image假设。

### 6. 独立核验、结果范围与下一必需工作

新verifier独立逐趟insertion与endpoint positions计算，通过21622条
相邻rank轨道，含11045次first meeting、10577次不meeting、7716次非零
energy curl；6538条任意交错输入/不等长block histories核488.6。
400个显式最短rank-edit证书将同一时间事件同时恢复W/C/E差，含资源
超限UNKNOWN检查；800个真实held-prefix孔洞容量检查。

对§487另直接补核90288个W/V/R恒等式、59028个q-held的R非负实例、
20412个signed atom stock-flux差，另观察到18个缺q-held的负R。
两个§486/§487文字反例均为ordinary有限输入。所有size结论来自上述
合流/区间交集/label-transport证明，不来自有限样本外推。

这个结果没有给joint atom/kernel坐标的逐坐标TV稳定性；相邻rank
重标会改变第三key相关的rank核费用，488.3只适用ordinary W/C与
全rank联合E。它也没有把X_P变成对任意输入的nearlinear量：没有
足够held constraints时X_P可二次大。因此主要未解门槛仍是同源的
廉价prefix与跨尺度occupation上界，不是再换一种名字宣布解决。

下一步研究对一个真正输入无关word族，是否能将初始交错预算分配到
各尺度且使总量匹配Poonen尺度；任意重新分块和变权都保留真实stock
重定价。主匹配及次uniform-INPUT TOTAL继续ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_temporal_block_transport.py | e5df9cc45d0a4b790db9939b080f25259db8900855042e09f65f43348b57820e |
| verify_root_temporal_block_transport.py | 1917b9527c54d7fe2f3691386999dcee8cf8cefa39f525d036e97ea21fd06057 |
| scratch-root-temporal-block-transport-audit.json | a72d940bc5c8bec0e7204f00d142fa4168225037bcd62f4c8cf7a07de356adea |
| scratch-root-unequal-rank-block-stitching-before-488.txt | 47f922a6e963f80fb5d2dd4ec2be90c7742758867e1abaa4e7877409fa7fbebb |
| scratch-root-rank-residue-atom-block-additivity-before-488.txt | 3ff2124ad7a58c592b2146a9a9beac9f763fc3192e9e5b34f55c1905e295f9fc |
