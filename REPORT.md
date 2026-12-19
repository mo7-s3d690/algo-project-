# Sorting Lab: one-page report

**Team:** _(fill in names and who owns which algorithm: Insertion __, Merge __, Quick __, Counting __)_

## What we found

We sorted the same arrays (sorted, reversed, random, seed 42) with four algorithms at n = 10, 100 and 1000 and counted comparisons. Counting sort makes no comparisons, so we counted its basic steps instead. Every measured count follows the growth the sections predict (`python benchmark.py`, counts table; the visualizer gives the same numbers).

| Algorithm | Sorted | Reversed | Random | Predicted |
|---|---|---|---|---|
| Insertion sort, n = 1000 | 999 | 499,500 | 241,840 | n − 1 · n(n−1)/2 · about n(n−1)/4 |
| Merge sort, n = 1000 | 4,932 | 5,044 | 8,694 | at most n⌈log₂n⌉ − 2^⌈log₂n⌉ + 1 = 8,977 |
| Quick sort (pivot = first), n = 1000 | 500,499 | 500,499 | 11,789 | n(n+1)/2 − 1 on sorted or reversed · about 2n ln n on random |
| Counting sort, n = 1000 | 3,000 steps | 3,000 steps | 3,000 steps | 2n + k |

- **Insertion sort** hits its formulas exactly: n − 1 on sorted input (Θ(n)) and n(n−1)/2 on reversed input (Θ(n²)). Random input lands near the middle, n(n−1)/4.
- **Merge sort** is Θ(n log n) for every input kind (T(n) = 2T(n/2) + Θ(n)). It is the only comparison sort here whose cost does not depend on the input order. Sorted and reversed differ by about 2%.
- **Quick sort** with the first element as pivot is the slow case on sorted *and* reversed input: the pivot is always the smallest or the largest item, so one side is empty every time. That gives n(n+1)/2 − 1 comparisons, Θ(n²): 500,499 at n = 1000, about 42× the random-input cost of 11,789. On random input it behaves like Θ(n log n).
- **Counting sort** costs 2n + k steps (count loop n, running sum k, output loop n), Θ(n + k), with no comparisons.

## Which algorithm we would pick

| Input | Pick | Why |
|---|---|---|
| Sorted (or almost sorted) | **Insertion sort** | Only n − 1 comparisons, no extra memory. Quick sort with a first-element pivot is the worst choice here. |
| Reversed | **Merge sort** | Insertion sort needs n(n−1)/2 and quick sort is quadratic. Merge sort still costs about n log n. |
| Random | **Merge sort** (quick sort if memory is tight) | Fewest comparisons at n = 1000 (8,694 vs 11,789 for quick sort) and a guaranteed Θ(n log n). Quick sort is close and works in place, but has no guarantee with a first-element pivot. |
| Small integers with a small range k | **Counting sort** | 2n + k steps beat every comparison sort once k is O(n). |

## When counting sort is a bad choice

Its cost depends on the value range k, not only on n. Sorting `[1, 10000000]` (two items) needs a count array of 10⁷ entries and about 10⁷ steps, while insertion sort needs a single comparison. It also cannot sort values that are not small integers (names, decimals) without a mapping. Use it only when k is not much larger than n.

## Limits of our measurements

Random input uses a single seed, so the random rows are one sample, not an average. Counts, not running time, are what we compared, and they ignore memory moves (merge sort copies arrays, insertion sort shifts items).
