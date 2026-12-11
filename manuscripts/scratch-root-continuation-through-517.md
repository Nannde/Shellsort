# Root continuation through §517

2026-10-16。本turn PROGRESS：已登记517/ledger368，获得不依赖
small-tail/period cutoff的full odd-band实际低温能量drift。
主ALL合法固定word worst matching、次original uniform INPUT
TOTAL NlogN仍OPEN，goal ACTIVE。不得checkpoint complete/paused/
blocked。Root独立，无agents；不读具体Lean源码/高中生导读，新增
未Lean。最终新verifier/register/aggregate均exit0，无live process。
用户硬规则：negative/反例/勘误不能单独结束研究回合，partial
positive不完成最终goal。上一516也是PROGRESS。

## 权威状态与冻结

- Main through517，ledger368，README/roadmap同步517。
- scratch-root-sections-174-517-audit.json：1513 pairedunique tags，
  1227 matchinghashes，zero controls/mismatches。
- registration through517全部成功，NEVER重跑任何registration。
  Registerednotes/modules/verifiers/audits冻结；standalone verifier
  覆写audit，不常规重跑。安全聚合python verify_registered_sections_root.py。
- 517stem dense_band_digit_drift；note/audit为hyphen，source/verifier
  underscore；register是scratch-root-register-517.py。
- 516的统一随机word生成/PAC固定化及更早主接口详见through516；
  515same-pass repair/reserve边界详见through515。
- 已知全排序平均阶仍496/516 O(Nlog^(3/2)N)，主comparison下界
  Poonen与Pratt上界gap、187moves lower均保持。最终未解决。

## §517核心：同输入共同库存 + 平移稀疏加法证书

任意integer zero-charge affine period k（不限2幂），或ordinary
rank permutation size n。K取k或n，Q=sum displacement²。
D_d=Q-Q(S_dx)=2d sum_a L_ad，所有exactlag hinges由Monge完整
排序配对共同单调，故任意完整word：
 D_d(S_gx)<=D_d(x)，Q-Q(S_wx)<=sum_(g inw)D_g(x)。
周期版沿有限窗口取bulk极限，边界固定宽度。不是ordinary W_d单调。

h>=16，整数t>=1，m=ceil((2h)^(1/t))>=2，L=floor(h/8)。
B={0,L} union {(d*m^j)modL:0<=j<t,1<=d<m,d*m^j<2h}。
r<=R=t(m-1)+2。任意a<2h按base-m digit values展开，每value
拆L倍数+remainder，remainder在B；总L项<=31、remainders<=t。
当a<1.5h时总项<=t+23。

anchorq在J=odd[h,1.5h)中。实际执行w_q=(q+2b:b∈B)，全部在
G=odd[h,2h)。b0包含真正q-pass，未借用免费q-order。
每residue u modq选a=(2^-1u)modq<q，digit表示给gap正和
w_u=sq+2a<1.5h(t+25)。q本身已持，故semigroup包含所有
d>=C=2(t+25)h。只关闭C以上orders，不是当前[h,2h)全band，
不与419/420最小basis要求冲突。

word后所有inversion physicalspan<C。每key左右inversionpartners
各<=C-1，zerocharge使global gap1 output为identity，因此Qafter
<=K(C-1)²。finite n>=2h时所有wordgaps真合法，r passes实际
 W<=2r sqrt(nQentry)/h，TOTAL<=4r sqrt(nQentry)/h+2nr。
全部anchor/生成元取得、failed C/scans付款，entry Q大仍保留。

## 517正向drift：无需small V_d，未证明constant contraction

同一entryx，对每个anchor：sum_b D_(q+2b)(x)>=Q-K(C-1)²。
平均q，固定g出现最多r次，|G|<=3|J|。所以fullG随机单趟有
 E_g D_g>=delta[Q-K(C-1)²]+，delta=1/(3R)。
h3..15用G中相邻odd pair的真实conductor<=17h<C，same结论。

对全部h>=3、t>=1、任意periodk，或ordinary n>=2h：
 E_g Qnext <=Q-delta[Q-K(C-1)²]+
             <=(1-delta)Q+delta K(C-1)²。
固定t给delta=Omega_t(h^-1/t)，C=O_t(h)。
取t=ceil log2(2h)，m2,R=t+2，则
 E Qnext <=(1-1/[3(t+2)])Q
           +4(t+25)² K h²/[3(t+2)]。
即period-independent收缩Omega(1/logh)、noise O(Kh²logh)。
该law为full odd band；对任意真实prefix可条件化，无INPUT reset。
分析可取任意t界的max，实际g law同一，不是input-dependent选gap。

binary同一个LOWmask A，tau=#A、M=sumA-tau(tau-1)/2=I1：
 gIg=sumA-sum_r r*a_r -(g/2)sum_r a_r(a_r-1)，Mafter=M-gIg。
gIg共同单调，证书后混合区width<=C，Mafter<=floor(C²/4)。
所以 E_g gIg>=delta[M-floor(C²/4)]+。
这是跨moduli counts的真实共同lower，不独立求不同moduli/rank最坏。

边界：noise/收缩平衡只给Q=O(Kh²log²h)，不是O(Kh²)。直接
温度退火会累积log损失，不能据此把496降到NlogN，甚至不能称
已有清理段复杂度改善。pointwise conditional WORD mean不自动
derandomize为一条ALL-input好fixedword；386risk边界保持。

## 实现与核验（终态通过，冻结不重跑）

- 6000整数root；38020exactdigitcovers，71095residuewitnesses；
  4800独立Dijkstra Apéry与345anchor incidence，52smallband闭合。
- 40960binary counts对独立ordinary insertion/直接pair枚举，
  32832穷举binary banddrift。
- 180任意period完整均值、1440独立rankspan库存、6480共同单调；
  180实际affine闭合、630ordinary/periodic真实pass桥。
- 18ordinary fullconnector histories，含6条实付prefix与4个严格
  正lower；2个已持一个采样color的严格低温source（k1024,h16；
  k2048,h32），15个同LOWmask严格positive drift。
- 2000base2 log参数；h10^100不分配denseband的稀疏构造；3个
  真UNKNOWN资源分支。构造中的巨大全band只在明确调用odd_band
  时枚举；drift_parameters/anchors/sparseconnector不分配它。
- verifier第一次在巨温度资源测试发现validation eager枚举溢出；
  已在登记前修为纯标量validation、range anchors、算术gap membership，
  全verifier随后exit0。不是数学定理修正。旧冻结源/旧verifier未动。

严格同history demo：n4096,h16,t3，reverse原输入先实际gap2048，
prefixTOTAL6144。当前Q5726621696，fullG exactmean drop
11452289245/2，已证lower2445623296/33>0。接actualanchorword
W180314/C190502/scans12213，独立Apéry conductor275。此例只核
正向非空与付款，不承担allsize证明。

## 下一步真实问题，保完整goal

- 517第一次移除period与small-tail前提，但如何缩掉收缩/noise的
  log损失仍是核心。不能把517.7当原来constant drift猜想已证。
- 证书方法把整个sparseword的下降上界为sum initial D_g，可能
  丢失真实多pass的重叠结构；需要共同库存耗散/517binary计数的
  更强联合界，而非独立gap最大值。
- 可尝试将delta的sparsebasis counting与503–505 exactlag/rank
  hinges、lcm交集退款联合；注意additivebasis本身旧§100/117已有，
  517新内容为平移的bounded incidence及真实WORD-mean drift。
- 515跨g->h repair预算尚未建立小共同stock，仍需actualtargets
  与allhistory occupation付款；不缩回same-pass可计算性。
- 固定input-independentword、arbitraryN、全部divisor/rank×residue、
  paidprefix/stitching、actualC/scans及次original INPUT NlogN完整
  保留，主次ACTIVE。无blocker、无agents。
