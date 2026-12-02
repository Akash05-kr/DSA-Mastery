# Source Corrections Log

Total documented source corrections across all 432 entries: **405** (176 migrated from `#1–#86` + 229 newly documented across `#87–#432`).

| ID | Problem | Source Issue & Correction |
|---:|---|---|
| #2 | Reverse a Number | Source uses `int rev`. For `n = 1534236469` the reversed value is 9646324351, which overflows `int` (undefined behaviour). Fixed with a `long long` accumulator, plus an overflow-checked 32-bit variant. |
| #3 | Check Palindrome (Number) | Source returns `true` for `-121` (the reverse of -121 is also -121). Added `if (n < 0) return false`. |
| #3 | Check Palindrome (Number) | Source uses `int rev`, which overflows for large inputs like 2147483647. Replaced with `long long`. |
| #4 | GCD or HCF | Function renamed from `gcd` to `gcdEuclid` to avoid ambiguity with `std::gcd` under `using namespace std` (C++17). |
| #4 | GCD or HCF | Source loop already correct; added `long long`, absolute values and zero handling. |
| #5 | Armstrong Numbers | Source: `digits = log10(n) + 1` casts `log10(0) = -inf` to `int` for `n = 0`, which is undefined behaviour in the standard (when tested with glibc it still happened to return the right answer, true). |
| #5 | Armstrong Numbers | Source: `sum += pow(d, digits)` converts a `double` to `int` by truncation. **Tested:** with glibc the source gave no wrong answer for any n in [1, 20,000,000] and `pow(d, k)` was exact for all digits 0-9 and k up to 10, so this is a **portability risk, not an observed failure**: the standard does not promise exact results, and some other platforms/compilers return values like 124.99999. Replaced with integer arithmetic to be safe everywhere. |
| #5 | Armstrong Numbers | Source used `int sum`; 10-digit inputs can overflow it (9^10 x 10 is about 3.5e10). Replaced with `long long`. |
| #6 | Print All Divisors | Source states the output is `1 2 3 4 6 12` but its code prints `1 12 2 6 3 4` (partner printed immediately). The corrected code collects small and large divisors separately so the output really is ascending. |
| #6 | Print All Divisors | Source loop variable is `int`; `i * i` overflows for n close to INT_MAX. Used `long long`. |
| #7 | Check for Prime | Source uses `int i` with `i * i <= n`. For n = 2147483647 the product overflows at i = 46341 (undefined behaviour). Switched to `long long`. |
| #8 | Understand Recursion by Print Something N Times | Source base case is `n == 0`; a negative N would never reach it. Changed to `n <= 0`. |
| #9 | Print Name N Times Using Recursion | Source hard-codes the name "Rahul"; the function now takes the name as a parameter (behaviour otherwise identical). |
| #12 | Sum of First N Numbers | Source returns `int`; the sum overflows `int` for N above about 65,535. Changed to `long long`. |
| #13 | Factorial of N Numbers | Source returns `int`: overflows from 13! onward. Changed to `long long` (valid up to 20!). |
| #14 | Reverse an Array | Source calls `reverseArray(arr, 0, arr.size() - 1)`; the unsigned subtraction is converted to int implicitly. Added an explicit `(int)` cast for clarity and safety on empty input. |
| #15 | Check if a String is Palindrome or Not | Source passes `s.size() - 1` (unsigned); added an explicit `(int)` cast so an empty string cleanly yields -1. |
| #16 | Fibonacci Number | Source returns `int`: F(47) and above overflow `int`. Changed to `long long` (valid up to F(90)). |
| #16 | Fibonacci Number | Source states time complexity O(2^N); the tight bound is O(phi^N) with phi about 1.618 (both are exponential; 2^N is a safe upper bound). |
| #17 | Hashing Theory | Source prints the map in `unordered_map` iteration order and shows the example output as 1, 2, 3; that order is not guaranteed. Output now follows first-occurrence order. |
| #18 | Counting Frequencies of Array Elements | Source iterates the `unordered_map` directly, which prints in an unspecified order (its example shows 10, 5, 15 which is not guaranteed). The code now prints in first-occurrence order. |
| #18 | Counting Frequencies of Array Elements | Source uses a fixed `int arr[]` with a hard-coded `n`; rewritten with `vector<int>` and a function so it can be reused. |
| #19 | Find the Highest / Lowest Frequency Element | Source: ties are resolved by `unordered_map` iteration order, which is unspecified, so the answer can vary between compilers. Added the tie rule "smaller value wins". |
| #19 | Find the Highest / Lowest Frequency Element | Source hard-codes the array; rewritten as a reusable function over `vector<int>` and documented the non-empty precondition. |
| #20 | Selection Sort | Source complexity section says "Best (already sorted): O(n)". That is **incorrect** for selection sort: the inner scan runs in full even on sorted input, so the best case is O(n^2). The source's own comparison table (page 26) lists O(n^2) for the best case, contradicting its earlier text. The handbook uses O(n^2). |
| #23 | Merge Sort | Function names `merge` and `partition` (used in the source) clash with `std::merge` / `std::partition` when `using namespace std;` is active. Renamed to `mergeHalves` (here) and `lomutoPartition` (Quick Sort). |
| #24 | Recursive Bubble Sort | Source base case is `if (n == 1) return;`. For an empty vector `n = 0`, so the recursion never stops (stack overflow). Changed to `n <= 1`. |
| #24 | Recursive Bubble Sort | Source lists space as O(n) due to the recursion stack, which is correct (depth n). |
| #26 | Quick Sort | Source function name `partition` clashes with `std::partition` under `using namespace std;`. Renamed to `lomutoPartition`. |
| #26 | Quick Sort | Source claims the worst case needs "an already sorted array with a bad pivot choice". Precisely: with the last element as the pivot, any sorted or reverse-sorted array is the worst case, and so is an array of all equal elements when the partition uses `<=`. |
| #26 | Quick Sort | Recursion depth in the worst case is O(N), not O(log N); the source's space claim holds only on average. |
| #27 | Find the Largest Element in an Array | Source Approach 1 sorts the caller's array in place (a side effect the example output hides). The handbook version sorts a copy. |
| #27 | Find the Largest Element in an Array | Both source versions silently read out of bounds on an empty array. Documented as a precondition (non-empty). |
| #27 | Find the Largest Element in an Array | Source Approach 2 starts the loop at `i = 0` (one redundant comparison) and names a variable `max`, shadowing `std::max`. |
| #28 | Find Second Smallest and Second Largest Element in an Array | **Tested:** source Approach 1 (sorting) gives `Second largest is 7` for `[1, 2, 4, 5, 7, 7]` (should be 5) because it uses `arr[n-2]` without removing duplicates; the source text notes the issue but the code does not fix it. |
| #28 | Find Second Smallest and Second Largest Element in an Array | **Tested:** with `n = 1` the source prints `-1 -1` and then continues to `arr[1]` (AddressSanitizer: stack-buffer-overflow). The `if (n == 0 \|\| n == 1)` check has no `return`. Approach 2 contains the identical check (by reading the code; only Approach 1 was run). |
| #28 | Find Second Smallest and Second Largest Element in an Array | **Tested:** source Approach 3 returns `INT_MIN` for the second largest of `[3, 3]` instead of -1 (the sentinel leaks). Approach 2 initialises its sentinels the same way, so by reading the code it prints `INT_MAX` / `INT_MIN` for all-equal input (not run separately). All three versions here return -1 via a `long long` sentinel. |
| #29 | Check if an Array is Sorted | No logic errors found. The source uses C arrays and mixes `printf` with `<bits/stdc++.h>`; rewritten with `vector<int>` and `cout`. |
| #30 | Remove Duplicates In-Place from a Sorted Array | Source dry run skips `j = 6` and `j = 8` and shows blanks (`_`) for slots that actually keep their old values. The dry run here is complete and shows the real array. |
| #30 | Remove Duplicates In-Place from a Sorted Array | Source loop compares `int j` with `nums.size()` (signed/unsigned warning); cast added. |
| #31 | Left Rotate the Array by One | Source uses `int temp[n]` (variable-length array, not standard C++) and reads `arr[0]` even when `n = 0`. Replaced with `vector` and a size guard. |
| #31 | Left Rotate the Array by One | Both source functions print the result inside the function; here the function rotates in place and `main` prints. |
| #32 | Rotate Array by K Elements | **Tested:** source Method B (reversal) does not normalise `k`. For `n = 7`, `k = 9` the call `Reverse(arr, n - k, n - 1)` starts at index -2 and AddressSanitizer reports a stack-buffer-overflow. Added `k %= n` and an empty-array guard. |
| #32 | Rotate Array by K Elements | Source Method A normalises `k` but then has a dead check `if (k > n) return;` and uses variable-length arrays (`int temp[k]`, which is also zero-length when `k = 0`). Replaced with `vector` and an explicit `k == 0` return. |
| #32 | Rotate Array by K Elements | Source description of Method B mentions two equivalent orders; both work, this handbook uses (n-k, k, all) for right and (k, n-k, all) for left. |
| #33 | Move All Zeros to the End of the Array | No logic errors found. Loops compare `int` with `size()` in the source (signed/unsigned warnings under `-Wextra`); rewritten with `(int)size()`. |
| #33 | Move All Zeros to the End of the Array | The Approach 1 source returns a copy of the array; here the function works in place and `main` prints. |
| #34 | Linear Search | The source version is written in **C** (`#include <stdio.h>`, `printf`). The handbook uses C++17 (`vector`, `cout`); the algorithm is unchanged and also compiles as C with trivial edits. |
| #35 | Union of Two Sorted Arrays | **Tested:** in the source two-pointer code the leftover loops use `if (Union.back() != arr1[i])` without checking `Union.empty()`. With `arr1 = {1, 2}` and `arr2` empty the first loop never runs and `back()` is called on an empty vector (libstdc++ assertion failure / undefined behaviour). By reading the code, the `arr2` leftover loop has the same flaw when `arr1` is empty and `arr2` is not (this case was not run separately). Fixed by one shared `add` helper. |
| #35 | Union of Two Sorted Arrays | Source space note "O(1) if the output is not counted" is correct for the two-pointer version; the map/set versions need O(n + m) for the container itself. |
| #35 | Union of Two Sorted Arrays | Source shows map and set as two separate approaches; both are included in one program here. |
| #36 | Intersection of Two Sorted Arrays | Source heading for this section has no number (it follows #9 Union). Counted as its own entry (#36 in the inventory). |
| #36 | Intersection of Two Sorted Arrays | Source text is partly in Hinglish ("visited array ke saath", "output ke alawa"); translated. |
| #36 | Intersection of Two Sorted Arrays | No logic errors found: both brute-force variants and both two-pointer variants matched the expected results in all tests. Index types changed from `int` to `size_t` consistently to avoid signed/unsigned warnings. |
| #37 | Find the Missing Number in an Array | **Tested:** the source sum version computes `int sum = (N * (N + 1)) / 2;` which overflows for `N = 100000` (UndefinedBehaviorSanitizer: signed integer overflow `100000 * 100001`). Using `long long` and widening before the multiplication fixes it. |
| #37 | Find the Missing Number in an Array | The source hash version declares `int hash[N + 1] = {0};` (variable-length array, not standard C++); replaced with `vector<int>`. |
| #37 | Find the Missing Number in an Array | Source loops `for (j = 0; j < N - 1; j++)` rely on the array size being exactly N-1; the handbook iterates over the actual vector. |
| #38 | Count Maximum Consecutive One's in the Array | No logic errors found. The source loop compares `int i` with `nums.size()` (signed/unsigned warning); a range-for loop is used instead. Hinglish intuition translated. |
| #39 | Find the Number That Appears Once, and the Other Numbers Twice | **Tested:** source Approach 2 (hash array) with `[-3, 5, -3]` reads/writes `hash[-3]`: AddressSanitizer reports a heap-buffer-overflow. The approach needs non-negative values (documented, and only non-negative tests are run for it here). |
| #39 | Find the Number That Appears Once, and the Other Numbers Twice | Source Approach 3 is titled "Using unordered_map" but the code uses `map<int,int>`, so the complexity is O(N log M), not O(N) average. Both the code and the claim are stated correctly here. |
| #39 | Find the Number That Appears Once, and the Other Numbers Twice | The source's "this line will never execute" comments apply only to valid input. |
| #40 | Longest Subarray with Given Sum K (Positives) | Source sliding window starts with `long long sum = a[0];`, which reads out of bounds for an empty array. The equivalent loop here starts from 0. |
| #40 | Longest Subarray with Given Sum K (Positives) | Source Approach 3 stores prefix sums in a `map`, so the time is O(N log N); the source acknowledges that `unordered_map` gives O(N) average. Both statements are kept. |
| #40 | Longest Subarray with Given Sum K (Positives) | Source repeats the line "Space Complexity: O(1)" twice after the sliding window; harmless duplication. |
| #41 | Longest Subarray with Sum K (Positives and Negatives) | Source uses `int s`, `int sum` and `int k`; large values overflow. Replaced with `long long`. |
| #41 | Longest Subarray with Sum K (Positives and Negatives) | Source text is partly Hinglish ("Brute force se thoda behtar" = "a little better than brute force"); translated. |
| #41 | Longest Subarray with Sum K (Positives and Negatives) | Source Approach 3 uses `map`, so it is O(N log N); the source notes that `unordered_map` gives O(N) average. |
| #42 | Two Sum: Check if a Pair with a Given Sum Exists | **Tested:** with `int` arithmetic the brute force on `[-2000000000, -2000000000, 294967296]`, target 294967296 returns YES although no pair adds up to the target (the sum of the first two wraps around to exactly 294967296; signed overflow is undefined behaviour, but this is what happens here). The hash version's `target - num` also overflows for `[-2000000000, 7]`, target 2000000000 (UBSan: `2000000000 - -2000000000`). Everything is computed in `long long` here. |
| #42 | Two Sum: Check if a Pair with a Given Sum Exists | The source's two-pointer version sorts the caller's array in place, so the original positions are lost; the handbook sorts a copy (or (value, index) pairs). |
| #42 | Two Sum: Check if a Pair with a Given Sum Exists | Source main prints "variant 1" for both the brute-force and the two-pointer versions; only labels, not logic. |
| #43 | Sort an Array of 0s, 1s and 2s | **Tested:** the source Dutch National Flag code contains `Mid++;` (capital M). g++ reports `error: 'Mid' was not declared in this scope`. Fixed to `mid++`. |
| #43 | Sort an Array of 0s, 1s and 2s | Source Approach 1 (library sort) has only a text description and no code; code added here. |
| #43 | Sort an Array of 0s, 1s and 2s | The counting version's `else` branch counts any value other than 0/1 as a 2; the 0/1/2 guarantee is therefore a precondition. |
| #44 | Find the Majority Element That Occurs More Than N/2 Times | Source Boyer-Moore declares `int el;` uninitialised; it is harmless there only because `el` is not read for an empty array. Initialised to 0 here. |
| #44 | Find the Majority Element That Occurs More Than N/2 Times | Source returns -1 for "no majority"; this is ambiguous if -1 can be an element (documented). |
| #44 | Find the Majority Element That Occurs More Than N/2 Times | Source passes the vector by value (`vector<int> v`), copying it; passed by `const&` here. |
| #45 | Kadane's Algorithm: Maximum Subarray Sum | Source brute-force and improved versions use `int` sums and `INT_MIN`; sums above 2^31 overflow. Rewritten with `long long`. |
| #45 | Kadane's Algorithm: Maximum Subarray Sum | Source Kadane uses `LONG_MIN`, which is only 32-bit on LLP64 platforms such as Windows (not tested here, standard platform difference); `LLONG_MIN` is correct everywhere. |
| #45 | Kadane's Algorithm: Maximum Subarray Sum | **Tested:** the source's "print the subarray" code ends with `cout << "]n";`, a typo for `"]\n"`: it prints a literal `n` after the bracket instead of a newline (confirmed with `od -c`). |
| #45 | Kadane's Algorithm: Maximum Subarray Sum | The source has no entry numbered 19: the "print the subarray" variant is inside entry 18 and is covered here. |
| #46 | Stock Buy and Sell | Source uses `int` for prices and profit with `INT_MAX`; differences of extreme values (for example INT_MAX - INT_MIN) overflow. Rewritten with `long long`. |
| #46 | Stock Buy and Sell | Source numbers this entry 20 and skips 19; the missing 19 is the "print the subarray" part of the Kadane entry (#45 here). |
| #47 | Rearrange Array Elements by Sign | **Tested:** source single-pass variant 2 puts 0 with the **positives** (`A[i] < 0` test) while variant 1 and the unequal-count code put 0 with the **negatives** (`A[i] > 0` test), contradicting the source note. On `[0, -1, 2, 3]` variant 1 prints `2 0 3 -1`; variant 2 indexes `ans[4]` of a 4-element vector (assertion failure). One rule (`x > 0`) is used here. |
| #47 | Rearrange Array Elements by Sign | Source loops compare `int i` with `pos.size()` (signed/unsigned warnings); `size_t` is used. |
| #47 | Rearrange Array Elements by Sign | Source variant 2 is only valid for equal counts; the source does not say so. Documented as a precondition. |
| #48 | next_permutation: Find the Next Lexicographically Greater Permutation | **Tested:** the source brute force fails on arrays with duplicates: for `[1, 1, 2]` it returns `[1, 1, 2]` instead of `[1, 2, 1]` (swap-based generation produces repeated permutations, so the entry after the first match is identical). A sort-unique step fixes it here. |
| #48 | next_permutation: Find the Next Lexicographically Greater Permutation | The source brute force and optimal code compare `int i` with `size()` (signed/unsigned warnings); casts are used here. |
| #48 | next_permutation: Find the Next Lexicographically Greater Permutation | Source Hinglish ("Recursion use karenge...") translated. The optimal algorithm in the source is correct. |
| #49 | Leaders in an Array | **Tested (by re-running the source's comparison):** the source's two approaches disagree on duplicates. Its brute force marks an element as a non-leader only if `arr[j] > arr[i]`, so for `[5, 5, 5]` it returns `[5, 5, 5]`; its optimal version tests `arr[i] > max` and returns `[5]`. The problem statement says "strictly greater than all elements to its right", so the brute force is changed to `>=` here and both approaches now return `[5]`. |
| #49 | Leaders in an Array | Source uses `int arr[n] = {...}` with a runtime `n` (not standard C++) and reads `arr[n-1]` when `n = 0`. Replaced with `vector` and an empty guard. |
| #49 | Leaders in an Array | Source states space O(N) "with no extra space being used": the O(N) is only for the answer list; auxiliary space is O(1). |
| #49 | Leaders in an Array | Source names a variable `max`, shadowing `std::max`. |
| #50 | Longest Consecutive Sequence in an Array | **Tested:** the source brute force returns **1** for an empty array (`longest = 1` is the initial value and there is no empty check; the sort and hash versions return 0). Fixed. |
| #50 | Longest Consecutive Sequence in an Array | **Tested:** the source hash-set version overflows on `[INT_MAX, INT_MAX - 1]`: UBSan reports `2147483647 + 1` cannot be represented in `int` (the brute force has the same `x + 1`; `it - 1` overflows at `INT_MIN`). `long long` is used here. |
| #50 | Longest Consecutive Sequence in an Array | The source sort version sorts the caller's array in place; a copy is sorted here. Hinglish text translated. |
| #51 | Set Matrix Zeroes | **Tested:** the -1 sentinel approach corrupts data when the matrix contains -1: `[[1,-1],[0,1]]` becomes `[[0,0],[0,0]]` instead of `[[0,-1],[0,0]]`. The source itself warns about the risk but its code has no guard. |
| #51 | Set Matrix Zeroes | The source marker-array approach declares `int row[n] = {0};` with a runtime `n` (variable-length array with an initializer, not standard C++); `vector` is used here. |
| #51 | Set Matrix Zeroes | The source's `main` prints `cout << "n"` (the letter n) where a newline is intended (visible in its printed code); the matrix is printed on one line here. |
| #51 | Set Matrix Zeroes | None of the three source functions guards an empty matrix (`matrix[0].size()` in `main`). |
| #52 | Rotate Image by 90 Degrees | The source's `main` prints `cout << "n"` instead of a newline (visible in the printed code); matrices are printed on one line here. |
| #52 | Rotate Image by 90 Degrees | The function is named `rotate`, close to `std::rotate`; renamed `rotateImage`/`rotateExtra`. |
| #52 | Rotate Image by 90 Degrees | Square matrices only; the source states "matrix" without saying so. |
| #53 | Spiral Traversal of a Matrix | **Tested:** the source reads `mat[0].size()` on an empty matrix (libstdc++ assertion failure). An empty-matrix guard is added. |
| #53 | Spiral Traversal of a Matrix | Source states "Space Complexity: O(n)" for the answer list; the list has n x m elements (O(n x m) output) and the auxiliary space is O(1). |
| #53 | Spiral Traversal of a Matrix | The source passes the matrix by value (a full copy); passed by `const&` here. |
| #54 | Count Subarrays with Sum Equal to K | Source brute-force and better versions use `int` for the sum and the count; `long long` is used here (the count itself reaches N(N+1)/2). |
| #54 | Count Subarrays with Sum Equal to K | Source uses `vector arr = {...}` (class template argument deduction, valid in C++17) and prints without a newline in places; behaviour unchanged. |
| #54 | Count Subarrays with Sum Equal to K | The source optimal version is correct (`freq[0] = 1`, `long long`). The statement "the sliding window works only for positive numbers" is also correct and is explained here. |
| #55 | Program to Generate Pascal's Triangle | The source labels these three as Approach 1/2/3, but they solve **different tasks** (whole triangle, one row, one element), so they are not alternatives for the same output; they are presented as three tasks with increasing efficiency. |
| #55 | Program to Generate Pascal's Triangle | **Computed:** with `int` entries the triangle overflows from numRows = 35 (`C(34,17)` = 2,333,606,220 > INT_MAX); `long long` is used here. For the nth-row formula, `val * (N - k)` stays below 2^63 only up to N = 62 (checked exactly in Python), so row 62 is the largest tested here. |
| #55 | Program to Generate Pascal's Triangle | The source comment for the row formula reads `C(n,k) = C(n,k-1) * (n-k)/k`; the correct recurrence is `(n-k+1)/k`. Its code is correct because it uses `N` where `n + 1` appears. |
| #55 | Program to Generate Pascal's Triangle | The source element function loops `c - 1` times although its stated complexity is `O(min(c, r-c))`; the symmetry `k = min(k, n-k)` is applied here. Its `main` prints without newlines. |
| #56 | Majority Elements (More Than N/3 Times) | **Tested, no bug found:** the source extended Boyer-Moore matched a map-based ground truth on 200,000 random arrays (values 0-4, length up to 11). |
| #56 | Majority Elements (More Than N/3 Times) | The source shows `11 33` for the brute force and `33 11` for the map approach (and the same input again for Boyer-Moore); the problem does not define an order, so results are sorted for display. |
| #56 | Majority Elements (More Than N/3 Times) | Source passes vectors by value in two versions (`vector<int> v`); passed by `const&` here. |
| #56 | Majority Elements (More Than N/3 Times) | The source's statement "Your map version is correct" is an editor's note, not part of the algorithm. |
| #57 | 3 Sum: Find Triplets That Add Up to Zero | **Tested:** the source brute force adds three `int`s: for `[INT_MAX, INT_MAX, 2]` the sum wraps to 0 and it reports a triplet where none exists (true answer: none). The source hash version computes `third = -(arr[i] + arr[j])` in `int` too (by reading the code; not run separately). `long long` is used here. |
| #57 | 3 Sum: Find Triplets That Add Up to Zero | The source optimal version sorts the caller's array in place and takes a separate `n` parameter; a sorted copy and `size()` are used here. |
| #57 | 3 Sum: Find Triplets That Add Up to Zero | The source describes its hash version as a "classic 2-sum"; its inner `set<int>` correctly holds only the elements between `i` and `j`. |
| #58 | 4 Sum: Find Quadruplets That Add Up to a Target | **Tested:** the source brute force and hash version write `long long sum = nums[i] + nums[j];`: the addition happens in `int` before widening, so it overflows (UBSan: `2000000000 + 2000000000`). Consequences observed with the source code: for `[2e9, 2e9, -2e9, -2e9]`, target 0 it finds **no** quadruple although one exists (a false negative), and for `[2e9, 2e9, 0, 0]`, target -294967296 it reports a quadruple that does not sum to the target (a false positive). The source's optimal version widens correctly (`long long sum = nums[i]; sum += nums[j]; ...`); all versions here widen first. |
| #58 | 4 Sum: Find Quadruplets That Add Up to a Target | The source optimal version sorts the caller's vector (taken by reference); a sorted copy is used here. |
| #59 | Length of the Longest Subarray with Zero Sum | **Tested:** the source uses `int` prefix sums. For `[2000000000, 2000000000, 294967296]` the true sum is 2^32, which wraps to 0, and the source returns 3 instead of 0 (signed overflow is undefined behaviour; this is the observed result here). `long long` is used. |
| #59 | Length of the Longest Subarray with Zero Sum | Source passes a C array and a separate `n` (`int A[], int n`); a `vector` is used here. Hinglish explanation translated. |
| #60 | Count the Number of Subarrays with Given XOR K | **Computed:** the source lists the four subarrays for `[4, 2, 2, 6, 4]`, K = 6 as `[4,2]`, `[2,2,6]`, `[6]` and `[2,6,4]` (while remarking "actually correct 4 are"). `[2, 6, 4]` has XOR 2^6^4 = 0, not 6. The correct four are `[4,2]`, `[4,2,2,6,4]` (the whole array), `[2,2,6]` and `[6]`. The count 4 and the code are right. |
| #60 | Count the Number of Subarrays with Given XOR K | The source passes the vector by value and counts with `int`; `const&` and `long long` are used here. Hinglish text translated. |
| #61 | Merge Overlapping Sub-intervals | The source brute force returns the merged groups in order of first appearance in the input (not sorted), unlike the sorted approach; the book sorts its output for display and says so. |
| #61 | Merge Overlapping Sub-intervals | The source optimal version is wrapped in a `class Solution` with a method named `merge`, sorts the caller's vector, and iterates `for (auto interval : intervals)` (copying each interval); a free function, a sorted copy and `const auto&` are used here. |
| #61 | Merge Overlapping Sub-intervals | Complexity check: the source brute force restarts its scan after every absorption; this does not make it worse than O(N^2) (each scan absorbs at least one interval or ends a group), so its stated bound is correct. |
| #62 | Merge Two Sorted Arrays Without Extra Space | The source heading says "Without Extra Space" but implements only the variant where `nums1` already has `n` spare slots (LeetCode 88). The classic two-array variant (no spare slots) is covered by the supplementary gap method. |
| #62 | Merge Two Sorted Arrays Without Extra Space | The source wraps the function in `class Solution` with a method named `merge` (which clashes in spirit with `std::merge`); a free function `mergeBack` is used. No logic errors found in the back-to-front merge. |
| #63 | Find the Repeating and Missing Numbers | **Computed:** the sum-of-squares method is exact only while `n(n+1)(2n+1)` fits in `long long`: that holds up to n = 1,664,510 and fails beyond (checked exactly in Python). The source does not mention the limit; the large test here uses n = 1,000,000, which is inside it. |
| #63 | Find the Repeating and Missing Numbers | The source frequency-array version declares `int hash[n + 1] = {0};` with a runtime `n` (variable-length array with an initializer, not standard C++); `vector` is used here. |
| #63 | Find the Repeating and Missing Numbers | The source calls the XOR approach "Can Ignore"; it is the only method here with no overflow limit, so it is kept as the optimal one. Its bit expression `xorAll & (~(xorAll - 1))` is the same value as `xorAll & -xorAll` for positive integers (a standard binary-arithmetic identity; not run separately). |
| #64 | Count Inversions in an Array | **Tested:** the source brute force counts in `int`. For a reversed array of 100,000 elements the true count is 4,999,950,000; the source's `int` counter produced 704,982,704 here (wrapped). Its merge-sort version already uses `long long`. |
| #64 | Count Inversions in an Array | The source merge-sort version sorts the caller's array as a side effect (its own comment says so); a copy is sorted here. |
| #64 | Count Inversions in an Array | No logic errors found in the merge-sort counting itself. |
| #65 | Count Reverse Pairs | **Tested:** the source uses `int` for `2 * a[j]`. For `[2147483647, 1500000000]` it computes `1500000000 * 2` in `int` (UBSan: signed integer overflow), wraps to a negative number and counts 1 reverse pair; the true answer is 0. Fixed with 64-bit arithmetic. |
| #65 | Count Reverse Pairs | **Tested:** the source counts in `int`. For 100,000 elements (50,000 x 10^9 followed by 50,000 x 1) the true count is 2,500,000,000; the source's `int` counter printed -1,794,967,296 (brute-force version, wrapped). |
| #65 | Count Reverse Pairs | The source names its wrapper `team(vector<int>& skill, int n)` (leftover names from another problem) and a helper `merge`; renamed to `reversePairs` and `mergeHalves`. Hinglish text translated. |
| #66 | Maximum Product Subarray | Source brute force, prefix-suffix and DP versions all use `int` products. A run of 31 twos has product 2^31 (does not fit in `int`; signed overflow is undefined behaviour); `long long` is used here (the products of the tests stay in range). |
| #66 | Maximum Product Subarray | The source reads `nums[0]` and `arr[0]` without an empty check; non-empty input is documented as a precondition. |
| #66 | Maximum Product Subarray | The source marks the DP approach "IGNORE"; it is kept here as the optimal, standard solution. The prefix-suffix algorithm, as implemented in this book, matched the brute force on 3,000 random arrays (the source version itself was not run). |
| #67 | Binary Search | The source text is in Hinglish; translated. Its iterative and recursive code is correct as written (it already uses the overflow-safe midpoint). |
| #67 | Binary Search | The source states the complexity of the recursive version as "Space Complexity: O(1)"; the recursion stack makes it **O(log N)**. Corrected here. |
| #67 | Binary Search | A linear-search baseline is added as a supplementary approach (the source gives only the two binary-search versions). |
| #68 | Implement Lower Bound | The source takes a separate `n` parameter in addition to the vector; `arr.size()` is used here (an inconsistent `n` would read out of bounds). Hinglish text translated; its algorithm is correct. |
| #69 | Implement Upper Bound | Hinglish text translated. The source's edge-case list (empty array, all <= x, all > x, duplicates) is correct and is reproduced in the tests here. |
| #70 | Search Insert Position | The source gives only the binary-search version (the same code as the lower bound); the linear scan is a supplementary baseline. Hinglish text translated; the code is correct. |
| #71 | Floor and Ceil in a Sorted Array | **Computed (simulation):** the source's "Quick Dry Run" for `x = 5` in `{3,4,4,7,8,10}` shows the elements 3, 4, 4, 7 being examined in order, which does not correspond to binary search. The actual midpoints are [2, 4, 3] (floor) and [2, 4, 3] (ceil); the final answers (floor 4, ceil 7) in the source are correct. |
| #71 | Floor and Ceil in a Sorted Array | The source reports "not found" as -1, which is ambiguous for arrays that can contain -1; noted in the constraints. |
| #71 | Floor and Ceil in a Sorted Array | Hinglish text translated. |
| #72 | Last Occurrence in a Sorted Array | The source brute force and binary search are correct, and its printed dry-run table matches the real execution (verified by simulation). The source passes `n` separately from the vector; `v.size()` is used here. Hinglish text translated. |
| #73 | Count Occurrences in a Sorted Array | The source passes `n` separately; `arr.size()` is used. No logic errors found; Hinglish text translated. |
| #74 | Search an Element in a Rotated Sorted Array | No logic errors found: the source code matched a linear search on 3,000 random rotated arrays in this handbook's re-implementation. Hinglish text translated. |
| #75 | Search an Element in a Rotated Sorted Array II (Duplicates) | No logic errors found: the source algorithm matched a linear search on 5,000 random rotated arrays with many duplicates, and its stated O(N) worst case is confirmed by counting iterations (500,000 for 10^6 equal elements). The function takes a non-const vector in the source; `const&` is used here. Hinglish text translated. |
| #76 | Minimum in Rotated Sorted Array | The source reads `nums[low]` after the loop even for an empty vector (undefined behaviour); non-empty input is documented as a precondition. |
| #76 | Minimum in Rotated Sorted Array | The source explanation says "Right half is sorted when nums[mid] <= nums[high]", which is correct; its warning "distinct values" is essential: this handbook demonstrates (by running the code) that `[3, 3, 1, 3]` returns 3 instead of 1. |
| #76 | Minimum in Rotated Sorted Array | Hinglish text translated; the source code otherwise matches the algorithm verified on 3,000 random rotated arrays. |
| #77 | Find Out How Many Times the Array Has Been Rotated | No logic errors found; the source states the distinct-values assumption itself. Hinglish text translated; the direction convention (count = index of the minimum) is stated explicitly here. |
| #78 | Search Single Element in a Sorted Array | No logic errors found: the source binary search matched XOR on 3,000 random valid arrays in this handbook's re-implementation. The two brute-force versions are labelled "brute" in the source; the XOR one is a valid O(N) alternative. Hinglish text translated. |
| #79 | Peak Element in an Array | **Tested:** the source brute force tests `nums[i] >= nums[i-1]` and `nums[i] >= nums[i+1]` (non-strict) although the statement defines a peak with strict inequalities. On `[1, 2, 2, 1]` it returns index 1, whose right neighbour is equal. The brute force here uses strict comparisons (and the binary version already behaves consistently for inputs whose adjacent elements differ, the problem assumption). |
| #79 | Peak Element in an Array | The source does not state the "adjacent elements differ" assumption; added in the constraints. Hinglish text translated. |
| #80 | Finding the Square Root of a Number Using Binary Search | **Tested:** the source labels its brute force "O(N)" time, but its loop breaks when `i * i > n`; for n = 10^9 it ran only 31,623 iterations, i.e. O(sqrt(N)). Corrected here. |
| #80 | Finding the Square Root of a Number Using Binary Search | The source binary search is correct (it already uses a `long long` mid). Hinglish text translated. |
| #81 | Nth Root of a Number Using Binary Search | **Tested:** the source brute force computes `long long power = pow(i, n);` (a `double` converted to `long long`). When `pow` exceeds the `long long` range the conversion is undefined (it produced a huge negative number here), so `if (power > m) break;` never fires: for `n = 100, m = 1000000` the source loop ran 1,000,000 iterations instead of 2. The corrected brute force multiplies with an early exit. |
| #81 | Nth Root of a Number Using Binary Search | The source optimal version is correct: its `power()` helper stops as soon as the product exceeds `m`, so there is no overflow. Hinglish text translated. |
| #82 | Koko Eating Bananas | **Tested:** the source computes `hours += (p + k - 1) / k;` in `int`. For `piles = {2000000000}`, `h = 2` the expression overflows (UBSan: `2000000000 + 1000000000`) and the source returned **147,483,649** instead of the true answer 1,000,000,000. Fixed with 64-bit arithmetic. |
| #82 | Koko Eating Bananas | The source gives only the binary-search solution; the linear search is a supplementary baseline. The source's `h < n` check is correct (the original problem guarantees `h >= n`). Hinglish text translated. |
| #83 | Minimum Days to Make M Bouquets | The source describes the brute force (try every day) without code; code added as a supplementary baseline. Its binary-search solution is correct; `mid = (low + high) / 2` is replaced by the overflow-safe form and the `m * k > n` test already uses `long long` in the source. |
| #83 | Minimum Days to Make M Bouquets | The source text says "Koko" in this entry (copy-paste from the previous problem). Hinglish text translated. |
| #84 | Find the Smallest Divisor Given a Threshold | **Tested:** the source accumulates `int sum += (x + d - 1) / d;`. For 100,000 elements of 10^9 and `limit = 2000000000` the sum overflows (UBSan) at some probed divisors; the source returned **1** while the true answer is **50,000**. (An earlier test with limit 10^9 happened not to overflow, so the bug depends on the input.) Fixed with 64-bit sums. |
| #84 | Find the Smallest Divisor Given a Threshold | The source describes the brute force without code; the code is a straightforward implementation. Hinglish text translated. |
| #85 | Capacity to Ship Packages Within D Days | **Tested:** the source computes `int high = accumulate(weights.begin(), weights.end(), 0);`: an `int` sum. For 50,000 packages of weight 50,000 (total 2.5e9) it overflows (UBSan: `2147450000 + 50000`), `high` becomes negative and the source returned **50,000** for `D = 1` instead of **2,500,000,000**. The sum and the result are 64-bit here. |
| #85 | Capacity to Ship Packages Within D Days | The source describes the brute force without code (the code here is a supplementary baseline). Hinglish text translated. |
| #86 | Kth Missing Positive Number | The source reads `vec.back()` for an empty array (undefined behaviour); an empty-array guard is added. Its formulas and both approaches are correct. Hinglish text translated. |
| #86 | Kth Missing Positive Number | The source "answer after the array" shortcut is redundant with the final formula (both give the same result) but is kept as an optimisation. |
| #87 | Aggressive Cows | Added guards for `cows <= 1` and `stalls.size() < cows`, fixed signed/unsigned loop comparison, and widened distance arithmetic to `long long`. |
| #88 | Allocate Minimum Number of Pages | Source uses `int high = accumulate(arr.begin(), arr.end(), 0);` which overflows 32-bit `int` when total pages > 2.14e9. Fixed using `long long` and `0LL`, plus added `m <= 0` and empty-array guards. |
| #89 | Split Array – Largest Sum | Source uses `int high = accumulate(..., 0);` (32-bit overflow risk) and omits `k > a.size()` / empty guards. Fixed with `long long` and boundary checks. |
| #90 | Painter’s Partition Problem | Source uses `int high = accumulate(..., 0);` (32-bit overflow) and does not guard empty arrays. Fixed with `long long` and `k >= n` handling. |
| #91 | Minimise Maximum Distance between Gas Stations | Added `n <= 1` guard to prevent `arr.size() - 1` unsigned underflow, and fixed signed/unsigned loop variable. |
| #92 | Median of Two Sorted Arrays of Different Sizes | Cast `(double)max(l1, l2) + min(r1, r2)` to avoid integer overflow before `/ 2.0`, and added empty-input guard. |
| #93 | K-th Element of Two Sorted Arrays | Added `k <= 0 // k > m + n` bounds guard and overflow-safe midpoint. |
| #94 | Find the Row with Maximum Number of 1’s | Replaced separate `n, m` parameters with `.size()` and used overflow-safe midpoint. |
| #95 | Search in a Sorted 2D Matrix | Added empty-matrix guard before reading `mat[0].size()` and used `long long` for `n * m - 1`. |
| #96 | Search in a Row and Column-wise Sorted Matrix | Added empty-matrix guard before `mat[0].size()`. |
| #97 | Find Peak Element (2D Matrix) | Added empty-matrix guard and overflow-safe midpoint. |
| #98 | Median of Row-Wise Sorted Matrix | Note: source Example 1 prints `[3, 8, 7]` in row 3 (unsorted typo in source diagram; brute force still sorts it). Added empty-matrix guard and overflow-safe midpoint. |
| #99 | Remove Outermost Parentheses | Added `result.reserve(s.size())` and `else if (ch == ')')` guard. |
| #99 | Remove Outermost Parentheses | Source Example 2 explanation writes `"" + "()()" + "()"` but prints `"(()())()"` on the next line; the true result is `"()()()"`. |
| #100 | Reverse Words in a String | Cast `(int)s.size() - 1` and used `res.append(...)` to avoid extra substring allocations. |
| #101 | Largest Odd Number in a String | Cast `(int)s.size() - 1` cleanly. |
| #102 | Longest Common Prefix | Pass `strs` by value so caller's array order is preserved; clarify `O(N log N * M)` complexity. |
| #103 | Isomorphic String | Cast to `unsigned char` before array indexing to avoid negative-index UB. |
| #104 | Check if One String is Rotation of Another | Added empty-string handling in brute force (`if (s.empty()) return true`). |
| #105 | Check if Two Strings Are Anagrams | Replaced `freq[c - 'A']` (crashes on lowercase) with safe `unsigned char` 256-entry table. |
| #106 | Sort Characters by Frequency | Added bounds check `c >= 'a' && c <= 'z'` and C++17 `std::array`. |
| #108 | Roman Numerals to Integer | Replaced `unordered_map` lookup with zero-overhead `switch` helper. |
| #109 | Implement atoi (String to Integer) | Fixed source `long res` (only 32-bit on Windows!) to `long long` and cast `isdigit((unsigned char)s[i])`. |
| #110 | Count Number of Substrings with Exactly K Distinct Characters | Upgraded result to `long long`, replaced `unordered_map` with O(1) 256-int array, and added `k <= 0` guard. |
| #110 | Count Number of Substrings with Exactly K Distinct Characters | Source Example 2 (`"abcbaa", k=3`) lists only 5 substrings and omits `"abcbaa"`, `"bcbaa"`, and `"cba"`; true count is 8. |
| #111 | Longest Palindromic Substring | Added empty-string guard and simplified `bestLen` tracking cleanly. |
| #113 | Reverse Every Word in a String | Translated Hinglish comment into English and used clean `s.resize(write)` instead of trailing-space `i--` hack. |
| #114 | Minimum Number of Bracket Reversals Needed to Make an Expression Balanced | Added early odd-length return at function entry. |
| #115 | Count and Say | Added `n <= 0` guard and used `move(next)`. |
| #116 | Hashing in Strings | Added verified C++17 demonstration program (source section had theory & math example without code). |
| #117 | Rabin Karp Algorithm – Pattern Searching | Upgraded `mod = 101` to `1000000007LL` with `long long` arithmetic and added `m == 0` guard. |
| #118 | Z Function | Used non-printable `\x01` separator (safer than `'$'` for general text) and added empty-pattern guard. |
| #119 | KMP Algorithm or LPS Array | Added empty-pattern guard and explicit `int` casts for sizes. |
| #120 | Shortest Palindromic Substring | Fixed source Approach 1 `ans1 += s[l]` bug (was storing half-palindrome instead of `s.substr`), and added empty-string guard in Approach 2. |
| #121 | Longest Happy Prefix | Added `n <= 1` guard, replaced `i--` loop hack with standard `while (i < n)` LPS builder, and used `s.compare` in brute force. |
| #122 | Count Palindromic Subsequence in Given String | Source prompt text says 'distinct palindromic subsequences' with example `'bccb' -> 6`, whereas all three source C++ implementations count ALL palindromic subsequences (including duplicates, `'aab' -> 4`, `'bccb' -> 9`). Preserved the source recurrence cleanly in `long long` and flagged this distinction honestly. |
| #124 | Delete Last Node of a Linked List | Added explicit `head == nullptr` guard (source accessed `head->next` directly). |
| #127 | Introduction to Doubly Linked List | Source section was conceptual; added verified C++17 array-to-DLL + forward/backward traversal demo. |
| #131 | Find Middle Element in a Linked List | Cleaned brute force middle calculation to standard `count / 2` steps after guarding `head == nullptr`. |
| #137 | Segregate even and odd nodes in Linked List | Used stack-allocated dummy nodes to eliminate heap memory leaks and checked `cur->data % 2 != 0` cleanly (also handles negative odd values unlike `== 1`). |
| #138 | Remove N-th node from the end of a Linked List | Added `N <= 0` and `N > len` guards and used stack `dummy` instead of leaked `new Node`. |
| #140 | Sort a Linked List | Renamed `merge` -> `mergeSortedLists` to avoid `std::merge` ambiguity and replaced leaked `new Node(-1)` with stack dummy. |
| #141 | Sort a Linked List of 0's, 1's and 2's (by changing links) | Replaced leaked `new Node(-1)` dummies with stack-allocated dummy nodes. |
| #142 | Find intersection of Two Linked Lists | Used concise `while (d1 != d2)` form that returns `nullptr` cleanly on disjoint lists without needing a loop limit. |
| #143 | Add 1 to a number represented by LL | Added `head == nullptr` guard in iterative approach returning `new Node(1)` and stopped carry loop early when `carry == 0`. |
| #144 | Add two numbers represented as Linked Lists | Replaced leaked `new Node()` dummy with stack-allocated `Node dummy(0)`. |
| #145 | Delete all occurrences of a given key in a doubly linked list | Added full `Node` DLL struct and verified driver (`main`) cleanly since source snippet omitted `main()`. |
| #146 | Find pairs with given sum in doubly linked list | Used `right->next != left` crossing guard instead of `left->data < right->data` and cast pair sum to `long long`. |
| #147 | Remove duplicates from sorted DLL | Added complete DLL test harness and `delete dup` cleanup (source snippet lacked `main()` and leaked unlinked duplicates). |
| #148 | Reverse Linked List in groups of Size K | Added `!head // k <= 1` guard and cleaned redundant `kthNode` vs `reverseLinkedList` naming. |
| #149 | Rotate a Linked List | Added `k %= len; if (k == 0) return head;` optimization and full test `main()` (source lacked `main()` and traversed needlessly on `k % len == 0`). |
| #150 | Flattening a Linked List | Used stack dummy node instead of leaked `new Node(-1)` and cleared `res->next = nullptr` consistently. |
| #151 | Clone Linked List with Random and Next Pointer | Replaced leaked `new Node(-1)` dummy in `getDeepCopyList` with stack dummy and unified null-safe checks. |
| #152 | Recursive Implementation of atoi() | Cast `(unsigned char)s[idx]` for `isdigit` and used `<climits>` `INT_MIN`/`INT_MAX` cleanly. |
| #157 | Generate All Binary Strings (No Consecutive 1s) | Replaced pass-by-value `curr + "0"` copies with in-place `push_back`/`pop_back` backtracking and `(int)` cast. |
| #158 | Generate Parentheses | Converted string-by-value concatenation into mutable `curr.push_back`/`pop_back` backtracking. |
| #160 | What are Subsequences? | Added verified C++17 comparison demo contrasting substrings vs subsequences for conceptual theory entry. |
| #161 | Count all subsequences with sum K | Fixed source early-return bug (`if (sum == 0) return 1;` mid-tree missed `0`/negative suffixes and miscounted `k == 0`) by checking at leaf with `pickedCount > 0`. |
| #162 | Check if there exists a subsequence with sum K | Fixed `k == 0` empty-subsequence bug by tracking `pickedCount > 0` at leaf. |
| #163 | Combination Sum – I | Added early `if (target == 0)` leaf cutoff and `(int)` cast cleanly. |
| #170 | Word Search (LeetCode) | Added `board[i][j] == word[0]` pre-filter and empty board/word guards cleanly. |
| #171 | N-Queen Problem | Return all Distinct Solutions to the N-Queens Puzzle | Added `main()` driver to Approach 1 and `n <= 0` guard in Approach 2. |
| #172 | Rat in a Maze | Consolidated 4 duplicated directional branches into `dr/dc/dir` loop, added `maze[n-1][n-1] == 0` fast guard, and added `main()`. |
| #173 | Word Break | Added `main()` driver cleanly cleanly matching PDF examples. |
| #174 | M – Coloring Problem | Replaced non-standard C99 VLA `int color[n]` + fixed `101x101` matrix with standard C++17 `vector<int>` + adjacency list, and added `K_3, M=2` example. |
| #176 | Expression Add Operators | Added empty `num` guard and included `"105", 5` leading-zero test case. |
| #177 | Introduction to Bit Manipulation [Theory] | Added verified C++17 interactive bit-operation driver for the conceptual theory section. |
| #178 | Check if the i-th bit is set or not | Cast to `unsigned int` before shifting to eliminate signed `1 << 31` UB and added bounds check. |
| #179 | Check if a number is odd or not | Added supplementary bitwise `(n & 1)` optimal method alongside source modulo approach. |
| #180 | Check if a number is power of 2 or not | Removed stray PDF annotation text (`N>0 jaruri`) from line 275 cleanly. |
| #181 | Count the number of set bits | Cast to `unsigned int` safely in both shift and Kernighan implementations. |
| #182 | Set the rightmost bit | Documented `n == 7` (`0111 / 1000 = 15`) nuance explicitly against source prompt statement ('all bits set -> 7') and guarded `n == -1` signed overflow. |
| #183 | Swap two numbers | Added `if (&a == &b) return;` alias guard to prevent zeroing self-swaps. |
| #184 | Divide two integers without using multiplication, division and mod operator | Explicitly tested `INT_MIN / -1` and `INT_MIN / 1` overflow boundaries cleanly. |
| #185 | Count number of bits to be flipped to convert A to B | Used Brian Kernighan over `unsigned int` so negative XOR values don't fail. |
| #188 | Find XOR of numbers from L to R | Added explicit `if (n <= 0) return 0;` guard in `xorTillN` so `L = 0` never passes `-1` into `% 4`. |
| #189 | Find the two numbers appearing odd number of times | Replaced `long x` + signed `int rightmost` with UB-free `unsigned int` LSB extraction and tested `{INT_MIN, 0, 5, 5}`. |
| #190 | Prime factors of a number | Used `long long i` in `i * i <= n` to prevent overflow and `if (n > 1)` consistently. |
| #191 | All Divisors of a Number | Used exact `long long i * i <= n` loop instead of floating-point `sqrt(n)` and added `n <= 0` guard. |
| #192 | Sieve of Eratosthenes | Removed Hinglish inline text, upgraded `i * i` to `long long`, and guarded `R < L` / `maxVal < 1`. |
| #193 | Find Prime Factorisation of a Number using Sieve | Replaced `while (n != 1)` with `while (x > 1)` (prevents infinite loop on `0`) and started inner loop at `i * i` cleanly. |
| #194 | Power (n, x) | Promoted `long` to `long long` in `powerRec` (Windows 64-bit LLP64 keeps `long` as 32-bit, which overflows on `INT_MIN`!) and added strict O(1)-space bitwise loop. |
| #195 | Implement Stack using Array | Used RAII `vector<int>` instead of raw `new[]` to prevent rule-of-three shallow-copy double-frees. |
| #196 | Implement Queue Using Array | Replaced raw `new int[]` (source omitted `~ArrayQueue()` destructor -> leak) with `vector<int>` and added wrap-around test. |
| #197 | Implement Stack using single Queue | Added empty guards to `pop()` and `top()`. |
| #198 | Implement Queue using Stack | Extracted shared `shift()` helper cleanly without duplicating transfer loops in `pop`/`peek`. |
| #199 | Implement Stack using Linked List | Added RAII destructor `~LinkedListStack()` freeing remaining nodes cleanly. |
| #200 | Implement Queue using Linked List | Fixed dangling `end` pointer when queue empties on `pop()` (`if (!start) end = nullptr;`) and added RAII destructor. |
| #202 | Implement Min Stack : O(2N) and O(N) Space Complexity | Upgraded source `stack<int>` / `int mini` to `stack<long long>` / `long long mini` (fixes `INT_MIN` signed overflow UB) and added `INT_MIN` test case. |
| #203 | Infix to Postfix | Added whitespace skip and `!st.empty()` guard before popping `'('`. |
| #204 | Prefix to Infix Conversion | Removed Hinglish explanatory lines cleanly and cast `(unsigned char)c` for `isalnum`. |
| #208 | Infix to Prefix | Added right-associative `c == '^'` tie-pop rule (missing in source), added `!st.empty()` guards, and removed unused `isOperator`. |
| #210 | Next Greater Element – 2 | Cleaned trailing space in `a2` output and matched #209 output helper cleanly. |
| #212 | Number of NGEs to the Right | Documented source PDF duplicate: #212 is titled '18. Number of NGEs to the Right' (pp. 774-777) but contains Next Greater Element prose/code; actual count query problem is in #213. |
| #213 | Number of NGEs to the Right | Renamed `merge` to `mergeCountGreater` (avoiding `std::merge` collision) and fixed `(int)` casts cleanly. |
| #215 | Sum of Subarray Minimums | Added duplicate `[1, 1]` test case verifying asymmetric `PSEE`/`NSE` tie-breaking cleanly. |
| #217 | Sum of Subarray Ranges | Unified 4 duplicate stack passes into one parameterized `sumExtremes(arr, bool)` helper and tested `[4,-2,-3,4,1] -> 59`. |
| #218 | Remove K Digits (heading mangled in source; unnumbered #24) | Streamlined with `string` as direct stack + inline leading-zero suppression (note PDF #218 had mangled unnumbered heading). |
| #220 | Maximal Rectangles | Space-optimized source `O(N*M)` prefix matrix down to `O(M)` rolling `heights` array and added empty-matrix guard. |
| #221 | Sliding Window Maximum | Added `n == 0 // k <= 0 // k > n` guard and used `<= nums[i]` to evict stale equal duplicates earlier. |
| #223 | Celebrity Problem | Added empty matrix & `top >= n` bounds check plus no-celebrity test case. |
| #224 | Implement LRU Cache | Added `delete lru` on eviction (source leaked evicted nodes), added RAII `~LRUCache()`, updated existing node value in place, and guarded `cap <= 0`. |
| #225 | LFU Cache | Added `delete evict` on eviction (preventing memory leaks) and RAII destructors for `FreqList` and `LFUCache`. |
| #226 | Length of Longest Substring without any Repeating Character | Cast `(unsigned char)s[right]` safely before indexing `lastSeen[256]` and added `"abba"` test. |
| #230 | Binary Subarray With Sum | Fixed source PDF Example 1 arithmetic error: `[1,0,0,1,1,0], goal = 2` has 7 valid subarrays (source listed 6, omitting `[0,1,1,0]` at indices `2..5`). |
| #231 | Count Number of Nice Subarrays | Fixed source `K--` uppercase typo on line 1191, used `(x & 1)` cleanly, and added `k < 0` guard. |
| #232 | Number of Substrings Containing All Three Characters | Promoted `result` to `long long` so `N = 50000` (`1.25e9`+) never risks overflow. |
| #234 | Longest Substring with At Most K Distinct Characters | Upgraded `while` to non-shrinking `if` window and guarded `k < 0` cleanly. |
| #235 | Subarray with K Different Integers | Added `k <= 0` guard cleanly (fixing `atMost(0)` when `k = 1`). |
| #236 | Smallest Window in a String Containing All Characters of Another String | Unified `while (matched == m)` shrink loop, guarded empty `p`, and used `(unsigned char)` indexing cleanly. |
| #237 | Minimum Window Subsequence | Removed intermediate `substr` allocations inside loops (extracting `substr` once at end) and fixed `(int)` casts. |
| #238 | Introduction to Priority Queues using Binary Heaps | Cleaned source stray `#include` line 163, extra closing brace line 349, and replaced raw `new[]` buffer with RAII `vector<int>`. |
| #239 | Min Heap and Max Heap Implementation | Added `if (!heap.empty())` guard before `heapifyDown(0)` and complete `main()` drivers omitted in source PDF. |
| #241 | Convert Min Heap to Max Heap | Converted recursive `MaxHeapify` (`O(log N)` stack) to iterative loop (`O(1)` stack) and added `n <= 1` guard cleanly. |
| #242 | Kth Largest / Smallest Element in an Array | Added `k <= 0 // k > n` bounds guard and used `(int)` cast cleanly. |
| #243 | Sort K Sorted Array | Unified two loops into a single `if (pq.size() > k)` pass and removed trailing spaces cleanly. |
| #244 | Merge M Sorted Lists | Used stack `ListNode dummy(0)` instead of leaked `new ListNode(0)` and removed Hinglish inline comment. |
| #245 | Replace Elements by Its Rank in the Array | Fixed source Approach 3 duplicate-ranking bug (`rank--` on every pop broke ties) using Min-Heap + `val != prevVal` tracking. |
| #246 | Task Scheduler | Added supplementary `O(N)` closed-form `leastIntervalMath` alongside source Max-Heap simulation cleanly. |
| #247 | Hands of Straights | Replaced `freq[start + i]` lookup with `freq.find(start + i)` to avoid inserting stray zero keys during map iteration, and removed Hinglish text. |
| #248 | Design Twitter | Upgraded source full-tweet scan to K-way Max-Heap merge from each user's `.back()` (`O(F log F)` instead of scanning all historical tweets) and added self-follow guard. |
| #249 | Connect N Ropes with Minimum Cost | Upgraded `res` and heap elements to `long long` cleanly and guarded `arr.size() <= 1`. |
| #250 | Kth Largest Element in a Stream of Running Integers | Reused `add(x)` in constructor cleanly instead of duplicating heap push/trim loop. |
| #251 | Maximum Sum Combination | Added `n == 0 // m == 0 // k <= 0` guards and `long long` intermediate sum safety. |
| #252 | Find Median from Data Stream | Cast `(double)maxHeap.top() + minHeap.top()` before division to avoid 32-bit signed overflow on large values. |
| #253 | Top K Frequent Elements in an Array | Corrected Complexity Analysis from `O(n + k log k)` to `O(N + D log k)` (`D` pushes of cost `log k`) and guarded `k > D` cleanly. |
| #255 | Fractional Knapsack Problem : Greedy Approach | Replaced VLA `Item arr[n]` + stray `/comp(...)` typo with `std::vector<Item>` and exact 64-bit cross-multiplication comparator. |
| #258 | Valid Parenthesis Checker | Replaced blocking `cin >> s` with self-contained verified test suite in `main()` and removed Hinglish comments. |
| #259 | N Meetings in One Room | Initialized `lastEnd = INT_MIN` cleanly (handles timestamp 0 or negative starts) and removed trailing space. |
| #260 | Jump Game – I | Added early exit `if (maxReach >= n - 1) return true;` cleanly. |
| #261 | Jump Game 2 | Added `n <= 1` and `currentEnd >= n - 1` early-break guards cleanly. |
| #262 | Minimum number of platforms required for a railway | Note source Brute Force inner loop `j = i + 1` relies on an interval graph max-overlap property relative to `arr[i]`'s window, and added `n == 0 -> 0` guard in Optimal. |
| #263 | Job Sequencing Problem | Replaced both source C99 VLAs (`int slot[maxi+1]` and `Job arr[n]`) with `std::vector` cleanly. |
| #265 | Shortest Job First (or SJF) CPU Scheduling | Upgraded `float`/`int` accumulators to `long long` + `double` and guarded empty `jobs` against divide-by-zero. |
| #266 | Program for Least Recently Used (LRU) Page Replacement Algorithm | Fixed memory leaks present in source `put()` on both duplicate-key removal and capacity eviction, plus added RAII destructor and `cap <= 0` guard. |
| #268 | Merge Overlapping Sub-intervals | Added empty input guard and noted source Approach 1 with `i = j` actually ran in `O(N log N)` rather than `O(N^2)`. |
| #269 | Non-overlapping Intervals | Added `n <= 1` empty guard (source accessed `intervals[0][1]` unconditionally). |
| #270 | Introduction to Trees | Added a self-contained stack-allocated C++ structural classifier demo matching the PDF's definitions cleanly. |
| #271 | Binary Tree Representation in C++ | Added `printPreorder` verification output (`1 2 3 5`) and `deleteTree` cleanup so `main()` verifies the constructed tree without leaks. |
| #272 | Binary Tree Traversal : Inorder Preorder Postorder | Added self-contained `main()` drivers for Approaches 2-4 (missing in PDF) and stack-allocated test nodes. |
| #273 | Now Iterative (Iterative Inorder & Preorder Traversal) | Added `main()` driver for Approach 2 and stack-allocated nodes cleanly. |
| #274 | Level Order Traversal / Level Order Traversal in Spiral Form | Added `main()` driver for Approach 2 and batched normal BFS output cleanly by level. |
| #277 | Preorder Inorder Postorder Traversals in One Traversal | Fixed empty-root return (`{pre, in, post}` instead of `{}`) so indexing `res[0..2]` is safe on empty trees, and removed Hinglish table text. |
| #280 | Calculate the Diameter of a Binary Tree | In the PDF, Approach 1 ('Brute Force') actually contained the `O(N)` single-pass code with a class-member `diameter` (which also risked stale state across calls); implemented true `O(N^2)` height-recomputing Brute in Approach 1 cleanly. |
| #281 | Maximum Sum Path in Binary Tree | Added all-negative test `[-3] -> -3` verifying `INT_MIN` initialization cleanly. |
| #282 | Check if Two Trees are Identical | Tightened PDF complexity claim from `O(N + M)` to exact `O(min(N, M))` since recursion exits at the shallower mismatch. |
| #285 | Vertical Order Traversal of Binary Tree | Added `if (!root) return ans;` null guard, removed Hinglish notes, and noted in Example that `multiset<int>` outputs overlapping `(0, 2)` nodes `{9, 10}` sorted ascending (`[1, 9, 10, 6]`), whereas the PDF text listed `[1, 10, 9, 6]`. |
| #286 | Top View of a Binary Tree | Clarified `std::map` complexity as `O(N log W)` (PDF wrote `O(N)`). |
| #288 | Left View / Right View of a Binary Tree | Added self-contained `main()` drivers (missing in PDF) and separated Hinglish notes cleanly. |
| #292 | Maximum Width of a Binary Tree | Promoted `currIndex` and `minIndex` from 32-bit `int` (PDF signed overflow bug on `2 * currIndex + 1` near 2^30) to `long long` cleanly. |
| #295 | Minimum Time Taken to Burn the Binary Tree from a Node | Switched PDF's value-indexed graph `unordered_map<int, vector<int>>` to `TreeNode*` parent map + pointer `visited` set (supports duplicate values safely & added leaf burn test). |
| #296 | Count Number of Nodes in a Binary Tree | Used `(1ULL << lh) - 1` instead of `(1 << lh) - 1` to avoid signed 32-bit left-shift UB when `lh == 31`. |
| #297 | Requirements needed to construct a Unique Binary Tree | Theory | Added `a != b` and range `[1..3]` validation on top of PDF's `a == 2 // b == 2` check, and added runnable `main()` verification. |
| #298 | Construct A Binary Tree from Inorder and Preorder Traversal | Used `unordered_map` for true `O(N)` lookup instead of PDF's `O(log N)` `std::map`, plus `deleteTree` cleanup. |
| #299 | Construct Binary Tree from Inorder and Postorder Traversal | Upgraded `map` to `unordered_map` for true `O(N)` time and added `deleteTree` cleanup. |
| #300 | Serialize And Deserialize a Binary Tree | Added `getline(...)` return guards before comparing `str != "#"` + `deleteTree` cleanup. |
| #301 | Morris Preorder Traversal of a Binary Tree | Documented source PDF prose typo on p. 1260 (wrote push to preorder in the `else` unthread step instead of `if (prev->right == NULL)` thread-creation step; PDF's C++ code was correct). |
| #303 | Flatten Binary Tree to Linked List | Passed `prev` by reference in Approach 1 instead of un-reset class-member state safely. |
| #304 | Introduction to Binary Search Trees | Added runnable C++ BST range-validator demo matching the PDF's example tree cleanly. |
| #305 | Search in a Binary Search Tree | Added both hit and miss test assertions cleanly in `main()`. |
| #309 | Insert a given Node in Binary Search Tree | Added duplicate-key guard (`else break`) and postorder `deleteTree` cleanup cleanly. |
| #311 | Kth Largest / Smallest Element in Binary Search Tree | Replaced PDF's `ans != -1` early-stop check (which breaks if a BST node holds `-1`) with explicit `bool found` and local parameters. |
| #312 | Check if a Tree is a Binary Search Tree (BST) or just a Binary Tree (BT) | Upgraded PDF's `long` / `LONG_MIN` / `LONG_MAX` to 64-bit `long long` (`LLONG_MIN` / `LLONG_MAX`) because Windows `long` is 32-bit (`INT_MAX == LONG_MAX`), and added `[INT_MAX]` verification. |
| #313 | Lowest Common Ancestor in a Binary Search Tree | Added self-contained `main()` drivers (missing in PDF for all 3 approaches). |
| #314 | Construct BST from Preorder Traversal | Promoted range bounds in Approach 3 to `long long` (`LLONG_MIN`, `LLONG_MAX`) and added `deleteTree` cleanup cleanly. |
| #315 | Inorder Successor / Predecessor in Binary Search Tree | CRITICAL SOURCE FIX: Fixed Approach 3 (PDF p. 1335) which broke immediately on `root->val == key` without scanning `cur->left`'s rightmost and `cur->right`'s leftmost children; also generalized Approach 1 when `key` is absent and added `main()` drivers. |
| #317 | Two Sum In BST | Check if there exists a pair with Sum K | Removed Hinglish comments and added distinct-node trap test (`k = 14` on `[7,3,15,9,20]`). |
| #318 | Recover BST – Two Nodes are Swapped, Correct it | Added complete `main()` drivers (missing in PDF) testing both adjacent and non-adjacent swaps, and removed Hinglish comments. |
| #319 | Largest BST in Binary Tree | Implemented true `O(N^2)` Top-Down Brute in Approach 1 (PDF's Brute code already used bottom-up `O(N)` `Info`), promoted sentinel bounds to `long long`, and added runnable `main()` drivers (missing in PDF). |
| #320 | Introduction to Graph | Added runnable C++ Handshake Lemma (`TotalDegree = 2 * E`) demo for the PDF's example graph. |
| #321 | Graph Representation in C++ | Replaced PDF's blocking `cin >>` calls and non-ISO VLAs (`int adj[n+1][n+1]`, `vector<int> adj[n+1]`) with portable `std::vector` and self-contained verification output. |
| #322 | Connected Components in Graphs | Added runnable C++ solution matching the PDF's exact 10-node, 8-edge disconnected example (`4` components). |
| #323 | Breadth First Search (BFS): Level Order Traversal | Replaced PDF's non-ISO VLA `int vis[V] = {0}` with `std::vector<int>` and removed trailing print space cleanly. |
| #324 | Depth First Search (DFS) | Replaced PDF's non-ISO VLA `vector<int> adj[V]` with `std::vector<vector<int>>` and fixed trailing space in output. |
| #325 | Number of Provinces | Eliminated unnecessary `O(V^2)` matrix-to-list copy (which also added every undirected edge twice in PDF p. 1389) by scanning `adj[node][j]` directly. |
| #327 | Rotten Oranges : Min time to rot all oranges : BFS | Added unreachable `-1` test case and guarded `fresh > 0` cleanly in loop condition. |
| #328 | Flood Fill Algorithm - Graphs | Added `if (iniColor == newColor) return ans;` short-circuit and removed trailing spaces. |
| #329 | Detect Cycle in an Undirected Graph (using BFS) | Replaced PDF's non-ISO VLA `int vis[V] = {0}` with `std::vector<int>` and tested both acyclic and cyclic cases. |
| #330 | Detect Cycle in an Undirected Graph (using DFS) | Replaced PDF's non-ISO VLA `vector<int> adj[V]` with `std::vector<vector<int>>` cleanly. |
| #331 | Distance of Nearest Cell having 1 | Removed trailing space on each output row cleanly. |
| #332 | Surrounded Regions | Replace O’s with X’s | Added empty-grid guard and removed trailing spaces. |
| #334 | Word Ladder - I : G-29 | Added early exit when `targetWord` is absent from `wordList`. |
| #335 | G-30 : Word Ladder-II | Added `endWord` missing check, `continue` after finding `endWord`, removed Hinglish text & trailing spaces. |
| #336 | Number of Islands | CRITICAL SOURCE DISCREPANCY: PDF Example 1 (p. 1432) printed `Output: 3` (the 4-directional answer) even though its problem rule & 8-directional C++ BFS code connect `(1,1)-(2,2)-(3,3)` diagonally to output `1`; documented honestly and verified `1`! |
| #337 | Bipartite Graph | DFS Implementation | Replaced PDF's non-ISO VLA `int color[V]` with `vector<int>` and tested both bipartite & odd-cycle graphs. |
| #338 | Detect cycle in a directed graph (using DFS) : G-19 | Replaced PDF's non-ISO VLAs `int vis[V], pathVis[V]` with `std::vector<int>` and tested both cyclic & DAG graphs. |
| #339 | Topological Sort Algorithm | DFS : G-21 | Replaced PDF's non-ISO VLAs `vector<int> adj[V]` with `std::vector<vector<int>>` and fixed trailing space. |
| #340 | Kahn’s Algorithm | Topological Sort Algorithm | BFS : G-22 | Replaced PDF's non-ISO VLA `vector<int> adj[V]` with `std::vector<vector<int>>` and fixed trailing space. |
| #341 | Detect a Cycle in a Directed Graph | Added both cyclic & acyclic verification cases cleanly. |
| #342 | Course Schedule I and II | Pre-requisite Tasks | Topological Sort : G-24 | Documented PDF Example 1's reversed schedule typo (`3 2 1 0` instead of `0 1 2 3`) cleanly and added cyclic test in Approach 2. |
| #343 | Find Eventual Safe States – BFS – Topological Sort : G-25 | Replaced PDF's non-ISO VLA `vector<int> adjRev[V]` with `std::vector<vector<int>>` and fixed trailing space. |
| #344 | Alien Dictionary – Topological Sort : G-26 | Added missing prefix-contradiction (`"abc", "ab"`) and cycle (`ans.size() < K`) validation missing from PDF, and replaced VLA `vector<int> adj[K]`. |
| #345 | Shortest Path in Undirected Graph with Unit Distance : G-28 | Replaced PDF's non-ISO VLA `vector<int> adj[N]` and removed trailing print space. |
| #346 | Shortest Path in Directed Acyclic Graph (DAG) using Topological Sort : G-27 | Replaced PDF's non-ISO VLA `vector<pair<int,int>> adj[N]` and verified both PDF examples cleanly. |
| #347 | Dijkstra’s Algorithm (Using Set) : G-33 | Replaced PDF's non-ISO VLA `vector<vector<int>> adj[V]` with `vector<vector<pair<int, int>>>` and removed trailing space. |
| #348 | Dijkstra’s Algorithm – Using Priority Queue : G-32 | Removed trailing space on output cleanly. |
| #349 | G-36: Shortest Distance in a Binary Maze | Added blocked `source`/`destination` guard (`grid == 0 -> -1`) and unreachable test case. |
| #350 | G-37: Path With Minimum Effort | Added `if (diff > dist[r][c]) continue;` guard against stale duplicate pops cleanly. |
| #351 | G-38: Cheapest Flights Within K Stops | Corrected PDF time complexity claim from `O(E)` to exact `O(K * E)` and used C++17 `tuple` cleanly. |
| #352 | Network Delay Time | Added `if (time > dist[node]) continue;` lazy skip to avoid redundant relaxations cleanly. |
| #353 | G-40: Number of Ways to Arrive at Destination | CRITICAL FIX: Added missing `if (dis > dist[node]) continue;` (prevents stale heap pops from double-counting `ways[adjNode]`), replaced VLA `adj[n]`, and corrected Complexity to `O((V+E) log V)`. |
| #354 | G-39: Minimum Multiplications to Reach End | CRITICAL FIX: Added `if (start == end) return 0;` guard (omitted in PDF!) and `1LL` multiplication overflow protection cleanly. |
| #355 | Bellman Ford Algorithm: G-41 | Removed trailing space cleanly. |
| #356 | Floyd Warshall Algorithm: G-42 | Converted `-1` sentinels to `1e9` (`INF`) uniformly and restored cleanly, fixing PDF's signed-overflow risk & trailing spaces. |
| #358 | Minimum Spanning Tree - Theory: G-44 | Added runnable C++ verification demo illustrating tree edge invariant and MST weight summary. |
| #359 | Prim’s Algorithm – Minimum Spanning Tree: G-45 | Replaced PDF's non-ISO VLA `vector<vector<int>> adj[V]` with `vector<vector<pair<int, int>>>`. |
| #362 | Number of Operations to Make Network Connected – DSU: G-49 | Added `components--` inside union check (skipping PDF's extra `unordered_set` scan) and added reachable-solution test case cleanly. |
| #364 | Accounts Merge – DSU: G-50 | Sorted final test output deterministically in `main()` because `unordered_map` order is unspecified, and used `const` refs. |
| #365 | Number of Islands – II (Online Queries) – DSU: G-51 | Verified both PDF Example 1 and 12-op driver cleanly. |
| #366 | Making a Large Island – DSU: G-52 | Replaced `std::set` with `unordered_set` cleanly and tested both standard and all-1s edge cases. |
| #367 | Swim in Rising Water | Used `tuple<int, int, int>` instead of heap-allocated `vector<int>` inside PQ and added LeetCode 5x5 spiral test. |
| #368 | Bridges in Graph – Using Tarjan’s Algorithm (Time In & Low Time): G-55 | Replaced PDF's non-ISO VLAs (`int tin[n], low[n]`, `vector<int> adj[n]`), removed mutable class `timer`, and added multi-component outer DFS loop. |
| #369 | Articulation Point in Graph: G-56 | Replaced PDF's non-ISO VLAs (`int tin[n], low[n]`, `vector<int> adj[n]`) and fixed trailing print space. |
| #370 | Strongly Connected Components – Kosaraju’s Algorithm (G-54) | Replaced PDF's non-ISO VLAs (`vector<int> adj[V], adjT[V]`) cleanly with `vector<vector<int>>`. |
| #372 | Dynamic Programming: Climbing Stairs | Source PDF Tabulation omitted `if (n <= 1) return 1;` before writing `dp[1] = 1` (would go out-of-bounds for `n = 0`); added the guard. |
| #382 | Minimum / Maximum Falling Path Sum (DP 12) | Source PDF prose claimed sample `[[1,4,3,1],[2,3,-1,-1],[1,1,-1,8]]` gave `4 -> -1 -> 8 = 11` (wrong path & not minimum); actual minimum falling path sum is `-1` (`1 + (-1) + (-1)`). Also changed memo unvisited sentinel `-1` to `INT_MAX` because `-1` is a real subproblem sum in this example. |
| #387 | Count Subsets with Sum K (DP-17) | Source PDF Memoization (`if (target == 0) return 1;`) and Tabulation (`dp[0][arr[0]] = 1`) fail if `arr` contains `0`s (compare `#391` Target Sum which gets `ind == 0` right). Updated Approaches 1 & 2 to be zero-safe cleanly. |
| #391 | Target Sum (DP - 21) | Source PDF Tabulation initialized `for (int i = 0; i <= n; i++) dp[i][0] = 1;` and also added `dp[i][0] += dp[i-1][0]` when `nums[i-1] == 0` (redundant overwrite risk vs starting from `dp[0][0] = 1` only); cleaned to `dp[0][0] = 1`. |
| #394 | Rod Cutting Problem (DP - 24) | Source PDF 'Approach 1: Memoization' prose described recursive `f(ind, len)` but pasted iterative Tabulation code instead. Implemented true recursive Top-Down Memoization in Approach 1 here. |
| #402 | Distinct Subsequences (DP - 32) | CRITICAL BUG IN SOURCE PDF Approach 3: `for (int j = m - 1; j >= 0; j--)` during backward `i = n - 1..0` loop overwrites `dp[j+1]` BEFORE `dp[j]` reads it, causing `"rabbbit"` vs `"rabbit"` to wrongly return `4` instead of `3`! Fixed to `for (int j = 0; j < m; j++)` and promoted DP types to `unsigned long long`. |
| #412 | Longest Increasing Subsequence | Binary Search | (DP - 43) | Added `if (nums.empty()) return 0;` guard before `temp.push_back(nums[0])`. |
| #415 | Longest Bitonic Subsequence | (DP - 46) | Source PDF dry run on `[10,20,30,40,50,40,30,20]` misprinted `LDS_dp = [1,2,3,4,5,4,3,2]` (`5+5-1=9?`); exact values are `LIS=[1,2,3,4,5,3,2,1]`, `LDS=[1,2,3,4,4,3,2,1]`, yielding `5 + 4 - 1 = 8`. |
| #422 | Palindrome Partitioning – II | Front Partition | (DP - 53) | Source PDF claimed `O(N^2)` time for two-pointer `isPalindrome` inside `O(N^2)` loops (actually `O(N^3)` worst case); added `O(N^2)` `isPal` precomputation in Approach 2 to achieve true `O(N^2)` runtime. |
| #424 | Maximum Rectangle Area with all 1's | DP on Rectangles | (DP - 55) | Source PDF `largestRectangleArea(vector<int>& heights)` took `height` by non-const reference and called `heights.push_back(0);` every row without popping, growing `height` by 1 element per row; fixed by passing `heights` by value. |
| #427 | Implement Trie – II (with frequency counts) | Source PDF `erase(word)` assumed caller validity and returned unconditionally if missing; added explicit `countWordsEqualTo(word) == 0` pre-check and destructor cleanup. |
| #429 | Number of Distinct Substrings in a String Using Trie | Source PDF Approach 2 (`Node* links[26];`) omitted `= {nullptr}` zero-initialization (critical UB fixed) and listed `"striver" -> 28`` (`7*8/2 = 28` omits `""`; including empty string gives `29`, matching `+ 1` in its own code). |
| #430 | Bit PreRequisites for TRIE Problems | Replaced signed shift `1 << 31` with unsigned `1U << i` to conform to C++17 strict aliasing/shift rules. |
| #431 | Maximum XOR of Two Numbers in an Array | Source PDF used signed `(1 << i)` at `i == 31` (UB in C++17); replaced with unsigned `1U << i` and `static_cast<unsigned int>(num)` plus destructor memory cleanup. |
| #432 | Maximum Xor Queries | Trie | Fixed signed shift UB `(1 << i)` at `i == 31` with `(1U << i)` and added `~Trie()` memory cleanup. |
