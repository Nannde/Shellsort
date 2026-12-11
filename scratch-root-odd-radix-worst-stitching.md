# §492 完整奇基数word的同源worst-case锐渐近式：最优comparison基数5

2026-10-16。Root独立续§491，回到worst-case主线。对491的同一个
完整all-N fixed word，给exact moves maximum及ONE original attainer，
证明包含loglog修正的锐渐近式，再把actual comparisons完整转移。
这是一族具体标准Shellsort words的matching分析，不是ALL schedules
最优复杂度已解；无文献最佳常数声明，未Lean。

### 1. 同一个纯b-power merger的精确worst functional

b>=3固定奇数，s=(b-1)/2，H_b(e)为balanced base-b absolute digit sum。
对长度n的P_(b,n)，m=floor(n/2)。§273和491.2给

\[
 V_b(m):=\max_{x\in\operatorname{Fix}(2)}W_{P_{b,n}}(x)
   =\max_{1\le j\le m}\left(
        T_b(j)+(m-j)H_b(j)\right),\qquad
 T_b(j)=\sum_{e=1}^{j}H_b(e),\quad V_b(0)=0.
 \tag{492.1}
\]

取任何最大化j，actual rank-color word
`B^j (AB)^(m-j) A^(j+n mod2)`给ordinary 2-sorted attainer。
这是同一rank path上的area加occupation，不是把每个edge独立最大化。

### 2. 纯基数worst action的全高度锐估计

每个digit的周期平均D_b=(b²-1)/(4b)。使用491的period discrepancy，
对e=1,...,j求和直到最高可能digit，得到

\[
 T_b(j)=D_b j\log_bj+O_b(j),\qquad
 H_b(j)\le s\log_bj+O_b(1),\qquad
 \delta_b:=s-D_b=s^2/b>0.
 \tag{492.2}
\]

这里sum of digit-period errors为O_b(j)，因为所有相关period的和
几何有界于constant_b*j。只用ordinary integer uniform计数，没有
使用§491的INPUT bridge概率。

令m充分大。取k=floor(log_b(m/logm))、j=(b^k-1)/2，其k个balanced
digits全部为s，故H_b(j)=sk、j<=m/(2logm)。492.1给lower
`V_b(m)>=s m(log_bm-log_blogm)-O_b(m)`。

upper分两段：j<=m/logm时，492.2给V的该项<=m max_(e<=j)H_b(e)，
不超过`s m(log_bm-log_blogm)+O_b(m)`。
若j>m/logm，令u=jlogm/m>1，由492.2

\[
 \begin{split}
 T_b(j)+(m-j)H_b(j)
 &\le s m\log_bj-\delta_b j\log_bj+O_b(m)\\
 &\le s m(\log_bm-\log_b\log m)
      +\frac m{\log b}\left(s\log u-\frac{\delta_b}2u\right)+O_b(m).
 \end{split}
 \tag{492.3}
\]

第二步用j>m/logm保证logj>=logm/2（large m）。括号在u>=1有有限
supremum，只依b。故all-size吸收有限小m后得到

\[
 \boxed{\quad
 V_b(m)=\frac{s}{\log b}m(\log m-\log\log m)+O_b(m).
 \quad}
 \tag{492.4}
\]

这把旧pure-three record-envelope估计推广到实际固定奇基数word，
不证明任意binary word也满足同样lower。

### 3. 全N完整word的exact同源最大值

用491.1的G_(b,N)，令d=2^a<N、n=floor(N/d)、r=N-dn。则

\[
 \boxed{\quad
 M_W(N,b):=\max_{x\in S_N}W_{G_{b,N}}(x)
 =\sum_{\substack{d=2^a\\d<N}}
       \left[rV_b(\lfloor(n+1)/2\rfloor)
                    +(d-r)V_b(\lfloor n/2\rfloor)\right].
 \quad}
 \tag{492.5}
\]

upper：每个实际node在merger前已完成两个parity children，故其费用
不超过492.1；全部nodes同history，安全相加。

matching lower：对每个node先选492.1的ordinary parent target（一个
2-sorted输入）。它的even/odd subsequence分别就是child在完成排序
后必须占有的递增rank set。再把各child的同源hard pattern按相对
ranks嵌入这个set。递归到singleton，得到ONE original permutation。
执行实际完整word时，children排序费用恰是自己的max，完成后又恰还原
parent target。该归纳同时支付所有node的费用，允许odd N、不等长
children，不改变任何gap顺序。

`full_worst_source`实际输出这个original input及exact maximum；
`merger_worst`输出j和parent pattern。它们依赖N,b和预先指定word，
没有让word观察realized input。超资源cap返回UNKNOWN，不宣称已算出。

### 4. 全word主项与loglog次项

把492.4代入492.5。每个column的所有node sizes总和为N，rounding及
每node的O_b(n)项每column至多O_b(N)。对L=logN，dyadic levels有

\[
 \sum_a\log(N/2^a)=\frac{L^2}{2\log2}+O(L),\qquad
 \sum_{a:\ N/2^a\ge3}\log\log(N/2^a)
        =\frac{L\log L}{\log2}+O(L).
 \tag{492.6}
\]

第二式由单调log的积分上下夹逼或Stirling式得出；底部有限小nodes
每层O(N)费用吸收到余项，避免loglog1未定义。floor/ceil node sizes
替代N/d产生的误差也在O_b(NlogN)内，未把实际数组padding。

于是

\[
 \boxed{\quad
 M_W(N,b)=\frac{b-1}{8\log2\log b}NL^2
       -\frac{b-1}{4\log2\log b}NL\log L+O_b(NL).
 \quad}
 \tag{492.7}
\]

这同时给upper和同源attaining lower；all-N不仅是dyadic subsequence。

### 5. actual comparisons的同源夹逼

G的每个g-pass已实际持2g-order，491.6的root-inclusive MIN记录
R_g<=2g对所有inputs成立。设p=#G、A=sum_(g in G)g=O_b(NlogN)。
pointwise C=W+Np-sumR，故

\[
 M_W+Np-2A\le M_C(N,b):=\max_x C_{G_{b,N}}(x)
                 \le M_W+Np.
 \tag{492.8}
\]

lower用492.5的同一个moves-max original input，不能误写成W/C
各自最大化后逐项相加。Np=(NL²)/(2log2 logb)+O_b(NL)，记录差只
为O_b(NL)，从而

\[
 \boxed{\quad
 M_C(N,b)=\frac{b+3}{8\log2\log b}NL^2
       -\frac{b-1}{4\log2\log b}NL\log L+O_b(NL).
 \quad}
 \tag{492.9}
\]

此式已支付所有children取得、完整pass scans与actual records。
同一个moves-max输入也在O_b(NL)内达到comparison最大值；没有声称
有限N下两种maximizer必完全一致。

### 6. 该family的worst-case comparison主项最优基数5

在全部固定odd b>=3中，(b+3)/logb的导数符号为logb-1-3/b；
log5>8/5给其在b>=5严格递增，只剩3与5需用有理log区间比较。
比较得b5更小。moves的(b-1)/logb在b>=3严格递增，故选3。
W+C的主项与(b+1)/logb成比例，在b>=5递增，有限比较3、5仍选3。

其中b5的完整word给

\[
 \max_x C_{G_{5,N}}(x)
   =\frac{1}{\log2\log5}NL^2
     -\frac{1}{\log2\log5}NL\log L+O(NL).
 \tag{492.10}
\]

leading constant约0.896396829，b3约0.984898214，改善约8.99%。
这是该multiplicative grouped family的严格leading优化，不是全体
Shellsort算法的最佳常数声明，也不声称有限N下总费用总由b5最低。
491的真平均comparison主项最优b11，与worst-case最优b5不同。

### 7. 验证与最终goal边界

新独立verifier运行28236个全部小binary入口、56个exact merger
maxima，184932条全部original fullword histories及32个exact full
move maxima；742个较大不等长同源递归输入均字面达到492.5，同时
通过actual-record comparison sandwich。另63个极端balanced-digit
来源、3项有理log optimality证书、1个资源UNKNOWN边界，全部通过。

渐近式的证明是492.2–4及same-original492.5，再接492.6和records；
没有从数值curve拟合系数。新增未Lean。

§491–492给了实际full sorting words的正向常数改进和锐matching
分析，覆盖arbitrary N、binary actual orbit、block stitching及
comparison transfer。它们**只**匹配指定word族的worst upper/lower，
没有排除所有其他words，也没有关闭Poonen–Pratt的polylog gap。
全部divisor atoms与真正跨层混合的统一occupation仍待完成；主/次
goal继续ACTIVE，不能把family验收替换成ALL-schedule验收。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_odd_radix_worst_stitching.py | 8cba9f0552d1348140be4bda4804ccc1a05905618be8b739f86cec3b3458b613 |
| verify_root_odd_radix_worst_stitching.py | aa22b8619816b5eb264d393e5fe6cc44d55fc40e96fb756ba8a2c0b10c2f078f |
| scratch-root-odd-radix-worst-stitching-audit.json | 676821279c98b605b3d3e7d4310fb39f7f4730a3860fd62dad6b12f061de8658 |
