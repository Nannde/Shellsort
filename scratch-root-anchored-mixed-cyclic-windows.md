# §478 任意 N 的相邻 gap 解析取得费：带最大锚点的长短循环窗口与共同缺陷

2026-10-16。Root 独立继续 §476/§477。这里完成 through477 明列的
partial-last-row 解析 gate，给所有合法相邻 gaps q,q+1、任意 N 的
ALL-entry moves、同源首两趟 moves 与 actual source 比较记录。
新证明未 Lean 验证；不作经典 two-pass 极值或循环不等式首创声明。
主 ALL-schedule 匹配目标仍保持，后续多 checkpoint 费用不得独立取极值相加。

### 1. Mixed windows 与同一个 maximum anchor

令 p>=2，0<=v<p，0<=a<p。圆周位置 0,...,p-1 上有互异 keys z，
其中 z_(p-1) 是 global maximum。前 a 个位置采用长窗口 v+1，
其余采用窗口 v。定义

\[
 {\cal E}_{p,v,a}(z)=
 \sum_{j=0}^{p-1}\sum_{d=1}^{v+[j<a]-1}
       (v+[j<a]-d)[z_{j-d\bmod p}>z_j],\qquad
 B(v,a)=\frac{v(v-1)(v+1)}6+t v-\frac{t(t-1)}2,\quad t=\min(a,v).
 \tag{478.1}
\]

正向结论是 E>=B，numeric increasing z 达到等号。
锚点的位置和 maximum 假设必须保留；不是任意排列的任意长短窗口结论。
v=0 时所有费用为 0。对 v>=1，递归删除 minimum，
**停止于 p=v+1**；此时仍保留一个独立 maximum anchor。

### 2. 删除的不是额外假想费用

设 p>v+1，minimum 位于 k<p-1。删除它，实际其余 keys 保持原圆周次序，
更新 a'=a-[k<a]。记 T0 为跨过被删除位置、在新圆周中长度 d<v 的
真实 inverted arcs 数；T1 是长窗口在长度 v 上增加的那些真实 inverted
arcs 数。每条这样的 arc 相对于旧圆周的权重仅增加 1。
指向被删 minimum 的全部费用恰为 binom(v+[k<a],2)，离开它的费用为 0。
所以有 exact identity

\[
 {\cal E}_{p,v,a}(z)
   -{\cal E}_{p-1,v,a'}(z\setminus z_k)
     =\binom{v+[k<a]}2-(T0+T1).
 \tag{478.2}
\]

若 k<a，T0<=binom(v,2)，剩余长窗口最多 a-1 个，且在该 cut 的
额外长度 v arc 最多 v 条。因此 T1<=min(v,a-1)，给

\[
 {\cal E}_{p,v,a}-{\cal E}_{p-1,v,a-1}
    \ge (v-a+1)_+=B(v,a)-B(v,a-1).
 \tag{478.3}
\]

若 k>=a，则 a 不变，删除点在长窗口区间之后、最大锚点之前。
设 delta=p-1-k 是它到 maximum anchor 的正向距离。
Base arcs 中，结束于 maximum anchor 的至少 Z=(v-delta)_+ 条
绝不反序，所以 T0<=binom(v,2)-Z。跨 cut 的额外长窗口 arc 的
endpoint 必位于 prefix 0,...,a-1，可能数至多 Z，于是 T1<=Z。
因此

\[
 k\ge a:\quad
 T0+T1\le\binom v2,\qquad
 {\cal E}_{p,v,a}-{\cal E}_{p-1,v,a}\ge0
       =B(v,a)-B(v,a).
 \tag{478.4}
\]

这正是 maximum anchor 支付可能的长窗口补项，不能删除锚点以后再
无条件调用同一个式子。两种情况都证明 E-B 的删除费非负。

### 3. Base case 的共同全序证书

在 p=v+1，删去 anchor 后有 q=p-1 个旧位置。对 r<s<q，
令 b_rs=[z_r>z_s]，Q=sum_(r<s<t<q)(b_rs+b_st-b_rt)>=0，
K_same 是 endpoints 同属 prefix-long 或 suffix-short 的 b_rs 数。
此时每个 pair 的 antisymmetric coefficient 是
p-2(s-r)+[s<a]-[r<a]；含 anchor 的 inversion indicator 全为 0。
全 p 点的 triple identity 因而给

\[
 {\cal E}_{v+1,v,a}(z)-B(v,a)
       =Q+K_{\rm same}\ge0.
 \tag{478.5}
\]

不断以 478.2 删除，精确得到 E-B=sum(nonnegative deletion fees)
+base(Q+K_same)。该 certificate 对任意大小 p 成立，并可逐步复核；
不是一个把有限枚举推广到任意 p 的猜测。

### 4. 任意 N 的真实 residue block 极值

令 q>=2，N>q+1，入口 x 为 ordinary q-sorted permutation。
写 N=qL+a，0<=a<q；链 r 的长度是 L+eps_r，eps_r=[r<a]。
§476 已对这种实际长短链给出 ONE common quantile rounding，
故下一趟 moves 的 ALL-entry 最大值可精确放到一个共同 block order pi。
令 p=q+1，L=mp+v，0<=v<p。
对 r<s、d=s-r，两个 physical directions 的实际 pair 数为

\[
 A_{rs}=F_p(L+\epsilon_s-d),\quad
 B_{rs}=F_p(L+\epsilon_r-p+d),\qquad
 F_p(u)=\sum_{b\ge0}(u-bp)_+.
 \tag{478.6}
\]

以 descending residues 的 block order q-1,...,0 为 baseline。
任意 pi 的逆向 pairs 记为 b_rs，即 r<s 而 r 的 key block 更小。
直接求差得到

\[
 A_{rs}-B_{rs}
 =m(p-2d)+f_v(d)+m(\epsilon_s-\epsilon_r)
       +\epsilon_s[d\le v]-\epsilon_r[d\ge p-v],
 \quad f_v(d)=(v-d)_+-(v-p+d)_+.
 \tag{478.7}
\]

线性部分按 §477 的三元组恒等式精确等于 m(K_same+Q)。
Residual 部分就是 478.1 的 mixed-window antisymmetric kernel：
取 z_r=q-1-pos_pi(r)，再加最后的最大锚点 z_q=q。
因此同一个 pi 的实际 loss 恰为

\[
 W_{q+1}(x^*)-W_{q+1}(b_\pi)
    =m(K_{\rm same}+Q)+
       \bigl({\cal E}_{p,v,a}(z_\pi)-B(v,a)\bigr)\ge0.
 \tag{478.8}
\]

这完成了任意 partial last row 的极值证明。显式 ordinary attainer 为

\[
 x^*_{kq+r}=L(q-1-r)+(a-1-r)_++k,
 \quad 0\le r<q,\quad0\le k<L+[r<a].
 \tag{478.9}
\]

各旧 residue chain 的 rank blocks 按下降 residue 排列，block 长度
就是实际的 L/L+1；所有 keys 恰为 0,...,N-1。

### 5. 精确闭式，不再使用 subset DP 作为定义

令 M(q,L) 为 §477 的解析多项式（同一多项式在 L=1 时取 0）。
设 b=min(max(a-1,0),v)，则

\[
 M_N(q):=\max_{x\in\operatorname{Fix}(q)}W_{q+1}(x)
     =M(q,L)+m\binom a2+a b-\frac{b(b+1)}2.
 \tag{478.10}
\]

证明是在 §477 的等长 baseline 上，只增加终点 residue s<a 的
physical pairs。新增量为
sum_(d=1)^(a-1)(a-d)(m+[d<=v])，即右边修正项。
所有 q,N 都由 478.8 证明 upper，478.9 给同一个 actual attainer。
这替代了 through477 的 1225 个数值观测；这些观测本身不承担证明。

对任意实际 q-sorted x，共同分位数 pi_U 给 exact stability

\[
 M_N(q)-W_{q+1}(x)
 =D_{\rm round}(x)+
   \mathbb E_U\!\left[
      m(K_{\rm same}(\pi_U)+Q(\pi_U))
       +{\cal E}_{p,v,a}(z_{\pi_U})-B(v,a)\right],
 \quad D_{\rm round}\ge0.
 \tag{478.11}
\]

每个非负项都来自同一入口、同一个 U 的共同 residue order；
没有把各距离、各 atom 或不同阶段的独立极值当作相容的真实路径。

### 6. 原始输入付款和实际 comparisons

将 x* 每条 q-chain 分别逆序，得一个 ordinary original z*。
首 q-pass 恰 W=C=U_N(q)，实际输出 x*。因此

\[
 U_N(q)=a\binom{L+1}2+(q-a)\binom L2,\qquad
 \max_z W_{(q,q+1)}(z)=U_N(q)+M_N(q).
 \tag{478.12}
\]

这对所有合法相邻 gaps 及任意 N 精确成立，包括 L=1 的短链入口。

Source 的 q+1-chain 沿 residue 增加 1，首次 wrap 前各有效步产生
prefix minimum；wrap 后不会低于第一次 traversal 的 minimum。
令 K=floor(N/(q+1))，t=N mod(q+1)，k=min(K,q)，实际 record 数为

\[
 R_N^*(q)=(q+1)k-\binom k2+\min(t,q-k),\qquad
 C_{q+1}(x^*)=M_N(q)+N-R_N^*(q).
 \tag{478.13}
\]

这是直接对各 target-chain 的 min(q-r,chainlength)（额外 root q
使用 min(q,chainlength)）求和，并非把 C=W+scan 当成恒等式。
同一个 z* 与每趟 C-W<=N-gap 给出

\[
 U_N+M_N+N-R_N^*
   \le \max_z C_{(q,q+1)}(z)
   \le U_N+M_N+N-(q+1).
 \tag{478.14}
\]

没有证明 comparison 最大值也由 x* 达到；记录依赖真实顺序。

### 7. 核验和继续主问题的边界

独立 verifier 全部通过：40318 个 anchored mixed-window certificates、
144410 个全部共同 block 次序 penalties、770 个独立 subset-DP 最优值、
770 个同源首两趟与实际 record counts、20027 个全部小实际入口的
共同 stability identities、500 个较大 anchored certificates、
500 个较大 literal source histories、10 个全部 original 两趟最优值。
同时拒绝非 maximum anchor 的非法输入。All-size 证明是以上删除和
三元组推导；有限核验不替代它。

本节正向消除了任意 N 下取得费的静态/首两趟解析边界，并给可继续使用
的 exact joint deficiency。对于任意更早 prefix，其实际输出的 quantile
defects 可代入 478.11；但 attainer 不保证属于该 prefix 的像。
取得后实际 suffix 的继承余量仍须按 §433 跟踪，不能把 478.12 的
首两趟 attainer 迁移到各尺度后独立相加。完整 ALL-schedule matching、
全部 divisor atoms 的 sequential occupation、rank-residue congestion、
block stitching、comparisons transfer 与次方向均继续 OPEN/ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_anchored_mixed_cyclic_windows.py | a88937c534d3b8cafdfc85b23a67e4eb2cb759d03fdebec6c004700974d4ef33 |
| verify_root_anchored_mixed_cyclic_windows.py | 66c32c640197c9e034a5bff8bc5938b8cad64f1e9ac1ad5dc58055dcefa89d6d |
| scratch-root-anchored-mixed-cyclic-windows-audit.json | 5e2b6b4ec5ebe9155b8f577a9a4a2438ae1d3619e5129c08b9f45f8b36229a03 |
