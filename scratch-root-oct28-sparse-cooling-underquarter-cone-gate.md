# The one-field carry-cone architecture cannot extend below theta=1/4

2026-10-28, solo continuation. This is a structural limitation of the
PB/AO single coefficient-field construction. It is not a lower bound for
all Shellsort schedules and does not prove that theta<1/4 cooling is
impossible.

At a stage with anchor H, next anchor h=H/R, radix B, and adjacent digit
places d,Bd, the construction requires

    U_j in [H+2d,2H],
    beta_j in [h+2d,2h],
    B beta_j >= U_(j+1).                         UG1

The first two bounds are the exact endpoint ranges in the mixed-radix
inversion calculation. The third is the carry-cone condition making all
positive carries nonnegative, and is what lets all within-row offset
orders share one inversion list.

Since U_(j+1) may be as large as 2H while beta_j<=2h=2H/R, a uniform
cone over the legal coefficient interval requires

    B(2H/R) >= 2H,
    hence R <= B.                              UG2

The existing AO proof uses the stronger convenient sufficient condition
R<=B/2 to handle the partial/top digit. When R>B, UG2 is already
impossible for the endpoint choice U_(j+1)=2H: no retuning of beta inside
its legal next-stage interval can make every carry coefficient nonnegative.

For the production rule

    B=2^floor(theta log_2 h),
    m=ceil(h/floor(theta log_2 h)),
    R=2^floor(log_2(sqrt(m)/(8B))),

the floor factors give

    R/B = Theta(h^(1/2-2theta)/sqrt(log h)).

Hence R/B tends to infinity for every fixed theta<1/4. The PB/AO
single-field architecture cannot supply a uniform all-carry cone in that
range. This prevents silently extending SW6 by changing constants.

The obstruction does not cover a source with temporary coefficient-range
violations, a construction that charges negative carries to anchor moves,
a multi-field phase coupling, or a different schedule. The rigorous
sparse-cooling exclusion remains theta in [1/4,1/2); theta below one
quarter requires a new cross-stage transport argument.
