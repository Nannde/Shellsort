# External-model boundary: Goodrich randomized Shellsort is outside the target class

2026-10-29. Goodrich, "Randomized Shellsort: A Simple Data-Oblivious Sorting
Algorithm," JACM 58 (2011), DOI 10.1145/2049697.2049701, describes an
O(n log n) data-oblivious randomized algorithm with very high probability of
sorting. Primary source: https://ics.uci.edu/~goodrich/pubs/J-75.pdf .

The paper explicitly differs from standard complete-insertion Shellsort:
its offset values are powers of two, but each offset iteration uses random
permutations/matchings between adjacent regions and region compare-exchange
operations. It then uses shaker/Pratt-style postprocessing. The random
matching operations are not complete insertion passes on fixed integer gaps.

Therefore this result does not provide a schedule in the present objective's
class (input-independent fixed gap words, arbitrary order/repetition, and
standard complete-insertion passes). It is useful literature context for the
separate randomized relaxation, but it must not be cited as a deterministic
or standard-gap O(n log n) solution here.
