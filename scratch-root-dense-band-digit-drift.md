# §517 稀疏同尺度加法证书给出无周期门槛的正向低温 drift

2026-10-16。Root独立续516，回到真正的能量消耗。新增定理直接
覆盖任意integer zero-charge affine period，不要求power2、不要求
h>=2k，也不预设small V_d。对完整odd band给显式正收缩，代价是
logarithmic收缩损失和相应噪声。没有证明constant drift，不改善
已登记原始INPUT平均TOTAL Nlog^(3/2)N；主worst匹配仍OPEN。
新增未Lean。复用经典digit additive bases、numerical semigroup
Apéry证书与已注册503/504的共同单调性，不作这些一般方法首创声明。

### 1. 真实同一输入的共同能量库存

记Q=sum displacement²，S_g为完整ordinary gap-sort，D_g=Q-Q(S_gx)。
普通rank permutation用size n；周期模型用任意period k、integer
bijection X(i)=i+v_(i mod k)、sum v=0。每period Q=sum v²。
503/504给 ordinary 输入上的以下共同单调性。对一般affine周期
亦成立：对X和shift X(i+ell)分别完整g-sort，shifted hinge的
Monge配对使每period L_ell=sum(X_i-X_(i+ell))_+不增。
有限窗口的两端只有固定宽度差，除以period数消失；所有相关
inversion lags有限，所以求和可交换。因此两种模型均有

\[
 D_d(x)=2d\sum_{a\ge1}L_{ad}(x)\ge0,\qquad
 D_d(S_gx)\le D_d(x),\qquad
 Q(x)-Q(S_wx)\le\sum_{g\in w}D_g(x).
 \tag{517.1}
\]

最后一式保留每个pass沿实际prefix的能量下降，再用其初始共同
库存upper；同一固定entry同时用于所有g，不挑不同最坏输入。
这里只对energy/rank-span作单调性，不把ordinary unweighted W_d
说成单调，也不把energy drop本身当successful moves。

### 2. 稀疏offset basis，所有anchor取得费用在word内

先取整数h>=16、任意整数t>=1，设m=ceil((2h)^(1/t))，至少取2；
L=floor(h/8)。令B由0、L及所有(d*m^j mod L)组成，其中
0<=j<t、1<=d<m、d*m^j<2h。记r=|B|，有

\[
 B\subset[0,L],\qquad r\le R:=t(m-1)+2,\qquad
 \forall a\in[0,2h)\cap\mathbb Z:\quad
 a=\sum_{\nu=1}^{s}b_\nu,\quad b_\nu\in B,\quad s\le t+31.
 \tag{517.2}
\]

证明将a展开成至多t个base-m digit values v_j=d_j*m^j。
每个v_j用floor(v_j/L)个L和一个非零remainder表示。remainder
在B内；所有quotients之和<=floor(a/L)<=31，因为L>=h/16。
重复用同一个offset是加法表示，实际word每个gap仍只执行一次。
特别当a<3h/2时，s<=t+23。

令J为[h,3h/2)内全部奇anchor，G为[h,2h)内全部奇gaps。
对q∈J执行一条确定word w_q=(q+2b:b∈B)，可按offset升序。
各gap均在G；b0给实际q-pass，未把q-order当免费旧约束。

因为q奇，每个residue u modq可写成2a modq、0<=a<q。
用517.2的a表示，得到由word gaps非负整数和构成的representative
w_u=sq+2a，满足w_u<1.5h(t+25)。记

\[
 C:=2(t+25)h,\qquad
 [C,\infty)\cap\mathbb Z\subset\langle q+2b:b\in B\rangle.
 \tag{517.3}
\]

证明任意d>=C减去同residue的w_u，余量为非负q倍数，而q本身
已实际执行。每个代表是同一semigroup的真正和，不用差或负系数。
全部旧orders经每个新完整pass保留，因此w_q后真持所有d>=C。
这只关闭C以上的orders，不声称关闭当前[h,2h)整个band，故不与
419/420精确basis义务冲突。获得q和其他生成元的费用全部支付。

### 3. 全rank能量和实际费用的完整付款

若ordinary permutation持所有d>=C，则每个inverted pair的
physical span<C。每key的较大左邻/较小右邻各至多C-1个，故其
最终identity位置与当前位置之差绝对值<=C-1。周期模型同理：
完整gap1的sorted output为integer increasing k-period bijection，
必为i+c；zero charge固定c0，输出identity。每key初始inversion
partners仍仅在其左右各C-1个sites内，所以|v_i|<=C-1。
因而w_q后的Q至多K(C-1)²，K分别为n或k。

另一方面finite footrule/Inv不等式及其period极限给每pass实际
W_g<=2sqrt(KQ)/g，Q沿word不增。ordinary size n>=2h时所有gaps
均合法，得到真正付清的connector预算

\[
 Q(S_{w_q}x)\le K(C-1)^2,\qquad
 W_{w_q}(x)\le\frac{2r\sqrt{KQ(x)}}h,\qquad
 W+C_{\rm key}+B_{\rm scan}
       \le\frac{4r\sqrt{nQ(x)}}h+2nr.
 \tag{517.4}
\]

后两项分别用于period moves和finite TOTAL；周期不定义一个没有
finite chain roots的免费comparison成本。若entry Q<=A*n*h²，
这个实际connector的TOTAL<=nr(4sqrt A+2)。初始Q可大，公式
保留它，没有预设均匀law或免除前缀取得费。

### 4. 从稀疏完整word严格转为dense随机单趟

对每个anchorq，517.1/4给sum_(b∈B)D_(q+2b)(x)>=Q-K(C-1)²。
均匀平均q∈J，固定g最多由r个(q,b)表示。并且h>=16时
|G|<=3|J|。所以

\[
 \mathbb E_{g\sim Unif(G)}D_g(x)
       \ge\frac{|J|}{r|G|}[Q(x)-K(C-1)^2]_+
       \ge\frac1{3R}[Q(x)-K(C-1)^2]_+.
 \tag{517.5}
\]

这是同一个当前实际x上的能量下界：证书word只服务证明，并未
将随机单趟替换成更多passes，也没有在证书中重置不同entry。
所有g的D_g非负；Q小于噪声时positive part合法。
计数界：|J|>=(h-2)/4、|G|<=(h+1)/2，所以比值<3。

h3..15时G含相邻奇数g0,g0+2，gcd1；其conductor为g0²-1
<=h(h+2)<=17h<C。执行G全部pass亦真取得所有d>=C。517.1
直接给mean drop>=[Q-K(C-1)²]_+/|G|，而|G|<=8<3R。
因此以下定理覆盖全部h>=3。

### 5. 无period cutoff的实际drift，及同一state自由取最强证明

对任意h>=3、t>=1设m和R同上，delta=1/(3R)、C=2(t+25)h。
任意上述integer zero-charge周期态，不论k大小与divisor结构；
或任意ordinary size n>=2h，同一输入严格满足

\[
 \boxed{\quad
 \mathbb E_g Q(S_gx)
     \le Q(x)-\delta[Q(x)-K(C-1)^2]_+
     \le(1-\delta)Q(x)+\delta K(C-1)^2.
 \quad}
 \tag{517.6}
\]

对固定t，delta=Omega_t(h^(-1/t))，C=O_t(h)。更有用的是取
t=ceil(log2(2h))，此时m2、R=t+2，直接得到绝对常数版本

\[
 \boxed{\quad
 \mathbb E_g Q(S_gx)
   \le\left(1-\frac1{3(t+2)}\right)Q(x)
       +\frac{4(t+25)^2}{3(t+2)}Kh^2,
 \qquad t=\lceil\log_2(2h)\rceil.
 \quad}
 \tag{517.7}
\]

即收缩系数1-Omega(1/logh)，噪声O(Kh²logh)，与完整period无关。
这消除了495的h>=2k门槛和497必须先付small V_d的前提，但没有
保留495的constant contraction；两种定理可共同用于相同轨道。
对同一个x可以在全部t的已证lower中取maximum，随机gap law G
始终相同，不因此按INPUT选择gap。不是把不同ranks的可达极值
合并成一个输入；这里只在同一总Q上选择最强的有效分析界。

### 6. binary actual-orbit和跨moduli计数的真正共同下界

finite binary x，zeros sites A、tau=|A|，a_r^(g)为modg的LOW counts。
定义moment M=sum A-tau(tau-1)/2=I1。所有值来自同一个LOW mask。
完整g-sort的binary成功数Ig及剩余moment有精确式

\[
 gI_g(x)=\sum_{i\in A}i-\sum_{r<g}r a_r^{(g)}
           -\frac g2\sum_{r<g}a_r^{(g)}(a_r^{(g)}-1),\qquad
 M(S_gx)=M(x)-gI_g(x).
 \tag{517.8}
\]

503保证gIg在任意其他完整pass后不增。w_q后无physical span>=C
的binary inversion；第一个HIGH至最后一个LOW的混合区长<=C，
所以剩余I1<=floor(C²/4)。完全沿517.5的同一anchor计数得

\[
 \boxed{\quad
 \mathbb E_{g\sim Unif(G)}gI_g(x)
      \ge\delta[M(x)-\lfloor C^2/4\rfloor]_+.
 \quad}
 \tag{517.9}
\]

因此不仅有一般能量说法，也给出当前待证明跨moduli计数不等式的
一个严格正向版本。系数含log或h^(-1/t)损失，不能冒充此前希望
证明的绝对constant版本。每个threshold均用原actual binary轨道，
没有独立优化counts。completepasses/全部background都保留。

### 7. 任意真实prefix后的条件化，以及尚未闭合的复杂度

上述不等式pointwise适用于每个当前state，故可以条件于任意已
发生的真实history。若下一gap预先独立均匀取G，任意h_t,t_t的
确定温度/证书参数和真实x_t均有

\[
 \mathbb E[Q(x_{t+1})\mid\mathcal F_t]
   \le Q(x_t)-\max_{u\ge1}
       \frac{[Q(x_t)-K(2(u+25)h_t-1)^2]_+}
                 {3\{u(\lceil(2h_t)^{1/u}\rceil-1)+2\}}.
 \tag{517.10}
\]

u较大时numerator为0，故pointwise maximum可按有限有效范围理解；
root至少2。参数max只是分析选择，实际gap word仍输入无关。
无需prefix输出uniform、无需把WORD随机性说成INPUT随机性。
若实际finite size不足2h_t，应另处理vacuous gaps，不能引用本节
作为一条所有g均合法的同分布pass。

517.7的noise/收缩平衡只给能量尺度O(Kh²log²h)，不是O(Kh²)。
若逐温度直接用footrule，moves/趟数的log损失仍会累积，尚不能
推出周期merger O(klogn)，亦不能把496的平均指数降到1。
本节的正向突破是第一次不付small-tail条件而给出全period、全部
真实binary/ordinary轨道的低温量化drift；最优数量级仍需消除或
共同退款这些损失。comparisons/scans、跨scale前缀和ALL fixed
schedules的最终matching义务完整保留，goal ACTIVE，未Lean。
pointwise条件WORD mean也不自动选择一条对所有输入同时便宜的
固定word；386的risk/derandomization边界没有被撤销。

本次新核验全部通过：6000个整数root、38020个exact digit covers、
71095个显式residue witnesses和4800个独立Dijkstra Apéry证书；
345个anchor incidence与52个smallband闭合。40960个binary counts
对普通插入/直接pair枚举，32832个全部binary输入drift；180个
任意period完整均值、1440个独立rankspan库存身份、6480个共同
单调性与630个ordinary/periodic完整pass桥。18条普通完整connector
history含6条实付prefix，4条有严格正lower；2个已持某个采样color
的真实低温source及15个同LOWmask严格正drift。2000个log参数、
h=10^100的不分配dense band的稀疏构造和3个真UNKNOWN资源分支。
有限核验不代替517.1–10的allsize证明；旧冻结verifier/audit未改。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_dense_band_digit_drift.py | 38dd0f6ffedae87f3410bd4c490d84222b334eeebfe9ec28a0865b71ea0f5c4a |
| verify_root_dense_band_digit_drift.py | 8a48ce606bc97efcd319c37cff5860516bf22515f8010a3e69eb984f75dd10b9 |
| scratch-root-dense-band-digit-drift-audit.json | 56d0a672428087771c956e7e70fede4400efb0369c03b96e85fca02303ca5fc3 |
