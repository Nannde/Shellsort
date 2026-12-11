# One rank stream through an actual multi-residue matching history

2026-10-27, root parallel research on shared prefix/transport accounting.
Unregistered, not Lean verified. This specializes the existing section306
marked-rank accounting and retained-order cutoff representation to a local
flux pipeline. It is a reusable exact interface, not a new complexity bound.

Fix ONE ordinary input of length N genuinely H-sorted. Fix any actual suffix
of complete g-passes which are matching on this history. The suffix may use
different residues modulo H; it preserves H-order at each pass endpoint.
All costs of obtaining this entrance must be paid separately on the same
original history. No periodicity, uniform chain lengths or coprimality is
assumed.

At one numerical threshold let t_u be the number of LOW keys in residue u
modulo H, 0<=u<H. Write g=qH+r,0<=r<H. Its inverted binary g-edges from
residue u are exactly the indices k satisfying

    t_u <= k < t_v-q-c_u,
    v=(u+r) mod H, c_u=floor((u+r)/H).

Consequently their count is

    f_u(t)=max(0,t_v-t_u-q-c_u),
    t'_u=t_u+f_u(t)-f_(u-r mod H)(t).                 HP1

Finite capacities are already respected: the target LOW site's existence
implies the smaller source site exists. Because the ordinary pass is a
matching, its threshold projection has no binary cascade, so these entry
inversions are precisely its successful threshold swaps. HP1 is the actual
complete-pass output cutoff, not a frozen-background relaxation.

Read the ORIGINAL input keys in increasing numerical rank. At one stage,
the next rank arrives in one residue k, incrementing t_k by1. Only f_k and
f_(k-r) can change. A positive change corresponds to this marker moving left
as the smaller key; a negative change corresponds to its moving right as
the larger key. They cannot both occur on an actual ordinary matching
history: that would require two successes involving the same ordinary key.
The flux change is therefore0, +e_u or -e_u, with coincident indices handled
once (in particular r=0 causes no fictitious pair of updates).

Updating HP1 gives exactly ONE output residue increment. Feed this increment
into the next stage. This retains the same ordinary rank path through every
stage, including every intervening residue. It never independently maximizes
different thresholds or supplies a new source array at a later pass.

Each negative flux change costs one ordinary successful shift, charged to
its larger endpoint rank. If that marker's source site is

    i=k+H*t_k(before increment),

the same success is a runner-root arrival iff i<g. Thus every stage's exact
actual costs are

    W_g = total negative flux changes,
    C_g = W_g+(N-g)_+ - negative changes with i<g,
    scans_g=(N-g)_+.                                  HP2

This uses the actual insertion root correction; binary swap counts alone
would weight a fine success by its rank span and would not give W_g.

Every flux coordinate starts and ends at0 over the complete numerical rank
stream. Therefore another exact representation of ordinary moves is

    W_suffix = (1/2) sum_(stages,u) TV_rank(f_(stage,u)).    HP3

TV here means variation ALONG THE SAME RANK STREAM in each actual stage.
It does not telescope for free between different residue stages, and no
uniform small bound on this total variation is asserted.

The pipeline has H counts and H flux values per stage. Each rank-stage
update touches at most two flux coordinates and outputs one new marker
site. It produces every complete-stage ordinary endpoint if requested.
This avoids explicit proof-network comparator expansion when testing
joint rank/residue hypotheses. It does not accelerate or alter the
executed Shellsort algorithm; scans remain fully charged.

Fresh implementation `scratch_root_oct27_matching_height_pipeline.py`
checks11338 ordinary small H-sorted histories (230822rank-stage updates)
against independent literal complete insertion. It also pays every
zero-residue Gray prefix before checking42 real mixed-residue bands
through N256:743passes,112937updates,3001moves,74402comparisons and71877
scans. Their paid prefixes separately cost6677moves,31778comparisons and
26747scans. All complete endpoints and cost triples agree. No old audit
or registered verifier was rerun.

This interface is now available to the parallel geometry/construction
routes. The mathematical work still needed is a whole-history bound or
legal construction controlling HP3 jointly with acquisition and scans.
An exact implementation of an existing marked-rank principle is not by
itself evidence of a new optimal asymptotic order.
