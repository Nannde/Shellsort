## 461. 真实H-sorted均值H也FALSE：H16全节点证书＋共享颜色复制给(1+epsilon)H下界、实付first-H给(2+epsilon)H；arbitrary FULL macro精确lift回held-H类

2026-10-16，Root独立继续460，未Lean。复用392真实marked coupling、401/460 exact integer mean、432真实rankordered stitching、449 joint energy与453 residue embedding。有限DAG Bellman核验/单调dummy嵌入/随机排列restriction均经典，不claim首创；新内容是一个实际H16源、可逐边核验的证书及保持ONE WORD的全尺寸strict-coefficient校准。最终ALL schedules matching未解，一般macro线性gate亦仍OPEN；本节不是渐近超线性moves lower。

### 一、实际H16输入的均值严格大于H，不经graph-fiber放宽

取N32/H16普通输入

\[
 y=(30,28,26,22,20,2,18,16,14,12,10,23,8,6,3,0
 \mid31,29,27,24,21,4,19,17,15,13,11,25,9,7,5,1),\qquad
 \mu:=\mathbb E_{\pi\in S_{16}}W_\pi(y)
 =\frac{36855022849}{2286144000}
 =16+\frac{276718849}{2286144000}>16.
\tag{461.1}
\]

所有x_i<x_(H+i)真成立，恰持有H-order，未持有任何更小g-order，故不抵触455的2sorted定理。概率是offset0..15的uniform FULL WORD，非uniform original INPUT；offset0真实inert，仍执行并付C。每个完整宏带word C136固定。

不是靠Monte Carlo或未知global max：证书保存ONE输入32条共同rankpath根与全部14002个CURRENT marked states的H!整数值。独立checker以literal逐gate二值交换重建36155条active GLOBALcolor边、核唯一marker、全部背景更新、两阈值保H-order、每条边的unmatched-mass严格下降与每个Bellman等式；根LOW序列由y的实际数值秩逐一重建，求和为mu。所有边都在证书内，terminal均0，所以有限DAG反向归纳唯一确定全部值。另safe import392纯函数逐32根复核；从未运行其mutatingdriver。

更独立的C++ reference只存完整普通数值array，不使用LOW bits/marked states/ideal rankpath/global input optimizer；literal完整宏带pass算真实moves，当前active-color平均用16!整数。实际1872630个numeric states/2515654个active transitions给相同mu，资源上限2million states/40秒，UNKNOWN无value。H16在上限内完整terminal。uint64范围由每完整词W<=H(H−1)/2、H<=16及有限active分母求和界保证。14002-node证书仍可脱离此较大reference逐边核验。

前期H14最优源添加两个更大有序pair给上述具体y，是寻找反例的启发，不是宣称H16 global最优；H15的对应extension仍小于15，不推parity或增长规律。Monte Carlo q-major探针只用作方向发现，未进入证书或结论。

### 二、共享同一颜色时钟的复制，不能独立拼各块最坏词

对任意H>=1写H=16k+r，0<=r<16。把k个y复制到pair indices16b..16b+15，数值整体加32b；每块的left在父数组前半、right在父数组后半，父半宽H。剩余r个pair给连续递增的两个rank，数值全大于完整块。任何i<=j的跨块宏带gate始终ordered，因为数值块顺序与pair indices一致；块内gate的offset与base完全相同。parent offset>=16全真inert，offset<16同时执行所有副本对应的base pass。

所以对**每条实际parent word、每个prefix**，所有块使用同一个restricted颜色顺序，真实W_parent=k W_base；不需要块间独立性。均匀parent full word限制到0..15恰uniform base word。设A_H=max_Hsorted input E_FULLWORD W，定义

\[
 c=\mu/16=\frac{36855022849}{36578304000}=1+\epsilon,
 \quad\epsilon=\frac{276718849}{36578304000}>0,\qquad
 A_H\ge\lfloor H/16\rfloor\mu\ge(1+\epsilon)H-\mu,
 \qquad A_{16k}\ge(1+\epsilon)16k.
\tag{461.2}
\]

Thus H+O(1)以及(1+o(1))H的统一预算均FALSE，不只是一个小尺寸H反例；linear上界O(H)仍未排除。式中的最坏输入是一个真实共同输入，所有rank/path/WORD均兼容，没有sum独立attainers。

父N=2H后可再接任意长度N−2H的高值递增tail，moves完全不变：跨core/tail和tail内部gate永久ordered。所有g>=2H也真实有序，因此任意真实older前缀逐pass0moves、C=(N−g)+照付；不是凭空给span barrier。先将core每个H-pair交换得到preimage x，再做实际H-pass：恰H个成功shift、C=N−H、输出复制源；tail即使使chains长于2也不动。随后uniform remaining offsets1..H−1，所有parent带内成功仍只发生于链前两个core slots，tail插入只有一条成功停止比较。得到

\[
 \mathbb E_{\rm actual\ first\ H,\ uniform\ rest}W(x)
 =H+\lfloor H/16\rfloor\mu
 \ge(2+\epsilon)H-\mu,\qquad
 C_{\rm band}(x)=\sum_{d=0}^{H-1}(N-H-d)
 =HN-\frac{H(3H-1)}2\quad\text{every word}.
\tag{461.3}
\]

这排除该first-H word law的2H+O(1)/(2+o(1))H预算。同一个输入在数字DESC完整宏带却只有12 moves/base（ASC82），所以不能把随机word benchmark说成每条固定schedule lower；它也没有给完整sorting suffix费用，更没有给uniform INPUT total lower。

### 三、条件held-H类仍包含一般宏带难度：严格的奇数颜色lift

这个结论是453 arbitrary-residue embedding在held-H上的显式corollary，避免把460的较小ideal域误认为丢掉了原问题。给任意base半宽m/ordinary permutation u of0..2m−1，不要求m-order。父H=2m、N4m，active left在2i，active right offset在2j+1，值分别m+u_i/m+u_(m+j)；left odd dummy用0..m−1，right even dummy用3m..4m−1。所有物理H-pairs真实有序。

只有奇数父颜色含active-active gate，且

\[
 i_{\rm parent}=2i,\quad j_{\rm parent}=2j+1,\qquad
 2i\le2j+1\iff i\le j,\qquad d_{\rm parent}=1+2(j-i).
\tag{461.4}
\]

所有dummy gate在**全部实际prefix**中永久ordered。ANY parent word（可任意顺序、重复或遗漏）限制到奇数颜色后、d映到(d−1)/2，与base轨道精确相同；均匀完整parent word限制恰均匀完整base word。父真实H-pass是0moves/C=2m，非免费获得更小q-sort。设B_m为一般ordinary2m-entry FULL macro mean的最坏值，A为上述Hsorted类，则

\[
 B_m\le A_{2m},\qquad A_H\le B_H,\qquad
 [\forall H\ A_H=O(H)]\iff[\forall m\ B_m=O(m)].
\tag{461.5}
\]

所以460的非线性ideal primitive虽缩小有限计算状态，证明其uniform linear规模仍保留原general FULL macro线性gate的难度（常数至多2），不能以entry H-order为由宣布绕过它。不是对所有Shellsort schedules最终matching的等价重定义。

### 四、joint Green预算的共同来源校准

复用449/451真实共享WORD预测向量恒等式2EW=S+EV，复制源全部rank仍在ONE原始输入、ONE filtration上。不是把独立秩极值相加。这里实际总预算给

\[
 S_{H}+\mathbb E V_{H}=2\lfloor H/16\rfloor\mu
 \ge2(1+\epsilon)H-2\mu,
 \quad H=16k\Rightarrow S_H+\mathbb E V_H=2(1+\epsilon)H>2H.
\tag{461.6}
\]

因此general held-H joint energy<=2H+O(1)亦FALSE；本节未将S与V分别上/下估，不排更大常数linear Green预算，也不由总量恒等式推出未知上界。应继续攻非线性实际occupation/耗散，不能继续以sharp coefficient1或first-H coefficient2作为目标。

新pure module提供有限输出资源控制的实际copies/preimage/tail构造、任意base奇数lift、scalar all-H benchmark及all-node marked证书builder。独立verifier核全部14002node/36155edges、32旧pure392根、1872630实际整数组states；28种实际first-H前缀、657个真正older zero passes付25183比较、10312共同history prefix/280完整复制词（含repetitions/长链padding）；108任意普通base/858liftprefix、746ALLsmall parent words；1000scalar参数、2确定word校准、3UNKNOWN无值全过。证明全尺寸部分来自上述rank-block/dummy invariant，不是有限测试外推；未修改/运行旧frozen mutating文件，新未Lean。

主ALL合法input-independent schedules最优渐近matching、全divisor atoms、多层拥塞、真正高效prefix获取、ALL-N最终算法stitching、deterministic ALLinput word与comparisons transfer继续OPEN；次uniform ORIGINAL INPUT expected TOTAL也OPEN。本节fullsupport scans仍quadratic，不能当主/次O(NlogN)进展已完成。
