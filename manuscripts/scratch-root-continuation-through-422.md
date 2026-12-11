# Root continuation through section422

2026-10-14. Supersedes through421 as the registration checkpoint.
Main worst-case matching moves/comparisons over all legal fixed words is
still the priority. Secondary user direction remains uniform-random-input
expected TOTAL O(N log N), including moves, comparisons and scans. Both
questions are OPEN and the goal is ACTIVE. Work alone; no concrete Lean
source or high-school guides. New derivations are not Lean-verified.

## Frozen state

- Main through422, ledger273; README and roadmap synchronized.
- Safe aggregate scratch-root-sections-174-422-audit.json has826 paired
  unique formula tags,904 matching hashes, no controls or mismatches.
- Registrations through422 succeeded; never rerun registration scripts.
- Registered notes, verifiers, audits and labs are frozen. Safe aggregate
  command: python verify_registered_sections_root.py. Standalone
  verifiers may overwrite their audit JSON; do not routinely rerun them.
- No423 registered and no live process.

##422: paid acquisition + shared Apéry closure

Frozen files:
- scratch-root-paid-consecutive-semigroup-closure-package.md
- verify_root_paid_consecutive_semigroup_closure_package.py
- scratch-root-paid-consecutive-semigroup-closure-package-audit.json

For N=2H, H=tq, execute actual gaps q and q+1, then the missing
first-window basis. With S=<q,q+1>, section420 gives

    B={H+r:t+1<=r<=q-1}, b=max(q-1-t,0).

The exact compulsory scan package is

    P=(N-q)+(N-q-1)+sum_(r=t+1)^(q-1)(N-H-r)
     =4tq-2q-1+b*tq-b*(t+q)/2.

The q and q+1 passes can incur extra long-chain comparisons; P is their
mandatory scan component. Basis comparisons are exact at N=2H because
their chains have at most two entries. If t>=q-1 the pair's additive
closure already holds the complete [H,2H) generic band, but this does not
sort the whole array or pay earlier/later scales.

For N>2H, if the entry holds **every** older gap g>=2H (the full span
barrier condition), basis passes are matchings and

    C_package <=(N-q)+(N-q-1)+floor(N/2)b
                 +sum_(r=t+1)^(q-1)(N-H-r).

The q/q+1 move and extra comparison costs remain unbounded here unless a
separate matching entry theorem is supplied. Holding only 2H is not the
span-barrier premise.

Audit: q<=32,t<=32 gives992 parameter pairs with exact basis/symbolic/
literal checks; 77 rectangular all-older-held entries and343 basis passes
check the matching upper. The all-size result is the exact section420
basis theorem plus arithmetic summation.

## Carry-forward research boundary

This is a paid generic closure component, not an unrestricted schedule
lower or a full sorting upper. It improves cross-scale accounting by
sharing obligations through one semigroup and charging the pair that
creates it. Prefix acquisition, actual rank/residue traffic and schedule
compatibility remain open. Section421 still forbids replacing the true
uniform-input pushforward law by a uniform image after a cheap prefix.
Sections417--420 remain in force: numeric residue density can be inert,
profile-specific repairs do not become generic, and omitted Apéry holes
have fixed-point witnesses.

Next main target: combine paid semigroup acquisition with a real same-input
depletion/transport bound across consecutive scales, while preserving
deterministic all-input word selection and comparison transfer. Do not
sum independent rank maxima or treat WORD mean as an ALL-input theorem.
