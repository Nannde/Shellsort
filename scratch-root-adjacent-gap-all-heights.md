# §477 相邻 gap 取得费的全部链长解析极值：循环窗口消去、共同稳定性与实际比较记录

2026-10-16。Root 独立继续 §429/§476。以下把 §429 的
L=m(q+1) 或 m(q+1)-1 限制完全去掉，给所有 q>=2、L>=2 的
ALL-entry moves 极值、同一个 original 的首两趟付款和 source 的实际
comparison 记录。不是任意完整 schedule 的最终复杂度定理；未 Lean 验证。
不作一般循环排序不等式或 two-pass 研究的文献首创声明。

### 1. 循环窗口的正向消去定理

对 p>=v>=1 个圆周位置上的互异实数 z_i，定义

\[
 {\cal F}_{p,v}(z)=
   \sum_{i\in\mathbb Z/p\mathbb Z}\sum_{d=1}^{v-1}
      (v-d)[z_i>z_{i+d}],
 \qquad
 {\cal F}_{p,v}(z)\ge {v(v-1)(v+1)\over6}.
 \tag{477.1}
\]

圆周按 numeric 递增顺序排布（允许旋转）达到等号。v=0 另约定费用和
右边均为 0，下面 residue v=0 时用此约定。

证明先处理 p=v。令 a_ab=[z_a>z_b]，a<b。递增排列的费用为
sum_(d=1)^(v-1) d(v-d)=v(v-1)(v+1)/6。任何排列与其费用之差为

\[
 \sum_{a<b}(v-2(b-a))a_{ab}
  =\sum_{a<b<c}(a_{ab}+a_{bc}-a_{ac})\ge0.
 \tag{477.2}
\]

每个三元组项非负来自全序传递性，不把不同 pairs 独立选择。

若 p>v，循环旋转使 global minimum 位于 0，然后删去它。指向该
minimum 的 inversions 总费用是 v(v-1)/2，离开它的费用为 0。
其余 pairs 只有跨过被删位置的短 arc 会改变权重：新圆周上长度 d
的这种 arcs 恰有 d 条，每条的权重较原来增加 1，1<=d<v。
令 T 为这些 arcs 中真实 inverted 的数目。于是

\[
 {\cal F}_{p,v}(z)
   ={\cal F}_{p-1,v}(z\setminus\min z)
       +{v(v-1)\over2}-T,
 \qquad
 0\le T\le\sum_{d=1}^{v-1}d={v(v-1)\over2}.
 \tag{477.3}
\]

不断删除直到 p=v，再用 477.2，给出 477.1 的全尺寸证明。实际上费用
excess 分解成每步非负 deletion fee 加最终的非负 triple certificate；
新模块输出并核对这一 exact decomposition。不是只给有限数值 lower。

### 2. 任意 L 的 actual next-pass move 极值

令 N=qL，入口所有普通 q-sorted permutations，目标 gap p=q+1。
§428/§476 的同步 rounding 允许只优化一个共同 residue block order。
对 r<s、d=s-r，两个 physical direction 的 pair 数是

\[
 A_d=F_p(L-d),\quad B_d=F_p(L-p+d),\qquad
 F_p(u)=\sum_{b\ge0}(u-bp)_+.
 \tag{477.4}
\]

写 L=mp+v，0<=v<p。直接求和给

\[
 A_d-B_d=m(p-2d)+f_v(d),\qquad
 f_v(d)=(v-d)_+-(v-p+d)_+.
 \tag{477.5}
\]

以 descending residues 的 block order q-1,...,0 为 baseline。
任意其他 low-to-high order pi 中，令 a_rs 表示 r<s 但 r 的 key block
在 s 之前，K=sum a_rs，Q=sum_(r<s<t)(a_rs+a_st-a_rt)>=0。
相对 baseline 的 move 损失是 sum a_rs(A_d-B_d)。

线性部分是 m(K+Q)，与 §429 相同。为处理此前未控制的 remainder，
令 pos_pi(r) 为 r 的 block 次序，z_r=q-1-pos_pi(r)，再添加
z_q=q 为新的 maximum anchor，使总位置数变成 p。
Anchor 与任何旧位置均无 a_rq；所有旧 pair 的 inversion indicator
恰为 a_rs。完整圆周 residual kernel f_v 正是 477.1 的 pairwise
antisymmetric kernel，因此

\[
 W_p(x^*)-W_p(b_\pi)
   =m(K+Q)+
       \left({\cal F}_{p,v}(z_\pi)
                    -{v(v-1)(v+1)\over6}\right)\ge0,
 \qquad x^*_{kq+r}=L(q-1-r)+k.
 \tag{477.6}
\]

这里全序/anchor/所有 weighted pairs 使用同一个 pi。
圆周不等式补掉了旧证明依赖 L 的同余限制；m=0 也由 remainder
certificate 控制，不凭近似主项吞掉误差。

因而 ALL q-sorted 入口的下一趟 moves 精确最大值，对每个 q,L 都为

\[
 M(q,L)=\max_{x\in\operatorname{Fix}(q)}W_{q+1}(x)
   ={q(q-1)(q+1)m(3m+1)\over12}
    +{q(q-1)mv\over2}
    +{v(v-1)(3q-v-1)\over6},
 \quad L=m(q+1)+v,\quad0\le v<q+1.
 \tag{477.7}
\]

它来自 sum_(d=1)^(q-1)(q-d)F_p(L-d)。Source x* 精确达到；
不是分别最大化多个 lag 后相加。当 v=0 或 L=m'(q+1)-1 时，
化回 §429 的原闭式，原定理被严格包含。

### 3. 共同入口的稳定性和首两趟付款

对一个实际 q-sorted 入口 x，用 §476 的同一 U 选 pi_U。
令 D_round=E_U W_p(b_pi_U)-W_p(x)>=0，
令 kappa_v(pi) 为 477.6 中的非负循环 excess。则

\[
 M(q,L)-W_p(x)=D_{\rm round}(x)
      +\mathbb E_U\{m(K(\pi_U)+Q(\pi_U))+\kappa_v(\pi_U)\}.
 \tag{477.8}
\]

该式在一个 source 上同时保留 rounding deficit、residue-order
defect 和新的循环窗口 defect，未用不同阶段的独立最大值替换实际历史。
当 m>0 时尤其有 E_U K<= (M-W_p(x))/m。

把 x* 的每条 q-chain 独立逆序成 ordinary original z*。实际首 q-pass
恰 W=C=U=q*binom(L,2)，并输出 x*。任意 original 的首 q-pass
moves/comparisons 都不超过 U，因此

\[
 \max_z W_{(q,q+1)}(z)=q\binom L2+M(q,L).
 \tag{477.9}
\]

这是所有 q,L 的同一个 original 上的完整两趟极值，不把 h-held
条件取得费当作免费。两个 gaps 通常还没有完全排序，后面 suffix 仍需付款。

### 4. Source 的实际比较记录，不把 W+scan 当恒等式

在 x* 的 p-chain 上，residue 每步增加 1；到首次 residue wrap 前
每步产生新 minimum，到 wrap 以后各 key 都高于此前已见同 residue 的
key。记录只能来自第一次 residue traversal。
Roots 0,...,q-1 的 record 数分别是 min(q-r,chainlength_r)，额外 root q
的数是 min(q,chainlength_q)。求和得到

\[
 R^*(q,L)={q(q+3)\over2}
         -\binom{\max(q+2-L,0)}2,\qquad
 C_p(x^*)=M(q,L)+N-R^*(q,L).
 \tag{477.10}
\]

例如 L<=q+1 时 R*=N-binom(L-1,2)，恢复 §424 的
C_p=W_p+binom(L-1,2)；L>=q+1 时 R*=q(q+3)/2。
L=q 时仅差一个 record，与 §429 的边界完全一致。

同一 z* 以及每趟 C-W<=N-gap 给出 whole-first-two comparison 包络

\[
 U+M+N-R^*\le\max_z C_{(q,q+1)}(z)
          \le U+M+N-(q+1),\qquad
 \text{width}=R^*-(q+1)\le {q(q+1)\over2}-1.
 \tag{477.11}
\]

未声称 x* 是 comparison maximizer；477.10 是 source 上的 actual
record identity。不能把它进一步当作所有后缀的共同极值。

### 5. 验证与主目标接口

新 verifier 核验 46230 个全部小循环 certificate、98372 个全部 block
order 的 exact penalty identity、72 个独立 subset-DP 最大值、
2808 个 literal source moves/records、143 个同源实付前两趟、
4380 个全部小入口的共同稳定性恒等式、500 个较大循环 certificate，
以及 1584 个旧同余闭式恢复。全部通过。All-size 依据是 deletion/
triple proof、同步 rounding 与实际 inversion/record 计数，不是枚举外推。

与全局目标的连接是：一个具有任意增长链长 L 的实际 adjacent
acquisition checkpoint，现在有解析 exact worst moves、同源首取得费、
actual record comparison 包络与共同 near-extremizer defect。
此前的同余前提和独立阶段极值不能再成为把这类 checkpoint 接入
多尺度论证的借口；真正尚缺的是后续 retained-image pushforward、
多 checkpoint 的同源交通与完整 schedule 的 matching budget。
本节不改变这些原始目标，goal 保持 ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_adjacent_gap_all_heights.py | 4bacae7b4f1195cd494113e9534a85dce8a9398574a597cd913950b517af9255 |
| verify_root_adjacent_gap_all_heights.py | ad4f0c67af261c704da7f67678d9d554faa60dbcbe085d36aa371140a52fd09b |
| scratch-root-adjacent-gap-all-heights-audit.json | 9a9b5058d50f3a0a17e9eacbc9f5a87865240d750e9e6d067ce4801f9fbdc530 |
