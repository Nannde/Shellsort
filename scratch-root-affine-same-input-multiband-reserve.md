# A same-input multiband reserve for coherent nested coset words

Root synthesis, 2026-10-11. This combines the discrete local proof interfaces with the protected finite-input transfer. Its conclusion concerns a constrained nested-coset family of legal standard Shellsort words. It does not determine the unconstrained lexicographically first word or the optimum over all words.

## 1. Explicit sufficient high-band conditions

Let d>=64 be a dyadic integer, and retain consecutive dyadic scales M from M0 down to M_min. Assume d divides M/4, r_M is nondecreasing with M, r_M>=1024d, and M>=16r_M d. At each band execute its actual mandatory negative anchor M-1, exactly r_M decreasing central regular gaps in [M/2,M), all 1 modulo d, and its divisible anchors 3M/4 and M/2. Divisible anchors are inert on the affine orbit. The central windows are those already specified in the registered word; arbitrary choices in them are allowed.

Start once at the reflected source of section 231 at M0. Do not replace the vector at any later band. Put p=M0+1 initially; later p at anchor entry is the previous band's last regular positive gap, retained through that anchor. The central windows give

\[
 \Delta_j\le2M/r_M,\quad p/q_{\rm anchor}\le17/16,\quad
 q_{\min}\ge M/2,\quad p-Q_{\rm last}\ge M/4.
\tag{MR1}
\]

The first decrement is included: after the preceding scale 2M, its last gap is at most M+3M/(4r_(2M)); the current first gap is at least M-3M/(8r_M)-1. Thus Delta_first<=9M/(8r_M)+1. At the source scale it is at most 3M/(8r_M)+2. The fitting hypotheses imply all four displayed inequalities, including p/q_anchor<=17/16. Every older gap of residue 0 or +/-1 is an actual no-op on this source, by section 231.

## 2. Strict falling is an invariant, with constants excluded

The source is odd reflected with an odd reflection index, and its minimal falling arm is strictly falling on every edge. The registered reflected unimodal domain is preserved by every regular pass and mandatory anchor.

For a positive q pass, old falling gradients lie in (-p,0) and p<2q. Their phase path has steps strictly inside (-1,1). Every sorted phase gap inside its image is therefore strictly below one; outside that image the complementary rising branch is monotone. Thus the new falling arm is strict, and its extended rising complement (including all extrema plateaus), after trimming its first and last edges, is an exact contiguous sublist of the old extended trimmed core. All of its block-deficit inequalities are preserved at the old retained negative normalization. The old falling phase endpoints are distinct by affine residue injectivity, so positive output is nonconstant.

For a negative anchor q=M-1, retained negative sortedness at 2M-1 gives integer rising gradients <=2M-2=2q. Outside the rising phase image, the old strictly falling phase branch has gaps strictly greater than one. The new falling arm remains strict; the extended rising core lies inside the old rising image after its two boundary edges are removed.

Constant negative output must be excluded separately. If it were constant, mean zero makes it identity and every incoming displacement is a multiple of q. Its rising gradients, bounded in [0,2q], are then 0,q,2q. The value q would collide the two numerical key residues because q=-1 modulo d, and is impossible. Every strictly falling gradient, whose magnitude is below 2q by retained positive sortedness and MR1, is therefore -q. Total rising magnitude is an even multiple of q, forcing the falling length L to be even. Odd reflection exchanges its endpoints and forces L odd. This contradiction also allows arbitrarily long paired extrema plateaus.

These are local discrete statements. No unique-extremum assumption, continuum tracking, or observed shape is used.

## 3. A max recurrence closes uniformly for growing d

Let D_ext(v;Q) be the maximum contiguous block deficit at slope Q/2 on the extended rising complement after deleting its first and last edges. The rank-witness counting lemma, using its conservative constant four, gives at a negative anchor

\[
 D_{\rm ext}(v';q)\le\max\left\{D_{\rm ext}(v;Q)/2,
 4q+\frac14\sum_{\rm falling}(-g-q)_+\right\},\qquad Q\ge2q.
\tag{MR2}
\]

The first branch is an exact old-core forward-excursion charge; the excess falling slope occurs only in the reset branch. The independent sharper count gives constant three, but it is unnecessary here. Retained positive sortedness bounds the excess sum by d(p-q).

At consecutive actual anchors Q=2q+1. Regular extended-core copying carries D_ext without adding shoulder charges. The normalized deficit c=D_ext/q therefore obeys

\[
 c_{\rm new}\le\max\{(1+1/(2q))c_{\rm old},\;4+d(p-q)/(4q)\}.
\tag{MR3}
\]

The source's first trimmed extended rising gradients are all M0-2, so its first-anchor deficit is zero. Its initial anchor is inert. For later anchors p-q<=3M/(4r_(2M))+1, and the reset term is at most five under the explicit fitting hypotheses. Also

\[
 \prod_{\rm retained\ anchors}(1+1/(2q))\le8/7,
 \qquad c\le40/7<6.
\tag{MR4}
\]

Indeed sum 1/(2q)<=sum 1/M<=2/M_min<=1/8, and exp(1/8)<=8/7. This bound is uniform in both d and the number of bands. It is not a fixed-d limit.

## 4. The entry arm is macroscopic, including plateau edges

At an anchor checkpoint let L be its strictly falling length and R its range. The extended rising complement has exactly d-L edges, even if either extremum has a plateau. Its trimmed core has d-L-2 edges. Using its entire core as a block and MR4 gives

\[
 R\ge(q/2)(d-L-14),\qquad R<pL,
 \qquad L>\frac{d-14}{2p/q+1}\ge\frac{8(d-14)}{25}\ge d/4.
\tag{MR5}
\]

If d-L<=2, the final length conclusion already follows; an empty core needs no negative-length convention. The last inequality uses d>=64. Odd reflection gives L odd, so its trimmed falling core has 2h vertices for h=(L-1)/2. They share its half-integer center, and h>=d/16 with 2h<d.

## 5. Falling slack and localized transport force the paid reserve

Section 237's core contraction and current-band reset give at band entry

\[
 C_{\rm in}\le4Md/r_M\le(p-Q_{\rm last})h/2.
\tag{MR6}
\]

The initial source core at p=M0+1 equals d/2-3, also below this cap. For later bands the preceding ending cap is d Delta_max,prev<=4Md/r_(2M), and the actual negative anchor copies a sublist at the SAME positive normalization p. During the mesh the local contraction keeps the core below max(old cap,d Delta_max,current), and the gap decrease M/4 or more clears the old cap before the ending checkpoint. Thus the previous-scale cap is justified inductively, not assumed.

The exact localized odd-tent inequality of section 239 applies at the entry core. The ending vector needs only the same reflection and global final positive sortedness; no ending arm condition occurs. Consequently

\[
 E_{\rm entry}-E_{\rm end}\ge M^2h^3/32,
 \qquad L_{\rm regular,band}\ge\frac{r_M h^3}{128d}
 \ge\frac{r_Md^2}{524288}.
\tag{MR7}
\]

This is proved on the one evolved periodic orbit, uniformly over every permitted central choice and with every mandatory anchor executed. It proves the periodic reserve premise that was left open in section 233 for this nested-coset family.

## 6. One finite input and the weighted-properties counterfamily

Fix epsilon in (0,1) and a sufficiently large dyadic N. Set M_min to the smallest retained dyadic M>=N^epsilon. Choose one common dyadic d>=64 dividing all coset moduli attached to physical intervals [H,2H) with H>=M_min/2. This factor-two indexing is necessary: an actual band M has regular gaps in [M/2,M). Section 227's nested dyadic moduli permit a common d(N)->infinity with d=o(r_(M_min)) and d=N^o(1). Thus all explicit fitting conditions hold on these high bands. One may choose a smaller common power of two to meet their constants.

Take M0 the largest dyadic <=N/[d(log N)^3], create the source once, restrict its integer keys to 0,...,N-1, and rank compress once. The complete older prefix is inert on this actual finite input. The raw numerical error cap V0<=M0d/4 persists. Rank compression preserves comparisons and costs; the locality argument follows the original raw labels. The executed retained high-band pass count, including all anchors, satisfies T=O(log^2 N/loglog N), giving TV0=o(N). The protected interior coupling from section 233 supplies at least N/(4d) distinct translation classes of actual inversions for every retained periodic pass. Hence

\[
 W_{\rm full}(N)\ge\frac{Nd}{2097152}\sum_{M_{\min}\le M\le M_0}r_M
 =\Omega\!\left(Nd\frac{\log^2N}{\log\log N}\right)
 =\Omega(B(N)d).
\tag{MR8}
\]

All these inversions belong to the same rank-compressed finite input. No fresh profiles are stitched. Later lower-band passes cannot erase moves already paid. Standard insertion comparisons are at least the corresponding inversion shifts, so the same lower applies to comparisons on this family.

Section 227 supplies legal words in this nested-coset family satisfying the registered weighted spectral, AL3, and quasiuniform selection properties. Since d(N)->infinity, those properties alone do not imply a uniform O(B) worst-case upper. The conclusion does not exclude the unconstrained lex-first word, other words selected with additional temporal conditions, or any possible optimal Shellsort schedule. The final matching complexity remains open.

The proof uses exact discrete counting, extended-core transport, localized energy transport, and finite locality. Newly added parts have not been Lean verified. Independent finite audits check the local interfaces and faithful trajectories; the growing-d theorem above follows from the uniform algebraic conditions, not finite-data extrapolation.
