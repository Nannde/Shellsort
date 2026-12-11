# A complete large-radix word with exact finite joint kernels: the full resource calculation

2026-10-27. Concrete growing-family attempt, using the existing RG coarse
grid and the new SP joint kernel. This proves a legal complete all-input
word and accounts for every macro, but its current uniform bound does
NOT meet PST's logarithmic saving. The exact-loop analysis below is
retained to prevent a false division by log²B after kernel replacement.
No old verifier, registration, goal or shared index is changed.

## GK1. The actual family and chronological dependencies

For any prescribed integer B>=2 and original lengthN, letJ=floor(log_B(N-1)).
For s=J down0, request the anchorB^s followed by B^s+B^j forj=s-1 down0,
omitting only globally vacuous gaps. This is RG's actual word.
Every targetg has genuinely held Bg,(B+1)g at its request entry:

    B(B^s+B^j)=B^(s+1)+B^(j+1),
    (B+1)(B^s+B^j)
       =(B^(s+1)+B^j)+(B^s+B^(j+1)).

The first term is from a completed earlier row, the second from this
row's already completed higherj. Topj uses a positive held anchor.
An anchor's two parents are the preceding anchor and preceding-row seed.
The initial parents are truly vacuous. No future generator is used.

Replace EVERY requested directg-pass by one fixed global multiplied
kernelgU_B. Choose U_B containing1, so it sorts each ACTUAL original
g-runner completely at all lengths. Its endpoint is EXACTLY directg-sort.
Thus induction preserves all preceding real parent orders above, for
every original input and for uneven runner lengths. The last anchor1
macro sorts the entire original array. This is an actual finite fixed
word, with all kernel passes and scans executed.

## GK2. The true conditional local Gaussian scale is B², not B

At a target's actual entry, each g-runner's rank-standardized ordinary
input holds B andB+1. The single-factor MDR bound with H=B, radixB,
and heldg_basis=B+1 gives the ALL-theta intrinsic Gaussian proxy

    sigma_B²=((B²-1)*((B+1)²-1))/12
             =Theta(B^4).                             GK1

This conditional class and scale are real at every target call. The
same certificate applies separately to each normalized runner length,
so summing their SP bounds givesN times a common per-key cost. Alternatively
one may use SP9's collective runner normalization from any sharper true
global entrance certificate; no such sharper uniform bound is assumed
in this calculation.

Set R_B=ceil[sigma_B sqrt(4ln(sigma_B+2))] and prescribe m_B>16R_B.
Let w_(m_B) be ANY true ordinary all-input finite sorter with uniform
TOTAL certificateF(m_B). SP7/SP9 yields one canonical U_B whose full
joint actual macro price is

    TOTAL_(gU_B)<=N[F(m_B)/(m_B-16R_B)+C].              GK2

All old global orders survive the actual complete passes. No hypothetical
shorter g-runner array or separate best input is substituted. W alone
is pointwise no larger than the directg-sort; comparisons/scans use
GK2's joint certificate, not move domination.

## GK3. Entire word cost, with the missing logarithms restored

There are at most(J+1)(J+2)/2 target macros. Hence the REAL complete
word has the honest uniform upper

    TOTAL(N)<= N (J+1)(J+2)/2
                 *[F(m_B)/(m_B-16R_B)+C].              GK3

The actual scans are also explicitly those of the concatenated global
gU_B words, namely sum_(targets g,u inU_B)(N-gu)_+. One may delete
already held repeated full passes to save scans; GK3 does not assume
an asymptotic saving from such overlaps without proving their support.

Taking a finite Pratt source hasF(m_B)/m_B=O(log²m_B). Even withm_B/R_B
slowly tending to infinity,

    logm_B=2logB+O(loglogB),

because the TRUE variance scale in GK1 isB². Thus each macro costs
O(Nlog²B), cancelling the outer O(log²N/log²B) count, and GK3 gives
only O(Nlog²N). A literal target has the older O(NB²) bound and gives
the worse O(NB² log²N/log²B) estimate. The large-radix fewer-cell
count alone cannot be cited as a loglog saving.

Using a hypothetically better TRUE finite kernelF would legitimately
propagate its density through GK3. But no new rate forF has been
constructed by this family, and choosingF to have the desired unknown
asymptotic rate would make the argument circular. In particular the
family is not a proof of PST's required paid soft compression prefix.

## GK4. What a noncircular improvement here would need

An improved argument could exploit the ACTUAL shared earlier-row history
to replace the whole Fix(B,B+1) worst-case variance by a substantially
smaller per-call concentration, or prove a joint price for a complete
row that avoids independent local worst-case kernels. Its comparison
and scan sum must be paid on that same actual history. Neither follows
from merely observing that the previous row was completed.

The fresh SP9 checker already verifies the exact multiplied-kernel
endpoint and fee decomposition in40318 ordinary original histories.
No new giant grid is materialized as purported asymptotic evidence.
A separate temporary base-B reversal probe was used only to calibrate
the candidate's behavior, not to assert a theorem or an optimum.

This growing-family attempt provides an exact legal plug-in word and
the full honest price formulaGK3, but does not yield the desired
uniform loglog saving from the presently proved certificates. The
new useful component is the SP9 finite joint kernel; the old coarse
family itself is explicitly not relabeled as a new asymptotic result.
