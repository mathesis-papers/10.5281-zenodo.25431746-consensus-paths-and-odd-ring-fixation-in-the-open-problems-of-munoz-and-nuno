Consensus paths and odd-ring fixation in the open problems of Muñoz and Nuño
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0. The bibliography is inline.
The linked Lean theorem establishes the support, consensus reachability
and closed classes at p=1. The note gives written proofs of the distance
bounds, rule 150 consequence, dual edge, relaxation and interval laws.

Run python3 check.py with Python 3.9 or later and assertions enabled.
For each length 3 through 14 the program constructs the two transition
graphs at p=1 and p=0, with 0<r<1. Reverse breadth-first search gives
the shortest distances to the set of constant states. It checks the
all-tie classes, the consensus rows, equality of the distance functions,
the upper bound and the lower-bound examples.

At r=1 the second test enumerates each nonconstant interval width up to
rotation on odd rings of lengths 3 through 31. At p=1/5, 1/2 and 7/10
it computes the four boundary outcomes directly from the neighbour rule
and verifies interval preservation, transition probabilities, the harmonic
equations and the one-defect formula with exact rational arithmetic.
