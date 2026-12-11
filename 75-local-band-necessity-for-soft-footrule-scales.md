# Local-band necessity：soft-footrule scales 的 $$\Omega(\log H)$$ 局部 gap 成本

第 74 篇构造了 single-scale expander--Apéry prefixes $$P_m$$，其中

$$P_m\subseteq[m,2m), \qquad |P_m|=\Theta(\log m),$$

并证明在适当 cutoffs 上

$$\mathcal F_N^*(P_m)=O(Nm), \qquad \frac{\mathcal F_N^*(P_m)}{W_N(P_m;1)}\to0.$$

它留下的唯一压缩问题是：早期执行的远大于 $$m$$ 的 gaps，能否在后来的 modulus
$$m$$ 上重复提供 residue mixing，从而避免每个尺度重新支付 $$\Theta(\log m)$$
个 local gaps。

本篇达到第 75 篇的正向 local-band theorem 门槛，并给出否定答案。对任意固定
$$A>0$$，若一个 prefix 的全部共同 fixed outputs 都满足

$$\mathcal F(x)\le ANm,$$

那么该 prefix 必须在自己的常数倍 band $$[m,Q_A m]$$ 中含
$$\Omega_A(\log m)$$ 个 gaps。远 gaps 的 residue phase 可以任意，但其 quotient
$$q=p/m$$ 同时放宽了 position-poset height constraint；simultaneous Dirichlet
正好利用这个 quotient budget 构造一个真实 fixed permutation refusal witness。

作为直接推论，任何严格递减、几何多尺度、逐尺度满足

$$\mathcal F_N^*(P_k)=O(NH_k)$$

的 cumulative flag 都必须使用

$$\boxed{ \Omega(\log^2 N) }$$

个不同 gaps。故第 74 篇的 single-scale seeds 不能被压成当前 sufficient theorem
所需的 $$O(\log N)$$ passes。这个 no-go 只关闭 uniform cumulative-image
soft-footrule mechanism，不声称一般 Shellsort 不可能达到 worst-case
$$O(N\log N)$$。

## 1. 设定与主定理

令

$$P\subseteq\{1,\ldots,N-1\}$$

是非空 prefix gap set，并令

$$m=\min P.$$

每个 $$p\in P$$ 唯一写成

$$p=q_pm+a_p, \qquad q_p\ge1, \qquad 0\le a_p<m. \qquad\text{(1.1)}$$

定义共同固定像的最大 Spearman footrule

$$\mathcal F_N^*(P) = \max_{x\in\mathrm{Fix}(P)} \sum_{v=0}^{N-1}|\mathrm{pos}_x(v)-v|.$$

### Theorem 1.1（local-band necessity）

对任意 $$A>0$$，存在只依赖 $$A$$ 的常数

$$Q_A\ge2, \qquad c_A>0, \qquad C_A>0,$$

使得：若

$$N\ge C_A m \qquad\text{(1.2)}$$

且

$$\mathcal F_N^*(P)\le ANm, \qquad\text{(1.3)}$$

则

$$\boxed{ \mathrm{card}\bigl(P\cap[m,Q_A m]\bigr) \ge c_A\log m. } \qquad\text{(1.4)}$$

这里不要求 $$\gcd(P)=1$$，所以结论比 soft schedule 所需版本更强。

一组可用的显式常数如下。取整数

$$M_A = \left\lceil\pi(A+2)\right\rceil,$$

$$R_A = \left\lceil2\pi M_A\right\rceil+1, \qquad Q_A = 2M_A+2,$$

$$c_A = \frac1{\log R_A}, \qquad C_A = 4M_A+1. \qquad\text{(1.5)}$$

常数并未优化；证明只需要它们与 $$m,N,P$$ 无关。

## 2. Quotient-weighted height extensions

把 position 写成

$$n=r+\ell m, \qquad 0\le r<m.$$

一个 gap $$p=q_pm+a_p$$ 从 residue $$r$$ 出发，到达

$$s=r+a_p\pmod m,$$

level increment 为

$$q_p+\varepsilon_{r,p}, \qquad \varepsilon_{r,p} = \mathbf1_{r+a_p\ge m}. \qquad\text{(2.1)}$$

令

$$z:\mathbb Z/m\mathbb Z\longrightarrow\mathbb Z$$

是任意 integer height profile。

### Lemma 2.1（height-extension interface）

若对全部 $$p\in P$$ 与 residues $$r$$ 都有

$$z_{r+a_p}-z_r \le q_p+\varepsilon_{r,p}, \qquad\text{(2.2)}$$

则按 lexicographic key

$$\boxed{ r+\ell m \longmapsto \bigl(\ell-z_r,\ r+\ell m\bigr) } \qquad\text{(2.3)}$$

排列 positions，得到 prefix position poset 的一个 linear extension。按该扩张
顺序依次赋 ranks $$0,\ldots,N-1$$，所得 permutation $$x_z$$ 满足

$$x_z\in\mathrm{Fix}(P) = \mathrm{Im}(T_P).$$

### Proof

考虑由 $$p$$ 产生的任一合法 poset edge

$$i=r+\ell m \prec j=i+p = s+(\ell+q_p+\varepsilon_{r,p})m.$$

两个 first keys 的差为

$$\begin{aligned} \bigl(\ell+q_p+\varepsilon_{r,p}-z_s\bigr) - \bigl(\ell-z_r\bigr) &= q_p+\varepsilon_{r,p}-(z_s-z_r)\\ &\ge0. \end{aligned}$$

若严格为正，source key 更小；若为零，则第二 coordinate 由 $$i<j$$ 打破 tie。
所以每条 generating edge 都按正确顺序出现，传递闭包中的全部 relations 亦然。
按 linear extension 赋 ranks 后，所有 gaps in $$P$$ 都已 sorted。
Preservation/retraction theorem 再给出
$$\mathrm{Fix}(P)=\mathrm{Im}(T_P)$$。$$\square$$

为方便统一处理 carry，后面将证明更强的 symmetric condition

$$|z_{r+a_p}-z_r|\le q_p. \qquad\text{(2.4)}$$

它自动推出 (2.2)。

## 3. Simultaneous Dirichlet 只需控制 local quotients

固定正整数 $$R,Q$$，定义

$$P_{\mathrm{loc}} = \{p\in P:q_p\le Q\}, \qquad b=|P_{\mathrm{loc}}|. \qquad\text{(3.1)}$$

### Lemma 3.1（simultaneous residue refusal）

若

$$R^b<m, \qquad\text{(3.2)}$$

则存在 frequency

$$1\le s<m \qquad\text{(3.3)}$$

使每个 $$p\in P_{\mathrm{loc}}$$ 都满足

$$\left\| \frac{s a_p}{m} \right\|_{\mathbb R/\mathbb Z} \le \frac1R. \qquad\text{(3.4)}$$

### Proof

把 unit cube $$[0,1)^b$$ 分成 $$R^b$$ 个 side length $$1/R$$ 的 half-open
boxes。考虑 $$R^b+1$$ 个 points

$$\left( \left\{\frac{t a_p}{m}\right\} \right)_{p\in P_{\mathrm{loc}}}, \qquad 0\le t\le R^b.$$

两个 points 落在同一 box。它们的 index difference $$s$$ 满足

$$1\le s\le R^b<m,$$

而每个 coordinate difference 的 circle norm 至多 $$1/R$$，得到 (3.4)。
当 $$b=0$$ 时条件为空，直接取 $$s=1$$。$$\square$$

因此 local gaps obey

$$\left| \sin\left(\frac{\pi s a_p}{m}\right) \right| \le \frac{\pi}{R}. \qquad\text{(3.5)}$$

对 nonlocal gaps 则不控制 phase；只使用

$$\left| \sin\left(\frac{\pi s a_p}{m}\right) \right| \le1, \qquad q_p>Q. \qquad\text{(3.6)}$$

这正是 quotient-weighted separation：local constraints 数量不足时有共同
approximate character；far gaps 即使看到该 character，其允许的 height jump
$$q_p$$ 也更大。

## 4. 低阶 characters 的相位修正

直接使用

$$\sin(2\pi sr/m)$$

在 composite $$m$$ 上不安全。例如 $$s=m/2$$ 时该 profile 恒为零。正确处理是允许
一个全局 phase $$\phi$$。

### Lemma 4.1（uniform character $$L^1$$ phase）

对任意 $$1\le s<m$$，存在 $$\phi\in[0,2\pi)$$，使

$$\sum_{r=0}^{m-1} \left| \cos\left(\frac{2\pi sr}{m}+\phi\right) \right| \ge \frac{2m}{\pi}. \qquad\text{(4.1)}$$

### Proof

对 $$\phi$$ 在 $$[0,2\pi)$$ 上积分。对每个固定 $$r$$，

$$\frac1{2\pi} \int_0^{2\pi}|\cos(\theta+\phi)|\,d\phi = \frac2\pi.$$

所以 (4.1) 左侧对 $$\phi$$ 的平均恰为 $$2m/\pi$$，至少一个 phase 不低于
其平均值。$$\square$$

固定该 $$\phi$$，并对整数 amplitude $$M\ge1$$ 定义

$$y_r = M\cos\left(\frac{2\pi sr}{m}+\phi\right), \qquad z_r=\lfloor y_r\rfloor. \qquad\text{(4.2)}$$

非平凡 character 的均值为零：

$$\sum_r y_r=0.$$

令

$$\bar z=\frac1m\sum_r z_r, \qquad V(z)=\sum_r|z_r-\bar z|.$$

### Lemma 4.2（rounded profile variation）

上述 profile 满足

$$|z_r|\le M \qquad\text{(4.3)}$$

以及

$$\boxed{ V(z) \ge \left(\frac{2M}{\pi}-1\right)m. } \qquad\text{(4.4)}$$

### Proof

写 $$z_r=y_r+e_r$$，其中 $$-1<e_r\le0$$。于是

$$\bar z=\bar e, \qquad |e_r-\bar e|\le1.$$

由 triangle inequality、(4.1) 与 $$\bar y=0$$，

$$\begin{aligned} V(z) &= \sum_r|y_r+e_r-\bar e|\\ &\ge \sum_r|y_r| - \sum_r|e_r-\bar e|\\ &\ge \frac{2Mm}{\pi}-m. \end{aligned}$$

式 (4.3) 由 $$M\in\mathbb Z$$ 与 $$-M\le y_r\le M$$ 立即得到。$$\square$$

## 5. Quotient budget 保证 extension 合法

由 cosine difference identity，

$$|y_{r+a_p}-y_r| \le 2M \left| \sin\left(\frac{\pi s a_p}{m}\right) \right|. \qquad\text{(5.1)}$$

若两个 reals 的距离严格小于整数 $$q$$，则其 floors 的距离至多 $$q$$。因此只需
证明 (5.1) 右侧严格小于 $$q_p$$。

### Lemma 5.1（all-gap feasibility）

取

$$R>2\pi M, \qquad Q>2M. \qquad\text{(5.2)}$$

若 Lemma 3.1 的 frequency $$s$$ 存在，则 (4.2) 的 rounded profile 对全部
$$p\in P$$ 满足

$$|z_{r+a_p}-z_r|\le q_p \qquad \text{对全部 }r. \qquad\text{(5.3)}$$

### Proof

若 $$p\in P_{\mathrm{loc}}$$，则由 (3.5)

$$|y_{r+a_p}-y_r| \le \frac{2\pi M}{R} <1 \le q_p.$$

若 $$p\notin P_{\mathrm{loc}}$$，则 $$q_p>Q>2M$$，而 (3.6) 给出

$$|y_{r+a_p}-y_r| \le2M <q_p.$$

对 floors 取 integer ceiling 后得到 (5.3)。Lemma 2.1 因而适用。$$\square$$

## 6. Bulk thresholds 把 height variation 积分成 footrule

固定 Lemma 2.1 构造的 permutation $$x_z$$，令

$$I_t(x_z)=\{i:(x_z)_i\le t\}, \qquad J_t=\{0,\ldots,t\}.$$

在 residue $$r$$ 上记二者的 counts 为

$$\ell_r(t)=|I_t(x)\cap(r+m\mathbb Z)|, \qquad u_r(t)=|J_t\cap(r+m\mathbb Z)|.$$

因为 $$m\in P$$，$$I_t(x_z)$$ 作为 position-poset order ideal，在每条
$$m$$-residue chain 上都是 initial segment；自然 prefix $$J_t$$ 也具有同一性质。
所以第 $$r$$ 条 chain 上的 symmetric-difference size 恰为
$$|\ell_r(t)-u_r(t)|$$。再因两集合大小相同，

$$E_t(x_z) = |I_t(x_z)\setminus J_t| = \frac12\sum_r|\ell_r(t)-u_r(t)|. \qquad\text{(6.1)}$$

### Lemma 6.1（bulk dirtiness）

设 $$x_z$$ 来自 Lemma 2.1 的 height order，且 $$|z_r|\le M$$。令

$$L=\left\lfloor\frac Nm\right\rfloor.$$

对每个 integer key

$$M\le k\le L-1-M, \qquad\text{(6.2)}$$

该 key 下恰有 $$m$$ 个 positions。处理其中任意非空 initial segment 后得到的
threshold $$t$$ 都满足

$$\boxed{ E_t(x_z) \ge \frac{V(z)-2m}{2}. } \qquad\text{(6.3)}$$

### Proof

由 (6.2) 与 $$|z_r|\le M$$，每个 residue 都存在唯一 position

$$r+(k+z_r)m$$

具有 first key $$k$$，且该 position 落在 $$\{0,\ldots,N-1\}$$ 内。

在处理完 key $$k$$ 的某个 initial segment 后，low-rank ideal 在 residue $$r$$
上的 count 可写成

$$\ell_r=k+z_r+\eta_r, \qquad \eta_r\in\{0,1\}. \qquad\text{(6.4)}$$

令 $$\bar\ell=m^{-1}\sum_r\ell_r$$、$$\bar\eta=m^{-1}\sum_r\eta_r$$。由 (6.4)，

$$\begin{aligned} \sum_r|\ell_r-\bar\ell| &= \sum_r|z_r-\bar z+\eta_r-\bar\eta|\\ &\ge V(z)-\sum_r|\eta_r-\bar\eta|\\ &\ge V(z)-m. \end{aligned} \qquad\text{(6.5)}$$

自然 prefix counts $$u_r$$ 的总和与 $$\ell_r$$ 相同，且任意两个 $$u_r$$ 相差
至多一。因此

$$\sum_r|u_r-\bar\ell|\le m. \qquad\text{(6.6)}$$

由 reverse triangle inequality，

$$\sum_r|\ell_r-u_r| \ge \sum_r|\ell_r-\bar\ell| - \sum_r|u_r-\bar\ell| \ge V(z)-2m.$$

结合 (6.1) 得到 (6.3)。$$\square$$

### Lemma 6.2（footrule lower bound）

若

$$L\ge4M+1, \qquad\text{(6.7)}$$

则

$$\boxed{ \mathcal F(x_z) \ge \left(\frac M\pi-\frac32\right)Nm. } \qquad\text{(6.8)}$$

### Proof

满足 (6.2) 的 keys 数为 $$L-2M$$，每个贡献 $$m$$ 个 distinct thresholds。
由 $$N<m(L+1)$$ 与 (6.7)，

$$m(L-2M) \ge \frac N2. \qquad\text{(6.9)}$$

Lemmas 4.2 与 6.1 给出每个这些 thresholds 上

$$E_t(x_z) \ge \frac12 \left( \frac{2M}{\pi}-3 \right)m = \left(\frac M\pi-\frac32\right)m. \qquad\text{(6.10)}$$

最后使用

$$\mathcal F(x_z) = 2\sum_{t=0}^{N-2}E_t(x_z)$$

以及 (6.9)，即得 (6.8)。Bulk keys 与 top boundary 相距至少 $$M$$，所以这些
thresholds 不包含 $$t=N-1$$。$$\square$$

## 7. Local-band theorem 的证明

现在使用 (1.5) 的 constants。令

$$P_{\mathrm{loc}} = \{p\in P:q_p\le2M_A+1\}, \qquad b=|P_{\mathrm{loc}}|.$$

若

$$R_A^b<m,$$

则 Lemma 3.1 给出 nonzero frequency $$s$$。由

$$R_A>2\pi M_A, \qquad 2M_A+1>2M_A,$$

Lemmas 4.1–5.1 构造一个合法

$$x_z\in\mathrm{Fix}(P).$$

条件 $$N\ge C_A m=(4M_A+1)m$$ 保证 Lemma 6.2 可用，因此

$$\begin{aligned} \mathcal F_N^*(P) &\ge \mathcal F(x_z)\\ &\ge \left(\frac{M_A}{\pi}-\frac32\right)Nm\\ &> ANm, \end{aligned}$$

其中最后一步来自

$$M_A\ge\pi(A+2).$$

这与 (1.3) 矛盾。所以

$$R_A^b\ge m, \qquad b\ge\frac{\log m}{\log R_A}=c_A\log m. \qquad\text{(7.1)}$$

每个 $$p\in P_{\mathrm{loc}}$$ 满足

$$m\le p = q_pm+a_p < (2M_A+2)m = Q_A m.$$

故

$$P_{\mathrm{loc}} \subseteq P\cap[m,Q_A m],$$

再结合 (7.1) 即得 Theorem 1.1。$$\square$$

## 8. Geometric multiscale flags 必须有 $$\Omega(\log^2N)$$ gaps

下面精确写出第 75 篇关闭的 sufficient-mechanism 类。

设对每个 $$N$$ 有严格递减、无重复的 gap schedule，被分成 cumulative stages

$$P_1\subset P_2\subset\cdots\subset P_K.$$

令

$$m_k=\min P_k.$$

假设存在与 $$N,k$$ 无关的常数

$$A_0>0, \qquad 1<\rho_-\le\rho_+<\infty$$

使全部 relevant stages 满足

$$\rho_- \le \frac{m_k}{m_{k+1}} \le \rho_+, \qquad\text{(8.1)}$$

以及 soft common-image bound

$$\mathcal F_N^*(P_k) \le A_0Nm_k. \qquad\text{(8.2)}$$

更一般的 scratch sufficient theorem 用 scales $$H_k$$ 和 band constants
$$c,C$$ 表述；由于 $$cH_k\le m_k\le CH_k$$，把 $$A_0$$ 替换为 $$A/c$$ 并抽取
固定间隔子列即可归约到 (8.1)–(8.2)。

### Theorem 8.1（quadratic-log pass lower bound）

满足 (8.1)–(8.2)，并覆盖从 $$\Theta(N)$$ 几何下降到 $$O(1)$$ 的全部尺度时，
schedule 的 distinct gap 数满足

$$\boxed{ |P_K| = \Omega_{A_0,\rho_-,\rho_+}(\log^2N). } \qquad\text{(8.3)}$$

### Proof

对 $$A_0$$ 应用 Theorem 1.1，得到 $$Q=Q_{A_0}$$。选择固定整数 $$J$$，使

$$\rho_-^J>Q. \qquad\text{(8.4)}$$

从所有满足

$$N^{1/3} \le m_k \le N^{2/3} \qquad\text{(8.5)}$$

的 stages 中，每隔 $$J$$ 个取一个。由几何尺度假设，所得 index set
$$\mathcal K$$ 满足

$$|\mathcal K|=\Theta(\log N). \qquad\text{(8.6)}$$

对充分大 $$N$$，(8.5) 保证

$$N\ge C_{A_0}m_k.$$

所以每个 $$k\in\mathcal K$$ 都由 Theorem 1.1 强迫

$$\mathrm{card}\bigl(P_k\cap[m_k,Qm_k]\bigr) \ge c_{A_0}\log m_k = \Omega(\log N). \qquad\text{(8.7)}$$

由 (8.4)，相邻选中 stages 满足

$$m_{k'}<\frac{m_k}{Q},$$

故 bands

$$[m_k,Qm_k], \qquad k\in\mathcal K,$$

两两不交。式 (8.7) 中计数的 gaps 因而也两两不同。对 (8.7) 求和并使用 (8.6)，
得到

$$|P_K| \ge \sum_{k\in\mathcal K} \mathrm{card}\bigl(P_k\cap[m_k,Qm_k]\bigr) = \Omega(\log^2N).$$

这证明 (8.3)。$$\square$$

### Corollary 8.2（soft cumulative-image flag no-go）

不存在总长 $$O(\log N)$$ 的严格递减 geometric cumulative gap flags，使每个内部
尺度都满足

$$\mathcal F_N^*(P_k)=O(NH_k)$$

并且当前 minimum gap 与 $$H_k$$ 保持固定常数比例。

由 soft-footrule scratch theorem，这正是试图用每 pass $$O(N)$$、总计
$$O(\log N)$$ passes 推出 worst-case $$O(N\log N)$$ 的 cumulative-image
sufficient mechanism。因此该 mechanism 现已关闭。

## 9. 为什么 far gaps 不能复用成 current-scale expansion

Theorem 1.1 的机制可以概括为

$$\boxed{ \text{phase sensitivity} \big/ \text{allowed quotient jump}. }$$

对 local gap $$p=q_pm+a_p$$，$$q_p=O_A(1)$$，所以它必须真实检测当前
modulus $$m$$ 上的 character。少于 $$c_A\log m$$ 个 local residues 时，
simultaneous Dirichlet 找到一个共同近共振。

对 far gap，residue $$a_p$$ 可能完全不共振，但 $$q_p$$ 同时很大。其 poset edge
允许 height profile 跨越 $$q_p+O(1)$$ levels；constant-amplitude character 因而
自动满足该约束。旧 gaps 不是毫无作用，而是其 residue information 按
$$1/q_p$$ 被定量折价，不能替代 current-scale 的 logarithmic local dimension。

这正面排除了第 74 篇后唯一可见的压缩逃逸，而不是通过再次搜索 nested schedules
间接观察失败。

## 10. 与第 74 篇的匹配和边界

第 74 篇 prefixes 满足

$$P_m\subset[m,2m), \qquad |P_m|=\Theta(\log m), \qquad \mathcal F_N^*(P_m)=O(Nm).$$

Theorem 1.1 证明其 local gap 数量级在 constants 内不可改进：

$$\boxed{ \text{single-scale soft mixing 的正确局部复杂度是 }\Theta(\log m). }$$

但本篇不能推出：

- 第 74 篇具体常数 $$16$$ 或 spectral gap $$1/4$$ 最优；
- 任意 $$O(\log m)$$ local residues 都足够；
- 所有 Shellsort $$O(N\log N)$$ mechanisms 都必须控制
  $$\mathcal F_N^*(P_k)$$；
- actual orbit 可以被 arbitrary common-image fixed point 强迫访问；
- 一般 Shellsort worst-case $$O(N\log N)$$ 不可能。

共同 fixed-image sufficient theorem 要求对全部 reachable prefix outputs 统一控制
footrule；正因如此，任一 fixed permutation 都是合法 refusal witness。本篇只关闭
这一强 uniform mechanism。

## 11. 经典输入与主张边界

本篇使用的 simultaneous Dirichlet pigeonhole、cyclic characters、trigonometric
difference identity、linear extensions、Spearman threshold identity 都是标准工具。
项目内新增的是 quotient-weighted height interface、finite-cutoff bulk integration
以及它们与第 74 篇 cumulative soft-image target 的组合。

本文未做足以支持“世界首次”的系统文献检索；规范主张仅是项目内对象级定理与路线
推论。

## 12. 计算依赖与复现

Theorems 1.1 与 8.1 不依赖 finite search、floating-point spectral computation 或
随机实例。第 74 篇的 exact Apéry diagnostics 工具仍可用于回归共同像定义：

[shell_sort_arithmetic_halver_search.py](../../tools/shell_sort_arithmetic_halver_search.py)

    python -B tools\shell_sort_arithmetic_halver_search.py --soft-closure-scan-max-n 12

当前工具 SHA-256：

    C7AA9C1BA7CB9067D07AAA8ADF3F20460188CC1EAFCFCC279844018AE40F9DFE

## 13. 路线决定

第 74 篇留下的二选一现已由 local-band necessity 解决：

$$\boxed{ \begin{minipage}{0.88\linewidth} 远尺度 gaps 不能以低于 logarithmic local cost 的方式重复充当当前尺度 expander；任何 geometric cumulative soft-footrule flag 都需要$$\Omega(\log^2N)$$个 passes。 \end{minipage} }$$

因此停止尝试把 $$P_m$$ 逐层拼接，也不搜索新的 small-bias constants、有限 nested
examples 或其他 $$L^p$$ rank potentials。若继续标准 Shellsort
$$O(N\log N)$$ 主问题，必须使用不要求每个 cumulative common image 都有
$$\mathcal F_N^*=O(NH)$$ 的 actual-orbit mechanism；这已超出本路线。

后续未编号
[power-spaced anchor--bridge scratch note](scratch-power-spaced-anchor-bridge-amortization.md)
已把该 survivor 精确化为：power-spaced dense anchors、其间的 sparse transport
bridges，以及依赖整个 future suffix 的 block amortization。该 note 同时证明直接
power jump 受 $$\Omega(NM/m)$$ transport lower bound 阻挡，因此剩余问题不是绕过
common-image reachability，而是证明或排除 sparse bridge 对全部 dirty fixed inputs 的
uniform suffix rescue bound。该 scratch note 在当时尚未构成第 76 篇。

[第 76 篇](76-haar-fiber-obstruction-to-nested-divisor-bridges.md) 随后完成第一个
bridge laboratory 的负向审计：pure Haar height-key permutation使 aligned dyadic
第 $$q$$ 趟精确支付 $$N(2^{q-1}-1)/4$$ moves；mixed-radix 推广与 bounded-gap
transport进一步给出全部 nested-divisor bridges 的
$$\Omega(N(M/m)^{1/3})$$ rescue lower bound。故 nested divisor ladders 不能实现该
survivor；尚未覆盖的是 nonnested、sheared residue transport。
