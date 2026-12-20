### Basic questions asked in Interviews

### My own Q/A session

n (input size) Acceptable complexity Typical approach
n ≤ 10 O(n!) Permutations, brute-force backtracking
n ≤ 20 O(2^n), O(n * 2^n) Subsets, bitmask DP
n ≤ 500 O(n^3) Floyd-Warshall, interval DP
n ≤ 5,000 O(n^2) 2D DP (LCS, edit distance), pair loops
n ≤ 10^5 O(n log n) Sorting, heap, binary search, segment tree
n ≤ 10^6 to 10^7 O(n) Hash map, two pointers, prefix sums, stack
n ≤ 10^9 or more O(log n) or O(1) Binary search, math, bit tricks
Rule of thumb for Python: about 10^7 simple operations per second. Aim for at most ~10^7 basic steps in
a test.