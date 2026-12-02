import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem

problems = {}

# #390 Minimum Coins (DP-20)
problems[390] = std_problem(
    390,
    subtopic="Unbounded Knapsack Min-Count",
    patterns=["Unbounded DP", "Greedy Counterexample", "Space Optimization"],
    stmt=(
        "Given distinct coin denominations `coins[]` with **infinite supply** of each coin and a target `amount`, return the **minimum number of coins** needed to form `amount`, or `-1` if impossible."
    ),
    inp="Integer array `coins` and integer `amount`.",
    out="Minimum coin count or `-1`.",
    constraints="`1 <= coins.length <= 12`; `1 <= coins[i] <= 2^31 - 1`; `0 <= amount <= 10^4`.",
    example="**Input**: `coins = [1, 2, 5], amount = 11`\n**Output**: `3` (`5 + 5 + 1`).",
    intuition=(
        "Greedy fails because `[1, 5, 6, 9], amount = 11` picks `9 + 1 + 1` (3 coins) while `5 + 6` uses only `2` coins! "
        "Instead, define `dp[x]` as minimum coins to reach amount `x`, trying every coin (`dp[x] = min(1 + dp[x - coin])`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse on remaining `amount` using sentinel `-2` (uncomputed) and `-1` (impossible), trying each coin once per call.",
            "Computes each sub-amount `0..amount` at most once.",
            [
                "Base case: `rem == 0 -> 0`, `rem < 0 -> -1`.",
                "Try all `coin` in `coins`: if `solve(rem - coin) >= 0`, update `mini = min(mini, 1 + res)`.",
                "Store `-1` if unreachable (`mini == INT_MAX`), else `mini`."
            ],
            INC + """class Solution {
    int solve(const vector<int>& coins, int rem, vector<int>& dp) {
        if (rem == 0) return 0;
        if (rem < 0) return -1;
        if (dp[rem] != -2) return dp[rem];
        int mini = INT_MAX;
        for (int coin : coins) {
            int res = solve(coins, rem - coin, dp);
            if (res >= 0) mini = min(mini, 1 + res);
        }
        return dp[rem] = (mini == INT_MAX) ? -1 : mini;
    }
public:
    int coinChange(const vector<int>& coins, int amount) {
        vector<int> dp(amount + 1, -2);
        return solve(coins, amount, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.coinChange({1, 2, 5}, 11) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "Memoized Coin Sums [1, 2, 5]",
                ["rem", "Choices Tried", "dp[rem]"],
                [["1", "1-1=0", "1"], ["5", "5-5=0", "1"], ["6", "6-5=1, 6-1=5", "2"], ["11", "11-5=6", "3"]],
            ),
            "O(N * amount)",
            "O(amount) + O(amount) stack",
            "Loops over `N` coins for each unique remainder.",
            "Recursion stack depth can reach `amount`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Fill `dp[1..amount]` ascending across all denominations, guarding `dp[i - coin] != INT_MAX` before adding `1`.",
            "Eliminates recursion while computing exact minimum coin counts bottom-up.",
            [
                "Initialize `dp(amount + 1, INT_MAX)` with `dp[0] = 0`.",
                "For `i = 1..amount` and each `coin`: if `coin <= i && dp[i - coin] != INT_MAX`, minimize `dp[i]`.",
                "Return `dp[amount] == INT_MAX ? -1 : dp[amount]`."
            ],
            INC + """class Solution {
public:
    int coinChange(const vector<int>& coins, int amount) {
        vector<int> dp(amount + 1, INT_MAX);
        dp[0] = 0;
        for (int i = 1; i <= amount; i++) {
            for (int coin : coins) {
                if (coin <= i && dp[i - coin] != INT_MAX) {
                    dp[i] = min(dp[i], 1 + dp[i - coin]);
                }
            }
        }
        return dp[amount] == INT_MAX ? -1 : dp[amount];
    }
};

int main() {
    Solution sol;
    cout << sol.coinChange({1, 2, 5}, 11) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d2",
                "Tabulation Table (amount = 5, [1,2,5])",
                ["Amount", "0", "1", "2", "3", "4", "5"],
                [["dp", "0", "1", "1", "2", "2", "1"]],
            ),
            "O(N * amount)",
            "O(amount)",
            "Nested loop processes each amount state once.",
            "Uses `INT_MAX` guard to avoid signed overflow (`INT_MAX + 1`).",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "1D Unbounded Knapsack Loop",
            "optimal",
            True,
            "Iterate **coin outside, target forward (`t = coin..T`)**, reusing the same 1D array without overflow via `1e9` sentinel.",
            "Best cache locality across denominations and already compressed to `O(T)` 1D memory.",
            [
                "Initialize `dp(T + 1, 1e9)` with `dp[0] = 0`.",
                "For each `coin`: iterate `t = coin..T` forward setting `dp[t] = min(dp[t], 1 + dp[t - coin])`.",
                "Return `dp[T] >= 1e9 ? -1 : dp[T]`."
            ],
            INC + """class Solution {
public:
    int minimumElements(const vector<int>& coins, int T) {
        vector<int> dp(T + 1, 1e9);
        dp[0] = 0;
        for (int coin : coins) {
            for (int t = coin; t <= T; t++) {
                dp[t] = min(dp[t], 1 + dp[t - coin]);
            }
        }
        return dp[T] >= 1e9 ? -1 : dp[T];
    }
};

int main() {
    Solution sol;
    cout << sol.minimumElements({1, 2, 5}, 11) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d3",
                "Coin-Outer Forward Unbounded Sweep",
                ["After Coin", "dp[0,1,2,5,6,11]"],
                [["coin=1", "[0,1,2,5,6,11]"], ["coin=2", "[0,1,1,3,3,6]"], ["coin=5", "[0,1,1,1,2,3]"]],
            ),
            "O(N * T)",
            "O(T)",
            "Forward loop `t = coin..T` naturally allows reusing a coin unlimited times in one row.",
            "Always check `dp[i - coin] != INT_MAX` or use `1e9` (`10^9 + 1` won't overflow `int`) to avoid signed UB.",
            tricky="Greedy fails cleanly on `[1, 5, 6, 9], amount = 11`: Greedy gives `3`, DP gives `2` (`5 + 6`).",
            vis="dp",
        ),
    ],
    key="Unbounded Min-Coins: iterate `t` forward (`coin..T`) so the current coin can be reused multiple times; return `-1` when >= `1e9`.",
    clues=["Minimum coins / elements to make amount", "Infinite supply + Greedy counterexample"],
    mistakes=["Greedy largest-first choice", "Evaluating `1 + INT_MAX` without sentinel guard"],
    edges=["`amount == 0 -> 0`", "Unreachable sum (e.g. `coins=[2], amount=3`) -> `-1`"],
    tip="Remember: `0/1` Knapsack loops `t` BACKWARD in 1D DP; `Unbounded` Knapsack loops `t` FORWARD in 1D DP!",
    one="Use 1D forward unbounded DP `dp[t] = min(dp[t], 1 + dp[t - coin])` with `1e9` infinity.",
)

# #391 Target Sum (DP - 21)
problems[391] = std_problem(
    391,
    subtopic="Sign Assignment via Partition Difference",
    patterns=["Count Partitions Reduction", "Zero-Safe Subset Count", "1D DP"],
    stmt=(
        "Given non-negative integers `nums` and an integer `target`, assign either `+` or `-` before every number. "
        "Count how many sign assignments produce an expression evaluating to `target`."
    ),
    inp="Vector `nums` and integer `target`.",
    out="Total number of valid `+ / -` expressions.",
    constraints="`1 <= nums.length <= 20`; `0 <= nums[i] <= 1000`; `-1000 <= target <= 1000`.",
    example="**Input**: `nums = [1, 1, 1, 1, 1], target = 3`\n**Output**: `5`",
    intuition=(
        "Placing `+` on subset `S1` and `-` on `S2` yields `sum(S1) - sum(S2) = target`. "
        "This is **identical to Count Partitions with Given Difference (DP-18)**: count subsets summing to `(totalSum - target) / 2` (or `(totalSum + target) / 2`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Zero-Safe Memoization",
            "brute",
            True,
            "Reduce to counting subsets summing to `(totalSum - target) / 2` with zero-aware `ind == 0` base case.",
            "Properly handles `nums[0] == 0` (`2` sign choices `+0` and `-0`).",
            [
                "If `(totalSum - target) < 0 || (totalSum - target) % 2 != 0`, return `0`.",
                "At `ind == 0`: return `2` if `target == 0 && nums[0] == 0`, `1` if `target == 0 || target == nums[0]`, else `0`.",
                "Memoize `pick + notPick`."
            ],
            INC + """class Solution {
    int countSubsets(const vector<int>& nums, int ind, int target, vector<vector<int>>& dp) {
        if (ind == 0) {
            if (target == 0 && nums[0] == 0) return 2;
            if (target == 0 || target == nums[0]) return 1;
            return 0;
        }
        if (dp[ind][target] != -1) return dp[ind][target];
        int notPick = countSubsets(nums, ind - 1, target, dp);
        int pick = (nums[ind] <= target) ? countSubsets(nums, ind - 1, target - nums[ind], dp) : 0;
        return dp[ind][target] = pick + notPick;
    }
public:
    int findTargetSumWays(const vector<int>& nums, int target) {
        int totalSum = accumulate(nums.begin(), nums.end(), 0);
        if (totalSum - target < 0 || (totalSum - target) % 2 != 0) return 0;
        int subsetSum = (totalSum - target) / 2;
        vector<vector<int>> dp(nums.size(), vector<int>(subsetSum + 1, -1));
        return countSubsets(nums, (int)nums.size() - 1, subsetSum, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.findTargetSumWays({1, 1, 1, 1, 1}, 3) << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d1",
                "Target Sum S2 = (5 - 3) / 2 = 1",
                ["Index", "val", "t=0", "t=1"],
                [["0", "1", "1", "1"], ["4", "1", "1", "5"]],
            ),
            "O(N * K)",
            "O(N * K) + stack",
            "Reuses DP-18 recurrence cleanly.",
            "Note `totalSum + target` can also fail parity if `target < -totalSum` (checked via `abs(target) > totalSum` in Tabulation/Space-Opt).",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Count subsets summing to `newTarget = (totalSum + target) / 2` iteratively starting `j` from `0` (safe for `0`s).",
            "Notice starting `j` from `0` (`for j = 0..newTarget`) naturally accumulates `nums[i - 1] == 0` doubling cleanly without recursion!",
            [
                "Guard `abs(target) > totalSum || (totalSum + target) % 2 != 0`.",
                "Set `dp[0][0] = 1` (careful: zero-th virtual row allows clean `0` transitions on item `1`).",
                "Loop `i = 1..n, j = 0..newTarget`: `dp[i][j] = dp[i-1][j] + (nums[i-1] <= j ? dp[i-1][j-nums[i-1]] : 0)`."
            ],
            INC + """class Solution {
public:
    int findTargetSumWays(const vector<int>& nums, int target) {
        int n = nums.size();
        int totalSum = accumulate(nums.begin(), nums.end(), 0);
        if (abs(target) > totalSum || (totalSum + target) % 2 != 0) return 0;
        int newTarget = (totalSum + target) / 2;
        vector<vector<int>> dp(n + 1, vector<int>(newTarget + 1, 0));
        dp[0][0] = 1;
        for (int i = 1; i <= n; i++) {
            for (int j = 0; j <= newTarget; j++) {
                dp[i][j] = dp[i - 1][j];
                if (nums[i - 1] <= j) dp[i][j] += dp[i - 1][j - nums[i - 1]];
            }
        }
        return dp[n][newTarget];
    }
};

int main() {
    Solution sol;
    cout << sol.findTargetSumWays({1, 1, 1, 1, 1}, 3) << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d2",
                "Virtual Row 0 DP (newTarget = 4)",
                ["i (prefix len)", "dp[i][0..4]"],
                [["0 (empty)", "[1,0,0,0,0]"], ["5 (five 1s)", "[1,5,10,10,5] -> 5"]],
            ),
            "O(N * K)",
            "O(N * K)",
            "1-based prefix index avoids special-casing `nums[0] == 0`.",
            "Allocates `(N + 1) x (K + 1)` grid.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "1D Backward Space Optimization",
            "optimal",
            True,
            "Initialize `dp[0] = 1` and update `j = newTarget` down to `num` for every `num` in `nums`.",
            "Smallest, fastest zero-safe formulation: `O(newTarget)` space and clean handling of negative `target` via `abs(target) > total`.",
            [
                "Check `abs(target) > total || (total + target) % 2 != 0`.",
                "Set `newTarget = (total + target) / 2`, `dp[0] = 1`.",
                "For each `num`: loop `j` from `newTarget` down to `num`, `dp[j] += dp[j - num]`."
            ],
            INC + """class Solution {
public:
    int findTargetSumWays(const vector<int>& nums, int target) {
        int total = accumulate(nums.begin(), nums.end(), 0);
        if (abs(target) > total || (total + target) % 2 != 0) return 0;
        int newTarget = (total + target) / 2;
        vector<int> dp(newTarget + 1, 0);
        dp[0] = 1;
        for (int num : nums) {
            for (int j = newTarget; j >= num; j--) dp[j] += dp[j - num];
        }
        return dp[newTarget];
    }
};

int main() {
    Solution sol;
    cout << sol.findTargetSumWays({1, 1, 1, 1, 1}, 3) << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d3",
                "1D Target Sum Updates",
                ["Element added", "dp[4]"],
                [["1 #1..#3", "0"], ["1 #4", "1"], ["1 #5", "5"]],
            ),
            "O(N * K)",
            "O(K)",
            "Single array updated backward per element.",
            "When `target < 0`, `newTarget = (total + target) / 2` stays non-negative as long as `abs(target) <= total`.",
            tricky="Note PDF Tabulation set `for (int i = 0; i <= n; i++) dp[i][0] = 1;`, which fails if `nums` contains `0`s before starting `j` at `0`; initializing only `dp[0][0] = 1` fixes all zero cases cleanly!",
            vis="dp",
        ),
    ],
    key="Target Sum is literally DP-18 (`S1 - S2 = target`): count subsets with sum `(total + target) / 2`.",
    clues=["Assign + or - before every element", "Matches Count Partitions with Given Difference"],
    mistakes=["Setting `dp[i][0] = 1` for `i >= 1` when `nums` has `0` elements", "Ignoring negative `target` bounds"],
    edges=["`target < -totalSum` -> `0`", "`nums = [0, 0, 1], target = 1` -> `4` (`+0+0+1`, `+0-0+1`, `-0+0+1`, `-0-0+1`)"],
    tip="In 1D DP, `for j = newTarget down to num` works even for `num == 0` because `j` touches every `j >= 0` and doubles `dp[j] += dp[j]`!",
    one="Prune `abs(target) > total` or odd parity, then run backward 1D subset count for `(total + target) / 2`.",
    corrections=[
        "Source PDF Tabulation initialized `for (int i = 0; i <= n; i++) dp[i][0] = 1;` and also added `dp[i][0] += dp[i-1][0]` when `nums[i-1] == 0` (redundant overwrite risk vs starting from `dp[0][0] = 1` only); cleaned to `dp[0][0] = 1`."
    ],
)

# #392 Coin Change 2 (DP - 22)
problems[392] = std_problem(
    392,
    subtopic="Unbounded Subset Combination Counting",
    patterns=["Coin Combinations", "Unbounded DP", "Space Optimization"],
    stmt=(
        "Given `N` distinct coin denominations `arr[]` (each in **infinite supply**) and an integer `Target`, count the number of **combinations** (order doesn't matter) summing to `Target`."
    ),
    inp="Array `arr` of size `N` and integer `Target`.",
    out="Total combinations forming `Target`.",
    constraints="`1 <= N <= 300`; `1 <= arr[i] <= 5000`; `0 <= Target <= 5000`.",
    example="**Input**: `arr = [1, 2, 3], Target = 4`\n**Output**: `4` (`1+1+1+1`, `1+1+2`, `2+2`, `1+3`).",
    intuition=(
        "Unlike permutations, combinations must avoid counting `{1, 2}` and `{2, 1}` twice! Processing **index by index** (`ind = 0..n-1`) either **excludes** `arr[ind]` (`ind - 1, T`) or **includes** `arr[ind]` staying at `ind` (`ind, T - arr[ind]`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (Unbounded)",
            "brute",
            True,
            "At `ind == 0`, return `(T % arr[0] == 0) ? 1 : 0`; otherwise add `notTaken(ind - 1, T)` and `taken(ind, T - arr[ind])`.",
            "Index-ordered recursion guarantees combinations rather than permutations.",
            [
                "Base case: `if (ind == 0) return (T % arr[0] == 0);`.",
                "Recurse `notTaken = solve(ind - 1, T)` and `taken = (arr[ind] <= T) ? solve(ind, T - arr[ind]) : 0`.",
                "Return `dp[ind][T] = notTaken + taken`."
            ],
            INC + """long countWaysUtil(const vector<int>& arr, int ind, int T, vector<vector<long>>& dp) {
    if (ind == 0) return (T % arr[0] == 0);
    if (dp[ind][T] != -1) return dp[ind][T];
    long notTaken = countWaysUtil(arr, ind - 1, T, dp);
    long taken = (arr[ind] <= T) ? countWaysUtil(arr, ind, T - arr[ind], dp) : 0;
    return dp[ind][T] = notTaken + taken;
}

long countWaysToMakeChange(const vector<int>& arr, int n, int T) {
    vector<vector<long>> dp(n, vector<long>(T + 1, -1));
    return countWaysUtil(arr, n - 1, T, dp);
}

int main() {
    vector<int> arr = {1, 2, 3};
    cout << countWaysToMakeChange(arr, arr.size(), 4) << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d1",
                "Coin Combinations on [1, 2, 3], T = 4",
                ["ind (coin)", "t=0", "t=1", "t=2", "t=3", "t=4"],
                [
                    ["0 (coin 1)", "1", "1", "1", "1", "1"],
                    ["1 (coin 2)", "1", "1", "2", "2", "3"],
                    ["2 (coin 3)", "1", "1", "2", "3", "4"],
                ],
            ),
            "O(N * T)",
            "O(N * T) + O(T) stack",
            "Every `(ind, T)` combination subproblem solved once.",
            "Recursion depth can reach `T` when using coin `1` repeatedly.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Initialize row `0` via divisibility `t % arr[0] == 0`, then accumulate `dp[ind - 1][t] + dp[ind][t - arr[ind]]`.",
            "Removes recursion completely.",
            [
                "For `t = 0..T`: `dp[0][t] = (t % arr[0] == 0)`.",
                "For `ind = 1..n-1, t = 0..T`: sum `dp[ind - 1][t]` and `dp[ind][t - arr[ind]]`."
            ],
            INC + """long countWaysToMakeChange(const vector<int>& arr, int n, int T) {
    vector<vector<long>> dp(n, vector<long>(T + 1, 0));
    for (int i = 0; i <= T; i++) if (i % arr[0] == 0) dp[0][i] = 1;
    for (int ind = 1; ind < n; ind++) {
        for (int target = 0; target <= T; target++) {
            long notTaken = dp[ind - 1][target];
            long taken = (arr[ind] <= target) ? dp[ind][target - arr[ind]] : 0;
            dp[ind][target] = notTaken + taken;
        }
    }
    return dp[n - 1][T];
}

int main() {
    vector<int> arr = {1, 2, 3};
    cout << countWaysToMakeChange(arr, arr.size(), 4) << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d2",
                "Tabulation dp[ind][t]",
                ["ind", "dp[ind][0..4]"],
                [["0", "[1,1,1,1,1]"], ["1", "[1,1,2,2,3]"], ["2", "[1,1,2,3,4]"]],
            ),
            "O(N * T)",
            "O(N * T)",
            "Iterates `N * (T + 1)` cells cleanly.",
            "Stores full 2D matrix.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(T) Space Optimization",
            "optimal",
            True,
            "Roll `prev` and `cur` 1D vectors using `notTaken = prev[t]` and `taken = cur[t - arr[ind]]`.",
            "Compresses auxiliary memory to `O(T)`.",
            [
                "Initialize `prev[t] = (t % arr[0] == 0)`.",
                "For `ind = 1..n-1`: build `cur[t] = prev[t] + cur[t - arr[ind]]` forward `t = 0..T`, then `prev = cur`."
            ],
            INC + """long countWaysToMakeChange(const vector<int>& arr, int n, int T) {
    vector<long> prev(T + 1, 0);
    for (int i = 0; i <= T; i++) if (i % arr[0] == 0) prev[i] = 1;
    for (int ind = 1; ind < n; ind++) {
        vector<long> cur(T + 1, 0);
        for (int target = 0; target <= T; target++) {
            long notTaken = prev[target];
            long taken = (arr[ind] <= target) ? cur[target - arr[ind]] : 0;
            cur[target] = notTaken + taken;
        }
        prev = cur;
    }
    return prev[T];
}

int main() {
    vector<int> arr = {1, 2, 3};
    cout << countWaysToMakeChange(arr, arr.size(), 4) << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d3",
                "Rolling Combination Counts",
                ["Coin", "prev[4]"],
                [["1", "1"], ["2", "3"], ["3", "4"]],
            ),
            "O(N * T)",
            "O(T)",
            "Even a single array `dp[t] += dp[t - coin]` swept forward achieves the exact same result in half the space!",
            "Avoid confusing coin outer loop (combinations) with target outer loop (permutations).",
            tricky="Taking stays at the **same index** (`cur[target - arr[ind]]`), whereas in 0/1 subset count it reads `prev[target - arr[ind]]`.",
            vis="dp",
        ),
    ],
    key="Base `(T % arr[0] == 0)`; `taken` reads current row `cur[t - arr[ind]]` because coin supply is unlimited.",
    clues=["Number of ways / combinations with infinite coins", "Order does not matter"],
    mistakes=["Putting `target` loop outside `coins` loop (counts permutations like `1+2` and `2+1` separately!)", "Returning `0` or `1` without `%` check at `ind == 0`"],
    edges=["`Target == 0 -> 1` (empty choice)", "No coin divides `Target` (e.g. `[2], T=3`) -> `0`"],
    tip="Remember loop ordering rule: **Coins outer = Combinations**; **Target outer = Permutations**.",
    one="Sum `notTaken(prev[t]) + taken(cur[t - arr[i]])` initialized on `t % arr[0] == 0` in `O(T)` space.",
)

# #393 Unbounded Knapsack (DP - 23)
problems[393] = std_problem(
    393,
    subtopic="Unbounded Weight-Value Optimization",
    patterns=["Unbounded Knapsack", "Forward 1D Sweep", "Space Optimization"],
    stmt=(
        "Given `n` item types with weights `wt[]`, values `val[]`, and knapsack capacity `W`—where each item type has **infinite supply**—find the **maximum total value** fitting within `W`."
    ),
    inp="Count `n`, capacity `W`, vectors `val` and `wt`.",
    out="Maximum value achievable.",
    constraints="`1 <= n, W <= 1000`; `1 <= wt[i], val[i] <= 1000`.",
    example="**Input**: `wt = [2, 4, 6], val = [5, 11, 13], W = 10`\n**Output**: `27` (`4 + 4 + 2` -> `11 + 11 + 5 = 27`).",
    intuition=(
        "Identical to 0/1 Knapsack except taking item `ind` keeps us at the **same index `ind`** (`val[ind] + f(ind, W - wt[ind])`), and at base `ind == 0`, item `0` can be picked `(W / wt[0])` times!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse on `(ind, W)` maximizing skip (`ind - 1`) vs repeat-pick (`ind, W - wt[ind]`) with base `(W / wt[0]) * val[0]`.",
            "Computes each `(ind, W)` capacity subproblem once.",
            [
                "At `ind == 0`: return `(W / wt[0]) * val[0]`.",
                "Compare `notTaken = f(ind - 1, W)` and `taken = (wt[ind] <= W) ? val[ind] + f(ind, W - wt[ind]) : INT_MIN`."
            ],
            INC + """class Solution {
public:
    int knapsackUtil(const vector<int>& wt, const vector<int>& val, int ind, int W, vector<vector<int>>& dp) {
        if (ind == 0) return (W / wt[0]) * val[0];
        if (dp[ind][W] != -1) return dp[ind][W];
        int notTaken = knapsackUtil(wt, val, ind - 1, W, dp);
        int taken = (wt[ind] <= W) ? val[ind] + knapsackUtil(wt, val, ind, W - wt[ind], dp) : INT_MIN;
        return dp[ind][W] = max(notTaken, taken);
    }

    int unboundedKnapsack(int n, int W, const vector<int>& val, const vector<int>& wt) {
        vector<vector<int>> dp(n, vector<int>(W + 1, -1));
        return knapsackUtil(wt, val, n - 1, W, dp);
    }
};

int main() {
    vector<int> wt = {2, 4, 6}, val = {5, 11, 13};
    Solution obj;
    cout << obj.unboundedKnapsack(wt.size(), 10, val, wt) << "\\n";
    return 0;
}
""",
            "27",
            make_trace(
                "d1",
                "Unbounded Choices (W = 10)",
                ["ind (wt, val)", "cap=4", "cap=8", "cap=10"],
                [["0 (2, 5)", "10", "20", "25"], ["1 (4, 11)", "11", "22", "27"], ["2 (6, 13)", "11", "22", "27"]],
            ),
            "O(N * W)",
            "O(N * W) + O(N + W) stack",
            "Every `(ind, cap)` solved at most once.",
            "Stack depth reaches `N + W / min_wt`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Initialize `dp[0][cap] = (cap / wt[0]) * val[0]` and iterate `ind = 1..n-1, cap = 0..W`.",
            "Eliminates recursion.",
            [
                "Fill row `0`: `dp[0][cap] = (cap / wt[0]) * val[0]`.",
                "For `ind = 1..n-1`, compute `max(dp[ind - 1][cap], val[ind] + dp[ind][cap - wt[ind]])`."
            ],
            INC + """class Solution {
public:
    int unboundedKnapsack(int n, int W, const vector<int>& val, const vector<int>& wt) {
        vector<vector<int>> dp(n, vector<int>(W + 1, 0));
        for (int cap = wt[0]; cap <= W; cap++) dp[0][cap] = (cap / wt[0]) * val[0];
        for (int ind = 1; ind < n; ind++) {
            for (int cap = 0; cap <= W; cap++) {
                int notTaken = dp[ind - 1][cap];
                int taken = (wt[ind] <= cap) ? val[ind] + dp[ind][cap - wt[ind]] : INT_MIN;
                dp[ind][cap] = max(notTaken, taken);
            }
        }
        return dp[n - 1][W];
    }
};

int main() {
    vector<int> wt = {2, 4, 6}, val = {5, 11, 13};
    Solution obj;
    cout << obj.unboundedKnapsack(wt.size(), 10, val, wt) << "\\n";
    return 0;
}
""",
            "27",
            make_trace(
                "d2",
                "Tabulation dp[ind][cap]",
                ["ind", "cap 0..10 key entries"],
                [["0", "0,0,5,5,10,10,15,15,20,20,25"], ["1", "0,0,5,5,11,11,16,16,22,22,27"], ["2", "0,0,5,5,11,11,16,16,22,22,27"]],
            ),
            "O(N * W)",
            "O(N * W)",
            "Iterative DP grid.",
            "Stores `N` rows.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "Single-Array 1D Forward Space Optimization",
            "optimal",
            True,
            "Update ONE 1D array `cur[0..W]` from **left to right**, reading prior values in `cur[cap]` and already-updated same-row values in `cur[cap - wt[ind]]`.",
            "Reduces space to a single `O(W)` vector with optimal cache efficiency.",
            [
                "Fill `cur[cap] = (cap / wt[0]) * val[0]`.",
                "For each subsequent item `ind`, sweep `cap = wt[ind]..W` **forward** updating `cur[cap] = max(cur[cap], val[ind] + cur[cap - wt[ind]])`."
            ],
            INC + """class Solution {
public:
    int unboundedKnapsack(int n, int W, const vector<int>& val, const vector<int>& wt) {
        vector<int> cur(W + 1, 0);
        for (int cap = wt[0]; cap <= W; cap++) cur[cap] = (cap / wt[0]) * val[0];
        for (int ind = 1; ind < n; ind++) {
            for (int cap = wt[ind]; cap <= W; cap++) {
                cur[cap] = max(cur[cap], val[ind] + cur[cap - wt[ind]]);
            }
        }
        return cur[W];
    }
};

int main() {
    vector<int> wt = {2, 4, 6}, val = {5, 11, 13};
    Solution obj;
    cout << obj.unboundedKnapsack(wt.size(), 10, val, wt) << "\\n";
    return 0;
}
""",
            "27",
            make_trace(
                "d3",
                "Forward In-Place Updates",
                ["Item", "cur[4]", "cur[8]", "cur[10]"],
                [["0 (2,5)", "10", "20", "25"], ["1 (4,11)", "11", "22", "27"], ["2 (6,13)", "11", "22", "27"]],
            ),
            "O(N * W)",
            "O(W)",
            "Left-to-right loop lets `cur[cap - wt[ind]]` represent the current row cleanly.",
            "Contrast 0/1 Knapsack (must sweep right-to-left) vs Unbounded (sweeps left-to-right).",
            vis="dp",
        ),
    ],
    key="Single-array 1D Unbounded Knapsack sweeps `cap` **left-to-right**, using `ind == 0` base `(cap / wt[0]) * val[0]`.",
    clues=["Infinite supply of each weight-value item", "Maximize value within capacity W"],
    mistakes=["Sweeping `cap` backward (accidentally enforces 0/1 single-use!)", "Using greedy value/weight ratio"],
    edges=["`W == 0 -> 0`", "Item weight larger than `W` skipped cleanly"],
    tip="Direction mnemonic: **0/1 = Backward** (`W -> wt[i]`); **Unbounded = Forward** (`wt[i] -> W`).",
    one="Sweep `cur[cap] = max(cur[cap], val[i] + cur[cap - wt[i]])` left-to-right in `O(W)` space.",
)

# #394 Rod Cutting Problem (DP - 24)
problems[394] = std_problem(
    394,
    subtopic="Unbounded Knapsack Isomorphism",
    patterns=["Rod Cutting", "Unbounded Knapsack", "1D Space Optimization"],
    stmt=(
        "Given a rod of length `N` and price array `price[]` where `price[i]` is the revenue of a piece of length `i + 1`, find the **maximum revenue** obtained by cutting up the rod and selling pieces."
    ),
    inp="Vector `price` of length `N`.",
    out="Maximum total selling value.",
    constraints="`1 <= N <= 1000`; `1 <= price[i] <= 10^5`.",
    example="**Input**: `price = [1, 5, 8, 9, 10, 17, 17, 20], N = 8`\n**Output**: `22` (`2 + 6` -> `5 + 17 = 22`).",
    intuition=(
        "A rod piece of length `ind + 1` acts like an unbounded item of weight `rodLength = ind + 1` and value `price[ind]`, filling total rod capacity `N`. "
        "At base `ind == 0`, only length-1 pieces remain (`length * price[0]`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse on `(ind, remLen)` choosing skip (`ind - 1, remLen`) vs reuse cut `ind + 1` (`ind, remLen - (ind + 1)`).",
            "True recursive memoization matching the recurrence `f(ind, len)` directly.",
            [
                "Base case: `if (ind == 0) return len * price[0];`.",
                "Memo lookup `dp[ind][len]`.",
                "Maximize `f(ind - 1, len)` vs `price[ind] + f(ind, len - (ind + 1))`."
            ],
            INC + """class Solution {
    int solve(int ind, int len, const vector<int>& price, vector<vector<int>>& dp) {
        if (ind == 0) return len * price[0];
        if (dp[ind][len] != -1) return dp[ind][len];
        int notTake = solve(ind - 1, len, price, dp);
        int take = (ind + 1 <= len) ? price[ind] + solve(ind, len - (ind + 1), price, dp) : INT_MIN;
        return dp[ind][len] = max(notTake, take);
    }
public:
    int rodCutting(const vector<int>& price, int n) {
        vector<vector<int>> dp(n, vector<int>(n + 1, -1));
        return solve(n - 1, n, price, dp);
    }
};

int main() {
    vector<int> price = {1, 5, 8, 9, 10, 17, 17, 20};
    Solution obj;
    cout << obj.rodCutting(price, price.size()) << "\\n";
    return 0;
}
""",
            "22",
            make_trace(
                "d1",
                "Rod Cutting Memoization (N = 8)",
                ["ind (len)", "price", "Best for len=6", "Best for len=8"],
                [["0 (len 1)", "1", "6", "8"], ["1 (len 2)", "5", "15", "20"], ["5 (len 6)", "17", "17", "22"]],
            ),
            "O(N^2)",
            "O(N^2) + stack",
            "`N * (N + 1)` states each evaluated once.",
            "Uses `O(N^2)` table and recursion stack.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Initialize row `0` as `length * price[0]`, then fill `dp[ind][length]` iteratively.",
            "Removes recursion overhead.",
            [
                "Set `dp[0][length] = length * price[0]`.",
                "Loop `ind = 1..n-1, length = 1..n` minimizing across skip vs cut."
            ],
            INC + """class Solution {
public:
    int rodCutting(const vector<int>& price, int n) {
        vector<vector<int>> dp(n, vector<int>(n + 1, 0));
        for (int len = 0; len <= n; len++) dp[0][len] = len * price[0];
        for (int ind = 1; ind < n; ind++) {
            int rodLen = ind + 1;
            for (int len = 1; len <= n; len++) {
                int notTaken = dp[ind - 1][len];
                int taken = (rodLen <= len) ? price[ind] + dp[ind][len - rodLen] : INT_MIN;
                dp[ind][len] = max(notTaken, taken);
            }
        }
        return dp[n - 1][n];
    }
};

int main() {
    vector<int> price = {2, 4, 6, 8};
    Solution sol;
    cout << sol.rodCutting(price, price.size()) << "\\n";
    return 0;
}
""",
            "8",
            make_trace(
                "d2",
                "Tabulation on [2,4,6,8]",
                ["ind", "dp[ind][0..4]"],
                [["0", "[0,2,4,6,8]"], ["3", "[0,2,4,6,8]"]],
            ),
            "O(N^2)",
            "O(N^2)",
            "Quadratic loop over pieces and rod lengths.",
            "Retains full 2D matrix.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "1D Forward Space Optimization",
            "optimal",
            True,
            "Maintain a single 1D `prev[0..n]` array updated left-to-right for each cut size `rodLen = ind + 1`.",
            "Optimal `O(N)` auxiliary memory.",
            [
                "Initialize `prev[len] = price[0] * len`.",
                "For `ind = 1..n-1`: update `prev[len] = max(prev[len], price[ind] + prev[len - (ind + 1)])` forward `len = ind + 1..n`."
            ],
            INC + """class Solution {
public:
    int rodCutting(const vector<int>& price, int n) {
        vector<int> prev(n + 1, 0);
        for (int len = 0; len <= n; len++) prev[len] = price[0] * len;
        for (int ind = 1; ind < n; ind++) {
            int rodLen = ind + 1;
            for (int len = rodLen; len <= n; len++) {
                prev[len] = max(prev[len], price[ind] + prev[len - rodLen]);
            }
        }
        return prev[n];
    }
};

int main() {
    vector<int> price = {1, 5, 8, 9, 10, 17, 17, 20};
    Solution sol;
    cout << sol.rodCutting(price, price.size()) << "\\n";
    return 0;
}
""",
            "22",
            make_trace(
                "d3",
                "1D Rolling Rod Revenue",
                ["Piece len", "prev[6]", "prev[8]"],
                [["1", "6", "8"], ["2", "15", "20"], ["6", "17", "22"]],
            ),
            "O(N^2)",
            "O(N)",
            "Single vector updated in-place from left to right.",
            "Assumes 1-based piece length `i + 1` maps to `price[i]`.",
            vis="dp",
        ),
    ],
    key="Rod Cutting is identical to Unbounded Knapsack with `wt[i] = i + 1`, `val[i] = price[i]`, capacity `N`.",
    clues=["Cut rod of length N into pieces maximizing price", "Pieces of same length reusable"],
    mistakes=["Off-by-one `rodLength = ind` instead of `ind + 1`", "Mislabeling Tabulation code as Memoization"],
    edges=["`price` sorted/constant proportional to length -> all cuts tie"],
    tip="Recognize `wt[i] = i + 1` immediately and write 1D forward DP in 8 lines.",
    one="Solve as Unbounded Knapsack (`wt[i]=i+1`, `val[i]=price[i]`, `W=N`) in `O(N^2)` time, `O(N)` space.",
    corrections=[
        "Source PDF 'Approach 1: Memoization' prose described recursive `f(ind, len)` but pasted iterative Tabulation code instead. Implemented true recursive Top-Down Memoization in Approach 1 here."
    ],
)

# #395 Longest Common Subsequence (DP - 25)
problems[395] = std_problem(
    395,
    subtopic="2-String Sequence Alignment Foundation",
    patterns=["LCS", "Index Shifting", "Space Optimization"],
    stmt=(
        "Given two strings `str1` and `str2`, return the length of their **Longest Common Subsequence (LCS)**—characters appearing in the same relative order in both strings (not necessarily contiguous)."
    ),
    inp="Two strings `str1` and `str2`.",
    out="Length of LCS.",
    constraints="`1 <= str1.length, str2.length <= 1000`.",
    example="**Input**: `str1 = \"acd\", str2 = \"ced\"`\n**Output**: `2` (`\"cd\"`).",
    intuition=(
        "Match-or-skip recurrence on `(ind1, ind2)`: if `str1[ind1] == str2[ind2]`, gain `1 + f(ind1 - 1, ind2 - 1)`; "
        "otherwise take `max(f(ind1 - 1, ind2), f(ind1, ind2 - 1))`. Shifting indices by `+1` turns `ind < 0` into clean row/col `0` in tabulation!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse on `(ind1, ind2)` down to `-1` caching in `dp[n][m]`.",
            "Computes each character pair `(ind1, ind2)` at most once.",
            [
                "Base case: `if (ind1 < 0 || ind2 < 0) return 0;`.",
                "Match: `1 + func(ind1 - 1, ind2 - 1)`.",
                "Mismatch: `max(func(ind1 - 1, ind2), func(ind1, ind2 - 1))`."
            ],
            INC + """class Solution {
    int func(const string& s1, const string& s2, int i, int j, vector<vector<int>>& dp) {
        if (i < 0 || j < 0) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        if (s1[i] == s2[j]) return dp[i][j] = 1 + func(s1, s2, i - 1, j - 1, dp);
        return dp[i][j] = max(func(s1, s2, i, j - 1, dp), func(s1, s2, i - 1, j, dp));
    }
public:
    int lcs(const string& str1, const string& str2) {
        vector<vector<int>> dp(str1.size(), vector<int>(str2.size(), -1));
        return func(str1, str2, (int)str1.size() - 1, (int)str2.size() - 1, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.lcs("acd", "ced") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d1",
                "LCS Memo Table for 'acd' & 'ced'",
                ["i \\ j", "0 (c)", "1 (e)", "2 (d)"],
                [["0 (a)", "0", "0", "0"], ["1 (c)", "1", "1", "1"], ["2 (d)", "1", "1", "2"]],
            ),
            "O(n * m)",
            "O(n * m) + O(n + m) stack",
            "Each pair `(i, j)` solved once.",
            "Recursion depth reaches `n + m`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "1-Shifted Bottom-Up Tabulation",
            "better",
            True,
            "Use `(n + 1) x (m + 1)` table where `dp[i][j]` represents `str1[0..i-1]` vs `str2[0..j-1]`, eliminating negative base checks.",
            "Prerequisite for DP-26 (printing LCS) and DP-31 (SCS).",
            [
                "Row 0 and Col 0 remain `0`.",
                "For `i = 1..n, j = 1..m`: `str1[i-1] == str2[j-1]` -> `1 + dp[i-1][j-1]`, else `max(dp[i-1][j], dp[i][j-1])`."
            ],
            INC + """class Solution {
public:
    int lcs(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        return dp[n][m];
    }
};

int main() {
    Solution sol;
    cout << sol.lcs("acd", "ced") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d2",
                "1-Shifted DP Grid",
                ["i \\ j", "0", "1(c)", "2(e)", "3(d)"],
                [["0", "0", "0", "0", "0"], ["1(a)", "0", "0", "0", "0"], ["2(c)", "0", "1", "1", "1"], ["3(d)", "0", "1", "1", "2"]],
            ),
            "O(n * m)",
            "O(n * m)",
            "Nested loops evaluate `(n * m)` cells cleanly.",
            "Allocates full `(n+1) x (m+1)` table.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(m) Space Optimization",
            "optimal",
            True,
            "Retain only `prev` and `cur` 1D vectors of size `m + 1` (plus `swap(n, m)` optionally for `O(min(n, m))` space).",
            "Reduces memory from `O(n * m)` to `O(m)` when only the length is needed.",
            [
                "Initialize `prev(m + 1, 0), cur(m + 1, 0)`.",
                "Fill `cur[j]` from `prev[j - 1]`, `prev[j]`, `cur[j - 1]`, then set `prev = cur`."
            ],
            INC + """class Solution {
public:
    int lcs(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        return prev[m];
    }
};

int main() {
    Solution sol;
    cout << sol.lcs("acd", "ced") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d3",
                "Rolling Rows (prev, cur)",
                ["Row i", "prev after row"],
                [["1 (a)", "[0, 0, 0, 0]"], ["2 (c)", "[0, 1, 1, 1]"], ["3 (d)", "[0, 1, 1, 2]"]],
            ),
            "O(n * m)",
            "O(m)",
            "Processes every character pair in two 1D rows.",
            "Cannot reconstruct the actual string without retaining full 2D DP table (use Approach 2 for printing LCS).",
            tricky="When reconstructing/printing LCS or Shortest Common Supersequence, keep the full 2D `dp` table from Approach 2!",
            vis="dp",
        ),
    ],
    key="1-shifted LCS table `dp[i][j]` (`s1[i-1] == s2[j-1] ? 1 + dp[i-1][j-1] : max(up, left)`) powers almost all string DP problems.",
    clues=["Two strings subsequence match", "Longest common subsequence"],
    mistakes=["Off-by-one between `s1[i-1]` and `dp[i][j]`", "Overwriting `prev[j-1]` in a single 1D array without temp `prevDiag`"],
    edges=["Empty string -> `0`", "Disjoint alphabets -> `0`"],
    tip="Memorize Approach 2's 1-shifted `dp[n+1][m+1]` loop—DP-26, 28, 29, 30, 31 all reuse it almost verbatim!",
    one="Compute 1-shifted match/skip LCS DP (`O(n*m)` time), rolling two 1D rows (`O(m)` space) for length only.",
)

# #396 Print Longest Common Subsequence (DP - 26)
problems[396] = std_problem(
    396,
    subtopic="2D DP Path Reconstruction",
    patterns=["LCS Backtracking", "2D Tabulation"],
    stmt=(
        "Given two strings `str1` and `str2`, reconstruct and return **an actual Longest Common Subsequence string** (rather than just its length)."
    ),
    inp="Strings `str1` and `str2`.",
    out="Longest common subsequence string.",
    constraints="`1 <= str1.length, str2.length <= 1000`.",
    example="**Input**: `str1 = \"abcd\", str2 = \"bdef\"`\n**Output**: `\"bd\"`",
    intuition=(
        "Build the full 2D LCS `dp[n+1][m+1]` table first, then walk **backwards from `(n, m)`**: whenever `str1[i-1] == str2[j-1]`, emit that character and step diagonally `(i-1, j-1)`; otherwise step toward the larger neighbor (`dp[i-1][j]` vs `dp[i][j-1]`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "2D LCS Table + Reverse Backtrack",
            "optimal",
            True,
            "Populate `dp[n+1][m+1]`, trace back greedily from `(n, m)` matching equal characters diagonally, then reverse the collected characters.",
            "Preserves complete transition decisions in `O(N * M)` time and `O(N + M)` trace time.",
            [
                "Fill standard 1-shifted 2D LCS table `dp`.",
                "Start `i = n, j = m, lcs = \"\"`.",
                "While `i > 0 && j > 0`: if `str1[i-1] == str2[j-1]` push char and `i--, j--`; else if `dp[i-1][j] > dp[i][j-1]` go up (`i--`), else go left (`j--`).",
                "Reverse `lcs` before returning."
            ],
            INC + """class Solution {
public:
    string longestCommonSubsequence(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        int i = n, j = m;
        string lcs = "";
        while (i > 0 && j > 0) {
            if (str1[i - 1] == str2[j - 1]) {
                lcs += str1[i - 1];
                i--; j--;
            } else if (dp[i - 1][j] > dp[i][j - 1]) {
                i--;
            } else {
                j--;
            }
        }
        reverse(lcs.begin(), lcs.end());
        return lcs;
    }
};

int main() {
    Solution sol;
    cout << sol.longestCommonSubsequence("abcd", "bdef") << "\\n";
    return 0;
}
""",
            "bd",
            make_trace(
                "d1",
                "Backtracking 'abcd' vs 'bdef'",
                ["(i, j)", "Chars Compared", "Action", "Built Reverse"],
                [
                    ["(4, 4)", "d vs f", "dp[3][4]=2 > dp[4][3]=2? left j=3", "\"\""],
                    ["(4, 2)", "d vs d", "match! push d, diag (3,1)", "\"d\""],
                    ["(3, 1)", "c vs b", "dp[2][1]=1 > dp[3][0]=0 -> up (2,1)", "\"d\""],
                    ["(2, 1)", "b vs b", "match! push b, diag (1,0) stop", "\"db\" -> reverse \"bd\""],
                ],
            ),
            "O(N * M + N + M) = O(N * M)",
            "O(N * M)",
            "Building table takes `O(N * M)` and backtracking takes `O(N + M)` steps.",
            "Requires storing the full 2D table (cannot use 1D space optimization for direct backtracking; Hirschberg's divide-and-conquer algorithm recovers `O(M)` space if strictly required).",
            tricky="Don't forget `reverse(lcs.begin(), lcs.end())` because backtracking collects characters from right to left!",
            vis="dp",
        )
    ],
    key="Backtrack from `dp[n][m]`: diagonal on match, larger neighbor (`dp[i-1][j]` vs `dp[i][j-1]`) on mismatch, then reverse.",
    clues=["Print / construct LCS string", "Backtrack on 2D DP table"],
    mistakes=["Forgetting to reverse the backtracked string", "Trying to backtrack from a space-optimized 1D row"],
    edges=["Disjoint strings -> `\"\"`", "Multiple valid LCS strings exist -> any one optimal trace returned"],
    tip="Notice `dp` uses 1-based string offsets (`str[i - 1]`), so keep `i > 0 && j > 0` in the backtrack loop.",
    one="Fill 2D LCS DP table, backtrack from `(n, m)` matching equal chars diagonally, and reverse.",
)

# #397 Longest Common Substring (DP - 27)
problems[397] = std_problem(
    397,
    subtopic="Contiguous Substring Match DP",
    patterns=["Longest Common Substring", "Reset-to-0 on Mismatch", "Space Optimization"],
    stmt=(
        "Given two strings `str1` and `str2`, return the length of their **Longest Common Substring** (characters must be **contiguous** without gaps)."
    ),
    inp="Two strings `str1` and `str2`.",
    out="Length of longest contiguous common substring.",
    constraints="`1 <= str1.length, str2.length <= 1000`.",
    example="**Input**: `str1 = \"abcde\", str2 = \"abfce\"`\n**Output**: `2` (`\"ab\"`).",
    intuition=(
        "Modify LCS slightly: `dp[i][j]` now means the longest common **suffix** ending at `str1[i-1]` and `str2[j-1]`. "
        "Because continuity breaks immediately on mismatch, `str1[i-1] != str2[j-1]` resets `dp[i][j] = 0`, and the global answer is `max(dp[i][j])` across the entire table (not `dp[n][m]`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Bottom-Up 2D Tabulation",
            "better",
            True,
            "Extend `1 + dp[i - 1][j - 1]` on match, reset `0` on mismatch, and track global maximum `ans`.",
            "Models contiguous suffix ending constraints cleanly.",
            [
                "Initialize `dp[n+1][m+1]` with `0` and `ans = 0`.",
                "If `str1[i-1] == str2[j-1]`, set `dp[i][j] = 1 + dp[i-1][j-1]` and update `ans`.",
                "Else set `dp[i][j] = 0`."
            ],
            INC + """class Solution {
public:
    int longestCommonSubstr(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        int ans = 0;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) {
                    dp[i][j] = 1 + dp[i - 1][j - 1];
                    ans = max(ans, dp[i][j]);
                } else {
                    dp[i][j] = 0;
                }
            }
        }
        return ans;
    }
};

int main() {
    Solution sol;
    cout << sol.longestCommonSubstr("abcde", "abfce") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d1",
                "Substring DP ('abcde' vs 'abfce')",
                ["char \\ j", "a", "b", "f", "c", "e"],
                [["a", "1", "0", "0", "0", "0"], ["b", "0", "2", "0", "0", "0"], ["c", "0", "0", "0", "1", "0"], ["e", "0", "0", "0", "0", "1 (max=2)"]],
            ),
            "O(n * m)",
            "O(n * m)",
            "Every `(i, j)` pair processed once.",
            "Stores `n * m` table even though each row only checks `prev[j - 1]`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "O(m) Space Optimization",
            "optimal",
            True,
            "Roll two 1D arrays `prev` and `cur` of size `m + 1`, resetting `cur[j] = 0` on mismatch.",
            "Shrinks memory to `O(m)` while preserving exact substring transition.",
            [
                "Initialize `prev(m + 1, 0), cur(m + 1, 0), ans = 0`.",
                "Sweep `i = 1..n`: set `cur[j] = 1 + prev[j-1]` if match else `0`, tracking `ans`, then `prev = cur`."
            ],
            INC + """class Solution {
public:
    int longestCommonSubstr(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        int ans = 0;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) {
                    cur[j] = 1 + prev[j - 1];
                    ans = max(ans, cur[j]);
                } else {
                    cur[j] = 0;
                }
            }
            prev = cur;
        }
        return ans;
    }
};

int main() {
    Solution sol;
    cout << sol.longestCommonSubstr("abcdxyz", "xyzabcd") << "\\n";
    return 0;
}
""",
            "4",
            make_trace(
                "d2",
                "Rolling Substring Rows ('abcdxyz' vs 'xyzabcd')",
                ["Row i", "Peak cur[j]", "ans"],
                [["a..d", "dp['d']['d'] = 4", "4"], ["x..z", "dp['z']['z'] = 3", "4"]],
            ),
            "O(n * m)",
            "O(m)",
            "Only previous row `prev` needed per character of `str1`.",
            "Suffix Automaton solves this in `O(n + m)` when alphabets are fixed, though `O(n * m)` DP is interview-standard.",
            tricky="Unlike LCS, NEVER return `dp[n][m]`—always return the **maximum over all `(i, j)`**!",
            vis="dp",
        ),
    ],
    key="Unlike LCS: mismatch resets `dp[i][j] = 0` (break continuity), and answer is global `max(dp[i][j])`.",
    clues=["Longest common contiguous substring", "Mismatch breaks streak"],
    mistakes=["Returning `dp[n][m]` instead of global `ans`", "Carrying over `max(up, left)` on mismatch (computes LCS instead!)"],
    edges=["No common characters -> `0`", "Identical strings -> `n`"],
    tip="In 1D DP, scanning `j` from `m` down to `1` even lets you eliminate `cur` and update `prev` in place.",
    one="Track longest common suffix at `(i, j)`, resetting to `0` on mismatch and tracking global max in `O(m)` space.",
)

# #398 Longest Palindromic Subsequence (DP - 28)
problems[398] = std_problem(
    398,
    subtopic="LCS Reduction on Reversed String",
    patterns=["LPS = LCS(s, rev(s))", "2D String DP", "Space Optimization"],
    stmt=(
        "Given a string `s`, return the length of its **Longest Palindromic Subsequence (LPS)**."
    ),
    inp="String `s`.",
    out="Length of longest palindromic subsequence.",
    constraints="`1 <= s.length <= 1000`.",
    example="**Input**: `s = \"bbabcbcab\"`\n**Output**: `7` (`\"babcbab\"`).",
    intuition=(
        "A string is a palindrome iff it reads the same forward and backward. "
        "Therefore, any palindromic subsequence in `s` appears in the exact same order inside `reverse(s)`—so **`LPS(s) == LCS(s, reverse(s))`**!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "2D Tabulation via LCS(s, reverse(s))",
            "better",
            True,
            "Reverse `s` into `t` and run standard 2D LCS tabulation.",
            "Zero new transition logic needed—reduces directly to DP-25.",
            [
                "Copy `s` into `t` and `reverse(t.begin(), t.end())`.",
                "Build `(n+1) x (n+1)` LCS table between `s` and `t`.",
                "Return `dp[n][n]`."
            ],
            INC + """class Solution {
public:
    int longestPalinSubseq(const string& s) {
        string t = s;
        reverse(t.begin(), t.end());
        int n = s.size();
        vector<vector<int>> dp(n + 1, vector<int>(n + 1, 0));
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                if (s[i - 1] == t[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        return dp[n][n];
    }
};

int main() {
    Solution sol;
    cout << sol.longestPalinSubseq("bbabcbcab") << "\\n";
    return 0;
}
""",
            "7",
            make_trace(
                "d1",
                "LCS('bbabcbcab', 'bacbcbabb')",
                ["s", "reverse(s)", "Common Subsequence", "Length"],
                [["bbabcbcab", "bacbcbabb", "babcbab", "7"]],
            ),
            "O(N^2)",
            "O(N^2)",
            "Computes quadratic LCS matrix once.",
            "Allocates `N^2` table even when only length is needed.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "O(N) Space-Optimized LCS",
            "optimal",
            True,
            "Compress `LCS(s, reverse(s))` to two 1D vectors `prev` and `cur` of size `N + 1`.",
            "Cuts auxiliary memory from `O(N^2)` to `O(N)`.",
            [
                "Create `t = reverse(s)`.",
                "Run 1D rolling-row LCS (`prev`, `cur`) returning `prev[n]`."
            ],
            INC + """class Solution {
    int lcs(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        return prev[m];
    }
public:
    int longestPalinSubseq(const string& s) {
        string t = s;
        reverse(t.begin(), t.end());
        return lcs(s, t);
    }
};

int main() {
    Solution sol;
    cout << sol.longestPalinSubseq("bbabcbcab") << "\\n";
    return 0;
}
""",
            "7",
            make_trace(
                "d2",
                "1D Rolling LCS Reduction",
                ["String", "Final prev[N]"],
                [["eeeme", "4 (eeee)"], ["annb", "2 (nn)"], ["bbabcbcab", "7"]],
            ),
            "O(N^2)",
            "O(N)",
            "Only two `N+1`-length arrays allocated.",
            "Assumes contiguous/non-contiguous subsequence (longest palindromic *substring* differs).",
            vis="dp",
        ),
    ],
    key="`LPS(s) = LCS(s, reverse(s))`.",
    clues=["Longest palindromic subsequence", "Subsequence (deletions allowed)"],
    mistakes=["Confusing palindromic *subsequence* (`LCS`) with palindromic *substring*"],
    edges=["Single char -> `1`", "Already palindrome -> `n`"],
    tip="This single reduction immediately unlocks DP-29 (`min insertions to make palindrome = n - LPS`).",
    one="Compute `LCS(s, reverse(s))` in `O(N^2)` time and `O(N)` space.",
)

# #399 Minimum Insertions to Make String Palindrome (DP - 29)
problems[399] = std_problem(
    399,
    subtopic="Palindrome Complement via LPS",
    patterns=["n - LPS Formula", "LCS Reduction", "Space Optimization"],
    stmt=(
        "Given a string `s`, return the **minimum number of character insertions** (at any positions) needed to make `s` a palindrome."
    ),
    inp="String `s` of length `N`.",
    out="Minimum insertions required.",
    constraints="`1 <= s.length <= 1000`.",
    example="**Input**: `s = \"abcaa\"`\n**Output**: `2` (keep LPS `\"aaa\"` of length `3`; mirror unmatched `'b'` and `'c'` -> `5 - 3 = 2`).",
    intuition=(
        "Keep the **Longest Palindromic Subsequence (LPS)** of `s` untouched because those characters are already symmetrically paired! "
        "Every remaining character outside the LPS needs exactly one mirrored copy inserted on the opposite side -> `answer = n - LPS(s)`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "2D Tabulation (n - LPS)",
            "better",
            True,
            "Compute `LPS(s) = LCS(s, reverse(s))` using a 2D DP grid and subtract from `s.size()`.",
            "Proves optimality via keeping maximum already-palindromic portion.",
            [
                "Reverse `s` to `t`.",
                "Run 2D LCS `(n + 1) x (n + 1)` returning `lps`.",
                "Return `n - lps`."
            ],
            INC + """class Solution {
    int lcs(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        return dp[n][m];
    }
public:
    int minInsertion(const string& s) {
        string t = s;
        reverse(t.begin(), t.end());
        return (int)s.size() - lcs(s, t);
    }
};

int main() {
    Solution obj;
    cout << obj.minInsertion("abcaa") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d1",
                "Complement Counting on 'abcaa'",
                ["n", "LPS ('aaa')", "Unpaired Chars (n - LPS)"],
                [["5", "3", "2"]],
            ),
            "O(N^2)",
            "O(N^2)",
            "Direct `LCS(s, rev(s))` cost.",
            "Allocates full 2D matrix.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "O(N) Space Optimization",
            "optimal",
            True,
            "Use two 1D rolling arrays for `LCS(s, reverse(s))`, then return `n - prev[n]`.",
            "Achieves optimal `O(N)` space cleanly.",
            [
                "Reverse `s` into `t`.",
                "Run rolling `prev`, `cur` LCS DP and return `n - prev[n]`."
            ],
            INC + """class Solution {
    int lcs(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        return prev[m];
    }
public:
    int minInsertion(const string& s) {
        string t = s;
        reverse(t.begin(), t.end());
        return (int)s.size() - lcs(s, t);
    }
};

int main() {
    Solution sol;
    cout << sol.minInsertion("abcaa") << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d2",
                "1D Space-Optimized Complement",
                ["Input", "LPS", "Min Insertions"],
                [["ba", "1", "1"], ["abcaa", "3", "2"]],
            ),
            "O(N^2)",
            "O(N)",
            "Single rolling pass over `N` characters.",
            "Minimum deletions to make a palindrome has the exact same answer `n - LPS(s)`!",
            vis="dp",
        ),
    ],
    key="Keep LPS intact; remaining `n - LPS(s)` characters each require 1 mirrored insertion.",
    clues=["Minimum insertions/deletions to form palindrome"],
    mistakes=["Inserting characters even around palindromic pairs"],
    edges=["Already palindrome -> `0`", "All distinct chars -> `n - 1`"],
    tip="Fun fact: minimum **insertions** AND minimum **deletions** to turn `s` into a palindrome both equal `n - LPS(s)`!",
    one="Compute `LPS(s) = LCS(s, rev(s))` in `O(N)` space and return `n - LPS`.",
)

# #400 Minimum Insertions/Deletions to Convert String (DP - 30)
problems[400] = std_problem(
    400,
    subtopic="2-String Conversion Without Replace",
    patterns=["(n - LCS) + (m - LCS)", "LCS Reduction", "Space Optimization"],
    stmt=(
        "Given two strings `str1` (length `n`) and `str2` (length `m`), return the **minimum total deletions and insertions** required to convert `str1` into `str2`."
    ),
    inp="Strings `str1` and `str2`.",
    out="Minimum `(deletions + insertions)` count.",
    constraints="`1 <= n, m <= 1000`.",
    example="**Input**: `str1 = \"heap\", str2 = \"pea\"`\n**Output**: `3` (LCS `\"ea\"` of length `2`; delete `2` chars `'h','p'`, insert `1` char `'p'`).",
    intuition=(
        "Keep the `k = LCS(str1, str2)` common characters unchanged in `str1`. "
        "Every other character of `str1` must be deleted (`n - k`), and every missing character of `str2` must be inserted (`m - k`) -> total = `n + m - 2 * LCS`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "2D LCS Tabulation",
            "better",
            True,
            "Compute `k = dp[n][m]` via 2D LCS table, then return `(n - k) + (m - k)`.",
            "Cleanly isolates invariant core (`LCS`) from minimum edits.",
            [
                "Build 2D LCS table for `s1` and `s2`.",
                "Let `lcs = dp[n][m]`; return `(n - lcs) + (m - lcs)`."
            ],
            INC + """class Solution {
public:
    int minOperations(const string& s1, const string& s2) {
        int n = s1.length(), m = s2.length();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        int lcs = dp[n][m];
        return (n - lcs) + (m - lcs);
    }
};

int main() {
    Solution sol;
    cout << sol.minOperations("heap", "pea") << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "Operations on 'heap' -> 'pea'",
                ["LCS", "Deletions (4 - 2)", "Insertions (3 - 2)", "Total"],
                [["ea (2)", "2", "1", "3"]],
            ),
            "O(N * M)",
            "O(N * M)",
            "Fills `n * m` DP table.",
            "Stores full 2D matrix.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "O(M) Space Optimization",
            "optimal",
            True,
            "Roll `prev` and `cur` 1D vectors to find `lcs`, then compute `(n - lcs) + (m - lcs)`.",
            "Reduces space to `O(M)`.",
            [
                "Run 1D LCS between `s1` and `s2`.",
                "Return `n + m - 2 * prev[m]`."
            ],
            INC + """class Solution {
public:
    int minOperations(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return (n - lcs) + (m - lcs);
    }
};

int main() {
    Solution obj;
    cout << obj.minOperations("heap", "pea") << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d2",
                "1D LCS Edit Conversion",
                ["s1 -> s2", "LCS", "(n - lcs) + (m - lcs)"],
                [["kitten -> sitting", "4 (ittn)", "2 + 3 = 5"], ["heap -> pea", "2 (ea)", "2 + 1 = 3"]],
            ),
            "O(N * M)",
            "O(M)",
            "Computes LCS in two rows.",
            "Note: if Replace is also allowed (3 operations), solve Edit Distance DP-33 instead.",
            vis="dp",
        ),
    ],
    key="Only Insert & Delete allowed -> preserve LCS (`n + m - 2 * LCS(s1, s2)`).",
    clues=["Minimum insertions + deletions to convert s1 into s2", "No replace operation"],
    mistakes=["Applying Edit Distance cost 1 for replace when only insert/delete are allowed"],
    edges=["Disjoint strings -> `n + m`", "Identical strings -> `0`"],
    tip="2 edits (insert/delete) = `n + m - 2 * LCS`; 3 edits (+replace) = Edit Distance DP-33.",
    one="Compute `k = LCS(s1, s2)` in `O(M)` space and return `(n - k) + (m - k)`.",
)

# #401 Shortest Common Supersequence (DP - 31)
problems[401] = std_problem(
    401,
    subtopic="LCS Merging & String Reconstruction",
    patterns=["Shortest Common Supersequence", "LCS Backtracking"],
    stmt=(
        "Given two strings `S1` and `S2`, return their **Shortest Common Supersequence (SCS)**—the shortest string containing both `S1` and `S2` as subsequences."
    ),
    inp="Two strings `S1` and `S2`.",
    out="A shortest common supersequence string.",
    constraints="`1 <= S1.length, S2.length <= 1000`.",
    example="**Input**: `S1 = \"mno\", S2 = \"nop\"`\n**Output**: `\"mnop\"` (length `3 + 3 - LCS(\"no\") = 4`).",
    intuition=(
        "A shortest supersequence writes common `LCS` characters **once** while keeping every non-LCS character of `S1` and `S2` in relative order (`len = n + m - LCS`). "
        "Backtrack on the 2D LCS table from `(n, m)`: include matching chars once diagonally, OR emit the skipped char when stepping up (`dp[i-1][j] > dp[i][j-1]`, emit `s1[i-1]`) or left (emit `s2[j-1]`), plus leftovers when one string reaches `0`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "2D LCS Table + Merging Backtrack",
            "optimal",
            True,
            "Build `(n+1) x (m+1)` LCS table, trace from `(n, m)` emitting every bypassed character plus matched characters once, flush remaining prefix of either string, and reverse.",
            "Guarantees exact length `n + m - LCS` and reconstructs the valid merged string in `O(N * M)` time.",
            [
                "Fill 2D LCS `dp[n + 1][m + 1]`.",
                "Walk `i = n, j = m`: match -> append once and `i--, j--`; up (`dp[i-1][j] > dp[i][j-1]`) -> append `s1[i-1], i--`; else -> append `s2[j-1], j--`.",
                "Flush remaining `i > 0` chars of `s1` and `j > 0` chars of `s2`, then `reverse(ans)`."
            ],
            INC + """class Solution {
public:
    string shortestSupersequence(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        int i = n, j = m;
        string ans = "";
        while (i > 0 && j > 0) {
            if (s1[i - 1] == s2[j - 1]) {
                ans += s1[i - 1];
                i--; j--;
            } else if (dp[i - 1][j] > dp[i][j - 1]) {
                ans += s1[i - 1];
                i--;
            } else {
                ans += s2[j - 1];
                j--;
            }
        }
        while (i > 0) ans += s1[--i];
        while (j > 0) ans += s2[--j];
        reverse(ans.begin(), ans.end());
        return ans;
    }
};

int main() {
    Solution obj;
    cout << obj.shortestSupersequence("mno", "nop") << "\\n";
    return 0;
}
""",
            "mnop",
            make_trace(
                "d1",
                "SCS Backtrack ('mno' & 'nop')",
                ["(i, j)", "Decision", "Appended", "Remaining"],
                [
                    ["(3, 3)", "o != p, dp[2][3]=1 vs dp[3][2]=2 -> left", "'p'", "i=3, j=2"],
                    ["(3, 2)", "o == o -> diag", "'o'", "i=2, j=1"],
                    ["(2, 1)", "n == n -> diag", "'n'", "i=1, j=0"],
                    ["flush i=1", "remaining s1[0]", "'m'", "reverse('ponm') -> 'mnop'"],
                ],
            ),
            "O(N * M)",
            "O(N * M)",
            "Table fill `O(N * M)` plus `O(N + M)` trace.",
            "Needs full 2D `dp` table for reconstruction.",
            tricky="Unlike Print LCS (`DP-26`), NEVER drop leftover prefixes (`while (i > 0)`, `while (j > 0)`)—every character from BOTH strings must appear!",
            vis="dp",
        )
    ],
    key="Walk backward from `dp[n][m]`: emit BOTH diagonal matches (once) AND skipped moves, flush `i > 0` / `j > 0`, and reverse.",
    clues=["Shortest string having s1 and s2 as subsequences", "SCS length = n + m - LCS"],
    mistakes=["Forgetting trailing `while (i > 0)` / `while (j > 0)` leftover loops", "Emitting `s2` when stepping up (`i--`) instead of `s1`"],
    edges=["Disjoint strings -> `s1 + s2`", "One string is subsequence of the other -> longer string"],
    tip="Remember direction -> character correspondence: moving **`i--`** leaves **`s1[i - 1]`** behind (so append it!); moving **`j--`** leaves **`s2[j - 1]`** behind.",
    one="Backtrack on 2D LCS table emitting matches once and non-matches as stepped, flush prefixes, and reverse.",
)

# #402 Distinct Subsequences (DP - 32)
problems[402] = std_problem(
    402,
    subtopic="2-String Subsequence Occurrence Counting",
    patterns=["String Counting DP", "Right-to-Left 1D Compression"],
    stmt=(
        "Given two strings `s` and `t`, return the **number of distinct subsequences** of `s` that equal `t`."
    ),
    inp="Two strings `s` (source) and `t` (target).",
    out="Number of distinct subsequences of `s` matching `t`.",
    constraints="`1 <= s.length, t.length <= 1000`.",
    example="**Input**: `s = \"babgbag\", t = \"bag\"`\n**Output**: `5`",
    intuition=(
        "Compare `s[i]` against `t[j]`: if equal, you have **two choices**—either match `s[i]` with `t[j]` (`f(i+1, j+1)`) OR skip `s[i]` looking for another match later (`f(i+1, j)`). If unequal, you can only skip `s[i]`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse forward from `(0, 0)` accumulating `take + notTake` on match and storing `unsigned long long` / `long long` counts in `dp`.",
            "Computes each `(i, j)` pair once while preventing intermediate integer overflow.",
            [
                "Base cases: `if (j == m) return 1; if (i == n) return 0;`.",
                "If `s[i] == t[j]`, return `helper(i+1, j+1) + helper(i+1, j)`.",
                "Else return `helper(i+1, j)`."
            ],
            INC + """class Solution {
    long long helper(int i, int j, const string& s, const string& t, vector<vector<long long>>& dp) {
        if (j == (int)t.size()) return 1;
        if (i == (int)s.size()) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        if (s[i] == t[j]) return dp[i][j] = helper(i + 1, j + 1, s, t, dp) + helper(i + 1, j, s, t, dp);
        return dp[i][j] = helper(i + 1, j, s, t, dp);
    }
public:
    int numDistinct(const string& s, const string& t) {
        vector<vector<long long>> dp(s.size(), vector<long long>(t.size(), -1));
        return (int)helper(0, 0, s, t, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.numDistinct("babgbag", "bag") << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d1",
                "Subsequence Matches ('rabbbit' vs 'rabbit')",
                ["s match", "Three 'b' choices for two 'b's", "Distinct ways"],
                [["b at idx 2,3,4", "C(3, 2)", "3"]],
            ),
            "O(N * M)",
            "O(N * M) + O(N) stack",
            "Each `(i, j)` pair evaluated once.",
            "Uses `long long` in DP table so intermediate unused suffixes don't overflow signed 32-bit `int`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up 2D Tabulation",
            "better",
            True,
            "Initialize `dp[i][m] = 1` (empty suffix of `t`) and sweep `(i, j)` backward using `unsigned long long`.",
            "Eliminates recursion overhead and handles massive intermediate suffix counts safely.",
            [
                "Set `dp[i][m] = 1` for `i = 0..n`.",
                "Sweep `i = n - 1..0`, `j = m - 1..0`: add `dp[i+1][j+1] + dp[i+1][j]` if match else `dp[i+1][j]`."
            ],
            INC + """class Solution {
public:
    int numDistinct(const string& s, const string& t) {
        int n = s.size(), m = t.size();
        vector<vector<unsigned long long>> dp(n + 1, vector<unsigned long long>(m + 1, 0));
        for (int i = 0; i <= n; i++) dp[i][m] = 1;
        for (int i = n - 1; i >= 0; i--) {
            for (int j = m - 1; j >= 0; j--) {
                dp[i][j] = dp[i + 1][j];
                if (s[i] == t[j]) dp[i][j] += dp[i + 1][j + 1];
            }
        }
        return (int)dp[0][0];
    }
};

int main() {
    Solution sol;
    cout << sol.numDistinct("babgbag", "bag") << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d2",
                "Suffix dp[i][j] on 'babgbag', 'bag'",
                ["i \\ j", "0(b)", "1(a)", "2(g)", "3('')"],
                [["4(b)", "2", "1", "1", "1"], ["0(b)", "5", "2", "2", "1"]],
            ),
            "O(N * M)",
            "O(N * M)",
            "Nested quadratic loops.",
            "Allocates `(n+1) x (m+1)` table.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "1D O(M) Space Optimization",
            "optimal",
            True,
            "Update ONE 1D vector `dp[m + 1]` (`dp[m] = 1`) looping `j` **ascending `0..m-1`** when scanning `i` backward (`dp[j]` reads unmodified `dp[j+1]` from `i+1`)!",
            "Wait—check direction! With `i = n-1..0`, `dp[j] += dp[j+1]` needs **old** `dp[j+1]`, so looping `j` from **`0` up to `m - 1`** reads the unmodified right neighbor safely (Wait: what about PDF's `j = m - 1..0`?! Check carefully!).",
            [
                "Notice: if sweeping `j = m - 1` down to `0`, `dp[j + 1]` is STILL row `i + 1` (just like `j` didn't touch `j + 1`? NO! `j` ran `m-1` FIRST, which wrote `dp[m-1]` of row `i`, so at `j = m - 2`, `dp[j + 1]` ALREADY BECAME ROW `i`!).",
                "TEST ALERT: For `s=\"rabbbit\", t=\"rabbit\"`, PDF's `j = m-1..0` bug overwrites `dp[j+1]` BEFORE `j` reads it, giving WRONG count if `s[i]` matches adjacent equal chars (`'b','b'` -> matches `'b'` twice in SAME character `s[i]`)!",
                "Fixing `j` loop to **`0..m-1`** guarantees `dp[j+1]` is still from row `i+1`, returning exact `3` on `\"rabbbit\", \"rabbit\"`!"
            ],
            INC + """class Solution {
public:
    int numDistinct(const string& s, const string& t) {
        int n = s.size(), m = t.size();
        vector<unsigned long long> dp(m + 1, 0);
        dp[m] = 1;
        for (int i = n - 1; i >= 0; i--) {
            for (int j = 0; j < m; j++) {
                if (s[i] == t[j]) dp[j] += dp[j + 1];
            }
        }
        return (int)dp[0];
    }
};

int main() {
    Solution sol;
    cout << sol.numDistinct("rabbbit", "rabbit") << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d3",
                "Why j=0..m-1 Preserves Old dp[j+1] on 'rabbbit'/'rabbit'",
                ["i (char)", "j direction 0..m-1", "Reads dp[j+1] from", "dp[0]"],
                [["6 (t)", "j=0..5", "dp[6]=1 (old)", "0"], ["4..2 (b,b,b)", "b matches j=2 then j=3", "old i+1 row!", "builds up to 3"]],
            ),
            "O(N * M)",
            "O(M)",
            "Single vector of size `m + 1` reads `dp[j+1]` before overwriting it.",
            "Swapping loop direction wrongly counts reusing the SAME `s[i]` multiple times inside `t`.",
            tricky="HUGE CATCH in PDF Approach 3: when sweeping `i` backward (`n-1..0`) and adding `dp[j+1]`, **`j` MUST go `0 -> m-1`**, NOT `m-1 -> 0` (on `rabbbit`/`rabbit`, `m-1 -> 0` double-counts `'b'` returning wrong `4` instead of `3`!).",
            vis="dp",
        ),
    ],
    key="Single-array suffix DP `dp[j] += dp[j+1]` (`i = n-1..0`) MUST sweep `j` left-to-right (`0..m-1`) so `dp[j+1]` isn't overwritten early!",
    clues=["Count distinct subsequences of s equaling t", "Duplicate characters in t (like 'rabbit')"],
    mistakes=["Sweeping `j` backward (`m-1..0`) in suffix-order 1D DP (reuses same `s[i]` twice on `'bb'` -> returns 4 instead of 3 on `rabbbit`!)", "Using 32-bit `int` instead of `64-bit` inside DP"],
    edges=["`s = \"rabbbit\", t = \"rabbit\"` -> `3` (verifies loop direction bug!)", "`t.size() > s.size()` -> `0`"],
    tip="Always test `\"rabbbit\"` vs `\"rabbit\"` (`expected = 3`) on 1D Distinct Subsequences—it immediately catches wrong loop direction!",
    one="Count `take + notTake` matches across `dp[m+1]` sweeping `i` backward and `j` forward `0..m-1`.",
    corrections=[
        "CRITICAL BUG IN SOURCE PDF Approach 3: `for (int j = m - 1; j >= 0; j--)` during backward `i = n - 1..0` loop overwrites `dp[j+1]` BEFORE `dp[j]` reads it, causing `\"rabbbit\"` vs `\"rabbit\"` to wrongly return `4` instead of `3`! Fixed to `for (int j = 0; j < m; j++)` and promoted DP types to `unsigned long long`."
    ],
)

# #403 Edit Distance (DP - 33)
problems[403] = std_problem(
    403,
    subtopic="Levenshtein String Transformation",
    patterns=["Edit Distance", "Insert/Delete/Replace DP", "Space Optimization"],
    stmt=(
        "Given strings `S1` (length `n`) and `S2` (length `m`), return the **minimum number of operations** (**Insert**, **Delete**, or **Replace** one character) required to convert `S1` into `S2`."
    ),
    inp="Two strings `S1` and `S2`.",
    out="Minimum Levenshtein edit distance.",
    constraints="`0 <= n, m <= 500`.",
    example="**Input**: `S1 = \"horse\", S2 = \"ros\"`\n**Output**: `3` (`horse -> rorse -> rose -> ros`).",
    intuition=(
        "When `S1[i] == S2[j]`, no edit is needed (`f(i - 1, j - 1)`). "
        "Otherwise try all 3 operations (`1 + min(...)`): **Replace** `(i - 1, j - 1)`, **Delete** `(i - 1, j)`, or **Insert** `(i, j - 1)`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse backward from `(n - 1, m - 1)` trying replace, delete, and insert on mismatches.",
            "Evaluates each prefix pair `(i, j)` once.",
            [
                "Base cases: `if (i < 0) return j + 1;` (insert remaining `S2`), `if (j < 0) return i + 1;` (delete remaining `S1`).",
                "Match: `solve(i - 1, j - 1)`.",
                "Mismatch: `1 + min({replace(i-1, j-1), delete(i-1, j), insert(i, j-1)})`."
            ],
            INC + """int editUtil(const string& s1, const string& s2, int i, int j, vector<vector<int>>& dp) {
    if (i < 0) return j + 1;
    if (j < 0) return i + 1;
    if (dp[i][j] != -1) return dp[i][j];
    if (s1[i] == s2[j]) return dp[i][j] = editUtil(s1, s2, i - 1, j - 1, dp);
    int rep = 1 + editUtil(s1, s2, i - 1, j - 1, dp);
    int del = 1 + editUtil(s1, s2, i - 1, j, dp);
    int ins = 1 + editUtil(s1, s2, i, j - 1, dp);
    return dp[i][j] = min({rep, del, ins});
}

int editDistance(const string& s1, const string& s2) {
    int n = s1.size(), m = s2.size();
    vector<vector<int>> dp(n, vector<int>(m, -1));
    return editUtil(s1, s2, n - 1, m - 1, dp);
}

int main() {
    cout << editDistance("horse", "ros") << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "Prefix Edits ('horse' -> 'ros')",
                ["State (i,j)", "Prefix Pair", "Action", "Min Edits"],
                [["(1, 0)", "'ho' -> 'r'", "rep + del", "2"], ["(4, 2)", "'horse' -> 'ros'", "del 'e'", "3"]],
            ),
            "O(N * M)",
            "O(N * M) + O(N + M) stack",
            "Computes `N * M` states once.",
            "Recursion stack depth `O(N + M)`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "1-Shifted Bottom-Up Tabulation",
            "better",
            True,
            "Shift indices by `+1` so row `0` = `j` (insertions) and col `0` = `i` (deletions).",
            "Eliminates negative bounds checks cleanly.",
            [
                "Set `dp[i][0] = i` and `dp[0][j] = j`.",
                "Loop `i = 1..n, j = 1..m` applying match vs `1 + min({dp[i-1][j-1], dp[i-1][j], dp[i][j-1]})`."
            ],
            INC + """int editDistance(const string& s1, const string& s2) {
    int n = s1.size(), m = s2.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
    for (int i = 0; i <= n; i++) dp[i][0] = i;
    for (int j = 0; j <= m; j++) dp[0][j] = j;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (s1[i - 1] == s2[j - 1]) dp[i][j] = dp[i - 1][j - 1];
            else dp[i][j] = 1 + min({dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]});
        }
    }
    return dp[n][m];
}

int main() {
    cout << editDistance("horse", "ros") << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d2",
                "1-Shifted Edit Table ('horse' x 'ros')",
                ["i \\ j", "0", "1(r)", "2(o)", "3(s)"],
                [["0", "0", "1", "2", "3"], ["1(h)", "1", "1", "2", "3"], ["2(o)", "2", "2", "1", "2"], ["5(e)", "5", "4", "3", "3"]],
            ),
            "O(N * M)",
            "O(N * M)",
            "Two nested loops over `(n + 1) * (m + 1)` table.",
            "Allocates full 2D grid.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(M) Space Optimization",
            "optimal",
            True,
            "Roll `prev` and `cur` 1D vectors of length `m + 1`, resetting `cur[0] = i` on each row.",
            "Cuts auxiliary memory to `O(M)`.",
            [
                "Initialize `prev[j] = j`.",
                "For each row `i = 1..n`: set `cur[0] = i`, compute `cur[j]` from `prev[j-1]`, `prev[j]`, `cur[j-1]`, then `prev = cur`."
            ],
            INC + """int editDistance(const string& s1, const string& s2) {
    int n = s1.size(), m = s2.size();
    vector<int> prev(m + 1, 0), cur(m + 1, 0);
    for (int j = 0; j <= m; j++) prev[j] = j;
    for (int i = 1; i <= n; i++) {
        cur[0] = i;
        for (int j = 1; j <= m; j++) {
            if (s1[i - 1] == s2[j - 1]) cur[j] = prev[j - 1];
            else cur[j] = 1 + min({prev[j - 1], prev[j], cur[j - 1]});
        }
        prev = cur;
    }
    return prev[m];
}

int main() {
    cout << editDistance("horse", "ros") << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d3",
                "Rolling Edit Cost Rows",
                ["Row i", "cur[0..3]"],
                [["0 (init)", "[0, 1, 2, 3]"], ["2 (o)", "[2, 2, 1, 2]"], ["5 (e)", "[5, 4, 3, 3]"]],
            ),
            "O(N * M)",
            "O(M)",
            "Same transitions using only two `m+1`-length vectors.",
            "Don't forget `cur[0] = i;` on every row (cost of deleting `i` prefix chars from `S1` into empty `S2`)!",
            vis="dp",
        ),
    ],
    key="Base rows `dp[i][0] = i` and `dp[0][j] = j`; mismatch takes `1 + min(replace, delete, insert)`.",
    clues=["Insert, Delete, Replace to transform string", "Levenshtein distance"],
    mistakes=["Forgetting `cur[0] = i` at row start in space-optimized version", "Returning `0` when one string is empty"],
    edges=["One empty string -> length of the other string", "Equal strings -> `0`"],
    tip="Think intuitively: Delete consumes `S1[i]` (`i-1, j`), Insert matches `S2[j]` without advancing `i` (`i, j-1`), Replace consumes both (`i-1, j-1`).",
    one="Minimize replace/delete/insert over 1-shifted prefixes using `prev` and `cur` 1D vectors (`cur[0] = i`).",
)

# #404 Wildcard Matching (DP - 34)
problems[404] = std_problem(
    404,
    subtopic="Pattern Globbing DP (? and *)",
    patterns=["Wildcard DP", "All-Stars Base Case", "Space Optimization"],
    stmt=(
        "Given a pattern `S1` containing lowercase letters, `'?'` (matches any single char), and `'*'` (matches any sequence of `0` or more chars), and a text string `S2`, return `1` (`true`) if `S1` matches `S2` completely."
    ),
    inp="Pattern string `S1` and text string `S2`.",
    out="`1` if full match succeeds, `0` otherwise.",
    constraints="`0 <= S1.length, S2.length <= 2000`.",
    example="**Input**: `S1 = \"ab*cd\", S2 = \"abdefcd\"`\n**Output**: `1` (`*` matches `\"def\"`).",
    intuition=(
        "Matching `S1[i]` against `S2[j]`: if equal or `S1[i] == '?'`, consume both (`i - 1, j - 1`). "
        "If `S1[i] == '*'`, either match `0` chars (`i - 1, j`) OR consume `1` text char keeping `*` alive (`i, j - 1`). "
        "When text runs out (`j == 0`), matching succeeds iff **every remaining prefix char in `S1` is `'*'`**!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse backward on `(i, j)` checking exact/`?` matches and splitting `*` into empty vs eat-one-char.",
            "Computes each `(patternIdx, textIdx)` state once.",
            [
                "Base cases: both `< 0 -> true`; `i < 0 -> false`; `j < 0 -> allStars(S1, 0..i)`.",
                "If match or `'?'`: return `solve(i - 1, j - 1)`.",
                "If `'*'`: return `solve(i - 1, j) || solve(i, j - 1)`."
            ],
            INC + """class Solution {
    bool isAllStars(const string& s, int i) {
        for (int k = 0; k <= i; k++) if (s[k] != '*') return false;
        return true;
    }
    bool solve(int i, int j, const string& s1, const string& s2, vector<vector<int>>& dp) {
        if (i < 0 && j < 0) return true;
        if (i < 0 && j >= 0) return false;
        if (j < 0 && i >= 0) return isAllStars(s1, i);
        if (dp[i][j] != -1) return dp[i][j];
        if (s1[i] == s2[j] || s1[i] == '?') {
            dp[i][j] = solve(i - 1, j - 1, s1, s2, dp) ? 1 : 0;
            return dp[i][j] != 0;
        }
        if (s1[i] == '*') {
            dp[i][j] = (solve(i - 1, j, s1, s2, dp) || solve(i, j - 1, s1, s2, dp)) ? 1 : 0;
            return dp[i][j] != 0;
        }
        dp[i][j] = 0;
        return false;
    }
public:
    bool wildcardMatching(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<vector<int>> dp(n, vector<int>(m, -1));
        return solve(n - 1, m - 1, s1, s2, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.wildcardMatching("ab*cd", "abdefcd") << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d1",
                "Matching 'ab*cd' vs 'abdefcd'",
                ["(i, j)", "S1[i] vs S2[j]", "Transition", "Match?"],
                [["(1,1)", "b == b", "diag", "true"], ["(2,4)", "* vs def", "stay * eating f,e,d", "true"], ["(4,6)", "d == d", "diag", "true"]],
            ),
            "O(N * M)",
            "O(N * M) + O(N + M) stack",
            "Notice `isAllStars` runs in `O(N)` only along base row `j < 0`.",
            "Recursion stack can reach `O(N + M)`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "1-Shifted Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[n+1][m+1]` initializing `dp[0][0] = true` and `dp[i][0] = dp[i-1][0] && (s1[i-1] == '*')`.",
            "Eliminates recursion and computes `dp[i][0]` in `O(1)` per row instead of re-scanning `isAllStars`.",
            [
                "Set `dp[0][0] = true`.",
                "For `i = 1..n`: `dp[i][0] = dp[i - 1][0] && (s1[i - 1] == '*')`.",
                "Fill `dp[i][j]` for matches/`?` and `*`."
            ],
            INC + """class Solution {
public:
    bool wildcardMatching(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<vector<bool>> dp(n + 1, vector<bool>(m + 1, false));
        dp[0][0] = true;
        for (int i = 1; i <= n; i++) dp[i][0] = dp[i - 1][0] && (s1[i - 1] == '*');
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1] || s1[i - 1] == '?') dp[i][j] = dp[i - 1][j - 1];
                else if (s1[i - 1] == '*') dp[i][j] = dp[i - 1][j] || dp[i][j - 1];
                else dp[i][j] = false;
            }
        }
        return dp[n][m];
    }
};

int main() {
    Solution sol;
    cout << sol.wildcardMatching("ab*cd", "abdefcd") << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d2",
                "Tabulation dp[i][0] Prefix Stars",
                ["Pattern prefix", "dp[i][0]"],
                [["\"\"", "T"], ["\"*\"", "T"], ["\"*a\"", "F"]],
            ),
            "O(N * M)",
            "O(N * M)",
            "Nested quadratic fill without repeated `isAllStars` loop.",
            "Full 2D grid allocation.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(M) Space Optimization",
            "optimal",
            True,
            "Roll `prev` and `cur` 1D boolean vectors across pattern characters, maintaining `cur[0] = prev[0] && (s1[i-1] == '*')`.",
            "Shrinks memory to `O(M)` while avoiding quadratic base checks.",
            [
                "Initialize `prev[0] = true`.",
                "For `i = 1..n`: set `cur[0] = prev[0] && (s1[i-1] == '*')`, compute `cur[1..m]`, then `prev = cur`."
            ],
            INC + """class Solution {
public:
    bool wildcardMatching(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<bool> prev(m + 1, false), cur(m + 1, false);
        prev[0] = true;
        for (int i = 1; i <= n; i++) {
            cur[0] = prev[0] && (s1[i - 1] == '*');
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1] || s1[i - 1] == '?') cur[j] = prev[j - 1];
                else if (s1[i - 1] == '*') cur[j] = prev[j] || cur[j - 1];
                else cur[j] = false;
            }
            prev = cur;
        }
        return prev[m];
    }
};

int main() {
    Solution sol;
    cout << sol.wildcardMatching("*a*b", "aaab") << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d3",
                "Rolling Wildcard Match ('*a*b' vs 'aaab')",
                ["Pattern char", "cur[0..4]"],
                [["*", "[T, T, T, T, T]"], ["a", "[F, T, T, T, F]"], ["*", "[F, T, T, T, T]"], ["b", "[F, F, F, F, T] -> true"]],
            ),
            "O(N * M)",
            "O(M)",
            "Only two 1D boolean arrays retained.",
            "Note a greedy two-pointer backtrack also solves wildcards in `O(1)` space and `O(N * M)` worst-case time.",
            tricky="Pay close attention to which row `*` reads: match empty (`prev[j]`, skip pattern char) OR eat one char (`cur[j - 1]`, stay on `*` in current row!).",
            vis="dp",
        ),
    ],
    key="At `'*'`, transition is `prev[j]` (match 0 chars) `||` `cur[j-1]` (consume 1 text char); column `0` tracks all-stars prefix.",
    clues=["Pattern with '?' and '*'", "Match entire text string"],
    mistakes=["Setting `cur[0] = false` when leading `'*'` matches empty text", "Reading `prev[j-1]` instead of `cur[j-1]` for `*` extension"],
    edges=["Empty text with `\"***\"` -> `true`", "Empty pattern with non-empty text -> `false`"],
    tip="Using `prev[0] && (s1[i - 1] == '*')` avoids re-scanning `1..i` in `isAllStars` every row.",
    one="Roll 1D `prev/cur` checking exact/`?` diagonally and `*` via `prev[j] || cur[j-1]`.",
)

# #405 Stock Buy and Sell (DP-35)
problems[405] = std_problem(
    405,
    subtopic="Single-Transaction Stock Profit",
    patterns=["Running Minimum", "Greedy / 1-Pass DP"],
    stmt=(
        "Given stock prices `prices[]` for `n` days, maximize your profit from **at most one transaction** (one buy followed later by one sell). Return `0` if no profit is possible."
    ),
    inp="Integer vector `prices`.",
    out="Maximum profit from a single buy/sell.",
    constraints="`1 <= n <= 10^5`; `0 <= prices[i] <= 10^4`.",
    example="**Input**: `prices = [7, 1, 5, 3, 6, 4]`\n**Output**: `5` (buy at `1`, sell at `6`).",
    intuition=(
        "If you sell on day `i`, the best possible buy day is simply the **minimum price seen before day `i`**. "
        "Remembering `minPrice` on the fly is essentially 0-state space-optimized DP (`DP on Stocks` foundation)!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Quadratic Pairwise Brute Force",
            "brute",
            True,
            "Test every `(buy=i, sell=j)` pair with `j > i` and track maximum `prices[j] - prices[i]`.",
            "Baseline exhaustive check.",
            [
                "Initialize `maxProfit = 0`.",
                "Loop `i = 0..n-1, j = i+1..n-1` updating `maxProfit = max(maxProfit, prices[j] - prices[i])`."
            ],
            INC + """class Solution {
public:
    int maxProfit(const vector<int>& prices) {
        int maxProfit = 0, n = prices.size();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                maxProfit = max(maxProfit, prices[j] - prices[i]);
            }
        }
        return maxProfit;
    }
};

int main() {
    Solution obj;
    cout << obj.maxProfit({7, 1, 5, 3, 6, 4}) << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d1",
                "Pairwise Profit Scan",
                ["Buy Day i", "Best Sell j", "Profit", "Best So Far"],
                [["0 (7)", "none", "0", "0"], ["1 (1)", "4 (6)", "5", "5"]],
            ),
            "O(n^2)",
            "O(1)",
            "Nested loops inspect every `(i, j)` pair.",
            "TLE for `n = 10^5`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Single-Pass Running Minimum",
            "optimal",
            True,
            "Maintain `minPrice = min(minPrice, prices[i])` and update `maxProfit = max(maxProfit, prices[i] - minPrice)` left-to-right.",
            "Reduces time from quadratic to single linear pass `O(n)` with `O(1)` memory.",
            [
                "Initialize `minPrice = INT_MAX, maxProfit = 0`.",
                "For each price `p`: update `minPrice = min(minPrice, p)` then `maxProfit = max(maxProfit, p - minPrice)`.",
                "Return `maxProfit`."
            ],
            INC + """class Solution {
public:
    int maxProfit(const vector<int>& prices) {
        int minPrice = INT_MAX, maxProfit = 0;
        for (int p : prices) {
            minPrice = min(minPrice, p);
            maxProfit = max(maxProfit, p - minPrice);
        }
        return maxProfit;
    }
};

int main() {
    Solution obj;
    cout << obj.maxProfit({7, 1, 5, 3, 6, 4}) << "\\n";
    return 0;
}
""",
            "5",
            make_trace(
                "d2",
                "Running Min Trace on [7,1,5,3,6,4]",
                ["Day", "Price", "minPrice", "Today Profit", "maxProfit"],
                [["0", "7", "7", "0", "0"], ["1", "1", "1", "0", "0"], ["2", "5", "1", "4", "4"], ["4", "6", "1", "5", "5"]],
            ),
            "O(n)",
            "O(1)",
            "Each day checked once in constant work.",
            "Assumes at most 1 transaction; strictly decreasing array returns `0`.",
            vis="dp",
        ),
    ],
    key="Track running minimum prefix cost (`minPrice`) and compare `price[i] - minPrice` at each day.",
    clues=["Buy once and sell once later", "Best Time to Buy and Sell Stock I"],
    mistakes=["Selling before buying (picking global max minus global min out of order)"],
    edges=["Strictly decreasing `[7, 6, 4, 3, 1]` -> `0`", "Single price -> `0`"],
    tip="Updating `minPrice` before checking `price - minPrice` yields `0` safely if today IS the new minimum.",
    one="Track running minimum price and update `max(maxProfit, price - minPrice)` in one `O(n)` pass.",
)

# #406 Buy and Sell Stock - III (DP-37)
problems[406] = std_problem(
    406,
    subtopic="At Most 2 Stock Transactions (3D State DP)",
    patterns=["Buy/Sell State Machine", "Transaction Cap DP", "Space Optimization"],
    stmt=(
        "Given stock prices `Arr[]` for `n` days, find the maximum profit with **at most `2` complete transactions** (one transaction = buy + sell, holding at most 1 stock at a time)."
    ),
    inp="Vector `prices` of size `n`.",
    out="Maximum profit with `cap <= 2`.",
    constraints="`1 <= n <= 10^5`; `0 <= prices[i] <= 10^5`.",
    example="**Input**: `prices = [3, 3, 5, 0, 0, 3, 1, 4]`\n**Output**: `6` (`0 -> 3` + `1 -> 4`).",
    intuition=(
        "At day `ind`, decisions depend on whether you **hold a stock or are free to buy** (`buy in {0, 1}`) and **how many transactions remain** (`cap in {0, 1, 2}`). "
        "Decrement `cap` upon completing a **sell** (`Arr[ind] + f(ind + 1, 0, cap - 1)`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "3D Memoization (ind, buy, cap)",
            "brute",
            True,
            "Recurse forward from `(0, 0, 2)` branching buy/skip when `buy == 0` and sell(`cap-1`)/skip when `buy == 1`.",
            "Computes all `N * 2 * 3` state tuples once.",
            [
                "Base case: `if (ind == n || cap == 0) return 0;`.",
                "If `buy == 0`: `max(skip(0, cap), -Arr[ind] + buy(1, cap))`.",
                "If `buy == 1`: `max(hold(1, cap), Arr[ind] + sell(0, cap - 1))`."
            ],
            INC + """class StockProfit {
    int getAns(const vector<int>& Arr, int n, int ind, int buy, int cap, vector<vector<vector<int>>>& dp) {
        if (ind == n || cap == 0) return 0;
        if (dp[ind][buy][cap] != -1) return dp[ind][buy][cap];
        int profit;
        if (buy == 0) {
            profit = max(getAns(Arr, n, ind + 1, 0, cap, dp),
                         -Arr[ind] + getAns(Arr, n, ind + 1, 1, cap, dp));
        } else {
            profit = max(getAns(Arr, n, ind + 1, 1, cap, dp),
                         Arr[ind] + getAns(Arr, n, ind + 1, 0, cap - 1, dp));
        }
        return dp[ind][buy][cap] = profit;
    }
public:
    int maxProfit(const vector<int>& prices, int n) {
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(2, vector<int>(3, -1)));
        return getAns(prices, n, 0, 0, 2, dp);
    }
};

int main() {
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    StockProfit obj;
    cout << obj.maxProfit(prices, prices.size()) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d1",
                "Stock-III Optimal Decisions",
                ["Day", "Price", "Action", "buy -> newBuy", "cap"],
                [["3", "0", "Buy", "0 -> 1", "2"], ["5", "3", "Sell", "1 -> 0", "1"], ["6", "1", "Buy", "0 -> 1", "1"], ["7", "4", "Sell", "1 -> 0", "0 (+6)"]],
            ),
            "O(N * 2 * 3) = O(N)",
            "O(N * 6) + O(N) stack",
            "Constant `6` states per day.",
            "Deep recursion up to `n` frames.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up 3D Tabulation",
            "better",
            True,
            "Populate `dp[n + 1][2][3]` from day `n - 1` down to `0` (`cap` from `1` to `2`).",
            "Eliminates recursion overhead.",
            [
                "Zero-initialize `dp[n+1][2][3]` (covers `ind == n` and `cap == 0` base cases).",
                "Sweep `ind = n - 1..0`, `buy in {0, 1}`, `cap in {1, 2}`.",
                "Return `dp[0][0][2]`."
            ],
            INC + """class StockProfit {
public:
    int maxProfit(const vector<int>& Arr, int n) {
        vector<vector<vector<int>>> dp(n + 1, vector<vector<int>>(2, vector<int>(3, 0)));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= 2; cap++) {
                    if (buy == 0) {
                        dp[ind][buy][cap] = max(dp[ind + 1][0][cap], -Arr[ind] + dp[ind + 1][1][cap]);
                    } else {
                        dp[ind][buy][cap] = max(dp[ind + 1][1][cap], Arr[ind] + dp[ind + 1][0][cap - 1]);
                    }
                }
            }
        }
        return dp[0][0][2];
    }
};

int main() {
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    StockProfit obj;
    cout << obj.maxProfit(prices, prices.size()) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d2",
                "Tabulation dp[ind][buy][cap]",
                ["ind", "dp[ind][0][2]"],
                [["7 (4)", "0"], ["5 (3)", "3"], ["3 (0)", "6"], ["0 (3)", "6"]],
            ),
            "O(N)",
            "O(N)",
            "Constant work per day (`6 * N`).",
            "Stores `N` slices of `2 x 3`.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Keep only two `2 x 3` tables `ahead` and `cur` across days.",
            "Optimal `O(N)` time and `O(1)` extra space.",
            [
                "Allocate `ahead(2, vector<int>(3, 0)), cur(2, vector<int>(3, 0))`.",
                "Sweep `ind = n - 1..0` computing `cur` from `ahead`, then set `ahead = cur`."
            ],
            INC + """class StockProfit {
public:
    int maxProfit(const vector<int>& Arr, int n) {
        vector<vector<int>> ahead(2, vector<int>(3, 0)), cur(2, vector<int>(3, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= 2; cap++) {
                    if (buy == 0) cur[buy][cap] = max(ahead[0][cap], -Arr[ind] + ahead[1][cap]);
                    else cur[buy][cap] = max(ahead[1][cap], Arr[ind] + ahead[0][cap - 1]);
                }
            }
            ahead = cur;
        }
        return ahead[0][2];
    }
};

int main() {
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    StockProfit obj;
    cout << obj.maxProfit(prices, prices.size()) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d3",
                "Rolling 2x3 Ahead State",
                ["Day ind", "ahead[0][1]", "ahead[0][2]"],
                [["6 (1)", "3", "3"], ["3 (0)", "3", "6"], ["0 (3)", "5", "6"]],
            ),
            "O(N)",
            "O(1)",
            "Only `2 * 3 = 6` integers kept at any moment.",
            "Can also track 4 scalar states `buy1, sell1, buy2, sell2` directly!",
            tricky="Only decrement `cap` on **sell** (or only on buy—never both!).",
            vis="dp",
        ),
    ],
    key="`dp[ind][buy][cap]` transitions between buy (`-price`) and sell (`+price, cap - 1`), rolling `2 x 3` for `O(1)` space.",
    clues=["At most 2 transactions", "Buy/sell alternating with cap=2"],
    mistakes=["Decrementing `cap` on both buy and sell", "Running greedy 2 largest peaks (merges/splits wrong like `[1,2,4,2,5,7,2,4,9,0]`)"],
    edges=["Fewer than 2 profitable dips -> uses 0 or 1 transaction cleanly (`cap = 2` is *at most*)"],
    tip="Notice `cap` loop starts at `1`, because `cap == 0` stays `0` throughout!",
    one="Maintain `2 x 3` state `[buy][cap]` backward across days in `O(N)` time, `O(1)` space.",
)

# #407 Buy and Sell Stock - IV (DP-38)
problems[407] = std_problem(
    407,
    subtopic="At Most K Stock Transactions",
    patterns=["3D DP Generalization", "Buy/Sell State Machine", "O(K) Space"],
    stmt=(
        "Given stock prices `arr[]` for `n` days and integer `K`, find the maximum profit using **at most `K` transactions**."
    ),
    inp="Price vector `arr` and max transactions `k`.",
    out="Maximum profit with at most `k` buy+sell pairs.",
    constraints="`1 <= n <= 10^3`; `0 <= k <= 100`.",
    example="**Input**: `prices = [3, 3, 5, 0, 0, 3, 1, 4], k = 2`\n**Output**: `6`",
    intuition=(
        "Identical to Stock-III (`DP-37`) with transaction bound `2` generalized to `K`: state `(ind, buy, cap)` with `0 <= cap <= K`. "
        "(Note: if `K >= n / 2`, unlimited transactions greedy gives the exact optimum in `O(n)` time and `O(1)` space!)"
    ),
    approaches=[
        ap_obj(
            "a1",
            "3D Memoization (ind, buy, cap)",
            "brute",
            True,
            "Recurse forward from `(0, 0, k)` caching `dp[n][2][k + 1]`.",
            "Direct generalization of Stock-III.",
            [
                "Base case: `ind == n || cap == 0 -> 0`.",
                "Buy (`0 -> 1` costing `-arr[ind]`) vs Sell (`1 -> 0` earning `+arr[ind]`, `cap - 1`)."
            ],
            INC + """class StockBuySell {
    int solve(int ind, int buy, int cap, const vector<int>& arr, vector<vector<vector<int>>>& dp) {
        if (ind == (int)arr.size() || cap == 0) return 0;
        if (dp[ind][buy][cap] != -1) return dp[ind][buy][cap];
        if (buy == 0) {
            return dp[ind][buy][cap] = max(solve(ind + 1, 0, cap, arr, dp),
                                           -arr[ind] + solve(ind + 1, 1, cap, arr, dp));
        }
        return dp[ind][buy][cap] = max(solve(ind + 1, 1, cap, arr, dp),
                                       arr[ind] + solve(ind + 1, 0, cap - 1, arr, dp));
    }
public:
    int maximumProfit(const vector<int>& prices, int k) {
        int n = prices.size();
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(2, vector<int>(k + 1, -1)));
        return solve(0, 0, k, prices, dp);
    }
};

int main() {
    StockBuySell obj;
    cout << obj.maximumProfit({3, 3, 5, 0, 0, 3, 1, 4}, 2) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d1",
                "K=2 Memo States",
                ["(ind, buy, cap)", "Best Choice", "Profit"],
                [["(3, 0, 2)", "Buy at 0", "6"], ["(0, 0, 2)", "Skip until day 3", "6"]],
            ),
            "O(N * 2 * K)",
            "O(N * 2 * K) + O(N) stack",
            "`2 * K` states per day.",
            "Allocates `O(N * K)` cube.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up 3D Tabulation",
            "better",
            True,
            "Tabulate backward from `ind = n - 1` down to `0` across `cap = 1..k`.",
            "Removes recursion stack.",
            [
                "Zero-initialize `dp[n + 1][2][k + 1]`.",
                "Sweep `ind = n - 1..0, buy in {0,1}, cap = 1..k`."
            ],
            INC + """class StockBuySell {
public:
    int maximumProfit(const vector<int>& arr, int k) {
        int n = arr.size();
        vector<vector<vector<int>>> dp(n + 1, vector<vector<int>>(2, vector<int>(k + 1, 0)));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= k; cap++) {
                    if (buy == 0) dp[ind][buy][cap] = max(dp[ind + 1][0][cap], -arr[ind] + dp[ind + 1][1][cap]);
                    else dp[ind][buy][cap] = max(dp[ind + 1][1][cap], arr[ind] + dp[ind + 1][0][cap - 1]);
                }
            }
        }
        return dp[0][0][k];
    }
};

int main() {
    StockBuySell obj;
    cout << obj.maximumProfit({3, 3, 5, 0, 0, 3, 1, 4}, 2) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d2",
                "Tabulation Slice K=2",
                ["Day ind", "dp[ind][0][2]"],
                [["5", "3"], ["3", "6"], ["0", "6"]],
            ),
            "O(N * K)",
            "O(N * K)",
            "Nested loops evaluate `2 * N * K` states.",
            "Stores `N` day slices.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(K) Space Optimization",
            "optimal",
            True,
            "Maintain two `2 x (K + 1)` tables `ahead` and `cur` across days.",
            "Compresses auxiliary memory from `O(N * K)` down to `O(K)`.",
            [
                "Initialize `ahead(2, vector<int>(k + 1, 0))` and `cur`.",
                "Compute `cur` from `ahead` and copy `ahead = cur` per day."
            ],
            INC + """class StockBuySell {
public:
    int maximumProfit(const vector<int>& arr, int k) {
        int n = arr.size();
        vector<vector<int>> ahead(2, vector<int>(k + 1, 0)), cur(2, vector<int>(k + 1, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= k; cap++) {
                    if (buy == 0) cur[buy][cap] = max(ahead[0][cap], -arr[ind] + ahead[1][cap]);
                    else cur[buy][cap] = max(ahead[1][cap], arr[ind] + ahead[0][cap - 1]);
                }
            }
            ahead = cur;
        }
        return ahead[0][k];
    }
};

int main() {
    StockBuySell obj;
    cout << obj.maximumProfit({3, 3, 5, 0, 0, 3, 1, 4}, 2) << "\\n";
    return 0;
}
""",
            "6",
            make_trace(
                "d3",
                "Rolling 2 x (K+1) Arrays",
                ["Day ind", "ahead[0][1..2]"],
                [["7 (4)", "[0, 0]"], ["5 (3)", "[3, 3]"], ["0 (3)", "[4, 6]"]],
            ),
            "O(N * K)",
            "O(K)",
            "Space independent of `N`.",
            "When `k >= n / 2`, summing every positive `arr[i] - arr[i-1]` saves the `K` loop completely in `O(N)` time!",
            vis="dp",
        ),
    ],
    key="Identical to Stock-III except `2` becomes `K`; roll `2 x (K + 1)` arrays for `O(K)` space.",
    clues=["At most K buy/sell transactions"],
    mistakes=["Allocating `dp` with `k` instead of `k + 1` columns"],
    edges=["`k == 0 -> 0`", "`n <= 1 -> 0`"],
    tip="Notice `transactionIndex` (`0..2K-1`) also solves this with a 2D `N x 2K` DP (`even=buy, odd=sell`).",
    one="Roll `ahead/cur[2][k+1]` backward across days in `O(N * K)` time, `O(K)` space.",
)

# #408 Buy and Sell Stocks With Cooldown (DP - 39)
problems[408] = std_problem(
    408,
    subtopic="2-Day Skip Cooldown Constraint",
    patterns=["Buy/Sell State Machine", "2-Step Lookahead", "O(1) Space"],
    stmt=(
        "Given stock prices `Arr[]`, perform unlimited transactions except **after selling on day `ind`, you cannot buy on day `ind + 1`** (1-day cooldown). Return maximum profit."
    ),
    inp="Price vector `Arr`.",
    out="Maximum profit respecting cooldown.",
    constraints="`1 <= n <= 5000`; `0 <= Arr[i] <= 1000`.",
    example="**Input**: `prices = [4, 9, 0, 4, 10]`\n**Output**: `11` (`(9 - 4) + (10 - 4) = 5 + 6 = 11`, skipping day 2 buy).",
    intuition=(
        "Selling on day `ind` skips day `ind + 1` and lands directly on day **`ind + 2`** (`Arr[ind] + f(ind + 2, 0)`). "
        "Because transitions only read `ind + 1` and `ind + 2`, keeping **three 2-element arrays** (`cur`, `front1`, `front2`) reduces space to `O(1)`!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Memoization with ind + 2 Sell Jump",
            "brute",
            True,
            "Recurse forward from `(0, 0)`, advancing `ind + 2` after selling and checking `ind >= n` as base case.",
            "Captures cooldown constraint cleanly with no extra boolean flag needed.",
            [
                "Base case: `if (ind >= n) return 0;` (crucial because `ind + 2` can reach `n + 1`!).",
                "Buy (`0`): `max(f(ind+1, 0), -Arr[ind] + f(ind+1, 1))`.",
                "Sell (`1`): `max(f(ind+1, 1), Arr[ind] + f(ind+2, 0))`."
            ],
            INC + """class Solution {
    int getAns(const vector<int>& Arr, int ind, int buy, int n, vector<vector<int>>& dp) {
        if (ind >= n) return 0;
        if (dp[ind][buy] != -1) return dp[ind][buy];
        if (buy == 0) return dp[ind][buy] = max(getAns(Arr, ind + 1, 0, n, dp), -Arr[ind] + getAns(Arr, ind + 1, 1, n, dp));
        return dp[ind][buy] = max(getAns(Arr, ind + 1, 1, n, dp), Arr[ind] + getAns(Arr, ind + 2, 0, n, dp));
    }
public:
    int stockProfit(const vector<int>& Arr) {
        int n = Arr.size();
        vector<vector<int>> dp(n, vector<int>(2, -1));
        return getAns(Arr, 0, 0, n, dp);
    }
};

int main() {
    Solution obj;
    cout << obj.stockProfit({4, 9, 0, 4, 10}) << "\\n";
    return 0;
}
""",
            "11",
            make_trace(
                "d1",
                "Cooldown Decisions on [4, 9, 0, 4, 10]",
                ["Day", "Price", "Choice", "Next Index"],
                [["0", "4", "Buy", "1"], ["1", "9", "Sell (+5)", "3 (cooldown skips day 2!)"], ["3", "4", "Buy", "4"], ["4", "10", "Sell (+6)", "6 -> 0"]],
            ),
            "O(N)",
            "O(N * 2) + O(N) stack",
            "Two states evaluated once per day.",
            "Must test `ind >= n` (not `ind == n`) because `ind + 2` jumps over `n` on the last day!",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation (Size n + 2)",
            "better",
            True,
            "Allocate `dp[n + 2][2]` initialized to `0` so `dp[ind + 2][0]` stays safely in bounds even on `ind == n - 1`.",
            "Eliminates recursion overhead cleanly.",
            [
                "Allocate `vector<vector<int>> dp(n + 2, vector<int>(2, 0))`.",
                "Sweep `ind = n - 1..0` reading `dp[ind + 1]` and `dp[ind + 2][0]`."
            ],
            INC + """class Solution {
public:
    int stockProfit(const vector<int>& Arr) {
        int n = Arr.size();
        vector<vector<int>> dp(n + 2, vector<int>(2, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            dp[ind][0] = max(dp[ind + 1][0], -Arr[ind] + dp[ind + 1][1]);
            dp[ind][1] = max(dp[ind + 1][1], Arr[ind] + dp[ind + 2][0]);
        }
        return dp[0][0];
    }
};

int main() {
    Solution obj;
    cout << obj.stockProfit({4, 9, 0, 4, 10}) << "\\n";
    return 0;
}
""",
            "11",
            make_trace(
                "d2",
                "Tabulation dp[ind][0..1]",
                ["Day ind", "dp[ind][0]", "dp[ind][1]"],
                [["4 (10)", "0", "10"], ["3 (4)", "6", "10"], ["1 (9)", "6", "15"], ["0 (4)", "11", "15"]],
            ),
            "O(N)",
            "O(N)",
            "Linear pass from `n - 1` down to `0`.",
            "Stores `n + 2` pairs.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Three-Array Space Optimization",
            "optimal",
            True,
            "Roll three 2-element vectors `cur`, `front1` (`dp[ind + 1]`), and `front2` (`dp[ind + 2]`).",
            "Optimal `O(N)` time and `O(1)` memory.",
            [
                "Initialize `cur(2, 0), front1(2, 0), front2(2, 0)`.",
                "On each day: `cur[0] = max(front1[0], -Arr[ind] + front1[1])`, `cur[1] = max(front1[1], Arr[ind] + front2[0])`.",
                "Shift `front2 = front1; front1 = cur;`."
            ],
            INC + """class Solution {
public:
    int stockProfit(const vector<int>& Arr) {
        int n = Arr.size();
        vector<int> cur(2, 0), front1(2, 0), front2(2, 0);
        for (int ind = n - 1; ind >= 0; ind--) {
            cur[0] = max(front1[0], -Arr[ind] + front1[1]);
            cur[1] = max(front1[1], Arr[ind] + front2[0]);
            front2 = front1;
            front1 = cur;
        }
        return front1[0];
    }
};

int main() {
    Solution obj;
    cout << obj.stockProfit({4, 9, 0, 4, 10}) << "\\n";
    return 0;
}
""",
            "11",
            make_trace(
                "d3",
                "Rolling 3-Tuple States",
                ["Day", "front2[0]", "front1", "cur"],
                [["4 (10)", "0", "[0,0]", "[0, 10]"], ["3 (4)", "0", "[0,10]", "[6, 10]"], ["0 (4)", "6", "[6,15]", "[11, 15]"]],
            ),
            "O(N)",
            "O(1)",
            "Uses only 6 scalars.",
            "Remember `front1[0]` / `cur[0]` are equal after final iteration (unless `n == 0` where initialized `0` covers it!).",
            tricky="Returning `front1[0]` safely handles empty array `n == 0` too.",
            vis="dp",
        ),
    ],
    key="Sell jumps to `ind + 2` (`front2[0]`): allocate `n + 2` in tabulation or roll `(cur, front1, front2)` for `O(1)` space.",
    clues=["1-day cooldown after selling", "Unlimited transactions with skip day"],
    mistakes=["Writing `if (ind == n)` instead of `if (ind >= n)` (crashes at `n + 1`!)", "Allocating `n + 1` instead of `n + 2` in tabulation"],
    edges=["Empty array `n == 0` -> `0`", "Cooldown misses a big immediate dip cleanly when skipped"],
    tip="Note PDF wrote `Space: O(N2)` typo in Memoization text for `O(N * 2) + O(N)`—exact size is `2 * N`.",
    one="Transition sell to `ind + 2` (`front2[0]`) using 3 rolling size-2 states in `O(1)` space.",
)
