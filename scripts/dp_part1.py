import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem

problems = {}

# #371 Dynamic Programming Introduction
problems[371] = std_problem(
    371,
    kind="theory",
    subtopic="Memoization, Tabulation & Space Optimization",
    patterns=["Overlapping Subproblems", "Memoization", "Tabulation", "Space Optimization"],
    stmt=(
        "Introduction to **Dynamic Programming (DP)** using the `n`-th Fibonacci number (`0, 1, 1, 2, 3, 5, ...`, 0-indexed). "
        "Contrast top-down **Memoization**, bottom-up **Tabulation**, and `O(1)` **Space Optimization** when eliminating exponential redundant recursion."
    ),
    inp="Integer `n >= 0` (example: `n = 10`).",
    out="The `n`-th Fibonacci number (`55` for `n = 10`).",
    constraints="`0 <= n <= 45` (within 32-bit signed integer).",
    example="**Input**: `n = 10`\n**Output**: `55`",
    intuition=(
        "Naive recursion solves identical subproblems (`F(3)`, `F(2)`, ...) exponentially many times. "
        "Caching each subproblem answer the first time (`dp[n]`) drops time to linear `O(n)`, and observing that `dp[i]` depends only on `dp[i-1]` and `dp[i-2]` eliminates the DP array."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "better",
            True,
            "Recurse from `n` to base cases `0` and `1` while caching each state in `dp[n]`.",
            "Avoids recomputing overlapping subproblems while keeping natural recursive flow.",
            [
                "Base case: `if (n <= 1) return n;`.",
                "Lookup: `if (dp[n] != -1) return dp[n];`.",
                "Compute and memoize: `return dp[n] = fib(n - 1, dp) + fib(n - 2, dp);`."
            ],
            INC + """class Solution {
public:
    int fib(int n, vector<int>& dp) {
        if (n <= 1) return n;
        if (dp[n] != -1) return dp[n];
        return dp[n] = fib(n - 1, dp) + fib(n - 2, dp);
    }
};

int main() {
    int n = 10;
    vector<int> dp(n + 1, -1);
    Solution sol;
    cout << sol.fib(n, dp) << "\\n";
    return 0;
}
""",
            "55",
            make_trace(
                "d1",
                "Memoized Calls for n = 5",
                ["State n", "Subcalls / Cached Lookup", "Stored dp[n]"],
                [
                    ["0, 1", "base cases", "0, 1"],
                    ["2", "fib(1) + fib(0)", "1"],
                    ["3", "fib(2) + fib(1) [cached]", "2"],
                    ["4", "fib(3) + fib(2) [cached]", "3"],
                    ["5", "fib(4) + fib(3) [cached]", "5"],
                ],
            ),
            "O(n)",
            "O(n) + O(n) stack",
            "Each integer `0..n` is solved once and saved in `dp`.",
            "Deep recursion (`n > 10^5`) can overflow the call stack.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[0..n]` iteratively from `0` and `1` up to `n`.",
            "Removes recursion stack overhead entirely.",
            [
                "Guard `if (n <= 1) return n;`.",
                "Set `dp[0] = 0`, `dp[1] = 1`.",
                "Loop `i = 2..n`: `dp[i] = dp[i - 1] + dp[i - 2]`."
            ],
            INC + """class Solution {
public:
    int fib(int n) {
        if (n <= 1) return n;
        vector<int> dp(n + 1, 0);
        dp[0] = 0;
        dp[1] = 1;
        for (int i = 2; i <= n; i++) dp[i] = dp[i - 1] + dp[i - 2];
        return dp[n];
    }
};

int main() {
    Solution sol;
    cout << sol.fib(10) << "\\n";
    return 0;
}
""",
            "55",
            make_trace(
                "d2",
                "Tabulation Table for n = 6",
                ["Index i", "0", "1", "2", "3", "4", "5", "6"],
                [["dp[i]", "0", "1", "1", "2", "3", "5", "8"]],
            ),
            "O(n)",
            "O(n)",
            "Single bottom-up pass.",
            "Allocates an `O(n)` vector even though only 2 previous values matter.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Track only `prev2` (`dp[i-2]`) and `prev` (`dp[i-1]`) as rolling scalar variables.",
            "Maintains `O(n)` time while shrinking auxiliary memory from `O(n)` to `O(1)`.",
            [
                "Return `n` for `n <= 1`.",
                "Set `prev2 = 0, prev = 1`.",
                "For `i = 2..n`: compute `curr = prev + prev2`, shift `prev2 = prev, prev = curr`."
            ],
            INC + """class Solution {
public:
    int fib(int n) {
        if (n <= 1) return n;
        int prev2 = 0, prev = 1;
        for (int i = 2; i <= n; i++) {
            int curr = prev + prev2;
            prev2 = prev;
            prev = curr;
        }
        return prev;
    }
};

int main() {
    Solution s;
    cout << s.fib(10) << "\\n";
    return 0;
}
""",
            "55",
            make_trace(
                "d3",
                "Rolling Variable Updates",
                ["i", "prev2", "prev", "curr"],
                [
                    ["init", "0", "1", "-"],
                    ["2", "1", "1", "1"],
                    ["3", "1", "2", "2"],
                    ["10", "34", "55", "55"],
                ],
            ),
            "O(n)",
            "O(1)",
            "Only constant scalar registers are maintained.",
            "Overflow occurs above `n = 46` for 32-bit `int` (use `long long` up to `n = 92`).",
            vis="dp",
        ),
    ],
    key="DP Progression: Express recurrence -> Memoize -> Tabulate -> Compress rolling state to minimum dimension.",
    clues=["Fibonacci recurrence", "Overlapping subproblems + Optimal substructure"],
    mistakes=["Accessing `dp[1]` when `n == 0`", "Keeping `O(n)` array when `dp[i]` only reads `dp[i-1..i-2]`"],
    edges=["`n = 0 -> 0`, `n = 1 -> 1`"],
    tip="Follow Striver's 3-step shortcut on 1D recurrences: index `i` -> write transitions -> `dp[i-1]/dp[i-2]` become `prev/prev2`.",
    one="Memoization caches recursion; Tabulation eliminates recursion; rolling variables eliminate redundant DP rows.",
)

# #372 Dynamic Programming: Climbing Stairs
problems[372] = std_problem(
    372,
    subtopic="1D Linear Recurrences",
    patterns=["Fibonacci Variant", "Tabulation", "Space Optimization"],
    stmt=(
        "You start at stair `0` and wish to climb to the top at stair `n`. Each move climbs either `1` step or `2` steps. "
        "Return the total number of **distinct ways** to reach stair `n`."
    ),
    inp="Integer `n >= 0` (example: `n = 3`, `n = 5`).",
    out="Total distinct ways.",
    constraints="`0 <= n <= 45`.",
    example="**Input**: `n = 3`\n**Output**: `3` (`1+1+1`, `1+2`, `2+1`).",
    intuition=(
        "To arrive at stair `i`, the final move must come either from `i - 1` (by taking 1 step) or `i - 2` (by taking 2 steps). "
        "Thus `ways(i) = ways(i - 1) + ways(i - 2)` with `ways(0) = 1`, `ways(1) = 1`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[0..n]` using `dp[i] = dp[i-1] + dp[i-2]` with early guard `if (n <= 1) return 1;`.",
            "Computes ways systematically without stack depth.",
            [
                "Handle `if (n <= 1) return 1;`.",
                "Set `dp[0] = 1, dp[1] = 1`.",
                "Iterate `i = 2..n` setting `dp[i] = dp[i - 1] + dp[i - 2]`."
            ],
            INC + """int climbStairs(int n) {
    if (n <= 1) return 1;
    vector<int> dp(n + 1, 0);
    dp[0] = 1;
    dp[1] = 1;
    for (int i = 2; i <= n; i++) dp[i] = dp[i - 1] + dp[i - 2];
    return dp[n];
}

int main() {
    cout << climbStairs(3) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "DP Ways Table (n = 4)",
                ["Stair i", "0", "1", "2", "3", "4"],
                [["dp[i]", "1", "1", "2", "3", "5"]],
            ),
            "O(n)",
            "O(n)",
            "Loops linearly once from `2` to `n`.",
            "Uses `O(n)` memory for array.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Replace `dp` array with rolling integers `prev2 = 1, prev1 = 1`.",
            "Matches optimal `O(n)` time with `O(1)` auxiliary space.",
            [
                "Return `1` if `n <= 1`.",
                "Initialize `prev2 = 1, prev1 = 1`.",
                "Update `curr = prev1 + prev2` across `i = 2..n`."
            ],
            INC + """int climbStairs(int n) {
    if (n <= 1) return 1;
    int prev2 = 1, prev1 = 1;
    for (int i = 2; i <= n; i++) {
        int curr = prev1 + prev2;
        prev2 = prev1;
        prev1 = curr;
    }
    return prev1;
}

int main() {
    cout << climbStairs(3) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d2",
                "Rolling Step Counts",
                ["i", "prev2", "prev1", "curr"],
                [["2", "1", "2", "2"], ["3", "2", "3", "3"]],
            ),
            "O(n)",
            "O(1)",
            "Single pass with two scalar variables.",
            "Large `n` (`> 45`) overflows 32-bit `int`.",
            tricky="Note `ways(0) = 1` (staying on step 0), whereas `fib(0) = 0`.",
            vis="dp",
        ),
    ],
    key="Climbing Stairs is shifted Fibonacci: `dp[0] = dp[1] = 1` and `dp[i] = dp[i-1] + dp[i-2]`.",
    clues=["1 or 2 steps at a time", "Count total distinct ways"],
    mistakes=["Writing `dp[1] = 1` without checking `n == 0`", "Confusing `ways(0) = 1` with `fib(0) = 0`"],
    edges=["`n = 0 -> 1`", "`n = 1 -> 1`"],
    tip="Always guard `n <= 1` before indexing `dp[1]`.",
    one="Use Fibonacci DP with base `ways(0) = ways(1) = 1` in `O(n)` time and `O(1)` space.",
    corrections=[
        "Source PDF Tabulation omitted `if (n <= 1) return 1;` before writing `dp[1] = 1` (would go out-of-bounds for `n = 0`); added the guard."
    ],
)

# #373 Frog Jump (DP-3)
problems[373] = std_problem(
    373,
    subtopic="1D Minimum Energy Path",
    patterns=["1D DP", "Memoization", "Space Optimization"],
    stmt=(
        "A frog starts at stair `0` and wants to reach stair `n - 1`. From stair `i`, it can jump to `i + 1` or `i + 2`. "
        "Jumping from stair `i` to stair `j` consumes `|height[i] - height[j]|` energy. Return the **minimum total energy** required."
    ),
    inp="Integer vector `height` of length `n`.",
    out="Minimum total energy to reach `n - 1`.",
    constraints="`1 <= n <= 10^5`; `0 <= height[i] <= 10^4`.",
    example="**Input**: `height = [30, 10, 60, 10, 60, 50]`\n**Output**: `40` (`0 -> 2 -> 4 -> 5`: `|30-60|? No: 0->1? |30-10|=20, |10-10|=0, |10-50|=40 -> total 60`; wait: `0 -> 2 (|30-60|=30)` vs `0->2->4(|60-60|=0)->5(|60-50|=10) = 40`!).",
    intuition=(
        "Greedy fails because a higher-energy jump now may land on a rock whose height matches later stairs cleanly. "
        "`dp[i]` is the minimum energy to reach index `i` from `0`, taking `min(dp[i-1] + |h[i]-h[i-1]|, dp[i-2] + |h[i]-h[i-2]|)`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse backward from `n - 1` computing 1-step and 2-step predecessor costs, caching in `dp[i]`.",
            "Captures optimal substructure directly.",
            [
                "Base case: `if (i == 0) return 0;`.",
                "Recurse for `jumpOne` (`i - 1`) and conditionally `jumpTwo` (`i - 2`, if `i > 1`).",
                "Memoize and return `dp[i] = min(jumpOne, jumpTwo)`."
            ],
            INC + """class Solution {
public:
    int solve(int i, const vector<int>& height, vector<int>& dp) {
        if (i == 0) return 0;
        if (dp[i] != -1) return dp[i];
        int jumpOne = solve(i - 1, height, dp) + abs(height[i] - height[i - 1]);
        int jumpTwo = INT_MAX;
        if (i > 1) jumpTwo = solve(i - 2, height, dp) + abs(height[i] - height[i - 2]);
        return dp[i] = min(jumpOne, jumpTwo);
    }

    int frogJump(vector<int>& height) {
        int n = height.size();
        if (n <= 1) return 0;
        vector<int> dp(n, -1);
        return solve(n - 1, height, dp);
    }
};

int main() {
    vector<int> h = {30, 10, 60, 10, 60, 50};
    Solution sol;
    cout << sol.frogJump(h) << "\\n";
    return 0;
}
""",
            "40",
            make_trace(
                "d1",
                "Memoized Energies for [30,10,60,10,60,50]",
                ["Index i", "height[i]", "jumpOne", "jumpTwo", "dp[i]"],
                [
                    ["0", "30", "-", "-", "0"],
                    ["1", "10", "20", "-", "20"],
                    ["2", "60", "70", "30", "30"],
                    ["3", "10", "80", "20", "20"],
                    ["4", "60", "70", "30", "30"],
                    ["5", "50", "40", "60", "40"],
                ],
            ),
            "O(n)",
            "O(n) + O(n) stack",
            "Every stair `0..n-1` is solved once.",
            "Uses `O(n)` recursion stack.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Populate `dp[0..n-1]` iteratively from left to right.",
            "Eliminates recursion overhead.",
            [
                "Handle `n <= 1 -> 0` and set `dp[0] = 0`.",
                "For `i = 1..n-1`, compute `jumpOne` and `jumpTwo` (`i > 1`) from `dp`.",
                "Return `dp[n - 1]`."
            ],
            INC + """class Solution {
public:
    int frogJump(const vector<int>& height) {
        int n = height.size();
        if (n <= 1) return 0;
        vector<int> dp(n, INT_MAX);
        dp[0] = 0;
        for (int i = 1; i < n; i++) {
            int jumpOne = dp[i - 1] + abs(height[i] - height[i - 1]);
            int jumpTwo = (i > 1) ? dp[i - 2] + abs(height[i] - height[i - 2]) : INT_MAX;
            dp[i] = min(jumpOne, jumpTwo);
        }
        return dp[n - 1];
    }
};

int main() {
    vector<int> h = {30, 10, 60, 10, 60, 50};
    Solution sol;
    cout << sol.frogJump(h) << "\\n";
    return 0;
}
""",
            "40",
            make_trace(
                "d2",
                "Tabulation dp[] Trace",
                ["i", "0", "1", "2", "3", "4", "5"],
                [["dp[i]", "0", "20", "30", "20", "30", "40"]],
            ),
            "O(n)",
            "O(n)",
            "Linear pass through `height`.",
            "Stores full `dp` table unnecessarily.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Keep only rolling variables `prev` (`dp[i-1]`) and `prev2` (`dp[i-2]`).",
            "Optimal `O(n)` time and `O(1)` extra space.",
            [
                "Guard `if (n <= 1) return 0;`.",
                "Start `prev = 0, prev2 = 0`.",
                "For `i = 1..n-1`, compute `cur = min(jumpOne, jumpTwo)`, shift `prev2 = prev, prev = cur`."
            ],
            INC + """class Solution {
public:
    int frogJump(const vector<int>& height) {
        int n = height.size();
        if (n <= 1) return 0;
        int prev = 0, prev2 = 0;
        for (int i = 1; i < n; i++) {
            int jumpOne = prev + abs(height[i] - height[i - 1]);
            int jumpTwo = (i > 1) ? prev2 + abs(height[i] - height[i - 2]) : INT_MAX;
            int cur = min(jumpOne, jumpTwo);
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
};

int main() {
    vector<int> h = {30, 10, 60, 10, 60, 50};
    Solution sol;
    cout << sol.frogJump(h) << "\\n";
    return 0;
}
""",
            "40",
            make_trace(
                "d3",
                "Rolling Energy Variables",
                ["i", "jumpOne", "jumpTwo", "prev2 -> prev"],
                [
                    ["1", "20", "INF", "0 -> 20"],
                    ["2", "70", "30", "20 -> 30"],
                    ["3", "80", "20", "30 -> 20"],
                    ["4", "70", "30", "20 -> 30"],
                    ["5", "40", "60", "30 -> 40"],
                ],
            ),
            "O(n)",
            "O(1)",
            "Constant space per step in one loop.",
            "Only computes total minimum energy (not path reconstruction).",
            vis="dp",
        ),
    ],
    key="Greedy fails on height jumps; `dp[i]` minimizes `dp[i-1] + |d1|` and `dp[i-2] + |d2|`.",
    clues=["Minimum energy over +1 / +2 jumps", "Cost `abs(h[i] - h[j])`"],
    mistakes=["Evaluating `i - 2` when `i == 1`", "Choosing greedily smaller adjacent jump"],
    edges=["`n == 1 -> 0`"],
    tip="Initialize `jumpTwo = INT_MAX` when `i <= 1` so 1-step jump wins cleanly.",
    one="Take `min(prev + |h[i]-h[i-1]|, prev2 + |h[i]-h[i-2]|)` across `i = 1..n-1` in `O(1)` space.",
)

# #374 Frog Jump with k Distances (DP-4)
problems[374] = std_problem(
    374,
    subtopic="1D DP with Bounded Jump Window",
    patterns=["1D DP", "Generalized Recurrence", "Memoization"],
    stmt=(
        "A frog starts at stair `0` and wants to reach stair `n - 1`. From stair `i`, it can jump to any stair `i + j` (`1 <= j <= k`) inside bounds, paying `|heights[i] - heights[i+j]|` energy. "
        "Return the **minimum total energy** required."
    ),
    inp="Height array `heights` of size `n` and integer `k`.",
    out="Minimum total energy to reach `n - 1`.",
    constraints="`1 <= n <= 10^5`; `1 <= k <= 100`.",
    example="**Input**: `heights = [30, 10, 60, 10, 60, 50], k = 2`\n**Output**: `40`",
    intuition=(
        "Generalize DP-3 (`k = 2`) by replacing the two transitions (`i-1, i-2`) with an inner loop checking all predecessors `i - j` for `1 <= j <= k` where `i - j >= 0`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (k-Loop)",
            "better",
            True,
            "Recurse on `solveUtil(ind)` minimizing across `j = 1..k` while `ind - j >= 0`.",
            "Eliminates exponential branching across `k`-way jump choices.",
            [
                "Base case: `if (ind == 0) return 0;`.",
                "Cache check: `if (dp[ind] != -1) return dp[ind];`.",
                "Try all `j = 1..k` with `ind - j >= 0` and save minimum cost."
            ],
            INC + """int solveUtil(int ind, const vector<int>& height, vector<int>& dp, int k) {
    if (ind == 0) return 0;
    if (dp[ind] != -1) return dp[ind];
    int mmSteps = INT_MAX;
    for (int j = 1; j <= k; j++) {
        if (ind - j >= 0) {
            int jump = solveUtil(ind - j, height, dp, k) + abs(height[ind] - height[ind - j]);
            mmSteps = min(mmSteps, jump);
        }
    }
    return dp[ind] = mmSteps;
}

int solve(int n, const vector<int>& height, int k) {
    if (n <= 1) return 0;
    vector<int> dp(n, -1);
    return solveUtil(n - 1, height, dp, k);
}

int main() {
    vector<int> height{30, 10, 60, 10, 60, 50};
    cout << solve(height.size(), height, 2) << "\\n";
    return 0;
}
""",
            "40",
            make_trace(
                "d1",
                "k = 2 Recursion States",
                ["ind", "Valid Predecessors", "dp[ind]"],
                [["0", "-", "0"], ["2", "0(30), 1(70)", "30"], ["5", "3(60), 4(40)", "40"]],
            ),
            "O(n * k)",
            "O(n) + recursion stack",
            "Up to `k` transitions for each of the `n` indices.",
            "Recursion stack depth can reach `n` for large `n`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "optimal",
            True,
            "Fill `dp[0..n-1]` iteratively trying up to `k` preceding indices per stair.",
            "Avoids recursion stack while keeping optimal `O(n * k)` complexity cleanly.",
            [
                "Initialize `dp[0] = 0`.",
                "For `i = 1..n-1`: loop `j = 1..k` whenever `i - j >= 0` and minimize `dp[i - j] + abs(height[i] - height[i - j])`.",
                "Return `dp[n - 1]`."
            ],
            INC + """int solve(int n, const vector<int>& height, int k) {
    if (n <= 1) return 0;
    vector<int> dp(n, INT_MAX);
    dp[0] = 0;
    for (int i = 1; i < n; i++) {
        for (int j = 1; j <= k; j++) {
            if (i - j >= 0) {
                dp[i] = min(dp[i], dp[i - j] + abs(height[i] - height[i - j]));
            }
        }
    }
    return dp[n - 1];
}

int main() {
    vector<int> height{30, 10, 60, 10, 60, 50};
    cout << solve(height.size(), height, 2) << "\\n";
    return 0;
}
""",
            "40",
            make_trace(
                "d2",
                "Bottom-Up k = 2 Table",
                ["i", "0", "1", "2", "3", "4", "5"],
                [["dp[i]", "0", "20", "30", "20", "30", "40"]],
            ),
            "O(n * k)",
            "O(n) (or `O(k)` circular buffer)",
            "Processes each step against at most `k` prior states.",
            "A circular `O(k)` buffer optimizes space when `k << n`, though `dp[n]` is clearer and tiny here.",
            vis="dp",
        ),
    ],
    key="Replace fixed 2-step check with `for j = 1..k` while `i - j >= 0`.",
    clues=["Minimum energy over `1..k` jumps", "Generalizes Frog Jump DP-3"],
    mistakes=["Accessing negative index `i - j < 0`", "Initializing `dp[i]` without `INT_MAX`"],
    edges=["`k >= n` behaves like all-pairs min-cost path up to `i`"],
    tip="Notice `O(k)` ring-buffer space optimization is possible in theory, while `O(n)` tabulation is standard for `n <= 10^5`.",
    one="Tabulate `dp[i] = min_{1<=j<=k}(dp[i-j] + |h[i]-h[i-j]|)` bottom-up in `O(n*k)`.",
)

# #375 Maximum sum of non-adjacent elements (DP 5)
problems[375] = std_problem(
    375,
    subtopic="House Robber / Pick-Not-Pick 1D DP",
    patterns=["Pick / Not Pick", "1D DP", "Space Optimization"],
    stmt=(
        "Given an integer array `arr` of length `N`, find the **maximum possible sum** of a subsequence such that **no two chosen elements are adjacent** in the original array."
    ),
    inp="Integer vector `arr` of length `N`.",
    out="Maximum non-adjacent subsequence sum.",
    constraints="`1 <= N <= 10^5`; `0 <= arr[i] <= 10^4`.",
    example="**Input**: `arr = [2, 1, 4, 9]`\n**Output**: `11` (`2 + 9 = 11`).",
    intuition=(
        "At index `i`, either **pick** `arr[i]` and skip `i - 1` (jumping to `i - 2`), or **skip** `arr[i]` and take the optimal sum up to `i - 1`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (Pick / Not-Pick)",
            "brute",
            True,
            "Recursively pick (`arr[i] + solve(i-2)`) vs not-pick (`solve(i-1)`) from `n - 1` down to `0`.",
            "Avoids `2^N` subsequence branching via `dp[i]` caching.",
            [
                "Base cases: `if (i < 0) return 0; if (i == 0) return arr[0];`.",
                "If cached (`dp[i] != -1`), return `dp[i]`.",
                "Store `max(arr[i] + solve(i - 2), solve(i - 1))`."
            ],
            INC + """class Solution {
public:
    int solve(const vector<int>& arr, int i, vector<int>& dp) {
        if (i < 0) return 0;
        if (i == 0) return arr[0];
        if (dp[i] != -1) return dp[i];
        int pick = arr[i] + solve(arr, i - 2, dp);
        int notPick = solve(arr, i - 1, dp);
        return dp[i] = max(pick, notPick);
    }

    int maximumNonAdjacentSum(const vector<int>& arr) {
        int n = arr.size();
        if (n == 0) return 0;
        vector<int> dp(n, -1);
        return solve(arr, n - 1, dp);
    }
};

int main() {
    vector<int> arr = {2, 1, 4, 9};
    Solution obj;
    cout << obj.maximumNonAdjacentSum(arr) << "\\n";
    return 0;
}
""",
            "11",
            make_trace(
                "d1",
                "Pick / Not-Pick Decisions on [2,1,4,9]",
                ["Index i", "arr[i]", "pick", "notPick", "dp[i]"],
                [
                    ["0", "2", "2", "-", "2"],
                    ["1", "1", "1+0=1", "2", "2"],
                    ["2", "4", "4+2=6", "2", "6"],
                    ["3", "9", "9+2=11", "6", "11"],
                ],
            ),
            "O(N)",
            "O(N) + O(N) stack",
            "Each index computed once.",
            "Recursion depth is `O(N)`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[0..n-1]` iteratively from base `dp[0] = arr[0]`.",
            "Eliminates recursion overhead.",
            [
                "Guard `n == 0` and `n == 1`.",
                "Set `dp[0] = arr[0]`, `dp[1] = max(arr[0], arr[1])`.",
                "Loop `i = 2..n-1`: `dp[i] = max(arr[i] + dp[i - 2], dp[i - 1])`."
            ],
            INC + """class Solution {
public:
    int maximumNonAdjacentSum(const vector<int>& arr) {
        int n = arr.size();
        if (n == 0) return 0;
        if (n == 1) return arr[0];
        vector<int> dp(n);
        dp[0] = arr[0];
        dp[1] = max(arr[0], arr[1]);
        for (int i = 2; i < n; i++) dp[i] = max(arr[i] + dp[i - 2], dp[i - 1]);
        return dp[n - 1];
    }
};

int main() {
    vector<int> arr = {2, 1, 4, 9};
    Solution obj;
    cout << obj.maximumNonAdjacentSum(arr) << "\\n";
    return 0;
}
""",
            "11",
            make_trace(
                "d2",
                "Tabulation dp[] for [2,1,4,9]",
                ["i", "0", "1", "2", "3"],
                [["dp[i]", "2", "2", "6", "11"]],
            ),
            "O(N)",
            "O(N)",
            "Linear loop over `n` items.",
            "Maintains full array when only two priors are needed.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Track `prev = dp[i-1]` and `prev2 = dp[i-2]` across a single forward pass.",
            "Optimal `O(N)` time and `O(1)` auxiliary memory.",
            [
                "If empty return `0`; set `prev2 = 0, prev = nums[0]`.",
                "For `i = 1..n-1`: `cur = max(nums[i] + prev2, prev)`, shift `prev2 = prev, prev = cur`."
            ],
            INC + """class Solution {
public:
    int maxSum(const vector<int>& nums) {
        if (nums.empty()) return 0;
        int prev2 = 0, prev = nums[0];
        for (int i = 1; i < (int)nums.size(); i++) {
            int cur = max(nums[i] + prev2, prev);
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
};

int main() {
    vector<int> arr = {3, 2, 5, 10, 7};
    Solution obj;
    cout << obj.maxSum(arr) << "\\n";
    return 0;
}
""",
            "15",
            make_trace(
                "d3",
                "Rolling Max Non-Adjacent Sum on [3,2,5,10,7]",
                ["i", "nums[i]", "include", "exclude", "prev"],
                [
                    ["init", "3", "-", "-", "3"],
                    ["1", "2", "2", "3", "3"],
                    ["2", "5", "8", "3", "8"],
                    ["3", "10", "13", "8", "13"],
                    ["4", "7", "15", "13", "15"],
                ],
            ),
            "O(N)",
            "O(1)",
            "Only scalar rolling variables are allocated.",
            "Assumes non-negative values; if negative integers are allowed, `max(0, ...)` or empty-subsequence handling may apply depending on problem variant.",
            vis="dp",
        ),
    ],
    key="Pick-or-skip recurrence: `dp[i] = max(arr[i] + dp[i-2], dp[i-1])`.",
    clues=["Maximum sum without adjacent elements", "House Robber linear street"],
    mistakes=["Accessing `dp[1]` when `n == 1`", "Forgetting `prev2` starts at `0`"],
    edges=["Single element array `[x]` -> `x`"],
    tip="Note that for all-non-negative numbers, `nums[i] + prev2` is safe without `max(..., 0)` checks.",
    one="Pick (`nums[i] + prev2`) vs exclude (`prev`) across indices in `O(1)` space.",
)

# #376 Dynamic Programming: House Robber (DP 6)
problems[376] = std_problem(
    376,
    subtopic="Circular Street DP Reduction",
    patterns=["Circular DP", "Two Linear Passes", "Space Optimization"],
    stmt=(
        "Houses arranged in a **circle** contain money `arr[i]`. Adjacent houses trigger an alarm if both are robbed, and house `0` is adjacent to house `n - 1`. "
        "Return the maximum money you can rob."
    ),
    inp="Integer array `arr` of size `n`.",
    out="Maximum circular non-adjacent sum.",
    constraints="`1 <= n <= 10^5`; `0 <= arr[i] <= 10^4`.",
    example="**Input**: `arr = [1, 5, 1, 2, 6]`\n**Output**: `11` (`5 + 6 = 11`).",
    intuition=(
        "House `0` and house `n - 1` cannot both be chosen simultaneously. Splitting into **two linear House Robber subproblems**—`arr[1..n-1]` (excluding first) and `arr[0..n-2]` (excluding last)—covers every valid circular subset."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Two-Pass Linear DP Split (O(1) Space)",
            "optimal",
            True,
            "Run linear `O(1)`-space House Robber on index ranges `[1..n-1]` and `[0..n-2]` and take the larger result.",
            "Directly reduces circular dependency into two independent linear intervals with zero extra array copying if indexed via `(l, r)`.",
            [
                "Handle base cases `n == 0 -> 0` and `n == 1 -> arr[0]`.",
                "Define linear helper `robRange(arr, l, r)` computing max non-adjacent sum using `prev` and `prev2`.",
                "Return `max(robRange(arr, 0, n - 2), robRange(arr, 1, n - 1))`."
            ],
            INC + """long long solveRange(const vector<int>& arr, int l, int r) {
    long long prev = arr[l], prev2 = 0;
    for (int i = l + 1; i <= r; i++) {
        long long pick = arr[i] + prev2;
        long long nonPick = prev;
        long long cur = max(pick, nonPick);
        prev2 = prev;
        prev = cur;
    }
    return prev;
}

long long robStreet(int n, const vector<int>& arr) {
    if (n == 0) return 0;
    if (n == 1) return arr[0];
    return max(solveRange(arr, 1, n - 1), solveRange(arr, 0, n - 2));
}

int main() {
    vector<int> arr{1, 5, 1, 2, 6};
    cout << robStreet(arr.size(), arr) << "\\n";
    return 0;
}
""",
            "11",
            make_trace(
                "d1",
                "Split Intervals for [1, 5, 1, 2, 6]",
                ["Linear Slice", "Array Values", "Optimal Pick", "Sum"],
                [
                    ["[1..n-1] (skip 0)", "[5, 1, 2, 6]", "5 + 6", "11"],
                    ["[0..n-2] (skip n-1)", "[1, 5, 1, 2]", "5 + 2", "7"],
                    ["Max", "-", "-", "11"],
                ],
            ),
            "O(n)",
            "O(1)",
            "Two linear index-bounded passes avoid even slicing copies.",
            "Requires `n == 1` guard before excluding index `0` or `n - 1`.",
            tricky="When `n == 1`, excluding first or last yields an empty array—always return `arr[0]` immediately!",
            vis="dp",
        )
    ],
    key="Break circular adjacency by taking `max(linear(0..n-2), linear(1..n-1))`.",
    clues=["Circular street / first and last adjacent", "House Robber II"],
    mistakes=["Forgetting `if (n == 1) return arr[0];`", "Overwriting `long long` sums with `int`"],
    edges=["`n = 1` (no exclusion conflict)", "`n = 2` -> `max(arr[0], arr[1])`"],
    tip="Pass `(l, r)` bounds instead of copying `arr1` and `arr2` vectors for true `O(1)` extra memory.",
    one="Solve linear House Robber twice (without first element, without last element) and take the max.",
)

# #377 Ninja's Training (DP 7)
problems[377] = std_problem(
    377,
    subtopic="2D State Transition with Previous Choice",
    patterns=["Grid / Multi-Choice DP", "Last-Activity State", "Space Optimization"],
    stmt=(
        "A ninja trains for `n` days with `3` activities daily (`0, 1, 2`). `points[day][activity]` gives merit points. "
        "The ninja **cannot repeat the same activity on two consecutive days**. Return the maximum points achievable."
    ),
    inp="`n x 3` integer matrix `points`.",
    out="Maximum total points across `n` days.",
    constraints="`1 <= n <= 10^5`; `0 <= points[i][j] <= 100`.",
    example="**Input**: `[[10,40,70],[20,50,80],[30,60,90]]`\n**Output**: `210` (`70 + 50 + 90`).",
    intuition=(
        "A 1D state `dp[day]` is ambiguous because future validity depends on which activity was done yesterday. "
        "Add a second state `last` (`0, 1, 2`, or `3` meaning 'none selected yet') so `dp[day][last]` captures optimal points through `day` ending without repeating `last` on day `day + 1`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (day, last)",
            "brute",
            True,
            "Recurse from `(n - 1, 3)` down to `day == 0` trying all `3` tasks not equal to `last`.",
            "Explores all non-consecutive task sequences once per `(day, last)` state.",
            [
                "Base case (`day == 0`): pick max `points[0][i]` with `i != last`.",
                "Transition: maximize `points[day][i] + f(day - 1, i)` over `i != last`.",
                "Cache in `dp[n][4]`."
            ],
            INC + """int f(int day, int last, const vector<vector<int>>& points, vector<vector<int>>& dp) {
    if (dp[day][last] != -1) return dp[day][last];
    if (day == 0) {
        int maxi = 0;
        for (int i = 0; i <= 2; i++) if (i != last) maxi = max(maxi, points[0][i]);
        return dp[day][last] = maxi;
    }
    int maxi = 0;
    for (int i = 0; i <= 2; i++) {
        if (i != last) maxi = max(maxi, points[day][i] + f(day - 1, i, points, dp));
    }
    return dp[day][last] = maxi;
}

int ninjaTraining(int n, const vector<vector<int>>& points) {
    vector<vector<int>> dp(n, vector<int>(4, -1));
    return f(n - 1, 3, points, dp);
}

int main() {
    vector<vector<int>> points = {{10, 40, 70}, {20, 50, 80}, {30, 60, 90}};
    cout << ninjaTraining(points.size(), points) << "\\n";
    return 0;
}
""",
            "210",
            make_trace(
                "d1",
                "Memoized Values (10/40/70, 20/50/80, 30/60/90)",
                ["day", "last=0", "last=1", "last=2", "last=3"],
                [
                    ["0", "70", "70", "40", "70"],
                    ["1", "150", "150", "120", "150"],
                    ["2", "210", "210", "180", "210"],
                ],
            ),
            "O(n * 4 * 3) = O(n)",
            "O(n * 4) + O(n) stack",
            "Constant `12` transitions per day across `n` days.",
            "Deep recursion for large `n`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[n][4]` iteratively day by day from `day = 0`.",
            "Eliminates call stack risk on `n = 10^5`.",
            [
                "Initialize `dp[0][0..3]` for all `4` `last` restrictions.",
                "For `day = 1..n-1` and `last = 0..3`, take max of `points[day][task] + dp[day-1][task]` (`task != last`).",
                "Return `dp[n - 1][3]`."
            ],
            INC + """int ninjaTraining(int n, const vector<vector<int>>& points) {
    vector<vector<int>> dp(n, vector<int>(4, 0));
    dp[0][0] = max(points[0][1], points[0][2]);
    dp[0][1] = max(points[0][0], points[0][2]);
    dp[0][2] = max(points[0][0], points[0][1]);
    dp[0][3] = max({points[0][0], points[0][1], points[0][2]});

    for (int day = 1; day < n; day++) {
        for (int last = 0; last < 4; last++) {
            for (int task = 0; task <= 2; task++) {
                if (task != last) dp[day][last] = max(dp[day][last], points[day][task] + dp[day - 1][task]);
            }
        }
    }
    return dp[n - 1][3];
}

int main() {
    vector<vector<int>> points = {{10, 40, 70}, {20, 50, 80}, {30, 60, 90}};
    cout << ninjaTraining(points.size(), points) << "\\n";
    return 0;
}
""",
            "210",
            make_trace(
                "d2",
                "Tabulation Table dp[day][last]",
                ["day", "dp[day][0..3]"],
                [["0", "[70, 70, 40, 70]"], ["1", "[150, 150, 120, 150]"], ["2", "[210, 210, 180, 210]"]],
            ),
            "O(n)",
            "O(4n) = O(n)",
            "Iterates `12 * n` states deterministically.",
            "Allocates `n` rows of size 4 when only the previous row is queried.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(1) Space Optimization",
            "optimal",
            True,
            "Maintain only a 4-element `prev` array across days.",
            "Reduces space to constant `O(4) = O(1)`.",
            [
                "Initialize `prev[0..3]` for day 0.",
                "On each day, build `temp[0..3]` from `prev` and assign `prev = temp`.",
                "Return `prev[3]`."
            ],
            INC + """int ninjaTraining(int n, const vector<vector<int>>& points) {
    vector<int> prev(4, 0);
    prev[0] = max(points[0][1], points[0][2]);
    prev[1] = max(points[0][0], points[0][2]);
    prev[2] = max(points[0][0], points[0][1]);
    prev[3] = max({points[0][0], points[0][1], points[0][2]});

    for (int day = 1; day < n; day++) {
        vector<int> temp(4, 0);
        for (int last = 0; last < 4; last++) {
            for (int task = 0; task <= 2; task++) {
                if (task != last) temp[last] = max(temp[last], points[day][task] + prev[task]);
            }
        }
        prev.swap(temp);
    }
    return prev[3];
}

int main() {
    vector<vector<int>> points = {{10, 40, 70}, {20, 50, 80}, {30, 60, 90}};
    cout << ninjaTraining(points.size(), points) << "\\n";
    return 0;
}
""",
            "210",
            make_trace(
                "d3",
                "Rolling prev[4] Vector",
                ["day", "prev[0..3]"],
                [["0", "[70, 70, 40, 70]"], ["1", "[150, 150, 120, 150]"], ["2", "[210, 210, 180, 210]"]],
            ),
            "O(n)",
            "O(1)",
            "Only constant-size vectors of length 4 exist.",
            "Generalizes directly to `k` activities in `O(n * k^2)` time and `O(k)` space.",
            vis="dp",
        ),
    ],
    key="Add `last` (including `3` for no previous restriction) as a second state dimension to forbid repeating tasks.",
    clues=["3 activities per day", "Cannot repeat same activity two days in a row"],
    mistakes=["Using `dp[day][3]` wrong in base initialization", "Passing `task == last`"],
    edges=["`n == 1` -> `prev[3]` directly gives maximum among the 3 options on day 0"],
    tip="`dp[day][3]` answers: 'max points ending at `day` with no restriction on tomorrow's choice'—which is literally the overall answer!",
    one="Track `dp[day][last]` across `last in {0,1,2,3}` and compress to a 4-element rolling row.",
)

# #378 Grid Unique Paths (DP 8)
problems[378] = std_problem(
    378,
    subtopic="2D Grid Path Counting",
    patterns=["2D Grid DP", "Combinatorics", "Space Optimization"],
    stmt=(
        "Given an `m x n` grid, start at `(0, 0)` and move only **Right** or **Down**. Return the total number of **unique paths** to `(m - 1, n - 1)`."
    ),
    inp="Two integers `m` (rows) and `n` (cols).",
    out="Number of unique paths.",
    constraints="`1 <= m, n <= 100` (fits within standard 32-bit `int` here when `C(m+n-2, m-1) <= 2 * 10^9`).",
    example="**Input**: `m = 3, n = 2`\n**Output**: `3` (`DDR`, `DRD`, `RDD`).",
    intuition=(
        "Every path arriving at `(i, j)` must enter from `(i - 1, j)` (above) or `(i, j - 1)` (left), so `dp[i][j] = dp[i-1][j] + dp[i][j-1]`. "
        "(Alternatively, choosing `m - 1` down steps out of `m + n - 2` total moves takes `O(min(m, n))` time via `nCr`.)"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse backward from `(m-1, n-1)` summing paths from `(i-1, j)` and `(i, j-1)`.",
            "Avoids recomputing overlapping grid coordinates.",
            [
                "Base cases: `(0,0) -> 1`, `i < 0 || j < 0 -> 0`.",
                "Cache `dp[i][j] = func(i - 1, j) + func(i, j - 1)`."
            ],
            INC + """class Solution {
    int func(int i, int j, vector<vector<int>>& dp) {
        if (i == 0 && j == 0) return 1;
        if (i < 0 || j < 0) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        return dp[i][j] = func(i - 1, j, dp) + func(i, j - 1, dp);
    }
public:
    int uniquePaths(int m, int n) {
        vector<vector<int>> dp(m, vector<int>(n, -1));
        return func(m - 1, n - 1, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.uniquePaths(3, 2) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "Memoized Paths on 3x2 Grid",
                ["Cell (i,j)", "(0,0)", "(0,1)", "(1,0)", "(1,1)", "(2,0)", "(2,1)"],
                [["Ways", "1", "1", "1", "2", "1", "3"]],
            ),
            "O(m * n)",
            "O(m * n) + O(m + n) stack",
            "Each grid coordinate evaluated at most once.",
            "Allocates `m * n` DP table.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Fill `dp[m][n]` row-by-row starting with `dp[0][0] = 1`.",
            "Eliminates recursion overhead.",
            [
                "Set `dp[0][0] = 1`.",
                "For `(i, j)` in row-major order, add `dp[i-1][j]` and `dp[i][j-1]` when in bounds."
            ],
            INC + """class Solution {
public:
    int uniquePaths(int m, int n) {
        vector<vector<int>> dp(m, vector<int>(n, 0));
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) { dp[0][0] = 1; continue; }
                int up = (i > 0) ? dp[i - 1][j] : 0;
                int left = (j > 0) ? dp[i][j - 1] : 0;
                dp[i][j] = up + left;
            }
        }
        return dp[m - 1][n - 1];
    }
};

int main() {
    Solution sol;
    cout << sol.uniquePaths(3, 2) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d2",
                "DP Table 3x2",
                ["Row \\ Col", "0", "1"],
                [["0", "1", "1"], ["1", "1", "2"], ["2", "1", "3"]],
            ),
            "O(m * n)",
            "O(m * n)",
            "Visits all `m * n` cells iteratively.",
            "Keeps full 2D grid in memory.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(n) Space Optimization",
            "optimal",
            True,
            "Maintain only the previous row `prev[n]` and update `temp[j] = prev[j] + temp[j-1]`.",
            "Shrinks auxiliary space from `O(m * n)` down to `O(n)`.",
            [
                "Initialize `prev(n, 0)`.",
                "For each row `i`: compute `temp[j] = up + left`, then assign `prev = temp`."
            ],
            INC + """class Solution {
public:
    int uniquePaths(int m, int n) {
        vector<int> prev(n, 0);
        for (int i = 0; i < m; i++) {
            vector<int> temp(n, 0);
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) { temp[j] = 1; continue; }
                int up = (i > 0) ? prev[j] : 0;
                int left = (j > 0) ? temp[j - 1] : 0;
                temp[j] = up + left;
            }
            prev.swap(temp);
        }
        return prev[n - 1];
    }
};

int main() {
    Solution sol;
    cout << sol.uniquePaths(3, 2) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d3",
                "Row-Compressed Transitions (3x2)",
                ["Row i", "temp / prev"],
                [["0", "[1, 1]"], ["1", "[1, 2]"], ["2", "[1, 3]"]],
            ),
            "O(m * n)",
            "O(n)",
            "Only one row stored between outer iterations (combinatorial `nCr` runs even faster in `O(min(m, n))` when no obstacles exist).",
            "Combinatorial formula fails when obstacles are introduced, whereas this DP generalizes immediately.",
            vis="dp",
        ),
    ],
    key="`dp[i][j] = up + left`; optimize to one 1D row since `dp[i][j]` only needs `prev[j]` and `cur[j-1]`.",
    clues=["Grid right/down movements only", "Count unique paths"],
    mistakes=["Using `C(m+n, n)` instead of `C(m+n-2, m-1)` if solving combinatorially", "Forgetting `(0,0)` base = 1"],
    edges=["`1 x 1` grid -> `1`"],
    tip="Note that row `i` can actually update a single 1D array in-place (`dp[j] += dp[j-1]`) because `dp[j]` holds `prev[j]` while `dp[j-1]` is already updated to `cur[j-1]`!",
    one="Accumulate `up + left` per cell with `O(n)` rolling row space.",
)

# #379 Grid Unique Paths 2 (DP 9)
problems[379] = std_problem(
    379,
    subtopic="2D Grid Path Counting with Obstacles",
    patterns=["Grid DP", "Blocked Cell Guard", "Space Optimization"],
    stmt=(
        "Given an `m x n` binary grid where `0` is a free cell and `1` is a blocked obstacle, return the number of unique paths from `(0, 0)` to `(m - 1, n - 1)` moving only **Right** or **Down**."
    ),
    inp="Binary 2D vector `matrix` of size `m x n`.",
    out="Number of obstacle-free paths.",
    constraints="`1 <= m, n <= 100`.",
    example="**Input**: `[[0,0,0],[0,1,0],[0,0,0]]`\n**Output**: `2`",
    intuition=(
        "Identical to Grid Unique Paths except any obstacle cell `matrix[i][j] == 1` contributes `0` paths through it (`dp[i][j] = 0`). "
        "Notice this check must happen **before** the `(0, 0)` check in case the start cell itself is blocked!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Add `matrix[i][j] == 1` check returning `0` ahead of `(0, 0)` in Unique Paths memoization.",
            "Rejects blocked cells naturally.",
            [
                "If `i < 0 || j < 0 || matrix[i][j] == 1` return `0`.",
                "If `i == 0 && j == 0` return `1`.",
                "Return memoized `func(i - 1, j) + func(i, j - 1)`."
            ],
            INC + """class Solution {
    int func(int i, int j, const vector<vector<int>>& matrix, vector<vector<int>>& dp) {
        if (i < 0 || j < 0 || matrix[i][j] == 1) return 0;
        if (i == 0 && j == 0) return 1;
        if (dp[i][j] != -1) return dp[i][j];
        return dp[i][j] = func(i - 1, j, matrix, dp) + func(i, j - 1, matrix, dp);
    }
public:
    int uniquePathsWithObstacles(const vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        vector<vector<int>> dp(m, vector<int>(n, -1));
        return func(m - 1, n - 1, matrix, dp);
    }
};

int main() {
    vector<vector<int>> maze{{0,0,0},{0,1,0},{0,0,0}};
    Solution sol;
    cout << sol.uniquePathsWithObstacles(maze) << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d1",
                "Obstacle Grid Paths",
                ["Row", "Col 0", "Col 1", "Col 2"],
                [["0", "1", "1", "1"], ["1", "1", "0 (obs)", "1"], ["2", "1", "1", "2"]],
            ),
            "O(m * n)",
            "O(m * n) + O(m + n) stack",
            "Visits each unblocked grid cell once.",
            "Uses `O(m * n)` table.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Loop `(i, j)` in row-major order, setting `dp[i][j] = 0` for blocked cells.",
            "Avoids recursion stack.",
            [
                "Check `matrix[i][j] == 1 -> dp[i][j] = 0` first.",
                "Set `(0, 0) -> 1` and accumulate `up + left` otherwise."
            ],
            INC + """class Solution {
public:
    int uniquePathsWithObstacles(const vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        vector<vector<int>> dp(m, vector<int>(n, 0));
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 1) { dp[i][j] = 0; continue; }
                if (i == 0 && j == 0) { dp[i][j] = 1; continue; }
                int up = (i > 0) ? dp[i - 1][j] : 0;
                int left = (j > 0) ? dp[i][j - 1] : 0;
                dp[i][j] = up + left;
            }
        }
        return dp[m - 1][n - 1];
    }
};

int main() {
    vector<vector<int>> maze{{0,0,0},{0,1,0},{0,0,0}};
    Solution sol;
    cout << sol.uniquePathsWithObstacles(maze) << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d2",
                "Bottom-Up Blocked Grid",
                ["Row", "dp row values"],
                [["0", "[1, 1, 1]"], ["1", "[1, 0, 1]"], ["2", "[1, 1, 2]"]],
            ),
            "O(m * n)",
            "O(m * n)",
            "Single traversal over grid.",
            "Allocates full 2D array.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(n) Space Optimization",
            "optimal",
            True,
            "Roll `prev` and `curr` 1D vectors resetting `curr[j] = 0` on obstacles.",
            "Optimal `O(n)` auxiliary memory.",
            [
                "Check `matrix[i][j] == 1 -> curr[j] = 0` first.",
                "Compute `curr[j] = (up from prev[j]) + (left from curr[j-1])`.",
                "Assign `prev = curr`."
            ],
            INC + """class Solution {
public:
    int uniquePathsWithObstacles(const vector<vector<int>>& matrix) {
        int m = matrix.size(), n = matrix[0].size();
        vector<int> prev(n, 0), curr(n, 0);
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 1) { curr[j] = 0; continue; }
                if (i == 0 && j == 0) { curr[j] = 1; continue; }
                int up = (i > 0) ? prev[j] : 0;
                int left = (j > 0) ? curr[j - 1] : 0;
                curr[j] = up + left;
            }
            prev = curr;
        }
        return prev[n - 1];
    }
};

int main() {
    vector<vector<int>> maze{{0,0,0},{0,1,0},{0,0,0}};
    Solution sol;
    cout << sol.uniquePathsWithObstacles(maze) << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d3",
                "Rolling Array with Obstacle Reset",
                ["Row i", "curr"],
                [["0", "[1, 1, 1]"], ["1", "[1, 0, 1]"], ["2", "[1, 1, 2]"]],
            ),
            "O(m * n)",
            "O(n)",
            "Only one row retained per transition.",
            "Overflow guard (`long long` or modulo) needed on huge grids without obstacles.",
            tricky="Always check `matrix[i][j] == 1` BEFORE `i == 0 && j == 0` so a blocked start cell immediately returns `0`.",
            vis="dp",
        ),
    ],
    key="Check `matrix[i][j] == 1 -> 0` before checking `(0, 0) -> 1`; roll previous row for `O(n)` space.",
    clues=["Grid unique paths with obstacles (`1`)", "Start or destination may be blocked"],
    mistakes=["Putting `(i == 0 && j == 0)` before `matrix[i][j] == 1`", "Forgetting to check out-of-bounds BEFORE reading `matrix[i][j]` in memoization"],
    edges=["`matrix[0][0] == 1` -> `0`", "`matrix[m-1][n-1] == 1` -> `0`"],
    tip="Order base checks safely: out-of-bounds -> obstacle -> `(0, 0)`.",
    one="Same DP as Unique Paths except obstacles force cell path counts to `0` before any base case.",
)

# #380 Minimum Path Sum In a Grid (DP 10)
problems[380] = std_problem(
    380,
    subtopic="2D Grid Min-Cost Path",
    patterns=["Grid DP", "Minimum Cost Path", "Space Optimization"],
    stmt=(
        "Given an `m x n` grid filled with non-negative integers, find a path from top-left `(0, 0)` to bottom-right `(m - 1, n - 1)` moving only **Right** or **Down** that **minimizes the sum** of values along the path."
    ),
    inp="Integer matrix `grid` of size `n x m`.",
    out="Minimum path sum.",
    constraints="`1 <= n, m <= 200`; `0 <= grid[i][j] <= 200`.",
    example="**Input**: `[[5,9,6],[11,5,2]]`\n**Output**: `21` (`5 -> 9 -> 5 -> 2`).",
    intuition=(
        "Greedy fails when a cheaper local step leads into huge numbers later (`5 -> 9` looks worse than staying low, wait: `5 -> 11 -> 5 -> 2 = 23` vs `5 -> 9 -> 5 -> 2 = 21`). "
        "DP captures exact optimal prefix cost at `(i, j)`: `grid[i][j] + min(up, left)`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse from `(n - 1, m - 1)` returning `1e9` out of bounds so invalid paths never beat valid ones.",
            "Computes optimal minimum path sum cleanly.",
            [
                "Base case: `(0,0) -> grid[0][0]`, out-of-bounds -> `1e9`.",
                "Transition: `grid[i][j] + min(minPath(i-1, j), minPath(i, j-1))`."
            ],
            INC + """class Solution {
public:
    int minPath(int i, int j, const vector<vector<int>>& grid, vector<vector<int>>& dp) {
        if (i == 0 && j == 0) return grid[0][0];
        if (i < 0 || j < 0) return 1e9;
        if (dp[i][j] != -1) return dp[i][j];
        return dp[i][j] = grid[i][j] + min(minPath(i - 1, j, grid, dp), minPath(i, j - 1, grid, dp));
    }

    int minPathSum(const vector<vector<int>>& grid) {
        int n = grid.size(), m = grid[0].size();
        vector<vector<int>> dp(n, vector<int>(m, -1));
        return minPath(n - 1, m - 1, grid, dp);
    }
};

int main() {
    vector<vector<int>> grid{{5, 9, 6}, {11, 5, 2}};
    Solution obj;
    cout << obj.minPathSum(grid) << "\\n";
    return 0;
}
""",
            "21",
            make_trace(
                "d1",
                "Min Cost Memoization [[5,9,6],[11,5,2]]",
                ["Row", "Col 0", "Col 1", "Col 2"],
                [["0", "5", "14", "20"], ["1", "16", "19", "21"]],
            ),
            "O(N * M)",
            "O(N * M) + O(N + M) stack",
            "Every cell evaluated once.",
            "Uses `1e9` sentinel assuming path sums stay below `10^9` (safe vs `INT_MAX` overflow on addition).",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[n][m]` from `(0, 0)` using `matrix[i][j] + min(up, left)`.",
            "Eliminates recursion overhead.",
            [
                "Set `dp[0][0] = matrix[0][0]`.",
                "Compute `up` (`dp[i-1][j]` if `i > 0` else `1e9`) and `left` (`dp[i][j-1]` if `j > 0` else `1e9`).",
                "Store `matrix[i][j] + min(up, left)`."
            ],
            INC + """class Solution {
public:
    int minPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, 0));
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (i == 0 && j == 0) dp[i][j] = matrix[i][j];
                else {
                    int up = (i > 0) ? dp[i - 1][j] : (int)1e9;
                    int left = (j > 0) ? dp[i][j - 1] : (int)1e9;
                    dp[i][j] = matrix[i][j] + min(up, left);
                }
            }
        }
        return dp[n - 1][m - 1];
    }
};

int main() {
    vector<vector<int>> matrix{{5, 9, 6}, {11, 5, 2}};
    Solution obj;
    cout << obj.minPathSum(matrix) << "\\n";
    return 0;
}
""",
            "21",
            make_trace(
                "d2",
                "Bottom-Up Min Cost Grid",
                ["Row", "Values"],
                [["0", "[5, 14, 20]"], ["1", "[16, 19, 21]"]],
            ),
            "O(N * M)",
            "O(N * M)",
            "Single nested loop over all cells.",
            "Retains whole 2D DP table.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(M) Space Optimization",
            "optimal",
            True,
            "Use `prev` (previous row) and `temp` (current row) 1D arrays of length `M`.",
            "Reduces space from `O(N * M)` to `O(M)`.",
            [
                "Initialize `prev(m, 0)`.",
                "Compute `temp[j] = matrix[i][j] + min(up, left)` using `prev[j]` and `temp[j - 1]`.",
                "Assign `prev = temp` after each row."
            ],
            INC + """class Solution {
public:
    int minSumPath(int n, int m, const vector<vector<int>>& matrix) {
        vector<int> prev(m, 0);
        for (int i = 0; i < n; i++) {
            vector<int> temp(m, 0);
            for (int j = 0; j < m; j++) {
                if (i == 0 && j == 0) temp[j] = matrix[i][j];
                else {
                    int up = (i > 0) ? prev[j] : (int)1e9;
                    int left = (j > 0) ? temp[j - 1] : (int)1e9;
                    temp[j] = matrix[i][j] + min(up, left);
                }
            }
            prev = temp;
        }
        return prev[m - 1];
    }
};

int main() {
    vector<vector<int>> matrix{{5, 9, 6}, {11, 5, 2}};
    Solution obj;
    cout << obj.minSumPath(matrix.size(), matrix[0].size(), matrix) << "\\n";
    return 0;
}
""",
            "21",
            make_trace(
                "d3",
                "Row-Compressed Cost",
                ["Row", "prev after row"],
                [["0", "[5, 14, 20]"], ["1", "[16, 19, 21]"]],
            ),
            "O(N * M)",
            "O(M)",
            "Only `M` integers stored across rows.",
            "Do not use `INT_MAX` as invalid sentinel when adding `grid[i][j]` (`INT_MAX + x` overflows!).",
            tricky="Adding `grid[i][j]` to `INT_MAX` causes signed overflow UB—always add AFTER `min(up, left)` or use `1e9`.",
            vis="dp",
        ),
    ],
    key="`dp[i][j] = grid[i][j] + min(up, left)` using `1e9` (not `INT_MAX`) for out-of-bounds.",
    clues=["Minimum sum path in right/down grid"],
    mistakes=["`matrix[i][j] + INT_MAX` integer overflow", "Greedy choice failing later rows"],
    edges=["`1 x 1` grid -> `grid[0][0]`"],
    tip="Either add `grid[i][j]` AFTER `min(up, left)` or use a safe `1e9` infinity.",
    one="Accumulate `grid[i][j] + min(prev[j], cur[j-1])` row by row in `O(M)` space.",
)

# #381 Minimum Path Sum in Triangular Grid (DP 11)
problems[381] = std_problem(
    381,
    subtopic="Variable-Width Triangular DP",
    patterns=["Bottom-Up Grid DP", "Variable Endpoint", "Space Optimization"],
    stmt=(
        "Given a `triangle` array of `n` rows (`row i` has `i + 1` elements), start at `(0, 0)` and move only to `(i + 1, j)` or `(i + 1, j + 1)`. "
        "Return the **minimum path sum** from top to bottom."
    ),
    inp="Lower-triangular matrix `triangle` with `n` rows.",
    out="Minimum path sum from apex `(0, 0)` to any cell in row `n - 1`.",
    constraints="`1 <= n <= 200`; `-10^4 <= triangle[i][j] <= 10^4`.",
    example="**Input**: `[[1],[2,3],[3,6,7],[8,9,6,10]]`\n**Output**: `14` (`1 + 2 + 3 + 8 = 14`).",
    intuition=(
        "Notice the asymmetry: there is **1 fixed start `(0, 0)`** and **`n` possible destinations** at row `n - 1`! "
        "Running recursion / tabulation **top-to-bottom in definition** (`f(i, j)` = min sum from `(i, j)` to the bottom row) avoids testing `n` different endpoints and eliminates out-of-bounds column checks completely!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (Start at Apex)",
            "brute",
            True,
            "Define `solve(i, j)` as minimum path from `(i, j)` down to row `n - 1`; start at `solve(0, 0)`.",
            "Fixed starting point at `(0, 0)` requires a single call, never crossing triangular bounds.",
            [
                "Base case: `if (i == n - 1) return triangle[i][j];`.",
                "Recurse `down = solve(i + 1, j)` and `diag = solve(i + 1, j + 1)`.",
                "Return `dp[i][j] = triangle[i][j] + min(down, diag)`."
            ],
            INC + """class Solution {
public:
    int solve(int i, int j, const vector<vector<int>>& triangle, int n, vector<vector<int>>& dp) {
        if (i == n - 1) return triangle[i][j];
        if (dp[i][j] != -1) return dp[i][j];
        int down = triangle[i][j] + solve(i + 1, j, triangle, n, dp);
        int diag = triangle[i][j] + solve(i + 1, j + 1, triangle, n, dp);
        return dp[i][j] = min(down, diag);
    }

    int minimumPathSum(const vector<vector<int>>& triangle) {
        int n = triangle.size();
        vector<vector<int>> dp(n, vector<int>(n, -1));
        return solve(0, 0, triangle, n, dp);
    }
};

int main() {
    vector<vector<int>> triangle{{1}, {2, 3}, {3, 6, 7}, {8, 9, 6, 10}};
    Solution obj;
    cout << obj.minimumPathSum(triangle) << "\\n";
    return 0;
}
""",
            "14",
            make_trace(
                "d1",
                "Bottom-To-Apex Memo Values",
                ["Row i", "dp[i][0..i]"],
                [["3 (base)", "[8, 9, 6, 10]"], ["2", "[11, 12, 13]"], ["1", "[13, 15]"], ["0", "[14]"]],
            ),
            "O(N^2)",
            "O(N^2) + O(N) stack",
            "Triangle has `N(N+1)/2` states.",
            "Memo sentinel `-1` collides only if optimal path sum equals `-1` (use `INT_MIN` sentinel or `bool` table if negatives exist).",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation (Row n-1 up to 0)",
            "better",
            True,
            "Initialize row `n - 1` directly from `triangle[n - 1]` and sweep upward to row `0`.",
            "Natural opposite direction of `solve(0, 0)` recursion removes stack usage.",
            [
                "Copy `triangle[n - 1]` into `dp[n - 1]`.",
                "For `i = n - 2` down to `0` and `j = 0..i`: `dp[i][j] = triangle[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1])`.",
                "Return `dp[0][0]`."
            ],
            INC + """class Solution {
public:
    int minimumPathSum(const vector<vector<int>>& triangle, int n) {
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int j = 0; j < n; j++) dp[n - 1][j] = triangle[n - 1][j];
        for (int i = n - 2; i >= 0; i--) {
            for (int j = i; j >= 0; j--) {
                dp[i][j] = triangle[i][j] + min(dp[i + 1][j], dp[i + 1][j + 1]);
            }
        }
        return dp[0][0];
    }
};

int main() {
    vector<vector<int>> triangle{{1}, {2, 3}, {3, 6, 7}, {8, 9, 6, 10}};
    Solution obj;
    cout << obj.minimumPathSum(triangle, triangle.size()) << "\\n";
    return 0;
}
""",
            "14",
            make_trace(
                "d2",
                "Tabulation Upward Sweep",
                ["i", "row values", "dp[i]"],
                [["3", "[8,9,6,10]", "[8,9,6,10]"], ["2", "[3,6,7]", "[11,12,13]"], ["1", "[2,3]", "[13,15]"], ["0", "[1]", "[14]"]],
            ),
            "O(N^2)",
            "O(N^2)",
            "Processes each cell once bottom-up.",
            "Allocates `N x N` table.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(N) Space Optimization",
            "optimal",
            True,
            "Sweep upward storing only the row below `front` and computing `cur` above it.",
            "Achieves `O(N)` extra space safely even with negative cell values.",
            [
                "Initialize `front = triangle[n - 1]`.",
                "Loop `i = n - 2` down to `0`, building `cur[j] = triangle[i][j] + min(front[j], front[j + 1])`.",
                "Assign `front = cur`; answer is `front[0]`."
            ],
            INC + """class Solution {
public:
    int minimumPathSum(const vector<vector<int>>& triangle, int n) {
        vector<int> front = triangle[n - 1], cur(n, 0);
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                cur[j] = triangle[i][j] + min(front[j], front[j + 1]);
            }
            front = cur;
        }
        return front[0];
    }
};

int main() {
    vector<vector<int>> triangle{{1}, {2, 3}, {3, 6, 7}, {8, 9, 6, 10}};
    Solution obj;
    cout << obj.minimumPathSum(triangle, triangle.size()) << "\\n";
    return 0;
}
""",
            "14",
            make_trace(
                "d3",
                "Rolling front[] Row",
                ["After Row i", "front[0..i]"],
                [["3", "[8, 9, 6, 10]"], ["2", "[11, 12, 13]"], ["1", "[13, 15]"], ["0", "[14]"]],
            ),
            "O(N^2)",
            "O(N)",
            "Only one 1D vector of length `N` maintained.",
            "Input remains unmodified (read-only).",
            tricky="Tabulate from row `n - 2` up to `0`—reverse of the recursion—so `dp[0][0]` gives the unique apex answer.",
            vis="dp",
        ),
    ],
    key="Start recursion from `(0, 0)` (fixed start) and tabulate backward from row `n - 1` up to `(0, 0)`.",
    clues=["Triangle matrix", "Fixed top start, variable bottom end"],
    mistakes=["Starting recursion from row `n - 1` (forces `n` calls + boundary checks)", "Tabulating top-down when base is bottom row"],
    edges=["1-row triangle `[[5]]` -> `5`"],
    tip="Notice bottom-up with `for j = 0..i` could even overwrite `front[j]` in-place without `cur`!",
    one="Compute upward from the bottom row using `front[j] = tri[i][j] + min(front[j], front[j+1])` in `O(N)` space.",
)

# #382 Minimum / Maximum Falling Path Sum (DP 12)
problems[382] = std_problem(
    382,
    subtopic="2D Variable Start & End Grid DP",
    patterns=["Grid DP", "3-Direction Transition", "Space Optimization"],
    stmt=(
        "Given an `n x m` integer matrix, start at **any cell in the first row** and finish at **any cell in the last row**. "
        "From `(i, j)`, move to `(i + 1, j)`, `(i + 1, j - 1)`, or `(i + 1, j + 1)`. Return the **minimum falling path sum**."
    ),
    inp="`n x m` integer matrix.",
    out="Minimum falling path sum from row `0` to row `n - 1`.",
    constraints="`1 <= n, m <= 100`; `-100 <= matrix[i][j] <= 100`.",
    example="**Input**: `[[1,4,3,1],[2,3,-1,-1],[1,1,-1,8]]`\n**Output**: `-1` (`(0,3)=1 -> (1,2)=-1 -> (2,2)=-1` sums to `-1`).",
    intuition=(
        "Unlike Triangle (fixed start), both start and end columns are variable. "
        "`dp[row][col]` tracks minimum falling cost starting at `(row, col)` and ending anywhere in row `n - 1`."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (All Start Columns)",
            "brute",
            True,
            "Memoize `dfs(row, col)` using an explicit visited sentinel (`INT_MAX` instead of `-1`, since negative path sums like `-1` occur cleanly!), and minimize across `col = 0..m-1`.",
            "Computes every reachable state once without false cache hits when actual cell sums equal `-1`.",
            [
                "Out of column bounds: return `1e9`.",
                "Last row (`row == n - 1`): return `matrix[row][col]`.",
                "Take `matrix[row][col] + min({down, downLeft, downRight})` and sweep `col = 0..m-1`."
            ],
            INC + """class Solution {
public:
    int dfs(int row, int col, const vector<vector<int>>& matrix, vector<vector<int>>& dp) {
        int n = matrix.size(), m = matrix[0].size();
        if (col < 0 || col >= m) return 1e9;
        if (row == n - 1) return matrix[row][col];
        if (dp[row][col] != INT_MAX) return dp[row][col];
        int down = dfs(row + 1, col, matrix, dp);
        int downLeft = dfs(row + 1, col - 1, matrix, dp);
        int downRight = dfs(row + 1, col + 1, matrix, dp);
        return dp[row][col] = matrix[row][col] + min({down, downLeft, downRight});
    }

    int minFallingPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, INT_MAX));
        int ans = 1e9;
        for (int col = 0; col < m; col++) ans = min(ans, dfs(0, col, matrix, dp));
        return ans;
    }
};

int main() {
    vector<vector<int>> matrix{{1, 4, 3, 1}, {2, 3, -1, -1}, {1, 1, -1, 8}};
    Solution obj;
    cout << obj.minFallingPathSum(matrix) << "\\n";
    return 0;
}
""",
            "-1",
            make_trace(
                "d1",
                "Falling Path DP from Bottom Up",
                ["Row", "col 0", "col 1", "col 2", "col 3"],
                [
                    ["2 (base)", "1", "1", "-1", "8"],
                    ["1", "3", "2", "-2", "-2"],
                    ["0", "3", "2", "1", "-1"],
                ],
            ),
            "O(N * M)",
            "O(N * M) + O(N) stack",
            "Each `(row, col)` state computed once.",
            "Sentinel `-1` in memo table would collide with negative sums like `-1`; fixed by using `INT_MAX`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Initialize row `n - 1` and compute upward to row `0`, returning `*min_element(dp[0])`.",
            "Eliminates recursion and sentinel ambiguity completely.",
            [
                "Copy `matrix[n - 1]` to `dp[n - 1]`.",
                "Sweep `row = n - 2..0`, computing min of 3 reachable cells in `row + 1`.",
                "Return minimum across `dp[0]`."
            ],
            INC + """class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<vector<int>> dp(n, vector<int>(m, 0));
        dp[n - 1] = matrix[n - 1];
        for (int row = n - 2; row >= 0; row--) {
            for (int col = 0; col < m; col++) {
                int down = dp[row + 1][col];
                int downLeft = (col > 0) ? dp[row + 1][col - 1] : (int)1e9;
                int downRight = (col < m - 1) ? dp[row + 1][col + 1] : (int)1e9;
                dp[row][col] = matrix[row][col] + min({down, downLeft, downRight});
            }
        }
        return *min_element(dp[0].begin(), dp[0].end());
    }
};

int main() {
    vector<vector<int>> matrix{{1, 4, 3, 1}, {2, 3, -1, -1}, {1, 1, -1, 8}};
    Solution obj;
    cout << obj.minFallingPathSum(matrix) << "\\n";
    return 0;
}
""",
            "-1",
            make_trace(
                "d2",
                "Tabulation Matrix",
                ["Row", "Values"],
                [["2", "[1, 1, -1, 8]"], ["1", "[3, 2, -2, -2]"], ["0", "[3, 2, 1, -1]"]],
            ),
            "O(N * M)",
            "O(N * M)",
            "Visits all `N * M` cells once.",
            "Stores full `N x M` DP table.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(M) Space Optimization",
            "optimal",
            True,
            "Track one rolling 1D vector `dp` initialized to `matrix[n - 1]` and sweep upward.",
            "Optimal `O(N * M)` time and `O(M)` extra memory.",
            [
                "Start `dp = matrix[n - 1]`.",
                "For `row = n - 2..0`, compute `curr[col]` from `dp[col-1..col+1]` and replace `dp = curr`.",
                "Return `*min_element(dp.begin(), dp.end())`."
            ],
            INC + """class Solution {
public:
    int minFallingPathSum(const vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        vector<int> dp = matrix[n - 1];
        for (int row = n - 2; row >= 0; row--) {
            vector<int> curr(m, 0);
            for (int col = 0; col < m; col++) {
                int down = dp[col];
                int downLeft = (col > 0) ? dp[col - 1] : (int)1e9;
                int downRight = (col < m - 1) ? dp[col + 1] : (int)1e9;
                curr[col] = matrix[row][col] + min({down, downLeft, downRight});
            }
            dp = curr;
        }
        return *min_element(dp.begin(), dp.end());
    }
};

int main() {
    vector<vector<int>> matrix{{1, 4, 3, 1}, {2, 3, -1, -1}, {1, 1, -1, 8}};
    Solution obj;
    cout << obj.minFallingPathSum(matrix) << "\\n";
    return 0;
}
""",
            "-1",
            make_trace(
                "d3",
                "Rolling Row dp[]",
                ["After Row", "dp[0..3]"],
                [["2", "[1, 1, -1, 8]"], ["1", "[3, 2, -2, -2]"], ["0", "[3, 2, 1, -1] (min = -1)"]],
            ),
            "O(N * M)",
            "O(M)",
            "Processes each cell in constant time with a single 1D row buffer.",
            "For **Maximum** Falling Path Sum, simply replace `min` with `max` and `1e9` with `-1e9`.",
            tricky="Do not use `-1` as unvisited sentinel in memoization when `matrix` can contain negative numbers (`-1` itself can be a valid path sum!).",
            vis="dp",
        ),
    ],
    key="Any-start, any-end grid DP sweeps upward using `down`, `downLeft`, and `downRight` with `O(M)` row compression.",
    clues=["Start anywhere in row 0, end anywhere in row n-1", "Down / diag-left / diag-right moves"],
    mistakes=["Using `-1` memo sentinel on negative grids", "Missing `col > 0` or `col < m - 1` bounds"],
    edges=["`1 x 1` matrix", "All-negative path sums (use `INT_MAX` unvisited sentinel)"],
    tip="Initialize `dp` with `INT_MAX` in memoization whenever negative numbers can make a subproblem sum equal `-1`.",
    one="Sweep upward computing `matrix[r][c] + min(down, downLeft, downRight)` in `O(M)` space.",
    corrections=[
        "Source PDF prose claimed sample `[[1,4,3,1],[2,3,-1,-1],[1,1,-1,8]]` gave `4 -> -1 -> 8 = 11` (wrong path & not minimum); actual minimum falling path sum is `-1` (`1 + (-1) + (-1)`). Also changed memo unvisited sentinel `-1` to `INT_MAX` because `-1` is a real subproblem sum in this example."
    ],
)

# #383 3-D DP : Ninja and his Friends (DP-13)
problems[383] = std_problem(
    383,
    subtopic="Simultaneous Dual-Agent 3D Grid DP",
    patterns=["3D DP", "Fixed Start Both Agents", "Space Optimization"],
    stmt=(
        "Given an `N x M` chocolate grid, **Alice** starts at `(0, 0)` and **Bob** starts at `(0, M - 1)`. "
        "Each row step, both move down simultaneously to column `j - 1`, `j`, or `j + 1`. "
        "Collecting chocolates from the same cell `(i, j1 == j2)` counts that cell only **once**. Return the maximum total chocolates collected together."
    ),
    inp="Matrix `grid` of size `N x M`.",
    out="Maximum chocolates collected jointly.",
    constraints="`2 <= N, M <= 70`; `0 <= grid[i][j] <= 100`.",
    example="**Input**: `[[2,3,1,2],[3,4,2,2],[5,6,3,5]]`\n**Output**: `21`.",
    intuition=(
        "Because both agents always occupy the **same row `i`**, their state is determined by `(i, j1, j2)` (`N * M * M` states). "
        "Running both greedily or sequentially fails because if Alice takes cell `(i, c)` first, we cannot tell how Bob's path interacts without knowing both columns simultaneously!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "3D Memoization (i, j1, j2)",
            "brute",
            True,
            "Try all `3 x 3 = 9` combined step deltas `dj1, dj2 in {-1, 0, +1}` from `(0, 0, M - 1)`.",
            "Captures cell-sharing (`j1 == j2`) cleanly at each row.",
            [
                "If `j1 < 0 || j1 >= m || j2 < 0 || j2 >= m`, return `-1e9`.",
                "At `i == n - 1`: return `grid[i][j1]` if `j1 == j2`, else `grid[i][j1] + grid[i][j2]`.",
                "Loop `dj1, dj2 in {-1, 0, 1}`, add current chocolates once if `j1 == j2`, and memoize `dp[i][j1][j2]`."
            ],
            INC + """class Solution {
public:
    int solve(int i, int j1, int j2, int n, int m,
              const vector<vector<int>>& grid, vector<vector<vector<int>>>& dp) {
        if (j1 < 0 || j1 >= m || j2 < 0 || j2 >= m) return -1e9;
        if (i == n - 1) return (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
        if (dp[i][j1][j2] != -1) return dp[i][j1][j2];

        int curr = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
        int maxi = -1e9;
        for (int dj1 = -1; dj1 <= 1; dj1++) {
            for (int dj2 = -1; dj2 <= 1; dj2++) {
                maxi = max(maxi, curr + solve(i + 1, j1 + dj1, j2 + dj2, n, m, grid, dp));
            }
        }
        return dp[i][j1][j2] = maxi;
    }

    int maximumChocolates(int n, int m, const vector<vector<int>>& grid) {
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(m, vector<int>(m, -1)));
        return solve(0, 0, m - 1, n, m, grid, dp);
    }
};

int main() {
    vector<vector<int>> grid{{2, 3, 1, 2}, {3, 4, 2, 2}, {5, 6, 3, 5}};
    Solution obj;
    cout << obj.maximumChocolates(grid.size(), grid[0].size(), grid) << "\\n";
    return 0;
}
""",
            "21",
            make_trace(
                "d1",
                "Joint States for Sample Grid",
                ["Row i", "Best Alice Col", "Best Bob Col", "Collected Here", "Cumulative Best"],
                [["0", "0 (2)", "3 (2)", "4", "21"], ["1", "1 (4)", "2 (2)", "6", "17"], ["2", "1 (6)", "3 (5)", "11", "11"]],
            ),
            "O(9 * N * M^2)",
            "O(N * M^2) + O(N) stack",
            "Each `(i, j1, j2)` checks `9` move pairs.",
            "3D cube allocates `N * M^2` entries.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "3D Bottom-Up Tabulation",
            "better",
            True,
            "Initialize base slice `dp[n - 1][j1][j2]` and sweep upward `i = n - 2..0`.",
            "Removes recursion overhead.",
            [
                "Fill `dp[n-1][j1][j2]` checking `j1 == j2`.",
                "Sweep `i = n - 2..0`, iterating `(j1, j2)` and 9 valid `(dj1, dj2)` moves.",
                "Return `dp[0][0][m - 1]`."
            ],
            INC + """class Solution {
public:
    int maximumChocolates(int n, int m, const vector<vector<int>>& grid) {
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(m, vector<int>(m, 0)));
        for (int j1 = 0; j1 < m; j1++) {
            for (int j2 = 0; j2 < m; j2++) {
                dp[n - 1][j1][j2] = (j1 == j2) ? grid[n - 1][j1] : grid[n - 1][j1] + grid[n - 1][j2];
            }
        }
        for (int i = n - 2; i >= 0; i--) {
            for (int j1 = 0; j1 < m; j1++) {
                for (int j2 = 0; j2 < m; j2++) {
                    int maxi = -1e9;
                    int curr = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
                    for (int dj1 = -1; dj1 <= 1; dj1++) {
                        for (int dj2 = -1; dj2 <= 1; dj2++) {
                            int nj1 = j1 + dj1, nj2 = j2 + dj2;
                            if (nj1 >= 0 && nj1 < m && nj2 >= 0 && nj2 < m) {
                                maxi = max(maxi, curr + dp[i + 1][nj1][nj2]);
                            }
                        }
                    }
                    dp[i][j1][j2] = maxi;
                }
            }
        }
        return dp[0][0][m - 1];
    }
};

int main() {
    vector<vector<int>> grid{{2, 3, 1, 2}, {3, 4, 2, 2}, {5, 6, 3, 5}};
    Solution obj;
    cout << obj.maximumChocolates(grid.size(), grid[0].size(), grid) << "\\n";
    return 0;
}
""",
            "21",
            make_trace(
                "d2",
                "Tabulation Slice dp[0][0][m-1]",
                ["Row i", "dp[i][0][3]"],
                [["2", "n/a (direct cell sums)"], ["1", "varies by (j1,j2)"], ["0", "dp[0][0][3] = 21"]],
            ),
            "O(9 * N * M^2)",
            "O(N * M^2)",
            "Iterative loops replace recursion stack.",
            "3D memory scales linearly with `N`.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "2D Space Optimization (M x M)",
            "optimal",
            True,
            "Compress row dimension from `N` down to rolling `next[m][m]` and `curr[m][m]` tables.",
            "Cuts space complexity by a factor of `N` down to `O(M^2)`.",
            [
                "Initialize `next[m][m]` from bottom row `n - 1`.",
                "Sweep `i = n - 2..0`, filling `curr[j1][j2]` from `next[j1+dj1][j2+dj2]`.",
                "Assign `next = curr`; return `next[0][m - 1]`."
            ],
            INC + """class Solution {
public:
    int maximumChocolates(int n, int m, const vector<vector<int>>& grid) {
        vector<vector<int>> next(m, vector<int>(m, 0)), curr(m, vector<int>(m, 0));
        for (int j1 = 0; j1 < m; j1++) {
            for (int j2 = 0; j2 < m; j2++) {
                next[j1][j2] = (j1 == j2) ? grid[n - 1][j1] : grid[n - 1][j1] + grid[n - 1][j2];
            }
        }
        for (int i = n - 2; i >= 0; i--) {
            for (int j1 = 0; j1 < m; j1++) {
                for (int j2 = 0; j2 < m; j2++) {
                    int maxi = -1e9;
                    int val = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
                    for (int dj1 = -1; dj1 <= 1; dj1++) {
                        for (int dj2 = -1; dj2 <= 1; dj2++) {
                            int nj1 = j1 + dj1, nj2 = j2 + dj2;
                            if (nj1 >= 0 && nj1 < m && nj2 >= 0 && nj2 < m) {
                                maxi = max(maxi, val + next[nj1][nj2]);
                            }
                        }
                    }
                    curr[j1][j2] = maxi;
                }
            }
            next = curr;
        }
        return next[0][m - 1];
    }
};

int main() {
    vector<vector<int>> grid{{2, 3, 1, 2}, {3, 4, 2, 2}, {5, 6, 3, 5}};
    Solution obj;
    cout << obj.maximumChocolates(grid.size(), grid[0].size(), grid) << "\\n";
    return 0;
}
""",
            "21",
            make_trace(
                "d3",
                "Rolling M x M Slices",
                ["Sweep Step", "Answer Tracking"],
                [["i = 2 (init)", "base chocolate pair values"], ["i = 0", "next[0][3] = 21"]],
            ),
            "O(9 * N * M^2)",
            "O(M^2)",
            "Same transitions with `N` factor dropped from memory.",
            "Assumes non-negative chocolate weights so `-1e9` stays unreachable for valid paths.",
            tricky="Deduplicate `grid[i][j1]` whenever `j1 == j2` BOTH in the base row AND at every intermediate step.",
            vis="dp",
        ),
    ],
    key="Simultaneous downward moves lock row `i` together for both friends -> state `(i, j1, j2)` with 9 move combinations.",
    clues=["Two agents picking simultaneously top-to-bottom", "Shared cell counted once"],
    mistakes=["Running Agent 1 then Agent 2 separately (breaks mutual interaction)", "Double-counting `(j1 == j2)`"],
    edges=["`M == 1` (single column, Alice and Bob share every row)"],
    tip="Notice Alice and Bob share the row index `i`—never track `i1` and `i2` separately!",
    one="Track `(i, j1, j2)` trying all 9 combined moves per row, compressing to `M x M` rolling slices.",
)

# #384 Subset Sum Equal to Target (DP-14)
problems[384] = std_problem(
    384,
    subtopic="Subset / Pick-Not-Pick Target DP",
    patterns=["0/1 Knapsack Decision", "Pick / Not Pick", "Space Optimization"],
    stmt=(
        "Given an array `arr` of `N` positive integers and an integer `K`, determine whether there exists a **subset** of `arr` whose sum equals `K`."
    ),
    inp="Vector `arr` of size `N` and target integer `K`.",
    out="`1` (`true`) if achievable, `0` (`false`) otherwise.",
    constraints="`1 <= N <= 10^3`; `1 <= arr[i], K <= 10^3`.",
    example="**Input**: `arr = [1, 2, 3, 4], K = 4`\n**Output**: `1` (`true`).",
    intuition=(
        "This is the foundational 0/1 Subset DP template. At `(ind, target)`, decide whether to exclude `arr[ind]` (`f(ind - 1, target)`) or include it when `arr[ind] <= target` (`f(ind - 1, target - arr[ind])`)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization",
            "brute",
            True,
            "Recurse backward from `(n - 1, K)` testing skip vs pick while memoizing `dp[ind][target]`.",
            "Computes each `(ind, target)` pair at most once.",
            [
                "Base cases: `if (target == 0) return true; if (ind == 0) return arr[0] == target;`.",
                "Recurse `notTaken = f(ind - 1, target)` and conditionally `taken = f(ind - 1, target - arr[ind])`.",
                "Memoize `notTaken || taken`."
            ],
            INC + """class Solution {
public:
    bool subsetSumUtil(int ind, int target, const vector<int>& arr, vector<vector<int>>& dp) {
        if (target == 0) return true;
        if (ind == 0) return arr[0] == target;
        if (dp[ind][target] != -1) return dp[ind][target];
        bool notTaken = subsetSumUtil(ind - 1, target, arr, dp);
        bool taken = false;
        if (arr[ind] <= target) taken = subsetSumUtil(ind - 1, target - arr[ind], arr, dp);
        dp[ind][target] = (notTaken || taken);
        return dp[ind][target];
    }

    bool subsetSumToK(int n, int k, const vector<int>& arr) {
        vector<vector<int>> dp(n, vector<int>(k + 1, -1));
        return subsetSumUtil(n - 1, k, arr, dp);
    }
};

int main() {
    vector<int> arr = {1, 2, 3, 4};
    Solution sol;
    cout << sol.subsetSumToK(arr.size(), 4, arr) << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d1",
                "Subset DP on [1, 2, 3, 4], K = 4",
                ["Index i", "t=0", "t=1", "t=2", "t=3", "t=4"],
                [
                    ["0 (val 1)", "T", "T", "F", "F", "F"],
                    ["1 (val 2)", "T", "T", "T", "T", "F"],
                    ["2 (val 3)", "T", "T", "T", "T", "T"],
                    ["3 (val 4)", "T", "T", "T", "T", "T"],
                ],
            ),
            "O(N * K)",
            "O(N * K) + O(N) stack",
            "State space size `N * K` with `O(1)` transition.",
            "Stack depth `O(N)`.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Initialize `dp[i][0] = true` and `dp[0][arr[0]] = true` (guarded `arr[0] <= k`), then fill forward.",
            "Eliminates recursion overhead.",
            [
                "Allocate `vector<vector<bool>> dp(n, vector<bool>(k + 1, false))`.",
                "Set `dp[i][0] = true` for all `i` and `dp[0][arr[0]] = true` when `arr[0] <= k`.",
                "Fill `i = 1..n-1, target = 1..k`."
            ],
            INC + """class Solution {
public:
    bool subsetSumToK(int n, int k, const vector<int>& arr) {
        vector<vector<bool>> dp(n, vector<bool>(k + 1, false));
        for (int i = 0; i < n; i++) dp[i][0] = true;
        if (arr[0] <= k) dp[0][arr[0]] = true;
        for (int i = 1; i < n; i++) {
            for (int target = 1; target <= k; target++) {
                bool notTaken = dp[i - 1][target];
                bool taken = (arr[i] <= target) ? dp[i - 1][target - arr[i]] : false;
                dp[i][target] = notTaken || taken;
            }
        }
        return dp[n - 1][k];
    }
};

int main() {
    vector<int> arr = {1, 2, 3, 4};
    Solution sol;
    cout << sol.subsetSumToK(arr.size(), 4, arr) << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d2",
                "Boolean Tabulation dp[i][t]",
                ["i", "Reachable Sums <= 4"],
                [["0", "{0, 1}"], ["1", "{0, 1, 2, 3}"], ["2", "{0, 1, 2, 3, 4}"]],
            ),
            "O(N * K)",
            "O(N * K)",
            "Nested loops evaluate each `(i, target)` once.",
            "Stores `N` boolean rows.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "1D Space Optimization",
            "optimal",
            True,
            "Roll a `prev` boolean vector of size `K + 1` forward across items.",
            "Compresses auxiliary memory from `O(N * K)` to `O(K)`.",
            [
                "Initialize `prev(k + 1, false)` with `prev[0] = true` and `arr[0]` (if `<= k`).",
                "For each item `i`, fill `cur[target] = prev[target] || prev[target - arr[i]]` and set `prev = cur`.",
                "Return `prev[k]`."
            ],
            INC + """class Solution {
public:
    bool subsetSumToK(int n, int k, const vector<int>& arr) {
        vector<bool> prev(k + 1, false);
        prev[0] = true;
        if (arr[0] <= k) prev[arr[0]] = true;
        for (int i = 1; i < n; i++) {
            vector<bool> cur(k + 1, false);
            cur[0] = true;
            for (int target = 1; target <= k; target++) {
                bool notTaken = prev[target];
                bool taken = (arr[i] <= target) ? prev[target - arr[i]] : false;
                cur[target] = notTaken || taken;
            }
            prev = cur;
        }
        return prev[k];
    }
};

int main() {
    vector<int> arr = {1, 2, 3, 4};
    Solution sol;
    cout << sol.subsetSumToK(arr.size(), 4, arr) << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d3",
                "Rolling prev[] Row",
                ["After i", "prev[0..4]"],
                [["0", "[T,T,F,F,F]"], ["1", "[T,T,T,T,F]"], ["3", "[T,T,T,T,T]"]],
            ),
            "O(N * K)",
            "O(K)",
            "Only one row stored at any step (and updating backward `k -> arr[i]` needs just one vector!).",
            "Always guard `if (arr[0] <= k)` before writing `dp[0][arr[0]]` to avoid out-of-bounds.",
            tricky="Without `if (arr[0] <= k)`, large `arr[0]` writes past the end of `dp[0]`!",
            vis="dp",
        ),
    ],
    key="Subset Sum template: base `(t==0 -> true, i==0 -> arr[0]==t)` and transition `notTaken || taken`.",
    clues=["Does any subset sum to K?", "0/1 Knapsack decision"],
    mistakes=["Writing `dp[0][arr[0]] = true` without checking `arr[0] <= k`"],
    edges=["`arr[0] > K`", "`K == 0 -> true` (empty subset)"],
    tip="Master this exact 3-step structure—Problems DP-15 through DP-18 all build directly on it!",
    one="Decide pick vs not-pick per element across achievable sums `0..K` in `O(K)` space.",
)

# #385 Partition Equal Subset Sum (DP-15)
problems[385] = std_problem(
    385,
    subtopic="Subset Sum Reduction",
    patterns=["0/1 Subset DP", "Sum Parity Pruning"],
    stmt=(
        "Given an integer array `arr` of length `n`, return `true` (`1`) if `arr` can be partitioned into **two subsets having equal sum**, and `false` otherwise."
    ),
    inp="Integer array `arr` of length `n`.",
    out="Boolean answer indicating equal-sum bipartition exists.",
    constraints="`1 <= n <= 200`; `1 <= arr[i] <= 100`.",
    example="**Input**: `arr = [2, 3, 3, 3, 4, 5]` (`totalSum = 20`)\n**Output**: `The Array can be partitioned into two equal subsets` (`10 + 10`, e.g. `{5,3,2}` & `{4,3,3}`).",
    intuition=(
        "If `totalSum` is **odd**, no integer equal split can exist. Otherwise, finding one subset summing to `target = totalSum / 2` automatically forces the complement to sum to `totalSum / 2`—reducing directly to Subset Sum DP-14."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Memoized Subset Sum Reduction",
            "brute",
            True,
            "Reject odd `totalSum`, otherwise call Subset Sum memoization for `target = totalSum / 2`.",
            "Direct reduction to DP-14.",
            [
                "Sum elements into `totalSum`; if `totalSum % 2 != 0` return `false`.",
                "Run `subsetSumUtil(n - 1, totalSum / 2, arr, dp)`."
            ],
            INC + """bool subsetSumUtil(int ind, int target, const vector<int>& arr, vector<vector<int>>& dp) {
    if (target == 0) return true;
    if (ind == 0) return arr[0] == target;
    if (dp[ind][target] != -1) return dp[ind][target];
    bool notTaken = subsetSumUtil(ind - 1, target, arr, dp);
    bool taken = (arr[ind] <= target) ? subsetSumUtil(ind - 1, target - arr[ind], arr, dp) : false;
    dp[ind][target] = (notTaken || taken);
    return dp[ind][target];
}

bool canPartition(int n, const vector<int>& arr) {
    int totalSum = accumulate(arr.begin(), arr.end(), 0);
    if (totalSum % 2 != 0) return false;
    int target = totalSum / 2;
    vector<vector<int>> dp(n, vector<int>(target + 1, -1));
    return subsetSumUtil(n - 1, target, arr, dp);
}

int main() {
    vector<int> arr = {2, 3, 3, 3, 4, 5};
    if (canPartition(arr.size(), arr))
        cout << "The Array can be partitioned into two equal subsets\\n";
    else
        cout << "The Array cannot be partitioned into two equal subsets\\n";
    return 0;
}
""",
            "The Array can be partitioned into two equal subsets",
            make_trace(
                "d1",
                "Equal Split Reduction on [2,3,3,3,4,5]",
                ["totalSum", "Parity", "target", "Achievable?"],
                [["20", "even", "10", "true ({2,3,5})"]],
            ),
            "O(N * K) where K = sum / 2",
            "O(N * K) + O(N) stack",
            "Runs DP-14 up to `totalSum / 2`.",
            "Stores full `N * K` DP matrix.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[n][target + 1]` bottom-up after odd-sum pruning.",
            "Eliminates recursion.",
            [
                "Prune odd `totalSum`.",
                "Run Subset Sum tabulation up to `target = totalSum / 2`."
            ],
            INC + """bool canPartition(int n, const vector<int>& arr) {
    int totalSum = accumulate(arr.begin(), arr.end(), 0);
    if (totalSum % 2 != 0) return false;
    int target = totalSum / 2;
    vector<vector<bool>> dp(n, vector<bool>(target + 1, false));
    for (int i = 0; i < n; i++) dp[i][0] = true;
    if (arr[0] <= target) dp[0][arr[0]] = true;
    for (int i = 1; i < n; i++) {
        for (int t = 1; t <= target; t++) {
            bool notTaken = dp[i - 1][t];
            bool taken = (arr[i] <= t) ? dp[i - 1][t - arr[i]] : false;
            dp[i][t] = notTaken || taken;
        }
    }
    return dp[n - 1][target];
}

int main() {
    vector<int> arr = {2, 3, 3, 3, 4, 5};
    cout << canPartition(arr.size(), arr) << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d2",
                "Tabulation Checks up to 10",
                ["i", "t = 10 reachable?"],
                [["0 (2)", "false"], ["3 (2,3,3,3)", "false"], ["5 (..4,5)", "true"]],
            ),
            "O(N * K)",
            "O(N * K)",
            "Iterative DP.",
            "2D allocation.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(K) Space Optimization",
            "optimal",
            True,
            "Compress Subset Sum DP to one rolling 1D boolean array `prev[target + 1]`.",
            "Optimal `O(sum / 2)` memory.",
            [
                "Return `false` if `totalSum % 2 != 0`.",
                "Use `prev` / `cur` 1D arrays of size `target + 1`."
            ],
            INC + """bool canPartition(int n, const vector<int>& arr) {
    int totalSum = accumulate(arr.begin(), arr.end(), 0);
    if (totalSum % 2 != 0) return false;
    int target = totalSum / 2;
    vector<bool> prev(target + 1, false);
    prev[0] = true;
    if (arr[0] <= target) prev[arr[0]] = true;
    for (int i = 1; i < n; i++) {
        vector<bool> cur(target + 1, false);
        cur[0] = true;
        for (int t = 1; t <= target; t++) {
            bool notTaken = prev[t];
            bool taken = (arr[i] <= t) ? prev[t - arr[i]] : false;
            cur[t] = notTaken || taken;
        }
        prev = cur;
    }
    return prev[target];
}

int main() {
    vector<int> arr = {2, 3, 3, 3, 4, 5};
    if (canPartition(arr.size(), arr))
        cout << "The Array can be partitioned into two equal subsets\\n";
    else
        cout << "The Array cannot be partitioned into two equal subsets\\n";
    return 0;
}
""",
            "The Array can be partitioned into two equal subsets",
            make_trace(
                "d3",
                "Rolling Array Equal Partition",
                ["Step", "prev[10]"],
                [["init", "false"], ["after 5", "true"]],
            ),
            "O(N * K)",
            "O(K)",
            "One vector of length `totalSum / 2 + 1`.",
            "Assumes non-negative numbers.",
            vis="dp",
        ),
    ],
    key="Odd total sum immediately returns `false`; otherwise check Subset Sum `totalSum / 2`.",
    clues=["Two subsets with equal sum", "Bipartition"],
    mistakes=["Skipping parity check `totalSum % 2 != 0`", "Writing `prev[arr[0]]` when `arr[0] > target`"],
    edges=["Single element -> `false` (unless `arr = [0]` where empty subset `0` & `{0}` -> `true`)"],
    tip="Odd total sum is an instant `O(N)` rejection before any DP allocation.",
    one="If `totalSum` is even, check Subset Sum Equal to `totalSum / 2` in `O(K)` space.",
)

# #386 Partition Set Into 2 Subsets With Minimum Absolute Sum Difference (DP-16)
problems[386] = std_problem(
    386,
    subtopic="Subset Sum Reachability Enumeration",
    patterns=["Subset Sum DP", "Minimize |S - 2*s1|", "Space Optimization"],
    stmt=(
        "Given an array `arr` of `n` non-negative integers with total sum `totSum`, partition it into two subsets `S1` and `S2` minimizing the **absolute difference `|sum(S1) - sum(S2)|`**."
    ),
    inp="Vector `arr` of length `n`.",
    out="Minimum possible `|S1 - S2|`.",
    constraints="`1 <= n <= 10^3`; `0 <= arr[i] <= 10^3`.",
    example="**Input**: `arr = [1, 2, 3, 4]` (`totSum = 10`)\n**Output**: `0` (`{1,4}` vs `{2,3}` gives `|5 - 5| = 0`).",
    intuition=(
        "The last row of the Subset Sum DP table (`dp[n - 1][0..totSum]`) tells us **every achievable subset sum `s1`**. "
        "Since `s2 = totSum - s1`, the absolute difference is simply `|totSum - 2 * s1|`. Sweeping `s` from `0` to `totSum / 2` where `dp[n - 1][s]` is `true` finds the exact minimum!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Memoized Full-Sum Table Query",
            "brute",
            True,
            "Populate `dp[n - 1][s]` for `s = 0..totSum` via Subset Sum memoization, then minimize `|totSum - 2*s|`.",
            "Direct reuse of DP-14 final row.",
            [
                "Compute `totSum` and run `subsetSumUtil` for sums `0..totSum`.",
                "Minimize `abs(totSum - 2 * s)` across all reachable `s`."
            ],
            INC + """bool subsetSumUtil(int ind, int target, const vector<int>& arr, vector<vector<int>>& dp) {
    if (target == 0) return true;
    if (ind == 0) return arr[0] == target;
    if (dp[ind][target] != -1) return dp[ind][target];
    bool notTaken = subsetSumUtil(ind - 1, target, arr, dp);
    bool taken = (arr[ind] <= target) ? subsetSumUtil(ind - 1, target - arr[ind], arr, dp) : false;
    dp[ind][target] = (notTaken || taken);
    return dp[ind][target];
}

int minSubsetSumDifference(const vector<int>& arr, int n) {
    int totSum = accumulate(arr.begin(), arr.end(), 0);
    vector<vector<int>> dp(n, vector<int>(totSum + 1, -1));
    int mini = INT_MAX;
    for (int s = 0; s <= totSum / 2; s++) {
        if (subsetSumUtil(n - 1, s, arr, dp)) mini = min(mini, abs(totSum - 2 * s));
    }
    return mini;
}

int main() {
    vector<int> arr = {1, 2, 3, 4};
    cout << minSubsetSumDifference(arr, arr.size()) << "\\n";
    return 0;
}
""",
            "0",
            make_trace(
                "d1",
                "Achievable Sums for [1,2,3,4] (totSum = 10)",
                ["s", "0", "1", "2", "3", "4", "5"],
                [["Achievable", "T", "T", "T", "T", "T", "T"], ["|10 - 2*s|", "10", "8", "6", "4", "2", "0"]],
            ),
            "O(N * totSum)",
            "O(N * totSum)",
            "Computes shared memo states once across all `s`.",
            "Top-down table is larger than needed in memory.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Build `dp[n][totSum + 1]` bottom-up and scan the last row `dp[n - 1][0..totSum/2]`.",
            "Eliminates recursion overhead and populates every achievable sum in one pass.",
            [
                "Fill Subset Sum table `dp[n][totSum + 1]`.",
                "Scan `dp[n - 1][s]` minimizing `totSum - 2 * s`."
            ],
            INC + """int minSubsetSumDifference(const vector<int>& arr, int n) {
    int totSum = accumulate(arr.begin(), arr.end(), 0);
    vector<vector<bool>> dp(n, vector<bool>(totSum + 1, false));
    for (int i = 0; i < n; i++) dp[i][0] = true;
    if (arr[0] <= totSum) dp[0][arr[0]] = true;
    for (int i = 1; i < n; i++) {
        for (int s = 1; s <= totSum; s++) {
            bool notTaken = dp[i - 1][s];
            bool taken = (arr[i] <= s) ? dp[i - 1][s - arr[i]] : false;
            dp[i][s] = notTaken || taken;
        }
    }
    int mini = INT_MAX;
    for (int s = 0; s <= totSum / 2; s++) {
        if (dp[n - 1][s]) mini = min(mini, totSum - 2 * s);
    }
    return mini;
}

int main() {
    vector<int> arr = {1, 2, 3, 4};
    cout << minSubsetSumDifference(arr, arr.size()) << "\\n";
    return 0;
}
""",
            "0",
            make_trace(
                "d2",
                "Last Row Sweep dp[n-1]",
                ["s", "dp[3][s]", "Difference |10 - 2*s|"],
                [["0..4", "true", "10..2"], ["5", "true", "0 (min)"]],
            ),
            "O(N * totSum)",
            "O(N * totSum)",
            "Single fill then half-table scan.",
            "Stores 2D boolean matrix.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "O(totSum) Space Optimization",
            "optimal",
            True,
            "Roll 1D `prev[totSum + 1]` across elements and evaluate `totSum - 2 * s` for all `s <= totSum / 2`.",
            "Halves memory allocation per row and removes `N` factor from space complexity.",
            [
                "Initialize `prev(totSum + 1, false)` with `prev[0]` and `prev[arr[0]]`.",
                "Roll `cur` across `i = 1..n-1`.",
                "Scan `prev[0..totSum / 2]` for minimum difference."
            ],
            INC + """int minSubsetSumDifference(const vector<int>& arr, int n) {
    int totSum = accumulate(arr.begin(), arr.end(), 0);
    vector<bool> prev(totSum + 1, false);
    prev[0] = true;
    if (arr[0] <= totSum) prev[arr[0]] = true;
    for (int i = 1; i < n; i++) {
        vector<bool> cur(totSum + 1, false);
        cur[0] = true;
        for (int s = 1; s <= totSum; s++) {
            bool notTaken = prev[s];
            bool taken = (arr[i] <= s) ? prev[s - arr[i]] : false;
            cur[s] = notTaken || taken;
        }
        prev = cur;
    }
    int mini = INT_MAX;
    for (int s = 0; s <= totSum / 2; s++) {
        if (prev[s]) mini = min(mini, totSum - 2 * s);
    }
    return mini;
}

int main() {
    vector<int> arr = {1, 2, 3, 4};
    cout << minSubsetSumDifference(arr, arr.size()) << "\\n";
    return 0;
}
""",
            "0",
            make_trace(
                "d3",
                "1D Reachability Check",
                ["totSum", "Closest s <= 5", "Min Diff"],
                [["10", "5", "0"]],
            ),
            "O(N * totSum)",
            "O(totSum)",
            "Only one boolean row kept at a time.",
            "Only handles non-negative integers (arrays with negative numbers require offset or meet-in-the-middle).",
            vis="dp",
        ),
    ],
    key="Subset Sum's final row exposes ALL achievable subset sums `s`, directly giving `min |totSum - 2*s|`.",
    clues=["Partition into two subsets minimizing sum difference", "Derived directly from Subset Sum final row"],
    mistakes=["Calling Subset Sum DP assuming `s = totSum / 2` works alone without checking nearby achievable sums"],
    edges=["Single element `[8]` -> `{8}, {}` -> diff `8`", "Array with zeros"],
    tip="Notice `dp[n - 1][0..totSum/2]` is already built for you as a free byproduct of running Subset Sum up to `totSum / 2`!",
    one="Compute achievable sums in `dp[0..totSum/2]` via DP-14 and return minimum `totSum - 2 * s`.",
)

# #387 Count Subsets with Sum K (DP-17)
problems[387] = std_problem(
    387,
    subtopic="Subset Counting DP & Zero-Element Edge Case",
    patterns=["Count Subsets", "Zero-Safe Base Case", "Space Optimization"],
    stmt=(
        "Given an array `arr` of `n` non-negative integers and a target `K`, count the total number of subsets whose elements sum to `K`."
    ),
    inp="Integer array `arr` and target `K`.",
    out="Total subset count.",
    constraints="`1 <= n <= 10^3`; `0 <= arr[i], K <= 10^3`.",
    example="**Input**: `arr = [1, 2, 2, 3], K = 3`\n**Output**: `3` (`{1,2}`, `{1,2}`, `{3}`).",
    intuition=(
        "Unlike existence checks (`||`), counting adds ways (`take + notTake`). "
        "**Crucial edge case**: if `arr` contains `0`s (e.g., `[0, 0, 1], K = 1`), returning early on `target == 0` misses picking vs not picking trailing `0`s! Handling `ind == 0` alone handles both positive integers AND zeros accurately."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Zero-Safe Top-Down Memoization",
            "brute",
            True,
            "Evaluate base case only at `ind == 0` (`2` if `target == 0 && arr[0] == 0`, `1` if `target == 0 || target == arr[0]`, else `0`).",
            "Handles both strictly positive inputs and zero-containing inputs correctly.",
            [
                "Wait until `ind == 0`: return `2` if `target == 0 && arr[0] == 0`; `1` if `target == 0 || target == arr[0]`; else `0`.",
                "Sum `notTake = solve(ind - 1, target)` and conditional `take = solve(ind - 1, target - arr[ind])`."
            ],
            INC + """class Solution {
public:
    int solve(int ind, int target, const vector<int>& arr, vector<vector<int>>& dp) {
        if (ind == 0) {
            if (target == 0 && arr[0] == 0) return 2;
            if (target == 0 || target == arr[0]) return 1;
            return 0;
        }
        if (dp[ind][target] != -1) return dp[ind][target];
        int notTake = solve(ind - 1, target, arr, dp);
        int take = (arr[ind] <= target) ? solve(ind - 1, target - arr[ind], arr, dp) : 0;
        return dp[ind][target] = take + notTake;
    }

    int countSubsets(const vector<int>& arr, int K) {
        int n = arr.size();
        vector<vector<int>> dp(n, vector<int>(K + 1, -1));
        return solve(n - 1, K, arr, dp);
    }
};

int main() {
    vector<int> arr = {1, 2, 2, 3};
    Solution obj;
    cout << obj.countSubsets(arr, 3) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "Counts on [1, 2, 2, 3], K = 3",
                ["i", "val", "t=0", "t=1", "t=2", "t=3"],
                [
                    ["0", "1", "1", "1", "0", "0"],
                    ["1", "2", "1", "1", "1", "1"],
                    ["2", "2", "1", "1", "2", "2"],
                    ["3", "3", "1", "1", "2", "3"],
                ],
            ),
            "O(N * K)",
            "O(N * K) + O(N) stack",
            "Computes each `(ind, target)` count once.",
            "Uses `O(N * K)` memory.",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Zero-Safe Bottom-Up Tabulation",
            "better",
            True,
            "Initialize row `0` cleanly (`dp[0][0] = 2` if `arr[0] == 0` else `1`, plus `dp[0][arr[0]] = 1`) and fill `t = 0..K`.",
            "Avoids recursion stack and accurately counts zero subsets when looping `t` from `0`.",
            [
                "Set `dp[0][0] = (arr[0] == 0) ? 2 : 1;`.",
                "If `arr[0] != 0 && arr[0] <= K`, set `dp[0][arr[0]] = 1`.",
                "Loop `i = 1..n-1, t = 0..K`: `dp[i][t] = notTake + take`."
            ],
            INC + """class Solution {
public:
    int countSubsets(const vector<int>& arr, int K) {
        int n = arr.size();
        vector<vector<int>> dp(n, vector<int>(K + 1, 0));
        dp[0][0] = (arr[0] == 0) ? 2 : 1;
        if (arr[0] != 0 && arr[0] <= K) dp[0][arr[0]] = 1;
        for (int i = 1; i < n; i++) {
            for (int t = 0; t <= K; t++) {
                int notTake = dp[i - 1][t];
                int take = (arr[i] <= t) ? dp[i - 1][t - arr[i]] : 0;
                dp[i][t] = take + notTake;
            }
        }
        return dp[n - 1][K];
    }
};

int main() {
    vector<int> arr = {1, 2, 2, 3};
    Solution obj;
    cout << obj.countSubsets(arr, 3) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d2",
                "Tabulation Count dp[i][t]",
                ["i", "t = 0", "t = 3"],
                [["0", "1", "0"], ["1", "1", "1"], ["2", "1", "2"], ["3", "1", "3"]],
            ),
            "O(N * K)",
            "O(N * K)",
            "Processes `(N * (K + 1))` entries bottom-up.",
            "Large counts beyond `2^31 - 1` would require modulo `10^9 + 7`.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "1D Backward Space Optimization",
            "optimal",
            True,
            "Initialize `dp(K + 1, 0)` with `dp[0] = 1` and `dp[arr[0]]++` (if `<= K`), then sweep `t` backward `K -> arr[i]` for remaining elements.",
            "Note why `dp[arr[0]]++` works even for `arr[0] == 0` (`dp[0]` becomes `2`!) and why reverse loop `K -> arr[i]` updates `dp[t]` safely even when `arr[i] == 0`!",
            [
                "Set `dp[0] = 1` and if `arr[0] <= K`, increment `dp[arr[0]]++`.",
                "For `i = 1..n-1`, iterate `t` from `K` down to `arr[i]` adding `dp[t - arr[i]]`."
            ],
            INC + """class Solution {
public:
    int countSubsets(const vector<int>& arr, int K) {
        vector<int> dp(K + 1, 0);
        dp[0] = 1;
        if (arr[0] <= K) dp[arr[0]]++;
        for (int i = 1; i < (int)arr.size(); i++) {
            for (int t = K; t >= arr[i]; t--) dp[t] += dp[t - arr[i]];
        }
        return dp[K];
    }
};

int main() {
    vector<int> arr = {1, 2, 2, 3};
    Solution obj;
    cout << obj.countSubsets(arr, 3) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d3",
                "1D Backward Accumulation on [1, 2, 2, 3]",
                ["Element", "dp[0..3] after pass"],
                [["init + 1", "[1, 1, 0, 0]"], ["+ 2", "[1, 1, 1, 1]"], ["+ 2", "[1, 1, 2, 2]"], ["+ 3", "[1, 1, 2, 3]"]],
            ),
            "O(N * K)",
            "O(K)",
            "Notice `t = K..0` backward also doubles counts cleanly when `arr[i] == 0` (`dp[t] += dp[t]` doubles every reachable count!).",
            "Assumes non-negative numbers.",
            tricky="In 1D DP, `dp[0] = 1; if (arr[0] <= K) dp[arr[0]]++;` plus reverse loop naturally supports `0`s—whereas PDF Memo/Tabulation early `if (target == 0) return 1;` fails on `0`s!",
            vis="dp",
        ),
    ],
    key="Count ways via `take + notTake`; handle `ind == 0` cleanly (without early `target == 0` shortcut) whenever `0` can exist.",
    clues=["Count subsets with exact sum K", "Zero elements double empty/target ways"],
    mistakes=["Returning `1` early on `target == 0` in memoization when trailing `0` elements exist", "Setting `dp[0][0] = 1` instead of `2` when `arr[0] == 0`"],
    edges=["`arr = [0, 0, 1], K = 1` -> `4` ways", "`K = 0` -> `2^(num zeros)`"],
    tip="Wait until `ind == 0` in top-down DP whenever `arr` may hold `0`s, or sort non-zeros first.",
    one="Sum `notTake + take` ways with zero-safe `ind == 0` initialization and backward 1D rolling sweep.",
    corrections=[
        "Source PDF Memoization (`if (target == 0) return 1;`) and Tabulation (`dp[0][arr[0]] = 1`) fail if `arr` contains `0`s (compare `#391` Target Sum which gets `ind == 0` right). Updated Approaches 1 & 2 to be zero-safe cleanly."
    ],
)

# #388 Count Partitions with Given Difference (DP-18)
problems[388] = std_problem(
    388,
    subtopic="Subset Count Algebra Reduction",
    patterns=["Count Subsets Reduction", "Parity & Bounds Pruning", "1D DP"],
    stmt=(
        "Given an array `arr` of `N` integers and non-negative difference `D`, count the number of partitions into two subsets `S1` and `S2` such that `sum(S1) - sum(S2) == D` (`S1 >= S2`)."
    ),
    inp="Vector `arr` and difference `D`.",
    out="Number of valid partitions.",
    constraints="`1 <= N <= 10^3`; `0 <= arr[i], D <= 10^3`.",
    example="**Input**: `arr = [1, 1, 2, 3], D = 1`\n**Output**: `3` (`{1,1,2}`, first `{1,3}`, second `{1,3}`).",
    intuition=(
        "Algebraically, `S1 + S2 = totalSum` and `S1 - S2 = D`. Adding gives `S1 = (totalSum + D) / 2` (or subtracting gives `S2 = (totalSum - D) / 2`). "
        "Whenever `totalSum + D` is even and `D <= totalSum`, the problem equals **Count Subsets with Sum `target`** (DP-17)!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Algebraic Reduction + Zero-Safe 1D DP",
            "optimal",
            True,
            "Prune if `D > totalSum` or `(totalSum + D) % 2 != 0`, otherwise count subsets summing to `(totalSum + D) / 2`.",
            "Linear auxiliary space `O(target)` and zero recursion stack.",
            [
                "Compute `totalSum`.",
                "If `d < 0` or `d > totalSum` or `(totalSum + d) % 2 != 0`, return `0`.",
                "Let `target = (totalSum + d) / 2`; initialize `dp[0] = 1` and `dp[arr[0]] += 1` (if `<= target`).",
                "Sweep `i = 1..n-1` computing `curr[sum] = dp[sum] + dp[sum - arr[i]]` across `sum = 0..target`."
            ],
            INC + """class Solution {
public:
    int countPartitions(const vector<int>& arr, int d) {
        int totalSum = accumulate(arr.begin(), arr.end(), 0);
        if (d < 0 || d > totalSum || (totalSum + d) % 2 != 0) return 0;
        int target = (totalSum + d) / 2;
        int n = arr.size();
        vector<int> dp(target + 1, 0);
        dp[0] = 1;
        if (arr[0] <= target) dp[arr[0]] += 1;
        for (int i = 1; i < n; i++) {
            vector<int> curr(target + 1, 0);
            for (int sum = 0; sum <= target; sum++) {
                int notTake = dp[sum];
                int take = (arr[i] <= sum) ? dp[sum - arr[i]] : 0;
                curr[sum] = take + notTake;
            }
            dp = curr;
        }
        return dp[target];
    }
};

int main() {
    Solution sol;
    vector<int> arr = {1, 1, 2, 3};
    cout << sol.countPartitions(arr, 1) << "\\n";
    return 0;
}
""",
            "3",
            make_trace(
                "d1",
                "Partition Count for [1,1,2,3], D=1 -> target=4",
                ["i (val)", "dp[0..4]"],
                [
                    ["0 (1)", "[1, 1, 0, 0, 0]"],
                    ["1 (1)", "[1, 2, 1, 0, 0]"],
                    ["2 (2)", "[1, 2, 2, 2, 1]"],
                    ["3 (3)", "[1, 2, 2, 3, 3] -> 3"],
                ],
            ),
            "O(N * K) where K = (totalSum + D) / 2",
            "O(K)",
            "Each item computes `target + 1` states using previous row `dp`.",
            "Use `modulo 10^9 + 7` for larger array sizes (`N > 30`).",
            tricky="Note PDF wrote `curr[0] = 1;` explicitly before `sum = 0`, which was immediately overwritten cleanly by `sum = 0` loop (`dp[0] + take` handles `arr[i] == 0` doubling too!).",
            vis="dp",
        )
    ],
    key="Transform `S1 - S2 = D` and `S1 + S2 = totalSum` into Count Subsets summing to `(totalSum + D) / 2` (equivalently `(totalSum - D) / 2`).",
    clues=["Two subset difference `S1 - S2 == D`", "Derived from Count Subsets DP-17"],
    mistakes=["Missing odd sum check `(totalSum + d) % 2 != 0`", "Setting `curr[0] = 1` unconditionally while skipping `sum = 0` when `arr` has zeros"],
    edges=["`D > totalSum -> 0`", "Arrays containing `0`s handled cleanly by looping `sum = 0..target`"],
    tip="Notice counting `S2 = (totalSum - D) / 2` runs faster because the DP table width is smaller!",
    one="Prune invalid parity/bounds, then count subsets summing to `(totalSum + D) / 2` in `O(K)` space.",
)

# #389 Assign Cookies
problems[389] = std_problem(
    389,
    subtopic="DP vs Greedy Two-Pointer Comparison",
    patterns=["Sort + Greedy Two Pointers", "2D Matching DP"],
    stmt=(
        "A teacher distributes cookies to students where each student gets at most one cookie. "
        "`student[i]` is the minimum size student `i` needs, and `cookie[j]` is cookie `j`'s size (`cookie[j] >= student[i]` satisfies student `i`). Maximize the number of satisfied students."
    ),
    inp="Vectors `student` (size `n`) and `cookie` (size `m`).",
    out="Maximum number of satisfied students.",
    constraints="`1 <= n, m <= 3 * 10^4`.",
    example="**Input**: `student = [1, 2, 3], cookie = [1, 1]`\n**Output**: `1`",
    intuition=(
        "Although you can formulate sorted subsequence matching as 2D DP `(i, j)` (skip cookie vs match cookie), sorting both arrays reveals the greedy property: "
        "always assign the **smallest sufficient cookie** to the **least greedy student**, saving larger cookies for greedier students (`O(n log n + m log m)` outperforms `O(n * m)` DP!)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Top-Down Memoization (After Sorting)",
            "brute",
            True,
            "Sort both arrays, then try assigning or skipping cookie `j` for student `i` with `dp[i][j]` caching.",
            "Demonstrates DP baseline on matching before proving Greedy collapses the state space.",
            [
                "Sort `student` and `cookie`.",
                "Recurse `solve(i, j)` maximizing `skip = solve(i, j+1)` and `take = 1 + solve(i+1, j+1)` when `cookie[j] >= student[i]`."
            ],
            INC + """class Solution {
    int solve(int i, int j, const vector<int>& student, const vector<int>& cookie, vector<vector<int>>& dp) {
        if (i == (int)student.size() || j == (int)cookie.size()) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int skip = solve(i, j + 1, student, cookie, dp);
        int take = (cookie[j] >= student[i]) ? 1 + solve(i + 1, j + 1, student, cookie, dp) : 0;
        return dp[i][j] = max(skip, take);
    }
public:
    int findContentChildren(vector<int>& student, vector<int>& cookie) {
        sort(student.begin(), student.end());
        sort(cookie.begin(), cookie.end());
        vector<vector<int>> dp(student.size(), vector<int>(cookie.size(), -1));
        return solve(0, 0, student, cookie, dp);
    }
};

int main() {
    vector<int> s{1, 2, 3}, c{1, 1};
    Solution obj;
    cout << obj.findContentChildren(s, c) << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d1",
                "Sorted Matching States",
                ["(i, j)", "cookie >= student?", "skip", "take", "dp[i][j]"],
                [["(0, 0)", "1 >= 1 (yes)", "1", "1", "1"], ["(1, 1)", "1 >= 2 (no)", "0", "0", "0"]],
            ),
            "O(n * m)",
            "O(n * m) + stack",
            "Solves every `(student, cookie)` pair.",
            "Memory limit exceeded if `n, m = 30000` (`9 * 10^8` cells).",
            vis="dp",
        ),
        ap_obj(
            "a2",
            "Bottom-Up Tabulation",
            "better",
            True,
            "Tabulate `(i, j)` backward from `(n - 1, m - 1)` to `(0, 0)`.",
            "Eliminates recursion.",
            [
                "Sort `student` and `cookie`.",
                "Fill `dp[i][j] = max(dp[i][j+1], (cookie[j] >= student[i] ? 1 + dp[i+1][j+1] : 0))`."
            ],
            INC + """class Solution {
public:
    int findContentChildren(vector<int>& student, vector<int>& cookie) {
        sort(student.begin(), student.end());
        sort(cookie.begin(), cookie.end());
        int n = student.size(), m = cookie.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = n - 1; i >= 0; i--) {
            for (int j = m - 1; j >= 0; j--) {
                int skip = dp[i][j + 1];
                int take = (cookie[j] >= student[i]) ? 1 + dp[i + 1][j + 1] : 0;
                dp[i][j] = max(skip, take);
            }
        }
        return dp[0][0];
    }
};

int main() {
    vector<int> s{1, 2}, c{1, 2, 3};
    Solution obj;
    cout << obj.findContentChildren(s, c) << "\\n";
    return 0;
}
""",
            "2",
            make_trace(
                "d2",
                "Tabulation on [1,2], [1,2,3]",
                ["i \\ j", "0", "1", "2"],
                [["0", "2", "2", "1"], ["1", "1", "1", "1"]],
            ),
            "O(n * m)",
            "O(n * m)",
            "Nested quadratic loops.",
            "Unnecessarily slow compared to greedy two-pointer.",
            vis="dp",
        ),
        ap_obj(
            "a3",
            "Optimal Sort + Greedy Two Pointers",
            "optimal",
            True,
            "Sort both arrays ascending, then match each cookie `j` to current student `i` greedily (`if cookie[j] >= student[i] -> i++`, always `j++`).",
            "Eliminates DP table entirely: `O(n log n + m log m)` time and `O(1)` auxiliary space!",
            [
                "Sort `student` and `cookie` ascending.",
                "Maintain `i = 0` (student) and `j = 0` (cookie).",
                "While both within bounds: if `cookie[j] >= student[i]` advance `i++`; always advance `j++`.",
                "Return `i` (number of satisfied students)."
            ],
            INC + """class Solution {
public:
    int findContentChildren(vector<int>& student, vector<int>& cookie) {
        sort(student.begin(), student.end());
        sort(cookie.begin(), cookie.end());
        int i = 0, j = 0;
        while (i < (int)student.size() && j < (int)cookie.size()) {
            if (cookie[j] >= student[i]) i++;
            j++;
        }
        return i;
    }
};

int main() {
    vector<int> s{1, 2, 3}, c{1, 1};
    Solution obj;
    cout << obj.findContentChildren(s, c) << "\\n";
    return 0;
}
""",
            "1",
            make_trace(
                "d3",
                "Greedy Two-Pointer Scan",
                ["j (cookie[j])", "i (student[i])", "Assigned?", "i after step"],
                [
                    ["0 (1)", "0 (1)", "yes", "1"],
                    ["1 (1)", "1 (2)", "no (too small)", "1 -> returns 1"],
                ],
            ),
            "O(n log n + m log m)",
            "O(1) (excluding sort stack)",
            "Each array traversed once after sorting.",
            "Requires monotonic sort order first.",
            tricky="Greedy strictly dominates DP (`n, m <= 3 * 10^4` passes easily vs quadratic TLE/MLE).",
            vis="dp",
        ),
    ],
    key="DP highlights why Greedy works here: after sorting, satisfying the least greedy student with the smallest valid cookie is always safe.",
    clues=["One-to-one monotone assignment", "Maximize satisfied students"],
    mistakes=["Running `O(n*m)` DP for `n = 30000`", "Advancing student pointer when cookie is too small"],
    edges=["Zero cookies -> `0`", "More students than cookies -> stops at `m`"],
    tip="Whenever sorting collapses pick/skip choices to a strict monotonic condition, replace `O(n*m)` DP with `O(n log n)` two pointers.",
    one="Sort both arrays and greedily match smallest valid cookies to least-demanding students.",
)
