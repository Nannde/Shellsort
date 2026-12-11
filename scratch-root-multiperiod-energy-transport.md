# §497 全 divisor 能量尾不再生、低 period 比较与真实低温退火

2026-10-16。Root 独立续 §496，返回清理段与全部 divisor atoms。
本节证明 complete gap-sort 的周期 L2 非扩张，故所有低 period 投影
的高 period 尾能量沿任意实际 word 单调不增。由此构造带显式 tail
费用的低温正向 drift，能越过 §495 的 h>=2k 门槛；不假定任何输入
重新均匀或独立。另给全部 atoms 的精确有符号微观账。未 Lean。

### 1. 分析比较态：允许实值与 ties，不改变实际 sorting 模型

令 v 为长度 k 的周期 displacement vector，X(i)=i+v_(i mod k)。
实际轨道仍用 integer affine bijection、zero charge 的模型。分析中
允许 v 为有界实数，X 的 value set 可有 ties；对每条 g-chain 作
完整数值排序，以保留该 chain 的平均 displacement 确定无限排序
alignment。记输出 displacement 为 S_g(v)。这是有限窗口 ordinary
完整插入排序的 bulk 极限，不是对 v 作 isotonic averaging。

对任意相同 k 的两个实值态 v,w，有限实数列排序的 rearrangement
inequality 给逐 chain 的平方距离非扩张。取相同窗口及相同 roots
排序，除以周期数后令窗口增长，得到

\[
 \boxed{\quad
 \|S_g(v)-S_g(w)\|_2^2\le\|v-w\|_2^2.
 \quad}
 \tag{497.1}
\]

严格的边界支付：固定 v,w,g 时，每个输入值距其 site 有统一有限
bound，initial inversion spans 有界。有限窗口和无限 alignment 的
差只在端点固定宽度内出现，每点 displacement 仍统一有界。因此
平方距离的边界和除以周期数趋零。ties 可用稳定排序或连续极限，
平方值输出相同。finite rearrangement 可逐去除两数组 pairing 的
交叉证明：若 a<=b、c<=d，将交叉 pairing 改为顺序 pairing 降低
平方距离 2(b-a)(d-c)>=0。

S_g 与 displacement 的任意 cyclic translation T_a 交换；这是对
X(i+a)-a 的同一个 gap-sort，只改 chain roots。若 d|k 且 v 已是
d-period，S_g(v) 仍为 d-period。取 w=0 可见 Q=||v||² 不增，但本节
需要完整的两个状态不等式，不能仅由 Q 单调性推出后续结论。

### 2. 所有 divisor 的高 period 尾能量沿整条 word 不再生

令 Pi_d 是投影到 d-period vectors 的正交投影，即

\[
 (\Pi_dv)_i=\frac d k\sum_{j\equiv i\ (\mathrm{mod}\ d)}v_j,
 \qquad U_d(v)=\|\Pi_dv\|^2,\qquad
 V_d(v)=\|v-\Pi_dv\|^2=Q(v)-U_d(v).
 \tag{497.2}
\]

S_g(Pi_dv) 在 d-period 子空间内。用最小距离性质和 497.1 得

\[
 \boxed{\quad
 V_d(S_gv)\le\|S_gv-S_g(\Pi_dv)\|^2\le V_d(v)
       \quad\text{对每个 }d\mid k\text{、每个 }g\ge1.
 \quad}
 \tag{497.3}
\]

无需 g 是 d 的倍数，也无需 d 为 2 的幂。对任意完整 word，每个
V_d 的逐趟亏损均非负，总亏损至多初始 V_d。同样由 translation
commutation 得所有 lag 的 seminorm 单调：

\[
 \|S_gv-T_aS_gv\|^2\le\|v-T_av\|^2,\qquad
 V_d(v)=\frac1{2(k/d)}\sum_{t=0}^{k/d-1}\|v-T_{td}v\|^2.
 \tag{497.4}
\]

这是一组实际周期轨道的共同正向预算，完全不依赖 INPUT law。
它不声称单独每个 Fourier coefficient 或每个 atom 都单调。

### 3. 全部 dyadic divisor atoms 的生产账与条件 drift

k 为 2 的幂时，定义 A_d=U_(2d)-U_d，d=1,2,...,k/2 的 dyadic
divisors。所有 A_d>=0，Q-U_1=sum_d A_d，V_d=sum_(e>=d)A_e。
尽管这些 atom 尾和沿 complete passes 不增，单个 A_d 仍可生产；
不能在微观交换或单独 atoms 上无证使用 497.3。

考虑一轨道的实际 inverted g-adjacent swaps：代表 sites i,i+g，
delta=X(i)-X(i+g)>0，left v 减 delta、right v 加 delta。
设 z_r=sum_(j mod d=r)v_j，r=i mod d，s=(i+g)mod d。若 r=s，
U_d 不变；否则精确有

\[
 \Delta U_d=\frac d k
       \bigl[2\delta(z_s-z_r)+2\delta^2\bigr],\qquad
 Q(v)-Q(v')=2g\delta,\qquad
 \Delta A_d=\Delta U_{2d}-\Delta U_d.
 \tag{497.5}
\]

这是有符号 charge flux，不把生产项删掉。对完整 g-sort 将真实
swaps 的账相加；若 d|g，Pi_d 精确保留，因此该条件下 V_d 的耗散
等于 Q 耗散，而 lower atoms A_e（2e|d）精确保留。

更强地，取 dyadic proper divisor d，令 l=k/d，h>=2l，g=dq 且 q
均匀在 [h,2h) 的奇数上。每个 mod-d chain 中减去自己的均值，并
将坐标、values 除以 d，得到 l-period 的零均值实值 comparison
state。§495 的 rank-span proof 对实值仍成立；cross-parity 的精确
coercivity 保留而不丢弃 parity atom，给出

\[
 \boxed{\quad
 \mathbb E Q(S_{dq}v)\le Q(v)
         -\frac{V_d(v)+A_d(v)}{16}+\frac k4(dh)^2.
 \quad}
 \tag{497.6}
\]

zero global charge 也不是本式的必需条件，因各 chain 单独减均值。
常数统一所有 dyadic divisors。physical temperature dh 仍需 >=2k，
所以 497.6 本身不消除低温 cutoff；越过 cutoff 使用下一节的低
period comparison，不能将两个 h 条件混用。

### 4. 真正低于 full period 的 robust drift

设实际 v 为 zero charge、k power2，取 d|k、d>=2，令 w=Pi_dv。
comparison w 有 period d、zero charge，允许实值 ties。对奇 g
均匀在 [h,2h)、h>=2d，§495 的同一实值 proof 按 period d 给
E||S_gw||²<=(15/16)U_d+kh²/4。结合 497.1 与 Minkowski，有

\[
 \sqrt{\mathbb E Q(S_gv)}
    \le\sqrt{\tfrac{15}{16}U_d+\tfrac14kh^2}+\sqrt{V_d}.
 \tag{497.7}
\]

以 2ab<=a²/32+32b² 处理交叉项，得显式线性预算

\[
 \boxed{\begin{split}
 \mathbb E Q(S_gv)
   &\le\frac{495}{512}U_d+33V_d+\frac{33}{128}kh^2\\
   &\le\frac{31}{32}Q(v)+33V_d(v)+\frac13kh^2,
       \qquad h\ge2d.
 \end{split}}
 \tag{497.8}
\]

h 可以远小于 2k。尚未小的 high-period tail 被完整计入 33V_d，
没有称其免费。因为 497.3 沿任意 suffix 保留 V_d 的已证上界，可
对随机 prefix 后的真实 ensemble 条件化并逐趟用 497.8，不要求
prefix 输出成为均匀 law。若 w=v 即实际 period 已经更小，该项为零。

### 5. 已证 tail moment 下的固定低温 suffix，末 gap1 付清

给一个真实周期 ensemble（可以是 §494 cycles 的带权 ensemble），
假定初始 mean Q<=64k h_0²，且有 **已证明** 的 mean V_d<=v_*。
取事先固定整数 H>=max(256,2d)，满足 99v_*<=kH²。只要 h>=H，
独立选 [h,2h) 的奇 gap，并令 hnext=ceil(127h/128)；最后接 gap1。
整个 suffix 在 INPUT 前生成，不根据实际轨道选 gap。设 L 为温度
数，则

\[
 \mathbb E Q_t\le64k h_t^2,\qquad
 \mathbb E K_{\rm suffix}\le16kL+17kH,\qquad
 L+1=O(1+\log(h_0/H)_+).
 \tag{497.9}
\]

证明：由 497.3，任何时刻 mean V_d<=v_*<=kh²/99；497.8 的噪声
至多 (2/3)kh²。hnext/h>=127/128，而
`(31/32)*64+2/3 <=64*(127/128)^2`，给 invariant。对实际 integer
bijection，§495 footrule 仍给每趟 E K<=16k。h>=256 时温度严格
缩减，hnext<=255h/256。最后执行温度 <128H/127，Q 不增，末
gap1 的期望 K<=2sqrt(k E Q)<=16k*(128H/127)<17kH。
无高温 pass 时直接用初始 Q bound 得同样预算。

gap1 对全部 finite inputs 确定排序，所以这里没有 Monte Carlo
sorting failure。若该 suffix 用于 cap n，取 h0=floor((n-1)/2)，
所有 gaps<n，同时适用于 actual n,n-1；末 gap1 的 scans 显式为
m-1，其余 scans<=mL。式中只要 h0/H 很小，L=0 或有限；不隐藏
对数正部边界。单条采样轨道的 K 不冒充 497.9 的期望证书。

这给 §494/496 一个更具体的正向充分条件：若能以 O(log n) 趟、
总周期 moves O(k log n) 的真实 prefix，建立某个 d=O(log n) 的
terminal ensemble tail mean V_d=O(k log²n)，则可取 H=O(log n)，
用 497.9 以 O(log n) 趟和 O(k log n) moves 结束整个 merger。
对 m=n,n-1 的 ensembles 同时证明这些 budgets 后，沿 §496 的
joint exact word selection 与 §494 的 k<=m^(1/8) transfer，允许
k~n^(1/8)，完整树便有平均 TOTAL O(NlogN)。**terminal tail 充分
小的前提目前未证明**；不能把非增长误称为已经缩到所需数量级。
§495 的末端 Q=O(k³) 本身只给 V_d<=O(k³)，不足以上述目标。

### 6. 核验与边界

verifier 448 个有理 comparison 状态的完整 sorting 非扩张及独立
rank-span energy 公式；1568 个 divisor 尾不再生，2912 个全部
translation seminorms，160 个完整 conditional divisor drift，160
个完整 low-period robust drift，992 个实际 comparison-tail 预算；
19983 个微观 charge/atom signed flux，144 个普通有限完整有理
插入 pass 与无限 comparison bulk 的独立核对。另 2432 个任意
period、非零 charge 的全 divisor 非扩张核验，覆盖非 2 幂的情形。
一个 h<2k 的
真实低温实例有严格正向 contraction；612 趟真实低温 history
核 tail 保留，3 条完整 suffix 核排序与 invariant 常数。全部通过。
有限核验不承担 allsize proof，证明由 497.1–9 给出。

比较态的 ties/实数只服务证明，实际排序 primitives 和输入模型
没有改变。本节没有将固定 LOW-mask 二次势的旧反例撤销，因为
这里使用的是完整 forward displacement 与真实 complete-pass
nonexpansion；也没有宣称逐 Fourier mode/atom 单调。

本节完成了正向低温接口和全部 dyadic divisor 的共同 tail 预算，
下一问题是实际 prefix 在同一 INPUT/cycle law 上能否建立所需的
低 period approximation。§496 的 O(Nlog^(3/2)N) 已登记上界仍保持；
主 worst matching 和次 NlogN 仍 OPEN/ACTIVE，新增未 Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_multiperiod_energy_transport.py | edcf1e6dda92a07cee41241c93fd1ca69c1a158a30875627752593cc0b506b9f |
| verify_root_multiperiod_energy_transport.py | a435ddfbdbdbeee01fdf137a9b7885f3f98cc3a9e4bf316a75f04d8dd7bda271 |
| scratch-root-multiperiod-energy-transport-audit.json | dc28350cb43965b1de0c6dd3d52428a166a8700b3795fa2b61a6b7ba2bf0e9f0 |
