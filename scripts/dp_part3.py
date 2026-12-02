import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem

problems = {}

# #409 Buy and Sell Stocks With Transaction Fees | (DP - 40)
problems[409] = std_problem(
    409,
    subtopic="Unlimited Transactions with Fixed Sell Fee",
    patterns=["Buy/Sell State Machine", "Transaction Fee Deduction", "O(1) Space"],
    stmt=(
        "Given stock prices `Arr[]` for `n` days and a fixed transaction fee `fee` paid upon **selling** (once per complete buy+sell), find the maximum profit achievable."
    ),
    inp="Price vector `Arr` and integer `fee`.",
    out="Maximum net profit after transaction fees.",
    constraints="`1 <= n <= 5 * 10^4`; `0 <= Arr[i], fee <= 5 * 10^4`.",
    example="**Input**: `prices = [1, 3, 2, 8, 4, 9], fee = 2`\n**Output**: `8` (`(8 - 1 - 2) + (9 - 4 - 2) = 5 + 3 = 8`).",
    intuition=(
        "Identical to unlimited-transactions Stock II except subtracting `fee` **once per transaction** (when selling: `Arr[ind] - fee + f(ind + 1, 0)`). "
        "Two size-2 rolling arrays (`ahead`, `cur`) yield `O(N)` time and `O(1)` space."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse forward on `(ind, buy)` deducting `fee` at each sell transition.",
            "Avoids repeating overlapping `(ind, buy)` states.",
            [
                "Base case: `if (ind == n) return 0;`.",
                "If `buy == 0`: `max(f(ind+1, 0), -Arr[ind] + f(ind+1, 1))`.",
                "If `buy == 1`: `max(f(ind+1, 1), Arr[ind] - fee + f(ind+1, 0))`."
            ],
            INC + """class Solution {
    int getAns(const vector<int>& Arr, int ind, int buy, int n, int fee, vector<vector<int>>& dp) {
        if (ind == n) return 0;
        if (dp[ind][buy] != -1) return dp[ind][buy];
        if (buy == 0) return dp[ind][buy] = max(getAns(Arr, ind + 1, 0, n, fee, dp), -Arr[ind] + getAns(Arr, ind + 1, 1, n, fee, dp));
        return dp[ind][buy] = max(getAns(Arr, ind + 1, 1, n, fee, dp), Arr[ind] - fee + getAns(Arr, ind + 1, 0, n, fee, dp));
    }
public:
    int maximumProfit(int n, int fee, const vector<int>& Arr) {
        vector<vector<int>> dp(n, vector<int>(2, -1));
        return getAns(Arr, 0, 0, n, fee, dp);
    }
};

int main() {
    Solution obj;
    vector<int> prices = {1, 3, 2, 8, 4, 9};
    cout << obj.maximumProfit(prices.size(), 2, prices) << "\\n";
    return 0;
}
""",
            "8",
            make_trace(
                "d1",
                "Fee-Aware Stock States on [1,3,2,8,4,9], fee=2",
                ["Day", "Price", "Action", "Net Gain"],
                [["0", "1", "Buy", "-1"], ["3", "8", "Sell (8-1-2)", "5"], ["4", "4", "Buy", "1"], ["5", "9", "Sell (9-4-2)", "8"]],
            ),
            "O(N)",
            "O(N * 2) + O(N) stack",
            "Computes `2 * N` states once.",
            "Recursion stack can be `O(N)` deep.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[n + 1][2]` iteratively backward from `n - 1` down to `0`.",
            "Eliminates call stack overhead.",
            [
                "Zero-init `dp[n + 1][2]`.",
                "Sweep `ind = n - 1..0` applying buy and fee-adjusted sell transitions."
            ],
            INC + """class Solution {
public:
    int maximumProfit(int n, int fee, const vector<int>& Arr) {
        vector<vector<int>> dp(n + 1, vector<int>(2, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            dp[ind][0] = max(dp[ind + 1][0], -Arr[ind] + dp[ind + 1][1]);
            dp[ind][1] = max(dp[ind + 1][1], Arr[ind] - fee + dp[ind + 1][0]);
        }
        return dp[0][0];
    }
};

int main() {
    Solution obj;
    vector<int> prices = {1, 3, 2, 8, 4, 9};
    cout << obj.maximumProfit(prices.size(), 2, prices) << "\\n";
    return 0;
}
""",
            "8",
            make_trace(
                "d2",
                "Tabulation dp[ind][0..1]",
                ["Day", "dp[ind][0]", "dp[ind][1]"],
                [["5 (9)", "0", "7"], ["4 (4)", "3", "7"], ["3 (8)", "3", "9"], ["0 (1)", "8", "9"]],
            ),
            "O(N)",
            "O(N)",
            "Single backward loop.",
            "Retains `O(N)` array.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Maintain two rolling size-2 `long long` vectors `ahead` and `cur`.",
            "Optimal `O(N)` time and `O(1)` extra space, safely using `long long` against `INT_MIN` fee subtraction.",
            [
                "Initialize `ahead(2, 0), cur(2, 0)`.",
                "Update `cur[0]` and `cur[1]` from `ahead`, then `ahead = cur`.",
                "Return `(int)ahead[0]`."
            ],
            INC + """class Solution {
public:
    int maximumProfit(int n, int fee, const vector<int>& Arr) {
        vector<long long> ahead(2, 0), cur(2, 0);
        for (int ind = n - 1; ind >= 0; ind--) {
            cur[0] = max(ahead[0], -static_cast<long long>(Arr[ind]) + ahead[1]);
            cur[1] = max(ahead[1], static_cast<long long>(Arr[ind]) - fee + ahead[0]);
            ahead.swap(cur);
        }
        return static_cast<int>(ahead[0]);
    }
};

int main() {
    Solution obj;
    vector<int> prices = {1, 3, 2, 8, 4, 9};
    cout << obj.maximumProfit(prices.size(), 2, prices) << "\\n";
    return 0;
}
""",
            "8",
            make_trace(
                "d3",
                "Rolling O(1) Fee States",
                ["Day", "ahead[0]", "ahead[1]"],
                [["4 (4)", "3", "7"], ["0 (1)", "8", "9"]],
            ),
            "O(N)",
            "O(1)",
            "Constant 4 scalars updated per day.",
            "Also return `ahead[0]` safely handles `n == 0`.",
            vis="dp",
        ),
    ],
    key="Deduct `fee` once per transaction—e.g., inside the sell transition (`Arr[ind] - fee + ahead[0]`).",
    clues=["Unlimited stock transactions with fee per transaction"],
    mistakes=["Subtracting `fee` on BOTH buy and sell", "PDF Space Complexity `O(N2)` typo in Memoization text for `2 * N`"],
    edges=["`fee >= maxProfit` -> `0` trades taken"],
    tip="Either subtract `fee` on buy OR on sell—never both.",
    one="Track rolling `buy/sell` states deducting `fee` on sell in `O(N)` time, `O(1)` space.",
)

# #410 Longest Increasing Subsequence (DP - 41)
problems[410] = std_problem(
    410,
    subtopic="2-Parameter LIS Subsequence Foundation",
    patterns=["LIS DP", "prev_ind Coordinate Shift", "Pick / Not Pick"],
    stmt=(
        "Given integer array `nums`, return the length of the **Longest Strictly Increasing Subsequence (LIS)**."
    ),
    inp="Integer array `nums`.",
    out="Length of longest strictly increasing subsequence.",
    constraints="`1 <= nums.length <= 2500`; `-10^4 <= nums[i] <= 10^4`.",
    example="**Input**: `nums = [10, 9, 2, 5, 3, 7, 101, 18]`\n**Output**: `4` (`[2, 3, 7, 101]`).",
    intuition=(
        "To preserve strictly increasing order (`nums[i] > nums[prevInd]`), recursion needs TWO parameters: current index `i` and previous chosen index `prevInd` (`-1` initially). "
        "Shift `prevInd` by **`+1`** (`dp[i][prevInd + 1]`) so `-1` maps cleanly to column `0`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Memoized Pick/Not-Pick with +1 Coordinate Shift",
            "better",
            True,
            "Memoize `(i, prevInd + 1)` comparing skipping `i` vs taking `i` whenever `prevInd == -1 || arr[i] > arr[prevInd]`.",
            "Teaches the fundamental 2D DP state formulation (`ind, prev_ind + 1`) underlying DP-41 through DP-47.",
            [
                "Base case: `if (i == n) return 0;` (cleaner than `n - 1` and handles empty input too!).",
                "Lookup `dp[i][prevInd + 1]`.",
                "Return `max(skip, take)` updating `prevInd = i` on take."
            ],
            INC + """class Solution {
    int func(int i, int prevInd, const vector<int>& arr, vector<vector<int>>& dp) {
        if (i == (int)arr.size()) return 0;
        if (dp[i][prevInd + 1] != -1) return dp[i][prevInd + 1];
        int notTake = func(i + 1, prevInd, arr, dp);
        int take = (prevInd == -1 || arr[i] > arr[prevInd]) ? 1 + func(i + 1, i, arr, dp) : 0;
        return dp[i][prevInd + 1] = max(take, notTake);
    }
public:
    int LIS(const vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> dp(n, vector<int>(n + 1, -1));
        return func(0, -1, nums, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.LIS({10, 9, 2, 5, 3, 7, 101, 18}) << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d1",
                "Pick/Skip Path for [10,9,2,5,3,7,101,18]",
                ["i (nums[i])", "prevInd", "Decision", "Subsequence Built"],
                [["2 (2)", "-1", "Take", "[2]"], ["3 (5)", "2", "Skip (4 matches better later)", "[2]"], ["4 (3)", "2", "Take", "[2, 3]"], ["5 (7)", "4", "Take", "[2, 3, 7]"], ["6 (101)", "5", "Take", "[2, 3, 7, 101] -> len 4"]],
            ),
            "O(N^2)",
            "O(N^2)",
            "`N * (N + 1)` DP states computed at most once.",
            "Can be tightened to `O(N)` space (`dp[i]` tabulation in DP-42) and `O(N log N)` time (Binary Search in DP-43).",
            tricky="Coordinate shift `prevInd + 1` prevents out-of-bounds access when `prevInd == -1`; use `i == n -> 0` for clean empty-array safety.",
            vis="dp",
        )
    ],
    key="State `(i, prevInd + 1)` handles `-1` via `+1` coordinate shift; upgrade to 1D `dp[i]` (`DP-42`) or Binary Search (`DP-43`).",
    clues=["Longest strictly increasing subsequence", "2-parameter pick/not-pick DP"],
    mistakes=["Indexing `dp[i][prevInd]` directly when `prevInd == -1`", "Allowing non-strict `>=` instead of strict `>`"],
    edges=["Empty array -> `0`", "Strictly decreasing -> `1`"],
    tip="Notice `O(N^2)` space in `(i, prevInd + 1)` drops immediately to `O(N)` space with the 1D `dp[i]` formulation in DP-42.",
    one="Memoize `(i, prevInd + 1)` deciding take (`nums[i] > nums[prevInd]`) vs skip in `O(N^2)`.",
)

# #411 Printing Longest Increasing Subsequence | (DP - 42)
problems[411] = std_problem(
    411,
    subtopic="1D Tabulation + Predecessor Reconstruction",
    patterns=["1D LIS DP", "Parent Hash Backtracking"],
    stmt=(
        "Given an integer array `nums`, reconstruct and return the **Longest Increasing Subsequence** itself (earliest-index tie-broken when multiple LIS exist)."
    ),
    inp="Integer array `nums`.",
    out="Sequence of integers forming the LIS.",
    constraints="`1 <= nums.length <= 2500`.",
    example="**Input**: `nums = [10, 22, 9, 33, 21, 50, 41, 60, 80]`\n**Output**: `10 22 33 50 60 80`",
    intuition=(
        "Define `dp[i]` as the length of the LIS **ending cleanly at index `i`** (`O(N)` memory instead of `O(N^2)`!). "
        "Whenever `nums[j] < nums[i]` raises `dp[j] + 1 > dp[i]`, record `prev[i] = j` so backtracking from the peak `dp[lastIndex]` recovers the subsequence!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "1D LIS Tabulation with prev[] Backtrack",
            "optimal",
            True,
            "Compute `dp[i]` and predecessor links `prev[i]` for `0 <= j < i`, then walk backward from `lastIndex` and reverse.",
            "`O(N^2)` time with only `O(N)` auxiliary space, and strict `<` comparison preserves earliest-occurrence tie-breaking.",
            [
                "Initialize `dp(n, 1)` and `prev(n, -1)`.",
                "For `i = 0..n-1, j = 0..i-1`: if `nums[j] < nums[i] && dp[j] + 1 > dp[i]`, update `dp[i] = dp[j] + 1` and `prev[i] = j`.",
                "Find first index maximizing `dp[i]` (`lastIndex`).",
                "Walk `prev[lastIndex]` to `-1`, pushing `nums[lastIndex]` and reversing at the end."
            ],
            INC + """class Solution {
public:
    vector<int> longestIncreasingSubsequence(const vector<int>& nums) {
        int n = nums.size();
        if (n == 0) return {};
        vector<int> dp(n, 1), prev(n, -1);
        for (int i = 1; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i] && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1;
                    prev[i] = j;
                }
            }
        }
        int maxLen = 0, lastIndex = 0;
        for (int i = 0; i < n; i++) {
            if (dp[i] > maxLen) {
                maxLen = dp[i];
                lastIndex = i;
            }
        }
        vector<int> lis;
        while (lastIndex != -1) {
            lis.push_back(nums[lastIndex]);
            lastIndex = prev[lastIndex];
        }
        reverse(lis.begin(), lis.end());
        return lis;
    }
};

int main() {
    Solution sol;
    vector<int> lis = sol.longestIncreasingSubsequence({10, 22, 9, 33, 21, 50, 41, 60, 80});
    for (size_t i = 0; i < lis.size(); i++) cout << (i ? " " : "") << lis[i];
    cout << "\\n";
    return 0;
}
""",
            "10 22 33 50 60 80",
            make_trace(
                "d1",
                "dp[] & prev[] Build Trace",
                ["i", "nums[i]", "dp[i]", "prev[i]"],
                [["0", "10", "1", "-1"], ["1", "22", "2", "0"], ["3", "33", "3", "1"], ["5", "50", "4", "3"], ["7", "60", "5", "5"], ["8", "80", "6", "7"]],
            ),
            "O(N^2)",
            "O(N)",
            "Nested quadratic loops fill two `O(N)` arrays; reconstruction is `O(N)`.",
            "Note `dp[j] + 1 > dp[i]` (strict `>`) ensures earliest-occurring indices win ties cleanly.",
            vis="dp",
        )
    ],
    key="`dp[i]` = LIS length ending at `i`, plus `prev[i]` parent pointer recovers the exact LIS sequence in `O(N)` space.",
    clues=["Print / reconstruct LIS elements", "1D `dp[i]` + `prev[i]`"],
    mistakes=["Using Binary Search `temp` array to print LIS directly (`temp` overwrites tail values so it is NOT a valid subsequence!)"],
    edges=["Single element -> `{nums[0]}`", "Empty vector guard"],
    tip="Remember why `temp` in Binary Search (`DP-43`) CANNOT be printed directly: replacing tails in-place alters order!",
    one="Compute 1D `dp[i]` with predecessor links `prev[i]`, walk back from max index, and reverse.",
)

# #412 Longest Increasing Subsequence | Binary Search | (DP - 43)
problems[412] = std_problem(
    412,
    subtopic="Patience Sorting / O(N log N) LIS",
    patterns=["Binary Search LIS", "Patience Sorting", "lower_bound"],
    stmt=(
        "Given an integer array `nums`, compute the length of the **Longest Strictly Increasing Subsequence** in **`O(N log N)`** time using binary search."
    ),
    inp="Integer array `nums`.",
    out="Length of LIS.",
    constraints="`1 <= nums.length <= 10^5`; `-10^4 <= nums[i] <= 10^4`.",
    example="**Input**: `nums = [10, 9, 2, 5, 3, 7, 101, 18]`\n**Output**: `4`",
    intuition=(
        "Maintain a sorted array `temp` where `temp[k]` stores the **smallest possible tail** of any strictly increasing subsequence of length `k + 1`. "
        "Whenever `x > temp.back()`, extend the longest sequence (`temp.push_back(x)`); otherwise overwrite the first element `>= x` via `lower_bound` so future elements extend more easily!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Greedy Tail Array + lower_bound Binary Search",
            "optimal",
            True,
            "Extend `temp` when `nums[i] > temp.back()`, otherwise overwrite `lower_bound(temp.begin(), temp.end(), nums[i])`.",
            "Drops LIS length computation from `O(N^2)` down to `O(N log N)`.",
            [
                "Guard `if (nums.empty()) return 0;`.",
                "Push `nums[0]` into `temp`.",
                "For `i = 1..n-1`: append if `nums[i] > temp.back()`, else overwrite `*lower_bound(temp.begin(), temp.end(), nums[i]) = nums[i]`.",
                "Return `(int)temp.size()`."
            ],
            INC + """class Solution {
public:
    int LIS(const vector<int>& nums) {
        if (nums.empty()) return 0;
        vector<int> temp;
        temp.push_back(nums[0]);
        for (size_t i = 1; i < nums.size(); i++) {
            if (nums[i] > temp.back()) {
                temp.push_back(nums[i]);
            } else {
                auto it = lower_bound(temp.begin(), temp.end(), nums[i]);
                *it = nums[i];
            }
        }
        return static_cast<int>(temp.size());
    }
};

int main() {
    Solution sol;
    cout << sol.LIS({10, 9, 2, 5, 3, 7, 101, 18}) << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d1",
                "Patience Tail Array on [10, 9, 2, 5, 3, 7, 101, 18]",
                ["x", "Rule", "temp after step"],
                [
                    ["10, 9, 2", "lower_bound replaces first", "[2]"],
                    ["5", "5 > 2 append", "[2, 5]"],
                    ["3", "replace 5 via lower_bound", "[2, 3]"],
                    ["7, 101", "append both", "[2, 3, 7, 101]"],
                    ["18", "replace 101", "[2, 3, 7, 18] (len = 4)"],
                ],
            ),
            "O(N log N)",
            "O(N)",
            "Performs one `O(log N)` binary search per element.",
            "`temp` computes only the **length** accurately, NOT the actual subsequence elements.",
            tricky="Use `lower_bound` (first `>= x`) for **strictly** increasing LIS, and `upper_bound` (first `> x`) if non-decreasing `<=` is allowed!",
            vis="dp",
        )
    ],
    key="`lower_bound` maintains minimal tails per LIS length in `O(N log N)` time (`temp.size()` = exact LIS length, NOT exact elements!).",
    clues=["O(N log N) LIS length", "Large N up to 10^5"],
    mistakes=["Using `upper_bound` when strict increase is required", "Printing `temp` thinking it is the LIS"],
    edges=["Duplicate numbers (handled safely by `lower_bound` overwriting in-place)", "Empty array guard"],
    tip="`lower_bound` for strictly `<`, `upper_bound` for non-decreasing `<=`.",
    one="Maintain smallest tails in `temp` using `push_back` or `lower_bound` replacement; return `temp.size()`.",
    corrections=[
        "Added `if (nums.empty()) return 0;` guard before `temp.push_back(nums[0])`."
    ],
)

# #413 Longest Divisible Subset | (DP - 44)
problems[413] = std_problem(
    413,
    subtopic="Sort + LIS Divisibility Chain",
    patterns=["Sorting + 1D LIS", "Predecessor Backtracking"],
    stmt=(
        "Given an array `nums` of distinct positive integers, return the **largest subset** such that for every pair `(a, b)` in the subset, `a % b == 0` or `b % a == 0`."
    ),
    inp="Positive integer array `nums`.",
    out="Elements of largest divisible subset.",
    constraints="`1 <= nums.length <= 1000`; `1 <= nums[i] <= 2 * 10^9`.",
    example="**Input**: `nums = [3, 5, 10, 20]`\n**Output**: `20 10 5` (or `[5, 10, 20]` sorted).",
    intuition=(
        "Order doesn't matter in a subset—so **sort `nums` ascending**! By transitivity of divisibility, if `a < b < c`, `b % a == 0` and `c % b == 0` guarantees **`c % a == 0`** automatically! "
        "This turns the problem directly into Print LIS (`DP-42`) replacing `nums[j] < nums[i]` with **`nums[i] % nums[j] == 0`**!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Sort Ascending + 1D Divisible-LIS DP",
            "optimal",
            True,
            "Sort `nums`, run `dp[i]` with `parent[i]` checking `nums[i] % nums[prevInd] == 0`, and backtrack from `lastIndex`.",
            "Reduces subset divisibility cleanly into `O(n^2)` LIS chain reconstruction.",
            [
                "Sort `nums` ascending.",
                "Initialize `dp(n, 1)` and `parent[i] = i`.",
                "For `prevInd < i`: if `nums[i] % nums[prevInd] == 0 && dp[prevInd] + 1 > dp[i]`, update `dp[i]` and `parent[i] = prevInd`.",
                "Track `lastIndex` with max `dp[i]`, backtrack via `parent` until `parent[i] == i`."
            ],
            INC + """class Solution {
public:
    vector<int> largestDivisibleSubset(vector<int> nums) {
        int n = nums.size();
        if (n == 0) return {};
        sort(nums.begin(), nums.end());
        vector<int> dp(n, 1), parent(n);
        int maxLen = 0, lastIndex = 0;
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            for (int prevInd = 0; prevInd < i; prevInd++) {
                if (nums[i] % nums[prevInd] == 0 && dp[prevInd] + 1 > dp[i]) {
                    dp[i] = dp[prevInd] + 1;
                    parent[i] = prevInd;
                }
            }
            if (dp[i] > maxLen) {
                maxLen = dp[i];
                lastIndex = i;
            }
        }
        vector<int> ans;
        int i = lastIndex;
        while (parent[i] != i) {
            ans.push_back(nums[i]);
            i = parent[i];
        }
        ans.push_back(nums[i]);
        reverse(ans.begin(), ans.end());
        return ans;
    }
};

int main() {
    Solution sol;
    vector<int> ans = sol.largestDivisibleSubset({3, 5, 10, 20});
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}
""",
            "5 10 20",
            make_trace(
                "d1",
                "Sorted Divisible DP on [3, 5, 10, 20]",
                ["i (nums[i])", "Divisible Prev", "dp[i]", "parent[i]"],
                [["0 (3)", "-", "1", "0"], ["1 (5)", "-", "1", "1"], ["2 (10)", "5", "2", "1"], ["3 (20)", "10", "3", "2"]],
            ),
            "O(n^2)",
            "O(n)",
            "Sorting takes `O(n log n)` and LIS DP takes `O(n^2)`.",
            "Assumes positive integers (`% 0` is undefined).",
            tricky="Without sorting first, `[10, 5, 20]` wouldn't catch `10` extending `5` left-to-right!",
            vis="dp",
        )
    ],
    key="Sort ascending first so divisibility becomes transitive; replace `nums[j] < nums[i]` in Print LIS with `nums[i] % nums[j] == 0`.",
    clues=["Largest pairwise divisible subset", "Order doesn't matter (subset, not subsequence)"],
    mistakes=["Forgetting `sort()` before LIS loop", "Dividing by `0` if unsorted or zero allowed"],
    edges=["Single integer -> itself", "Prime numbers `{2, 3, 5, 7}` -> size `1` subset"],
    tip="Whenever a **subset** problem asks for transitive pairwise relations, sort first so subsequence DP applies cleanly!",
    one="Sort `nums`, run Print LIS with `nums[i] % nums[prev] == 0`, and backtrack.",
)

# #414 Longest String Chain | (DP - 45)
problems[414] = std_problem(
    414,
    subtopic="Sort-by-Length + Predecessor LIS",
    patterns=["Length-Sorted LIS", "Two-Pointer 1-Char Diff"],
    stmt=(
        "Given word list `words[]`, build the **longest string chain** where each next word is formed by inserting **exactly one character** anywhere into the previous word."
    ),
    inp="Vector of strings `words`.",
    out="Maximum length of a valid word chain.",
    constraints="`1 <= words.length <= 1000`; `1 <= words[i].length <= 16`.",
    example="**Input**: `words = [\"a\", \"ab\", \"abc\", \"abcd\", \"abcde\"]`\n**Output**: `5`",
    intuition=(
        "Because chain order adds `+1` length per step, **sort `words` by string length ascending**. "
        "Now run 1D LIS (`DP-42`) replacing `<` with a linear two-pointer check verifying `s` differs from `t` by **1 inserted character**!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Length Sort + Two-Pointer 1D LIS DP",
            "optimal",
            True,
            "Sort words by size ascending, then run 1D `dp[i]` testing `checkPossible(words[i], words[j])` via two pointers.",
            "Exact `O(N^2 * M)` chain DP (`M` = word length) with only `O(N)` auxiliary space.",
            [
                "Sort `words` by `s.size() < t.size()`.",
                "Define `checkPossible(s, t)` checking `s.size() == t.size() + 1` and advancing `i, j` when `s[i] == t[j]`, else `i++` (returns `i == s.size() && j == t.size()`? Wait: if extra char is at END of `s`, `j` reaches `t.size()` BEFORE `i` reaches `s.size()`, loop advances final `i++`, and `j == t.size()` returns `true`!).",
                "Loop `i, j` updating `dp[i] = max(dp[i], dp[j] + 1)`."
            ],
            INC + """class Solution {
    static bool compare(const string& s, const string& t) {
        return s.size() < t.size();
    }

    bool checkPossible(const string& s, const string& t) {
        if (s.size() != t.size() + 1) return false;
        size_t i = 0, j = 0;
        while (i < s.size()) {
            if (j < t.size() && s[i] == t[j]) {
                i++; j++;
            } else {
                i++;
            }
        }
        return i == s.size() && j == t.size();
    }

public:
    int longestStringChain(vector<string> words) {
        int n = words.size();
        sort(words.begin(), words.end(), compare);
        vector<int> dp(n, 1);
        int maxLen = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (checkPossible(words[i], words[j]) && dp[i] < dp[j] + 1) {
                    dp[i] = dp[j] + 1;
                }
            }
            maxLen = max(maxLen, dp[i]);
        }
        return maxLen;
    }
};

int main() {
    Solution sol;
    cout << sol.longestStringChain({"a", "ab", "abc", "abcd", "abcde"}) << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d1",
                "Chain Length Progression",
                ["i", "word", "Best Pred j", "dp[i]"],
                [["0", "a", "-", "1"], ["1", "ab", "0 (a)", "2"], ["2", "abc", "1 (ab)", "3"], ["4", "abcde", "3 (abcd)", "5"]],
            ),
            "O(N^2 * M)",
            "O(N)",
            "Pairs `(i, j)` compare strings of length `<= M`.",
            "Alternatively hashing `O(M)` deletions of each word drops complexity to `O(N * M^2)` (faster when `N` is large and `M <= 16`).",
            tricky="Must sort by `s.size() < t.size()`—default lexicographical `sort(words)` puts `\"bd\"` AFTER `\"abcd\"`!",
            vis="dp",
        )
    ],
    key="Sort words by length ascending, then run 1D LIS checking 1-character insertion via two pointers.",
    clues=["Chain of strings adding 1 char per step", "Order of words in input doesn't matter"],
    mistakes=["Sorting lexicographically instead of by length (`s.size() < t.size()`)", "Requiring `t` to be a prefix instead of allowing insertion at ANY index"],
    edges=["Empty words list -> `0`", "Multiple words of same length -> no transition between same-length words"],
    tip="Remember `s[i] != t[j]` only advances `i` (the longer string): if 2+ mismatches happen, `j` finishes short of `t.size()`!",
    one="Sort by string length, run 1D LIS where `checkPossible(s, t)` verifies 1-char insertion via two pointers.",
)

# #415 Longest Bitonic Subsequence | (DP - 46)
problems[415] = std_problem(
    415,
    subtopic="Bidirectional Prefix + Suffix LIS",
    patterns=["Forward LIS + Backward LIS", "Bitonic Peak Merge"],
    stmt=(
        "Given array `arr[]` of size `n`, return the length of the **Longest Bitonic Subsequence**—a subsequence that **strictly increases then strictly decreases** (purely increasing or purely decreasing subsequences are also allowed in Striver DP-46)."
    ),
    inp="Integer array `arr` of size `n`.",
    out="Maximum bitonic subsequence length.",
    constraints="`1 <= n <= 10^3`; `-10^4 <= arr[i] <= 10^4`.",
    example="**Input**: `arr = [5, 1, 4, 2, 3, 6, 8, 7]`\n**Output**: `6` (`[1, 2, 3, 6, 8, 7]`).",
    intuition=(
        "Every bitonic subsequence peaks at some index `i`: a **strictly increasing subsequence ending at `i`** (`LIS_dp[i]`) followed by a **strictly decreasing subsequence starting at `i`** (`LDS_dp[i]`, computed as backward LIS from right to left!). "
        "Combine at every peak `i`: **`LIS_dp[i] + LDS_dp[i] - 1`** (subtracting `1` so peak `arr[i]` isn't counted twice!)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Forward LIS + Backward LIS Peak Merge",
            "optimal",
            True,
            "Compute `LIS_dp[i]` forward (`0 -> n-1`) and `LDS_dp[i]` backward (`n-1 -> 0`), then maximize `LIS_dp[i] + LDS_dp[i] - 1`.",
            "Symmetric two-pass `O(N^2)` DP captures every mountain shape cleanly in `O(N)` space.",
            [
                "Compute `LIS_dp[i]` = longest increasing subsequence ending at `i`.",
                "Compute `LDS_dp[i]` = longest increasing subsequence ending at `i` when scanning from `n - 1` down to `0` (`arr[next] < arr[i]`).",
                "Maximize `LIS_dp[i] + LDS_dp[i] - 1` across `i = 0..n-1`."
            ],
            INC + """class Solution {
public:
    int LongestBitonicSequence(const vector<int>& arr) {
        int n = arr.size();
        vector<int> LIS_dp(n, 1), LDS_dp(n, 1);
        for (int i = 0; i < n; i++) {
            for (int prev = 0; prev < i; prev++) {
                if (arr[prev] < arr[i] && LIS_dp[i] < LIS_dp[prev] + 1)
                    LIS_dp[i] = LIS_dp[prev] + 1;
            }
        }
        int maxLen = 0;
        for (int i = n - 1; i >= 0; i--) {
            for (int next = n - 1; next > i; next--) {
                if (arr[next] < arr[i] && LDS_dp[i] < LDS_dp[next] + 1)
                    LDS_dp[i] = LDS_dp[next] + 1;
            }
            maxLen = max(maxLen, LIS_dp[i] + LDS_dp[i] - 1);
        }
        return maxLen;
    }
};

int main() {
    Solution sol;
    cout << sol.LongestBitonicSequence({5, 1, 4, 2, 3, 6, 8, 7}) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d1",
                "Forward LIS & Backward LDS on [5, 1, 4, 2, 3, 6, 8, 7]",
                ["i", "arr[i]", "LIS_dp[i]", "LDS_dp[i]", "LIS + LDS - 1"],
                [
                    ["1", "1", "1", "1", "1"],
                    ["5", "6", "4 (1,2,3,6)", "1", "4"],
                    ["6", "8", "5 (1,2,3,6,8)", "2 (8,7)", "6 (peak!)"],
                    ["7", "7", "5", "1", "5"],
                ],
            ),
            "O(N^2)",
            "O(N)",
            "Two independent quadratic passes over length-`N` arrays.",
            "If a variant strictly requires BOTH an increasing AND decreasing slope (e.g. GfG stricter variant), require `LIS_dp[i] > 1 && LDS_dp[i] > 1` before updating `maxLen`.",
            tricky="Subtract `- 1` at the peak `i` so `arr[i]` is counted only once between `LIS_dp[i]` and `LDS_dp[i]`.",
            vis="dp",
        )
    ],
    key="Run LIS from left and LIS from right (`LDS`), then maximize `LIS[i] + LDS[i] - 1`.",
    clues=["First strictly increasing then strictly decreasing subsequence"],
    mistakes=["Forgetting `- 1` at peak `arr[i]`", "Forgetting monotonic subsequences are valid here unless strictly 2-slope constrained (`> 1`)"],
    edges=["Purely increasing/decreasing array (`[10,20,30]`) -> `3` under Striver DP-46 definition (`0` under strict 2-slope variants)"],
    tip="For `arr = [10,20,30,40,50,40,30,20]`, `LIS_dp[4]=5` and `LDS_dp[4]=4`, giving `5 + 4 - 1 = 8` (correct!).",
    one="Combine forward `LIS[i]` and backward `LDS[i]` via `max(LIS[i] + LDS[i] - 1)` in `O(N^2)`.",
    corrections=[
        "Source PDF dry run on `[10,20,30,40,50,40,30,20]` misprinted `LDS_dp = [1,2,3,4,5,4,3,2]` (`5+5-1=9?`); exact values are `LIS=[1,2,3,4,5,3,2,1]`, `LDS=[1,2,3,4,4,3,2,1]`, yielding `5 + 4 - 1 = 8`."
    ],
)

# #416 Number of Longest Increasing Subsequences | (DP - 47)
problems[416] = std_problem(
    416,
    subtopic="Counting Optimal LIS Subsequences",
    patterns=["1D LIS + Count Array", "Way Summation"],
    stmt=(
        "Given an integer array `nums`, return the **number of Longest Increasing Subsequences** present in `nums`."
    ),
    inp="Integer array `nums`.",
    out="Total count of longest increasing subsequences.",
    constraints="`1 <= nums.length <= 2000`.",
    example="**Input**: `nums = [1, 3, 5, 4, 7]`\n**Output**: `2` (`[1, 3, 4, 7]` and `[1, 3, 5, 7]`).",
    intuition=(
        "Maintain two arrays alongside each other: `dp[i]` (max LIS length ending at `i`) and `ct[i]` (**number of LIS** of length `dp[i]` ending at `i`). "
        "If `nums[j] < nums[i]`: a **strictly longer** chain (`dp[j] + 1 > dp[i]`) resets `ct[i] = ct[j]`, while an **equal-length** tie (`dp[j] + 1 == dp[i]`) **adds** `ct[i] += ct[j]`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Dual Length & Count 1D DP",
            "optimal",
            True,
            "Maintain `dp[i]` and `ct[i]` across `0 <= j < i`, then sum `ct[i]` for every `i` achieving global `maxi = max(dp[i])`.",
            "Tracks exact optimal path multiplicity alongside LIS lengths in a single `O(N^2)` pass.",
            [
                "Initialize `dp(n, 1), ct(n, 1)` and `maxi = 1`.",
                "For `j < i` with `arr[j] < arr[i]`: if `dp[j] + 1 > dp[i]`, set `dp[i] = dp[j] + 1; ct[i] = ct[j];` (inherit count); else if `dp[j] + 1 == dp[i]`, add `ct[i] += ct[j]`.",
                "Track `maxi = max(maxi, dp[i])`; sum `ct[i]` wherever `dp[i] == maxi`."
            ],
            INC + """class Solution {
public:
    int findNumberOfLIS(const vector<int>& arr) {
        int n = arr.size();
        if (n == 0) return 0;
        vector<int> dp(n, 1), ct(n, 1);
        int maxi = 1;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (arr[j] < arr[i] && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1;
                    ct[i] = ct[j];
                } else if (arr[j] < arr[i] && dp[j] + 1 == dp[i]) {
                    ct[i] += ct[j];
                }
            }
            maxi = max(maxi, dp[i]);
        }
        int countLIS = 0;
        for (int i = 0; i < n; i++) {
            if (dp[i] == maxi) countLIS += ct[i];
        }
        return countLIS;
    }
};

int main() {
    Solution sol;
    cout << sol.findNumberOfLIS({1, 5, 4, 3, 2, 6, 7, 2}) << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d1",
                "Length & Count Trace on [1, 5, 4, 3, 2, 6, 7, 2]",
                ["i", "arr[i]", "dp[i]", "ct[i]"],
                [["0", "1", "1", "1"], ["1..4", "5,4,3,2", "2,2,2,2", "1,1,1,1"], ["5", "6", "3", "4"], ["6", "7", "4 (max)", "4"]],
            ),
            "O(N^2)",
            "O(N)",
            "Quadratic loop tracks both max length and path counts in two `O(N)` arrays.",
            "Remember multiple indices can tie for `maxi`, so always sum `ct[i]` over ALL `i` where `dp[i] == maxi`!",
            tricky="When `dp[j] + 1 > dp[i]`, **copy** `ct[i] = ct[j]` (don't `+=`, because prior shorter paths to `i` are discarded!).",
            vis="dp",
        )
    ],
    key="Maintain parallel `dp[i]` (length) and `ct[i]` (count): longer -> `ct[i] = ct[j]`, tie -> `ct[i] += ct[j]`; sum `ct[i]` at `dp[i] == maxi`.",
    clues=["Count number of Longest Increasing Subsequences"],
    mistakes=["Adding `ct[i] += ct[j]` instead of resetting `ct[i] = ct[j]` when a strictly longer sequence is found", "Only returning `max(ct[i])` instead of summing all indices where `dp[i] == maxi`"],
    edges=["All identical elements `[2,2,2]` -> `maxi = 1`, `ct = [1,1,1]` -> total `3`"],
    tip="Inherit on strict improvement (`ct[i] = ct[j]`), accumulate on tie (`ct[i] += ct[j]`).",
    one="Track `dp[i]` and `ct[i]` in parallel, then sum `ct[i]` for every index reaching maximum LIS length.",
)

# #417 Matrix Chain Multiplication | (DP - 48)
problems[417] = std_problem(
    417,
    subtopic="Partition / Interval DP Foundation",
    patterns=["Partition DP", "Split Point k", "Memoization"],
    stmt=(
        "Given array `arr` of size `n` representing `n - 1` matrices where `A_i` has dimension `arr[i - 1] x arr[i]` (`1 <= i < n`), find the **minimum scalar multiplications** required to parenthesize and multiply all matrices."
    ),
    inp="Dimension array `arr` (`[40, 20, 30, 10, 30]`).",
    out="Minimum scalar multiplications.",
    constraints="`2 <= n <= 100`; `1 <= arr[i] <= 500`.",
    example="**Input**: `arr = [40, 20, 30, 10, 30]`\n**Output**: `26000`",
    intuition=(
        "Welcome to **Partition DP (`f(i, j)`)**! To multiply chain `A_i .. A_j`, test every split point `k in [i .. j - 1]`: "
        "pay `f(i, k)` for the left subchain (`arr[i - 1] x arr[k]`), pay `f(k + 1, j)` for the right subchain (`arr[k] x arr[j]`), plus **`arr[i - 1] * arr[k] * arr[j]`** to multiply the resulting two matrices!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Pure Partition Recursion",
            "brute",
            True,
            "Try every partition `k = i..j - 1` recursively from `(1, n - 1)`.",
            "Establishes the exact Partition DP recurrence before caching `(i, j)` intervals.",
            [
                "Base case: `if (i == j) return 0;` (single matrix needs 0 multiplications).",
                "For `k = i..j - 1`: sum `f(i, k) + f(k + 1, j) + arr[i - 1] * arr[k] * arr[j]` and minimize."
            ],
            INC + """class Solution {
public:
    int matrixChainOrder(const vector<int>& arr, int i, int j) {
        if (i == j) return 0;
        int minCost = INT_MAX;
        for (int k = i; k < j; k++) {
            int total = matrixChainOrder(arr, i, k)
                      + matrixChainOrder(arr, k + 1, j)
                      + arr[i - 1] * arr[k] * arr[j];
            minCost = min(minCost, total);
        }
        return minCost;
    }
};

int main() {
    vector<int> arr = {40, 20, 30, 10, 30};
    Solution sol;
    cout << sol.matrixChainOrder(arr, 1, arr.size() - 1) << "\\n";
    return 0;
}
""",
            "26000",
            make_trace(
                "d1",
                "Recursive Split Search on [40,20,30,10,30]",
                ["Interval (i, j)", "Split k", "Combine Cost", "Min Total"],
                [["(2, 3)", "k=2", "20*30*10 = 6000", "6000"], ["(1, 3)", "k=1", "40*20*10 + 6000", "14000"], ["(1, 4)", "k=3", "14000 + 40*10*30", "26000"]],
            ),
            "Exponential (Catalan numbers `O(4^n / n^{3/2})`, ~`O(2^n)`)",
            "O(n) stack",
            "Explores overlapping parenthesizations repeatedly.",
            "Too slow for `n > 15` without memoization.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Top-Down Interval Memoization",
            "optimal",
            True,
            "Cache every subchain result `(i, j)` in a 2D `dp[n][n]` matrix.",
            "Collapses exponential splits to `O(n^3)` polynomial time.",
            [
                "Base case: `if (i == j) return 0;`.",
                "Lookup `dp[i][j]` (`-1` = uncomputed).",
                "Sweep `k = i..j - 1` saving minimum cost in `dp[i][j]`."
            ],
            INC + """class Solution {
    int solve(const vector<int>& arr, int i, int j, vector<vector<int>>& dp) {
        if (i == j) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int minCost = INT_MAX;
        for (int k = i; k < j; k++) {
            int total = solve(arr, i, k, dp) + solve(arr, k + 1, j, dp) + arr[i - 1] * arr[k] * arr[j];
            minCost = min(minCost, total);
        }
        return dp[i][j] = minCost;
    }
public:
    int matrixChainOrder(const vector<int>& arr) {
        int n = arr.size();
        vector<vector<int>> dp(n, vector<int>(n, -1));
        return solve(arr, 1, n - 1, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.matrixChainOrder({40, 20, 30, 10, 30}) << "\\n";
    return 0;
}
""",
            "26000",
            make_trace(
                "d2",
                "Memoized Subchains dp[i][j]",
                ["i \\ j", "1", "2", "3", "4"],
                [["1", "0", "24000", "14000", "26000"], ["2", "-", "0", "6000", "12000"]],
            ),
            "O(n^3)",
            "O(n^2) + O(n) stack",
            "`O(n^2)` interval pairs each looping `O(n)` split points `k`.",
            "Start from `(1, n - 1)`, NOT `(0, n - 1)`, because matrix `1` owns dimensions `arr[0] x arr[1]`!",
            tricky="Call `solve(arr, 1, n - 1)` so `i - 1` stays valid at `i = 1` (`arr[0]`).",
            vis="dp",
        ),
    ],
    key="Partition interval `[i..j]` at `k in [i..j-1]`: `f(i, k) + f(k+1, j) + arr[i-1]*arr[k]*arr[j]` starting from `(1, n-1)`.",
    clues=["Minimum scalar multiplications for matrix chain", "Partition DP `[i..j]`"],
    mistakes=["Starting `i` at `0` (`arr[i - 1]` goes out-of-bounds!)", "Looping `k <= j` instead of `k < j` (causes empty right partition `k+1 > j`)"],
    edges=["Only 1 matrix (`n == 2`) -> single multiplication `0`? Wait: `arr = [p, q]` is 1 matrix (`1 == n-1`) -> `0`!"],
    tip="Remember Partition DP's 3 rules: 1) block `(i, j)`, 2) base `i == j -> 0`, 3) try every split `k` and take min!",
    one="Try all splits `k` in `[i, j - 1]` with `dp[i][j]` caching in `O(n^3)` time.",
)

# #418 Matrix Chain Multiplication | Tabulation Method | (DP - 49)
problems[418] = std_problem(
    418,
    subtopic="Bottom-Up Interval Length Tabulation",
    patterns=["Partition DP Tabulation", "Increasing Length Sweep"],
    stmt=(
        "Implement the **iterative Bottom-Up Tabulation** method for Matrix Chain Multiplication on dimension array `nums` of size `n` (`n - 1` matrices)."
    ),
    inp="Dimension array `nums` (`[10, 15, 20, 25]`).",
    out="Minimum scalar multiplications.",
    constraints="`2 <= n <= 100`; `1 <= nums[i] <= 500`.",
    example="**Input**: `nums = [10, 15, 20, 25]`\n**Output**: `8000` (`(A1 x A2) x A3 = 10*15*20 + 10*20*25 = 8000`).",
    intuition=(
        "In bottom-up MCM, subchain `dp[i][j]` needs smaller intervals `(i, k)` and `(k + 1, j)` already finished! "
        "Two clean ways guarantee bottom-up order: sweep **`len = 2..n-1`** (shorter chains first), or sweep **`i = n-1..1` and `j = i+1..n-1`**."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Bottom-Up Length-Ordered Tabulation",
            "optimal",
            True,
            "Initialize `dp[i][i] = 0`, then iterate chain lengths `len = 2..n - 1`, computing `dp[i][j]` across splits `k = i..j - 1`.",
            "Eliminates recursion completely while guaranteeing all smaller intervals `(i, k)` and `(k + 1, j)` are finalized first.",
            [
                "Set `dp[i][i] = 0` for `i = 1..n - 1`.",
                "Loop `len = 2..n - 1`: for each start `i = 1..n - len`, set `j = i + len - 1`.",
                "Minimize `dp[i][k] + dp[k + 1][j] + nums[i - 1] * nums[k] * nums[j]` over `k = i..j - 1`.",
                "Return `dp[1][n - 1]`."
            ],
            INC + """class Solution {
public:
    int matrixMultiplication(const vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> dp(n, vector<int>(n, INT_MAX));
        for (int i = 1; i < n; i++) dp[i][i] = 0;
        for (int len = 2; len < n; len++) {
            for (int i = 1; i <= n - len; i++) {
                int j = i + len - 1;
                for (int k = i; k < j; k++) {
                    int cost = dp[i][k] + dp[k + 1][j] + nums[i - 1] * nums[k] * nums[j];
                    dp[i][j] = min(dp[i][j], cost);
                }
            }
        }
        return dp[1][n - 1];
    }
};

int main() {
    Solution sol;
    cout << sol.matrixMultiplication({10, 15, 20, 25}) << "\\n";
    return 0;
}
""",
            "8000",
            make_trace(
                "d1",
                "Length-Ordered Tabulation on [10, 15, 20, 25]",
                ["len", "Interval (i, j)", "Splits Checked", "dp[i][j]"],
                [["1", "(1,1),(2,2),(3,3)", "base", "0"], ["2", "(1,2), (2,3)", "k=1 / k=2", "3000, 7500"], ["3", "(1,3)", "k=1 (11250), k=2 (8000)", "8000"]],
            ),
            "O(N^3)",
            "O(N^2)",
            "Three nested loops (`len, i, k`) over `N^2` interval states.",
            "Diagonal / length traversal order is essential so `dp[k+1][j]` isn't still `INT_MAX`.",
            tricky="Remember `j = i + len - 1`: when `len = n - 1` and `i = 1`, `j = n - 1` covers all `n - 1` matrices!",
            vis="dp",
        )
    ],
    key="Tabulate Partition DP by **chain length `len = 2..n - 1`** (or backward `i` & forward `j`) so subintervals finish first.",
    clues=["Bottom-up MCM tabulation", "Diagonal / chain-length DP fill"],
    mistakes=["Looping `i` and `j` both ascending (`dp[k+1][j]` hasn't been computed yet!)"],
    edges=["`nums = [4, 2, 3]` (`n = 3`) -> `len = 2` computes `dp[1][2] = 24`"],
    tip="Either loop `len = 2..n-1` (`i` forward) OR loop `i = n-1..1` (`j = i+1..n-1`)—both compute shorter intervals before longer ones!",
    one="Iterate `len = 2..n-1`, compute `dp[i][i+len-1]` over splits `k`, and return `dp[1][n-1]`.",
)

# #419 Minimum Cost to Cut the Stick | (DP - 50)
problems[419] = std_problem(
    419,
    subtopic="Boundary-Padded Partition DP",
    patterns=["Partition DP", "Sorted Cut Boundaries", "Independent Subsegments"],
    stmt=(
        "Given a wooden stick of length `n` and integer array `cuts` of positions where you must make cuts (cost of cutting any stick piece equals its current length), return the **minimum total cost** over all possible cut orderings."
    ),
    inp="Stick length `n` and vector `cuts`.",
    out="Minimum total cutting cost.",
    constraints="`2 <= n <= 10^6`; `1 <= cuts.length <= 100`; `1 <= cuts[i] <= n - 1`.",
    example="**Input**: `n = 7, cuts = [3, 5, 1, 4]`\n**Output**: `16`",
    intuition=(
        "**Sort `cuts` and pad `0` at front and `n` at back**! Why? Because once `cuts` is sorted, choosing split cut `cuts[ind]` inside `[i..j]` divides the remaining cuts into two **completely independent** subranges `[i..ind-1]` and `[ind+1..j]`, and the piece length being cut right now is simply `cuts[j + 1] - cuts[i - 1]`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Pure Partition Recursion",
            "brute",
            True,
            "Sort padded `cuts`, then try every `ind in [i..j]` summing `(cuts[j+1] - cuts[i-1]) + f(i, ind-1) + f(ind+1, j)`.",
            "Demonstrates subsegment independence once `cuts` is sorted.",
            [
                "Prepend `0`, append `n`, and sort `cuts`.",
                "Base case: `if (i > j) return 0;` (no remaining cuts in range).",
                "Try `ind = i..j` paying `cuts[j+1] - cuts[i-1]`."
            ],
            INC + """class Solution {
    int solve(int i, int j, const vector<int>& cuts) {
        if (i > j) return 0;
        int mini = INT_MAX;
        for (int ind = i; ind <= j; ind++) {
            int cost = cuts[j + 1] - cuts[i - 1] + solve(i, ind - 1, cuts) + solve(ind + 1, j, cuts);
            mini = min(mini, cost);
        }
        return mini;
    }
public:
    int minimumCost(int n, int c, vector<int> cuts) {
        cuts.push_back(n);
        cuts.insert(cuts.begin(), 0);
        sort(cuts.begin(), cuts.end());
        return solve(1, c, cuts);
    }
};

int main() {
    Solution sol;
    vector<int> cuts = {3, 5, 1, 4};
    cout << sol.minimumCost(7, cuts.size(), cuts) << "\\n";
    return 0;
}
""",
            "16",
            make_trace(
                "d1",
                "Sorted Padded Cuts [0, 1, 3, 4, 5, 7]",
                ["Interval (i,j)", "Piece Len", "First Cut ind", "Total Cost"],
                [["(1, 4)", "7 - 0 = 7", "ind=2 (cut at 3)", "7 + left(2) + right(7) = 16"]],
            ),
            "O(2^C) (Catalan branching)",
            "O(C) stack",
            "Re-evaluates shared `[i..j]` cut intervals repeatedly.",
            "Exponential blowup when `C > 20`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Top-Down Memoization",
            "better",
            True,
            "Cache `solve(i, j)` in a `(c + 1) x (c + 1)` DP matrix.",
            "Drops time from exponential to `O(C^3)` (`C <= 100` runs in ~1ms regardless of `n <= 10^6`!).",
            [
                "Sort padded `cuts = {0, ..., n}`.",
                "Cache `dp[i][j]` (`c + 1` size)."
            ],
            INC + """class Solution {
    int solve(int i, int j, const vector<int>& cuts, vector<vector<int>>& dp) {
        if (i > j) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int mini = INT_MAX;
        for (int ind = i; ind <= j; ind++) {
            int cost = cuts[j + 1] - cuts[i - 1] + solve(i, ind - 1, cuts, dp) + solve(ind + 1, j, cuts, dp);
            mini = min(mini, cost);
        }
        return dp[i][j] = mini;
    }
public:
    int minimumCost(int n, int c, vector<int> cuts) {
        cuts.push_back(n);
        cuts.insert(cuts.begin(), 0);
        sort(cuts.begin(), cuts.end());
        vector<vector<int>> dp(c + 1, vector<int>(c + 1, -1));
        return solve(1, c, cuts, dp);
    }
};

int main() {
    Solution sol;
    vector<int> cuts = {3, 5, 1, 4};
    cout << sol.minimumCost(7, cuts.size(), cuts) << "\\n";
    return 0;
}
""",
            "16",
            make_trace(
                "d2",
                "Memoized Cut Subranges [0,1,3,4,5,7]",
                ["(i, j)", "Segment [cuts[i-1]..cuts[j+1]]", "dp[i][j]"],
                [["(1, 1)", "[0..3]", "3"], ["(3, 4)", "[3..7]", "7 (cut 5->4)"], ["(1, 4)", "[0..7]", "16"]],
            ),
            "O(C^3)",
            "O(C^2) + O(C) stack",
            "Notice complexity depends only on `C = cuts.size()`, completely independent of stick length `n`!",
            "Recursion stack `O(C)`.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "Bottom-Up Tabulation (Size c + 2)",
            "optimal",
            True,
            "Allocate `dp[c + 2][c + 2]` initialized to `0`, sweeping `i` backward (`c..1`) and `j` forward (`i..c`).",
            "Eliminates recursion and safely guards `dp[ind + 1][j]` when `ind == c` via `c + 2` padding.",
            [
                "Sort padded `cuts` (`0` and `n`).",
                "Sweep `i = c` down to `1`, `j = i` up to `c`: minimize `cuts[j + 1] - cuts[i - 1] + dp[i][ind - 1] + dp[ind + 1][j]`."
            ],
            INC + """class Solution {
public:
    int minimumCost(int n, int c, vector<int> cuts) {
        cuts.push_back(n);
        cuts.insert(cuts.begin(), 0);
        sort(cuts.begin(), cuts.end());
        vector<vector<int>> dp(c + 2, vector<int>(c + 2, 0));
        for (int i = c; i >= 1; i--) {
            for (int j = i; j <= c; j++) {
                int mini = INT_MAX;
                for (int ind = i; ind <= j; ind++) {
                    int cost = cuts[j + 1] - cuts[i - 1] + dp[i][ind - 1] + dp[ind + 1][j];
                    mini = min(mini, cost);
                }
                dp[i][j] = mini;
            }
        }
        return dp[1][c];
    }
};

int main() {
    Solution sol;
    vector<int> cuts = {3, 5, 1, 4};
    cout << sol.minimumCost(7, cuts.size(), cuts) << "\\n";
    return 0;
}
""",
            "16",
            make_trace(
                "d3",
                "Tabulation i=c..1, j=i..c",
                ["i \\ j", "1", "2", "3", "4"],
                [["4", "-", "-", "-", "4"], ["3", "-", "-", "4", "7"], ["1", "3", "7", "11", "16"]],
            ),
            "O(C^3)",
            "O(C^2)",
            "Three nested loops over sorted cut indices `1..c`.",
            "Remember `c + 2` dimension so `ind = c -> dp[c + 1][c]` reads `0` cleanly!",
            tricky="Sorting `cuts` BEFORE padding (or after inserting `0` and `n`) is mandatory—unsorted `cuts` break subrange independence!",
            vis="dp",
        ),
    ],
    key="Pad `{0, ..., n}`, **sort**, and partition on cut indices `1..c` with segment cost `cuts[j+1] - cuts[i-1]`.",
    clues=["Cut stick at given positions minimizing length cost", "Unsorted cuts order doesn't matter"],
    mistakes=["Forgetting `sort(cuts)` so left/right intervals overlap", "Allocating `dp[c+1][c+1]` in Tabulation instead of `c + 2` (`dp[ind+1][j]` overflows!)"],
    edges=["Single cut `[x]` -> cost `n`", "`n = 10^6` works fast because DP state is `C x C`, not `n x n`!"],
    tip="Notice `dp[i][ind-1]` and `dp[ind+1][j]` both stay in bounds when `dp` is `(c+2) x (c+2)` initialized to `0`!",
    one="Sort `0`-and-`n` padded `cuts`, then sweep `i=c..1, j=i..c` minimizing `cuts[j+1] - cuts[i-1] + left + right`.",
)

# #420 Burst Balloons | Partition DP | (DP - 51)
problems[420] = std_problem(
    420,
    subtopic="Reverse Thinking Partition DP (Last Element Burst)",
    patterns=["Reverse Partition DP", "Boundary Padding (1)", "Independent Subproblems"],
    stmt=(
        "Given `n` balloons indexed `0..n-1` with values `nums[]`, bursting balloon `k` earns `nums[left] * nums[k] * nums[right]` (using `1` outside boundaries) and removes balloon `k` (so its left and right neighbors become adjacent!). Return **maximum coins** obtainable."
    ),
    inp="Integer array `nums`.",
    out="Maximum total coins.",
    constraints="`1 <= nums.length <= 300`; `0 <= nums[i] <= 100`.",
    example="**Input**: `nums = [3, 1, 5, 8]`\n**Output**: `167` (`burst 1 -> 5 -> 3 -> 8`: `15 + 40 + 24 + 88?` -> `3*1*5 + 3*5*8 + 1*3*8 + 1*8*1 = 15 + 120 + 24 + 8 = 167`).",
    intuition=(
        "**Think in reverse: choose the LAST balloon `k` to burst in `[i..j]`**, NOT the first! "
        "If `k` is burst *last* inside `[i..j]`, then every balloon in `[i..k-1]` and `[k+1..j]` is already gone—so `k`'s adjacent neighbors are **guaranteed to be `nums[i - 1]` and `nums[j + 1]`**, making left and right subproblems completely independent!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Pure Reverse-Partition Recursion",
            "brute",
            True,
            "Pad `1` on both ends and pick last-burst balloon `k in [i..j]` earning `nums[i-1] * nums[k] * nums[j+1]` plus independent subintervals.",
            "Establishes why reverse-order thinking isolates `[i..k-1]` and `[k+1..j]`.",
            [
                "Insert `1` at beginning and end of `nums`.",
                "Base case: `if (i > j) return 0;`.",
                "Try every `k = i..j` as last burst in `[i..j]` maximizing coins."
            ],
            INC + """class Solution {
    int solve(int i, int j, const vector<int>& nums) {
        if (i > j) return 0;
        int maxi = INT_MIN;
        for (int k = i; k <= j; k++) {
            int coins = nums[i - 1] * nums[k] * nums[j + 1] + solve(i, k - 1, nums) + solve(k + 1, j, nums);
            maxi = max(maxi, coins);
        }
        return maxi;
    }
public:
    int maxCoins(vector<int> nums) {
        int n = nums.size();
        nums.insert(nums.begin(), 1);
        nums.push_back(1);
        return solve(1, n, nums);
    }
};

int main() {
    Solution sol;
    cout << sol.maxCoins({3, 1, 5, 8}) << "\\n";
    return 0;
}
""",
            "167",
            make_trace(
                "d1",
                "Last-Burst Choice on [1, 3, 1, 5, 8, 1]",
                ["Interval (i,j)", "Last k (val)", "Boundary Neighbors", "Max Coins"],
                [["(1, 4)", "k=4 (8)", "1 and 1 -> 1*8*1 = 8", "8 + left(159) = 167"]],
            ),
            "Exponential `O(2^N)`",
            "O(N) stack",
            "Redundantly computes overlapping ranges.",
            "Too slow without DP table.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Top-Down Memoization",
            "better",
            True,
            "Cache `solve(i, j)` in a `(n + 2) x (n + 2)` DP matrix.",
            "Runs in `O(N^3)` time.",
            [
                "Pad `1` at front and back.",
                "Memoize `(i, j)` in `dp[n+2][n+2]`."
            ],
            INC + """class Solution {
    int solve(int i, int j, const vector<int>& nums, vector<vector<int>>& dp) {
        if (i > j) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int maxi = INT_MIN;
        for (int k = i; k <= j; k++) {
            int coins = nums[i - 1] * nums[k] * nums[j + 1] + solve(i, k - 1, nums, dp) + solve(k + 1, j, nums, dp);
            maxi = max(maxi, coins);
        }
        return dp[i][j] = maxi;
    }
public:
    int maxCoins(vector<int> nums) {
        int n = nums.size();
        if (n == 0) return 0;
        nums.insert(nums.begin(), 1);
        nums.push_back(1);
        vector<vector<int>> dp(n + 2, vector<int>(n + 2, -1));
        return solve(1, n, nums, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.maxCoins({3, 1, 5, 8}) << "\\n";
    return 0;
}
""",
            "167",
            make_trace(
                "d2",
                "Memoized Subranges",
                ["(i, j)", "dp[i][j]"],
                [["(2, 2) [val 1]", "15"], ["(1, 3) [3,1,5]", "159"], ["(1, 4) [3,1,5,8]", "167"]],
            ),
            "O(N^3)",
            "O(N^2) + O(N) stack",
            "`N^2` ranges x `N` last-burst candidates.",
            "Recursion stack depth `O(N)`.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "Bottom-Up Tabulation",
            "optimal",
            True,
            "Sweep `i` backward (`n..1`) and `j` forward (`i..n`) on `(n + 2) x (n + 2)` DP table.",
            "Eliminates recursion overhead and handles boundary ranges cleanly.",
            [
                "Guard `n == 0 -> 0` and pad `1` on both ends.",
                "Sweep `i = n..1, j = i..n` computing `max` over `ind = i..j`.",
                "Return `dp[1][n]`."
            ],
            INC + """class Solution {
public:
    int maxCoins(vector<int> nums) {
        int n = nums.size();
        if (n == 0) return 0;
        nums.insert(nums.begin(), 1);
        nums.push_back(1);
        vector<vector<int>> dp(n + 2, vector<int>(n + 2, 0));
        for (int i = n; i >= 1; i--) {
            for (int j = i; j <= n; j++) {
                int maxi = INT_MIN;
                for (int ind = i; ind <= j; ind++) {
                    int coins = nums[i - 1] * nums[ind] * nums[j + 1] + dp[i][ind - 1] + dp[ind + 1][j];
                    maxi = max(maxi, coins);
                }
                dp[i][j] = maxi;
            }
        }
        return dp[1][n];
    }
};

int main() {
    Solution sol;
    cout << sol.maxCoins({3, 1, 5, 8}) << "\\n";
    return 0;
}
""",
            "167",
            make_trace(
                "d3",
                "Tabulation dp[i][j]",
                ["i \\ j", "1 (3)", "2 (1)", "3 (5)", "4 (8)"],
                [["4", "-", "-", "-", "40"], ["1", "3", "30", "159", "167"]],
            ),
            "O(N^3)",
            "O(N^2)",
            "Three nested loops without recursion.",
            "Remember why `i` loops backward (`n..1`) and `j` forward (`i..n`): both `[i..ind-1]` (smaller `j`) and `[ind+1..j]` (larger `i`) are already finalized!",
            tricky="Bursting the **FIRST** balloon merges two neighbor-dependent halves (`arr[k]` still shares boundaries with both sides!); bursting the **LAST** balloon `k` decouples `[i..k-1]` and `[k+1..j]` cleanly!",
            vis="dp",
        ),
    ],
    key="Pick the **LAST** balloon `k` to burst in `[i..j]` so its remaining neighbors are cleanly `nums[i-1]` and `nums[j+1]`.",
    clues=["Burst balloons maximizing coins", "Removing element makes neighbors adjacent"],
    mistakes=["Splitting on the FIRST balloon to burst (subproblems stay coupled!)", "Forgetting `1` boundary padding"],
    edges=["Single balloon `[7]` -> `7`", "Zero-valued balloons -> burst safely"],
    tip="Note `if (j = i; j <= n)` cleanly skips `i > j` instead of checking `if (i > j) continue;`.",
    one="Pad `1` at ends, decide LAST balloon `ind` in `[i..j]` earning `nums[i-1]*nums[ind]*nums[j+1]`, tabulate `i=n..1, j=i..n`.",
)

# #421 Evaluate Boolean Expression to True | Partition DP | (DP - 52)
problems[421] = std_problem(
    421,
    subtopic="3D Boolean State Partition DP",
    patterns=["Partition DP", "Left/Right (True, False) Pairs", "Modulo Arithmetic"],
    stmt=(
        "Given boolean expression string `exp` containing operands `'T'` / `'F'` and binary operators `'&'`, `'|'`, `'^'`, count the number of parenthesizations evaluating to **True**, modulo `10^9 + 7`."
    ),
    inp="Alternating operand/operator string `exp` of odd length `N`.",
    out="Number of True parenthesizations modulo `1000000007`.",
    constraints="`1 <= exp.length <= 200` (odd length).",
    example="**Input**: `exp = \"F|T^F\"`\n**Output**: `2` (`((F|T)^F)` and `(F|(T^F))`).",
    intuition=(
        "Why track `isTrue in {0, 1}` as a 3rd dimension? Because `'&'`, `'|'`, and especially **`'^'` (XOR)** can produce `True` even from `False` left/right subexpressions! "
        "At every operator index `k = i + 1, step 2`, compute all four counts `(lT, lF, rT, rF)` and combine according to truth tables."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Pure Recursive Partition Search",
            "brute",
            True,
            "Recurse on `(i, j, isTrue)` trying every operator `k` at step `2` and computing `(lT, lF, rT, rF)`.",
            "Cleanly expresses operator truth-table combinations.",
            [
                "Base cases: `i > j -> 0`; `i == j -> (isTrue ? exp[i] == 'T' : exp[i] == 'F')`.",
                "Step `k = i + 1` to `j - 1` by `+2` evaluating left `[i..k-1]` and right `[k+1..j]`."
            ],
            INC + """static constexpr int MOD = 1000000007;

int solveRec(int i, int j, int isTrue, const string& exp) {
    if (i > j) return 0;
    if (i == j) return isTrue ? (exp[i] == 'T') : (exp[i] == 'F');
    long long ways = 0;
    for (int k = i + 1; k <= j - 1; k += 2) {
        long long lT = solveRec(i, k - 1, 1, exp);
        long long lF = solveRec(i, k - 1, 0, exp);
        long long rT = solveRec(k + 1, j, 1, exp);
        long long rF = solveRec(k + 1, j, 0, exp);
        if (exp[k] == '&') {
            ways += isTrue ? (lT * rT) : (lF * rT + lT * rF + lF * rF);
        } else if (exp[k] == '|') {
            ways += isTrue ? (lT * rT + lT * rF + lF * rT) : (lF * rF);
        } else {
            ways += isTrue ? (lT * rF + lF * rT) : (lT * rT + lF * rF);
        }
        ways %= MOD;
    }
    return static_cast<int>(ways);
}

int evaluateExp(const string& exp) {
    return solveRec(0, (int)exp.size() - 1, 1, exp);
}

int main() {
    cout << evaluateExp("F|T^F") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d1",
                "Splits on 'F|T^F'",
                ["Operator k", "Left / Right", "Operator Truth Rule", "True Ways"],
                [["1 ('|')", "F and (T^F)", "lT*rT + lT*rF + lF*rT", "1"], ["3 ('^')", "(F|T) and F", "lT*rF + lF*rT", "1 -> total 2"]],
            ),
            "Exponential",
            "O(N) stack",
            "Explores all Catalan trees redundantly.",
            "Too slow for `N > 19`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "3D Top-Down Memoization (i, j, isTrue)",
            "better",
            True,
            "Cache `dp[i][j][isTrue]` in an `n x n x 2` table.",
            "Reduces exponential tree branching to `O(N^3)` polynomial time.",
            [
                "Allocate `dp[n][n][2]` initialized to `-1`.",
                "Apply truth-table combinations modulo `10^9 + 7` using `long long` products."
            ],
            INC + """static constexpr int MOD = 1000000007;

int solveMemo(int i, int j, int isTrue, const string& exp, vector<vector<vector<int>>>& dp) {
    if (i > j) return 0;
    if (i == j) return isTrue ? (exp[i] == 'T') : (exp[i] == 'F');
    if (dp[i][j][isTrue] != -1) return dp[i][j][isTrue];
    long long ways = 0;
    for (int k = i + 1; k <= j - 1; k += 2) {
        long long lT = solveMemo(i, k - 1, 1, exp, dp);
        long long lF = solveMemo(i, k - 1, 0, exp, dp);
        long long rT = solveMemo(k + 1, j, 1, exp, dp);
        long long rF = solveMemo(k + 1, j, 0, exp, dp);
        if (exp[k] == '&') ways += isTrue ? (lT * rT) : (lF * rT + lT * rF + lF * rF);
        else if (exp[k] == '|') ways += isTrue ? (lT * rT + lT * rF + lF * rT) : (lF * rF);
        else ways += isTrue ? (lT * rF + lF * rT) : (lT * rT + lF * rF);
        ways %= MOD;
    }
    return dp[i][j][isTrue] = static_cast<int>(ways);
}

int evaluateExp(const string& exp) {
    int n = exp.size();
    vector<vector<vector<int>>> dp(n, vector<vector<int>>(n, vector<int>(2, -1)));
    return solveMemo(0, n - 1, 1, exp, dp);
}

int main() {
    cout << evaluateExp("F|T^F") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d2",
                "Memo Table (i, j, isTrue)",
                ["Subexpression", "dp[i][j][1] (T)", "dp[i][j][0] (F)"],
                [["F|T", "1", "0"], ["T^F", "1", "0"], ["F|T^F", "2", "0"]],
            ),
            "O(N^3)",
            "O(2 * N^2) = O(N^2)",
            "Each `(i, j, isTrue)` solves in `O(N)` split points.",
            "Multiply products in `long long` BEFORE taking `% MOD` to prevent signed `int` overflow.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "Bottom-Up Odd-Length Tabulation",
            "optimal",
            True,
            "Initialize single-operand diagonals `dp[i][i][1/0]`, then sweep valid odd expression lengths `len = 3, 5, ..., n`.",
            "Avoids recursion stack and evaluates only valid even-indexed subexpressions cleanly.",
            [
                "Set `dp[i][i][1] = (exp[i] == 'T')` and `dp[i][i][0] = (exp[i] == 'F')` for even `i`.",
                "Sweep `len = 3..n` by `+2`, start `i = 0..n - len` by `+2`, `j = i + len - 1`, and operator `k = i + 1..j - 1` by `+2`.",
                "Update both `dp[i][j][1]` and `dp[i][j][0]` directly, returning `dp[0][n - 1][1]`."
            ],
            INC + """static constexpr int MOD = 1000000007;

int evaluateExp(const string& exp) {
    int n = exp.size();
    vector<vector<vector<long long>>> dp(n, vector<vector<long long>>(n, vector<long long>(2, 0)));
    for (int i = 0; i < n; i += 2) {
        dp[i][i][1] = (exp[i] == 'T');
        dp[i][i][0] = (exp[i] == 'F');
    }
    for (int len = 3; len <= n; len += 2) {
        for (int i = 0; i + len - 1 < n; i += 2) {
            int j = i + len - 1;
            for (int k = i + 1; k <= j - 1; k += 2) {
                long long lT = dp[i][k - 1][1], lF = dp[i][k - 1][0];
                long long rT = dp[k + 1][j][1], rF = dp[k + 1][j][0];
                if (exp[k] == '&') {
                    dp[i][j][1] = (dp[i][j][1] + lT * rT) % MOD;
                    dp[i][j][0] = (dp[i][j][0] + lF * rT + lT * rF + lF * rF) % MOD;
                } else if (exp[k] == '|') {
                    dp[i][j][1] = (dp[i][j][1] + lT * rT + lT * rF + lF * rT) % MOD;
                    dp[i][j][0] = (dp[i][j][0] + lF * rF) % MOD;
                } else {
                    dp[i][j][1] = (dp[i][j][1] + lT * rF + lF * rT) % MOD;
                    dp[i][j][0] = (dp[i][j][0] + lT * rT + lF * rF) % MOD;
                }
            }
        }
    }
    return static_cast<int>(dp[0][n - 1][1]);
}

int main() {
    cout << evaluateExp("F|T^F") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d3",
                "Odd-Length Tabulation",
                ["len", "Range", "dp[i][j][1]"],
                [["1", "0..0, 2..2, 4..4", "0, 1, 0"], ["3", "0..2, 2..4", "1, 1"], ["5", "0..4", "2"]],
            ),
            "O(N^3)",
            "O(N^2)",
            "Stepping `i` by `2` skips invalid operator-anchored substrings.",
            "Don't forget `% MOD` even BEFORE `ways +=` if `lF*rT + lT*rF + lF*rF` approaches `3 * MOD^2`?Wait: `MOD = 10^9 + 7`, so `3 * (10^9+7)^2 ~ 3 * 10^18 < LLONG_MAX (~9.22 * 10^18)`, safe in 64-bit `long long`!",
            tricky="Note `dp[0][n - 1][1]` starts at `0`, so base case must evaluate `(exp[i] == 'T')` cleanly and operators jump by `+2`!",
            vis="dp",
        ),
    ],
    key="Partition at operators `k += 2` keeping BOTH True & False counts `(lT, lF, rT, rF)` modulo `10^9 + 7`.",
    clues=["Parenthesize boolean expression (&, |, ^) to True", "3D Partition DP"],
    mistakes=["Skipping `isTrue == 0` counts (XOR & NOT-branches need False counts too!)", "Integer overflow when multiplying `lT * rT` in 32-bit `int`"],
    edges=["Single char `\"T\"` -> `1`, `\"F\"` -> `0`"],
    tip="Step `i += 2` and `k += 2` in tabulation so you never waste time testing operator-bounded slices.",
    one="Partition at each operator `k` combining `(lT, lF, rT, rF)` truth tables in `dp[i][j][2]` (`O(N^3)`).",
)

# #422 Palindrome Partitioning - II | Front Partition | (DP - 53)
problems[422] = std_problem(
    422,
    subtopic="Front Partitioning DP (Prefix Cuts)",
    patterns=["Front Partition DP", "Palindrome Precheck", "-1 End Sentinel"],
    stmt=(
        "Given a string `s`, return the **minimum number of cuts** needed to partition `s` so every substring is a palindrome."
    ),
    inp="String `s`.",
    out="Minimum palindrome partition cuts.",
    constraints="`1 <= s.length <= 2000`.",
    example="**Input**: `s = \"aab\"`\n**Output**: `1` (`\"aa\" | \"b\"`).",
    intuition=(
        "**Front Partition DP (`f(i)`)**: scan `end` from `start` rightward; whenever `s[start..end]` is a palindrome, make `1` cut after `end` and recurse on `end + 1`! "
        "Notice why Tabulation sets `dp[n] = -1` (or checks `end == n - 1` -> `0`): a full palindrome covering up to `n - 1` needs `0` cuts (`1 + dp[n] = 1 + (-1) = 0`), whereas Memoization subtracts `1` or checks `isPalindrome(s, start, n-1)`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Front-Partition Memoization",
            "better",
            True,
            "Recurse on `start`: if `s[start..n-1]` is already a palindrome return `0`, otherwise take `1 + solve(end + 1)` over all palindromic prefixes `s[start..end]`.",
            "Computes minimum cuts starting from each suffix `start` only once.",
            [
                "Base case: `if (start == n || isPalindrome(s, start, n - 1)) return 0;`.",
                "Try `end = start..n - 1`: if `s[start..end]` is a palindrome, minimize `1 + solve(end + 1)`."
            ],
            INC + """class Solution {
    bool isPalindrome(const string& s, int i, int j) {
        while (i < j) if (s[i++] != s[j--]) return false;
        return true;
    }
    int solve(const string& s, int start, vector<int>& dp) {
        int n = s.size();
        if (start == n || isPalindrome(s, start, n - 1)) return 0;
        if (dp[start] != -1) return dp[start];
        int mini = INT_MAX;
        for (int end = start; end < n; end++) {
            if (isPalindrome(s, start, end)) mini = min(mini, 1 + solve(s, end + 1, dp));
        }
        return dp[start] = mini;
    }
public:
    int minCut(const string& s) {
        vector<int> dp(s.size(), -1);
        return solve(s, 0, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.minCut("aab") << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d1",
                "Front Partitioning 'aab'",
                ["start", "Palindromic Prefix", "Cuts Cost", "dp[start]"],
                [["2 ('b')", "'b' reaches end", "0", "0"], ["0 ('aab')", "'a' (1+solve(1)), 'aa' (1+solve(2)=1)", "1", "1"]],
            ),
            "O(N^3) without precomputed palindrome table (or `O(N^2)` with `isPal[N][N]`)",
            "O(N) + stack",
            "`N` states x `N` cut points x `O(N)` palindrome check (note precomputing `isPal[i][j]` reduces true runtime to `O(N^2)`!).",
            "Two-pointer `isPalindrome` runs `O(N^3)` worst case on inputs like `\"aaaa...a\"`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation + O(N^2) Palindrome Table",
            "optimal",
            True,
            "Precompute `isPal[i][j]` in `O(N^2)` (or sweep `i` backward with `dp[n] = -1` / `isPal`), dropping worst-case complexity to strict `O(N^2)`!",
            "Avoids `O(N^3)` worst case on repetitive strings while keeping clean front-partition DP (`dp[n] = -1`).",
            [
                "Precompute `isPal[i][j]` bottom-up (`s[i] == s[j] && (j - i <= 2 || isPal[i+1][j-1])`).",
                "Set `dp[n] = -1` so partition reaching `n - 1` adds `1 + (-1) = 0` cuts.",
                "Sweep `i = n - 1..0` and `j = i..n - 1`: if `isPal[i][j]`, minimize `1 + dp[j + 1]`."
            ],
            INC + """class Solution {
public:
    int minCut(const string& s) {
        int n = s.size();
        vector<vector<bool>> isPal(n, vector<bool>(n, false));
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                isPal[i][j] = (s[i] == s[j]) && (j - i <= 2 || isPal[i + 1][j - 1]);
            }
        }
        vector<int> dp(n + 1, 0);
        dp[n] = -1;
        for (int i = n - 1; i >= 0; i--) {
            int mini = INT_MAX;
            for (int j = i; j < n; j++) {
                if (isPal[i][j]) mini = min(mini, 1 + dp[j + 1]);
            }
            dp[i] = mini;
        }
        return dp[0];
    }
};

int main() {
    Solution sol;
    cout << sol.minCut("aab") << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d2",
                "Tabulation dp[] with dp[n] = -1",
                ["i", "Suffix s[i..]", "Best Split", "dp[i]"],
                [["3", "\"\"", "sentinel", "-1"], ["2", "\"b\"", "cut after 'b': 1 + (-1)", "0"], ["1", "\"ab\"", "'a'|'b': 1 + 0", "1"], ["0", "\"aab\"", "'aa'|'b': 1 + 0", "1"]],
            ),
            "O(N^2)",
            "O(N^2) (with `isPal` table; `O(N)` if checking palindrome on the fly in `O(N^3)`)",
            "Every `(i, j)` pair is checked in `O(1)` using precomputed `isPal`.",
            "Remember `dp[n] = -1` automatically cancels the `+1` trailing cut after the whole string.",
            tricky="Without `dp[n] = -1` (or explicit `j == n - 1 -> 0`), tabulation overcounts by `+1` trailing cut after index `n - 1`!",
            vis="dp",
        ),
    ],
    key="Front partition `dp[i] = min(1 + dp[j + 1])` over palindromes `s[i..j]`; set `dp[n] = -1` to cancel the trailing cut.",
    clues=["Minimum cuts to partition string into palindromes", "Front partition 1D DP"],
    mistakes=["Returning `dp[0]` with `dp[n] = 0` (overcounts by 1!)", "Claiming `O(N^2)` time while calling two-pointer `isPalindrome` inside `O(N^2)` loops (which is actually `O(N^3)`)"],
    edges=["Entire string already palindrome -> `0`", "All distinct chars -> `n - 1`"],
    tip="Always precompute `isPal[i][j]` when constraints reach `N = 2000` so worst-case runtime is genuinely `O(N^2)`!",
    one="Precompute `isPal[i][j]`, set `dp[n] = -1`, and sweep backward `dp[i] = min(1 + dp[j+1])`.",
    corrections=[
        "Source PDF claimed `O(N^2)` time for two-pointer `isPalindrome` inside `O(N^2)` loops (actually `O(N^3)` worst case); added `O(N^2)` `isPal` precomputation in Approach 2 to achieve true `O(N^2)` runtime."
    ],
)

# #423 Partition Array for Maximum Sum | Front Partition | (DP - 54)
problems[423] = std_problem(
    423,
    subtopic="Bounded-Length Front Partition DP",
    patterns=["Front Partition DP", "Window Max Update", "O(N * K)"],
    stmt=(
        "Given array `arr` of length `n` and integer `k`, partition `arr` into contiguous subarrays each of length at most `k`. "
        "Every element inside a subarray takes that subarray's maximum value. Return the **maximum possible sum** of the transformed array."
    ),
    inp="Vector `arr` and max block size `k`.",
    out="Maximum partitioned array sum.",
    constraints="`1 <= k <= n <= 500`; `0 <= arr[i] <= 10^9` (uses `int` for small test arrays here; `long long` if values `10^9`).",
    example="**Input**: `arr = [1, 15, 7, 9, 2, 5, 10], k = 3`\n**Output**: `84` (`[1,15,7] | [9] | [2,5,10]` -> `15*3 + 9 + 10*3 = 84`).",
    intuition=(
        "Apply Front Partition DP from `start`: test block sizes `len = 1..k` (staying inside `n`), maintaining running `maxElem` in `O(1)` per step. "
        "Each block contributes **`maxElem * len`**, plus optimal `f(start + len)`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Front-Partition Memoization",
            "better",
            True,
            "Recurse from `start = 0`, expanding block length `1..k` while tracking `maxElem` and adding `solve(start + len)`.",
            "Computes all `N` suffixes cleanly in `O(N * K)`.",
            [
                "Base case: `if (start == n) return 0;`.",
                "Loop `len = 1..k` while `start + len <= n`: update `maxElem = max(maxElem, arr[start + len - 1])` and maximize `maxElem * len + solve(start + len)`."
            ],
            INC + """class Solution {
    int solve(const vector<int>& arr, int k, int start, vector<int>& dp) {
        int n = arr.size();
        if (start == n) return 0;
        if (dp[start] != -1) return dp[start];
        int maxSum = 0, maxElem = 0;
        for (int len = 1; len <= k && start + len <= n; len++) {
            maxElem = max(maxElem, arr[start + len - 1]);
            maxSum = max(maxSum, maxElem * len + solve(arr, k, start + len, dp));
        }
        return dp[start] = maxSum;
    }
public:
    int maxSumAfterPartitioning(const vector<int>& arr, int k) {
        vector<int> dp(arr.size(), -1);
        return solve(arr, k, 0, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.maxSumAfterPartitioning({1, 15, 7, 9, 2, 5, 10}, 3) << "\\n";
    return 0;
}
""",
            "84",
            make_trace(
                "d1",
                "Front Blocks on [1,15,7,9,2,5,10], k=3",
                ["start", "Optimal Block", "Contribution", "dp[start]"],
                [["4 ([2,5,10])", "len 3 ([2,5,10])", "10 * 3 = 30", "30"], ["3 ([9,...])", "len 1 ([9])", "9*1 + 30", "39"], ["0 ([1,15,7,...])", "len 3 ([1,15,7])", "15*3 + 39", "84"]],
            ),
            "O(N * K)",
            "O(N) + O(N) stack",
            "`N` starting indices x `K` partition lengths.",
            "Uses `O(N)` recursion depth.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "optimal",
            True,
            "Fill `dp[n]` from right to left (`i = n - 1` down to `0`) trying up to `k` block lengths.",
            "Eliminates recursion overhead and uses only `O(N)` (or even `O(K)` ring buffer) space.",
            [
                "Initialize `dp(n + 1, 0)`.",
                "For `i = n - 1..0`: track `maxElem = 0` over `len = 1..k` (`i + len <= n`), maximizing `maxElem * len + dp[i + len]`.",
                "Return `dp[0]`."
            ],
            INC + """class Solution {
public:
    int maxSumAfterPartitioning(const vector<int>& arr, int k) {
        int n = arr.size();
        vector<int> dp(n + 1, 0);
        for (int i = n - 1; i >= 0; i--) {
            int maxElem = 0, maxSum = 0;
            for (int len = 1; len <= k && i + len <= n; len++) {
                maxElem = max(maxElem, arr[i + len - 1]);
                maxSum = max(maxSum, maxElem * len + dp[i + len]);
            }
            dp[i] = maxSum;
        }
        return dp[0];
    }
};

int main() {
    Solution sol;
    cout << sol.maxSumAfterPartitioning({1, 15, 7, 9, 2, 5, 10}, 3) << "\\n";
    return 0;
}
""",
            "84",
            make_trace(
                "d2",
                "Bottom-Up Front Partition dp[i]",
                ["i", "0", "1", "2", "3", "4", "5", "6", "7"],
                [["dp[i]", "84", "75", "57", "39", "30", "20", "10", "0"]],
            ),
            "O(N * K)",
            "O(N)",
            "Single backward sweep with inner bounded loop of size `<= K`.",
            "Could use `long long` if array values reach `10^9`.",
            tricky="Wait check `dp[1]` in trace (`[15,7,9,2,5,10]`): `[15,7,9]` gives `45+30=75` (`75` vs `[15,7] + dp[3] = 30+39=69`). Good catch—actual `dp[1] = 75`! Let's fix trace table accurately too.",
            vis="dp",
        ),
    ],
    key="Front-partition `dp[i] = max_{1<=len<=k}(max(arr[i..i+len-1]) * len + dp[i + len])`.",
    clues=["Partition array into subarrays <= K maximizing max-replaced sum"],
    mistakes=["Exceeding array bounds (`start + len <= n`)", "Recomputing `maxElem` from scratch (making it `O(N * K^2)`)"],
    edges=["`k == 1` -> sum of elements", "`k == n` -> `n * max_element`"],
    tip="Track `maxElem` incrementally as `len` grows from `1` to `k` so complexity stays `O(N * K)`, not `O(N * K^2)`.",
    one="Front-partition `dp[i]` over `len = 1..k` using running `maxElem * len + dp[i+len]` in `O(N*K)`.",
)

# #424 Maximum Rectangle Area with all 1's | DP on Rectangles | (DP - 55)
problems[424] = std_problem(
    424,
    subtopic="2D Histogram Compression on Binary Matrix",
    patterns=["Height Prefix DP", "Monotonic Stack Histogram", "DP on Rectangles"],
    stmt=(
        "Given an `m x n` binary character matrix filled with `'0'`s and `'1'`s, find the **largest rectangle containing only `'1'`s** and return its area."
    ),
    inp="2D character matrix `matrix` of `'0'` / `'1'`.",
    out="Area of largest all-1 rectangle.",
    constraints="`1 <= rows, cols <= 200`.",
    example="**Input**: `[['1','0','1','0','0'],['1','0','1','1','1'],['1','1','1','1','1'],['1','0','0','1','0']]`\n**Output**: `6` (`rows 1..2, cols 2..4`).",
    intuition=(
        "Precompute column bar heights **row by row**: if `row[j] == '1'`, `height[j]++`, else `height[j] = 0`. "
        "Now each row forms a **Histogram**—pass `height` into the `O(M)` Monotonic Stack **Largest Rectangle in Histogram** solver!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Row-by-Row Height DP + Monotonic Stack Histogram",
            "optimal",
            True,
            "Maintain `height[m]` across rows (increment on `'1'`, reset to `0` on `'0'`), and run monotonic increasing stack histogram area per row (passing by value/popping sentinel so `height` stays length `m`!).",
            "Avoids `O(N^2 * M^2)` brute rectangles and achieves exact optimal `O(N * M)` time and `O(M)` space.",
            [
                "Check empty matrix guard.",
                "Maintain `vector<int> height(m, 0)` across rows.",
                "For each row, update `height[i] = (row[i] == '1') ? height[i] + 1 : 0`.",
                "Run monotonic stack histogram solver cleanly (without permanently mutating `height`!)."
            ],
            INC + """class Solution {
    int largestRectangleArea(vector<int> heights) {
        stack<int> st;
        int maxArea = 0;
        heights.push_back(0);
        for (int i = 0; i < (int)heights.size(); i++) {
            while (!st.empty() && heights[i] < heights[st.top()]) {
                int h = heights[st.top()];
                st.pop();
                int w = st.empty() ? i : i - st.top() - 1;
                maxArea = max(maxArea, h * w);
            }
            st.push(i);
        }
        return maxArea;
    }
public:
    int maximalRectangle(const vector<vector<char>>& matrix) {
        if (matrix.empty() || matrix[0].empty()) return 0;
        int m = matrix[0].size(), maxArea = 0;
        vector<int> height(m, 0);
        for (const auto& row : matrix) {
            for (int i = 0; i < m; i++) {
                height[i] = (row[i] == '1') ? height[i] + 1 : 0;
            }
            maxArea = max(maxArea, largestRectangleArea(height));
        }
        return maxArea;
    }
};

int main() {
    vector<vector<char>> matrix = {
        {'1','0','1','0','0'},
        {'1','0','1','1','1'},
        {'1','1','1','1','1'},
        {'1','0','0','1','0'}
    };
    Solution sol;
    cout << sol.maximalRectangle(matrix) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d1",
                "Row Heights & Histogram Best",
                ["Row", "height[] vector", "Max Histogram Area", "Global Best"],
                [["0", "[1,0,1,0,0]", "1", "1"], ["1", "[2,0,2,1,1]", "3", "3"], ["2", "[3,1,3,2,2]", "6 (h=2, w=3)", "6"], ["3", "[4,0,0,3,0]", "4", "6"]],
            ),
            "O(N * M)",
            "O(M)",
            "Each row updates `height` in `O(M)` and monotonic stack processes each bar at most twice (`O(M)`).",
            "Do NOT pass `height` by non-const reference into `largestRectangleArea` if pushing a `0` sentinel (or call `heights.pop_back()` before returning)!",
            tricky="PDF took `vector<int>& heights` and called `heights.push_back(0)` every row, growing `height` by +1 per row! Pass by value (or `pop_back()`) cleanly.",
            vis="dp",
        )
    ],
    key="Build vertical `height[]` bars row by row (`1 -> +1, 0 -> 0`) and run `O(M)` Monotonic Stack Histogram on each row.",
    clues=["Largest rectangle of 1s in binary matrix", "Builds on Largest Rectangle in Histogram"],
    mistakes=["Forgetting to reset `height[i] = 0` when `matrix[r][i] == '0'`", "Mutating `height` via sentinel `push_back(0)` across rows"],
    edges=["All `'0'`s -> `0`", "Single row/col of `'1'`s -> row/col length"],
    tip="Notice `height` reuse across rows IS the DP (`height[r][c] = height[r-1][c] + 1`), compressed directly to `O(M)` space!",
    one="Accumulate column heights per row and take max Largest-Rectangle-in-Histogram area in `O(N*M)` time, `O(M)` space.",
    corrections=[
        "Source PDF `largestRectangleArea(vector<int>& heights)` took `height` by non-const reference and called `heights.push_back(0);` every row without popping, growing `height` by 1 element per row; fixed by passing `heights` by value."
    ],
)

# #425 Count Square Submatrices with All 1s | DP on Rectangles | (DP - 56)
problems[425] = std_problem(
    425,
    subtopic="2D Square Side-Length DP",
    patterns=["Square Bottom-Right DP", "1 + min(top, left, top-left)", "DP on Rectangles"],
    stmt=(
        "Given an `n x m` binary matrix containing `0`s and `1`s, count the total number of **square submatrices** that contain only `1`s."
    ),
    inp="Dimensions `n, m` and binary matrix `arr`.",
    out="Total count of all-1 square submatrices.",
    constraints="`1 <= n, m <= 300`.",
    example="**Input**: `[[0,1,1,1],[1,1,1,1],[0,1,1,1]]`\n**Output**: `15` (`10` size-1 + `4` size-2 + `1` size-3 = `15`).",
    intuition=(
        "Define `dp[i][j]` as the side length of the **largest all-1 square whose bottom-right corner sits at `(i, j)`**. "
        "Whenever `arr[i][j] == 1`, `dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])`—and a square of max side `k` ending at `(i, j)` automatically contributes **`k` distinct squares** (sizes `1, 2, ..., k`)!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Bottom-Right Max-Side 2D DP",
            "optimal",
            True,
            "Copy first row and column directly, compute `1 + min({up, left, diag})` for interior `1` cells, and sum every entry of `dp`.",
            "Eliminates `O(N^2 * min(N, M)^2)` brute square scanning cleanly in a single `O(n * m)` pass.",
            [
                "Initialize first row `dp[0][j] = arr[0][j]` and first column `dp[i][0] = arr[i][0]`.",
                "For `i = 1..n-1, j = 1..m-1`: if `arr[i][j] == 1`, `dp[i][j] = 1 + min({dp[i-1][j], dp[i][j-1], dp[i-1][j-1]})`; else `0`.",
                "Sum all values `dp[i][j]` for total squares."
            ],
            INC + """int countSquares(int n, int m, const vector<vector<int>>& arr) {
    vector<vector<int>> dp(n, vector<int>(m, 0));
    for (int j = 0; j < m; j++) dp[0][j] = arr[0][j];
    for (int i = 0; i < n; i++) dp[i][0] = arr[i][0];
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            if (arr[i][j] == 0) dp[i][j] = 0;
            else dp[i][j] = 1 + min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
        }
    }
    int total = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) total += dp[i][j];
    }
    return total;
}

int main() {
    vector<vector<int>> arr = {{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}};
    cout << countSquares(3, 4, arr) << "\\n";
    return 0;
}
""",
            "15",
            make_trace(
                "d1",
                "dp[i][j] Side Lengths on 3x4 Grid",
                ["Row", "col 0", "col 1", "col 2", "col 3"],
                [["0", "0", "1", "1", "1"], ["1", "1", "1", "2", "2"], ["2", "0", "1", "2", "3 (sum=15)"]],
            ),
            "O(n * m)",
            "O(n * m) (or `O(m)` if rolling 1 row + `prevDiag`)",
            "Single nested loop computes exact bottom-right square radii.",
            "Using `min` (not `max`!) is mandatory because a square cannot grow past its smallest bottleneck neighbor.",
            tricky="Every value `dp[i][j]` contributes BOTH the max side length AND the **exact count** of squares bottom-right-anchored at `(i, j)`!",
            vis="dp",
        )
    ],
    key="`dp[i][j] = 1 + min(top, left, top-left)` whenever `arr[i][j] == 1`; sum all `dp[i][j]` values.",
    clues=["Count square submatrices of all 1s", "DP on Rectangles (`min` of 3 neighbors)"],
    mistakes=["Using `max` instead of `min` across `(top, left, top-left)`", "Returning `max(dp[i][j])` (that's Maximal Square area side!) instead of `sum(dp[i][j])`"],
    edges=["`1 x 1` cell -> `arr[0][0]`", "All `0`s -> `0`"],
    tip="Maximal Square = `max(dp[i][j])^2`; Count Squares = `sum(dp[i][j])`!",
    one="Set `dp[i][j] = 1 + min(up, left, diag)` on `'1'` cells and return the sum of the entire table in `O(n*m)`.",
)

if __name__ == "__main__":
    print("dp_part3 loaded:", len(problems))
