from dsa_gen_helpers import INC, ap_obj, finalize_chapter, make_trace, std_problem


def build_greedy():
    # #254 Assign Cookies
    c254_dp = INC + """int assignCookiesDP(vector<int> g, vector<int> s) {
    sort(g.begin(), g.end());
    sort(s.begin(), s.end());
    int n = (int)g.size(), m = (int)s.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
    for (int i = n - 1; i >= 0; i--) {
        for (int j = m - 1; j >= 0; j--) {
            int skip = dp[i][j + 1];
            int take = (s[j] >= g[i]) ? 1 + dp[i + 1][j + 1] : 0;
            dp[i][j] = max(skip, take);
        }
    }
    return dp[0][0];
}

int main() {
    cout << assignCookiesDP({1, 2}, {1, 2, 3}) << "\\n";
    return 0;
}"""
    c254_o = INC + """int findContentChildren(vector<int> student, vector<int> cookie) {
    sort(student.begin(), student.end());
    sort(cookie.begin(), cookie.end());
    int i = 0, j = 0;
    while (i < (int)student.size() && j < (int)cookie.size()) {
        if (cookie[j] >= student[i]) i++;
        j++;
    }
    return i;
}

int main() {
    cout << findContentChildren({1, 2, 3}, {1, 1}) << "\\n";
    cout << findContentChildren({1, 2}, {1, 2, 3}) << "\\n";
    return 0;
}"""
    std_problem(
        254, "Two-Pointer Greedy Matching", ["Sort + Smallest-Sufficient Match"],
        "Given greed factors `student[]` and cookie sizes `cookie[]` (at most 1 cookie per student, valid iff `cookie[j] >= student[i]`), maximize the number of satisfied students.",
        "Arrays `student` and `cookie`.", "Maximum satisfied students.",
        ["Sort both ascending: always feed the *least greedy* child with the *smallest cookie that still satisfies them* so larger cookies stay saved for greedier children!"],
        "`{1,2,3}, {1,1} -> 1`; `{1,2}, {1,2,3} -> 2`.",
        ["2D DP explores skip/take over `(i, j)` in `O(N*M)` time/space, whereas Greedy Exchange Argument proves sorting both arrays and matching smallest sufficient cookie takes `O(N log N + M log M)` time and `O(1)` space!"],
        [
            ap_obj("a1", "Bottom-Up DP (`dp[i][j]`)", "brute", True, "Compute optimal matching via 2D `skip`/`take` recurrence after sorting.",
                   "Considers every valid bipartite assignment.", ["Sort arrays, fill `dp[i][j]` bottom-up."],
                   c254_dp, "2", make_trace("p254-a1-d1", "g=[1,2], s=[1,2,3]", ["dp[0][0]"], [["max(skip, 1+dp[1][1]) = 2"]]),
                   "O(N * M)", "O(N * M)", "Materializes 2D DP table.", "Unnecessary quadratic space/time.", stl=["sort"], vis="array"),
            ap_obj("a2", "Two-Pointer Sorted Greedy (`O(N log N + M log M)`)", "optimal", True, "Sort both arrays ascending; match `cookie[j] >= student[i]` advancing `i++` on match and `j++` always.",
                   "Saving larger cookies can never hurt future greedier students (exchange argument).",
                   ["Sort `student` and `cookie`.", "Walk `j = 0..m-1`: increment `i` whenever `cookie[j] >= student[i]`.", "Return `i`."],
                   c254_o, "1\n2",
                   make_trace("p254-a2-d1", "student=[1,2,3], cookie=[1,1]", ["i (stud)", "j (cook)", "Satisfies?", "Action"], [
                       ["0 (1)", "0 (1)", "1 >= 1 Yes", "i=1, j=1"],
                       ["1 (2)", "1 (1)", "1 >= 2 No", "j=2 -> stop, return i=1"],
                   ]), "O(N log N + M log M)", "O(1) aux", "Sorting dominates; two-pointer pass is `O(N + M)`.", "Requires sorting.", stl=["sort"], vis="array"),
        ],
        "Sort both arrays ascending and assign the smallest cookie `>= student[i]` using two pointers.",
        "Maximize satisfied children with resource constraints.",
        ["Matching largest cookie to largest child *backwards* when extra small cookies exist works too, just stay consistent on direction."],
        ["Empty cookies -> 0", "All cookies smaller than min greed -> 0"],
        "Always mention the exchange argument: swapping a bigger cookie down to a small child can only help remaining children.",
        "Sort both arrays ascending + two pointers advancing `i` when `cookie[j] >= student[i]`.",
        [], [259]
    )

    # #255 Fractional Knapsack Problem
    c255 = INC + """struct Item {
    int value, weight;
};

double fractionalKnapsack(int W, vector<Item> items) {
    sort(items.begin(), items.end(), [](const Item& a, const Item& b) {
        return (long long)a.value * b.weight > (long long)b.value * a.weight;
    });
    int curWeight = 0;
    double finalValue = 0.0;
    for (const auto& it : items) {
        if (curWeight + it.weight <= W) {
            curWeight += it.weight;
            finalValue += it.value;
        } else {
            int rem = W - curWeight;
            if (it.weight > 0) finalValue += (it.value / (double)it.weight) * rem;
            break;
        }
    }
    return finalValue;
}

int main() {
    cout << fixed << setprecision(6) << fractionalKnapsack(50, {{100, 20}, {60, 10}, {120, 30}}) << "\\n";
    return 0;
}"""
    std_problem(
        255, "Ratio Sorting Greedy", ["Value/Weight Density Sort"],
        "Given `N` items `(value, weight)` and knapsack capacity `W` where fractions of items may be taken, maximize total value.",
        "Capacity `W` and item list.", "Maximum achievable value (to 6 decimal places).",
        ["Fractional splitting makes Greedy **exact** (whereas 0/1 Knapsack without splitting requires DP!)", "Cross-multiply `(long long)a.value * b.weight > (long long)b.value * a.weight` to compare ratios with zero floating-point precision loss!"],
        "`W = 50`, `{{100,20},{60,10},{120,30}}` -> `240.000000` (`60 + 100 + 2/3*120`).",
        ["Compute value density `value / weight` and take items in descending ratio order greedily until capacity `W` runs out, taking a fraction of the last item if needed."],
        [ap_obj("a1", "Descending Value/Weight Density Greedy", "optimal", True, "Sort descending by `value / weight` via exact 64-bit cross-multiplication and pack greedily.",
                "Every unit of capacity filled with maximum remaining density strictly maximizes value.",
                ["Sort descending by `a.val * b.wt > b.val * a.wt`.", "Take full item while fitting, otherwise take proportional `(val / (double)wt) * remain` and break."],
                c255, "240.000000",
                make_trace("p255-d1", "W=50", ["Item (v,w)", "Ratio", "Taken w", "Value Added"], [
                    ["(60, 10)", 6.0, "10 (rem 40)", 60.0],
                    ["(100, 20)", 5.0, "20 (rem 20)", 160.0],
                    ["(120, 30)", 4.0, "20/30 fraction", "240.0 (full!)"],
                ]), "O(N log N)", "O(1) aux", "Sorting items by ratio dominates linear packing.", "Fails for indivisible 0/1 Knapsack (needs DP!).", stl=["sort"], vis="array")],
        "Sort descending by `value / weight` (use cross-product `1LL*a.v*b.w > 1LL*b.v*a.w`!) and pack greedily.",
        "Fractional Knapsack in O(N log N).",
        ["Applying this greedy ratio rule to **0/1 Knapsack** (`W=50, items={(60,10),(100,20),(120,30)}`: greedy takes `10+20=160` missing `20+30=220`!).", "Using C99 VLA `Item arr[n]`."],
        ["W == 0 -> 0.0", "Exact integer cross-multiplication avoids float division rounding issues"],
        "Always explain WHY Fractional Knapsack is Greedy while 0/1 Knapsack is DP (divisibility prevents leftover dead capacity).",
        "Sort descending by `value / weight` cross-product and take fractions on last fit.",
        ["Replaced VLA `Item arr[n]` + stray `/comp(...)` typo with `std::vector<Item>` and exact 64-bit cross-multiplication comparator."], [405]
    )

    # #256 Find Minimum Number of Coins
    c256 = INC + """vector<int> minIndianCoins(int V) {
    static const int coins[] = {1, 2, 5, 10, 20, 50, 100, 500, 1000};
    vector<int> ans;
    for (int i = 8; i >= 0; i--) {
        while (V >= coins[i]) {
            V -= coins[i];
            ans.push_back(coins[i]);
        }
    }
    return ans;
}

int main() {
    auto r1 = minIndianCoins(121);
    cout << r1.size() << ": ";
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = minIndianCoins(70);
    cout << r2.size() << ": ";
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        256, "Canonical Coin Change Greedy", ["Largest-Denomination-First Greedy"],
        "Given amount `V` and canonical Indian currency denominations `{1, 2, 5, 10, 20, 50, 100, 500, 1000}`, find the minimum number of coins/notes summing to `V`.",
        "Non-negative integer `V`.", "Count and list of coins used.",
        ["Greedy works ONLY for *canonical* coin systems (like INR/USD)! For arbitrary coin sets like `{1, 3, 4}` with `V = 6`, greedy picks `4+1+1 = 3` whereas DP finds `3+3 = 2`!"],
        "`V = 121 -> 3: 100 20 1`; `V = 70 -> 2: 50 20`.",
        ["Because Indian currency denominations satisfy canonical greedy dominance, repeatedly taking the largest note `<= V` uses the minimum number of coins."],
        [ap_obj("a1", "Descending Canonical Denomination Greedy", "optimal", True, "Scan denominations from largest (`1000`) down to `1`, subtracting while `V >= coin`.",
                "Every canonical step reduces remaining `V` maximally; note using `V / coins[i]` computes counts in `O(9) = O(1)` even if `V = 10^9`.",
                ["Iterate `i = 8` down to `0`.", "While `V >= coins[i]`, append `coins[i]` and subtract `V -= coins[i]`."],
                c256, "3: 100 20 1\n2: 50 20",
                make_trace("p256-d1", "V = 121", ["coin", "V >= coin?", "Coins Used", "V left"], [
                    [100, "121 >= 100", "100", 21], [20, "21 >= 20", "100, 20", 1], [1, "1 >= 1", "100, 20, 1", 0],
                ]), "O(V / 1000 + 9) or O(1) if dividing `V / coins[i]`", "O(ans.size())", "Only 9 fixed denominations; `V / coins[i]` counts arbitrary `V` in O(1).", "Does NOT generalize to arbitrary coin arrays (use Coin Change DP #390!).", vis="array")],
        "Canonical coin systems allow largest-first greedy; arbitrary denominations MUST use Coin Change DP!",
        "Minimum coins for canonical currency.",
        ["Assuming greedy works on arbitrary coin denominations like `{1, 3, 4}, V = 6`."],
        ["V == 0 -> 0 coins", "Large V (dividing `V / coin` beats looping for `V = 10^9`)"],
        "Always draw `{1, 3, 4}, V = 6` immediately to explain why Coin Change on LeetCode 322 requires DP instead of greedy!",
        "Iterate canonical coins descending, taking largest fitting notes first.",
        [], [257, 390]
    )

    # #257 Lemonade Change
    c257 = INC + """bool lemonadeChange(const vector<int>& bills) {
    int five = 0, ten = 0;
    for (int bill : bills) {
        if (bill == 5) {
            five++;
        } else if (bill == 10) {
            if (five == 0) return false;
            five--;
            ten++;
        } else { // bill == 20: prefer giving 10 + 5 over 5 + 5 + 5!
            if (ten > 0 && five > 0) { ten--; five--; }
            else if (five >= 3) five -= 3;
            else return false;
        }
    }
    return true;
}

int main() {
    cout << boolalpha << lemonadeChange({5, 5, 5, 10, 20}) << "\\n";
    cout << boolalpha << lemonadeChange({5, 5, 10, 10, 20}) << "\\n";
    return 0;
}"""
    std_problem(
        257, "Canonical Coin Change Greedy", ["Preserve Flexible `$5` Bills"],
        "Each lemonade costs `$5` and customers pay sequentially with `$5`, `$10`, or `$20` bills starting from empty cash register. Determine whether exact change can be returned to every customer.",
        "Sequential array `bills` in `{5, 10, 20}`.", "`true` or `false`.",
        ["When returning `$15` change for a `$20` bill, ALWAYS prefer giving `1 x $10 + 1 x $5` instead of `3 x $5` because `$5` bills are strictly more versatile (they can make change for BOTH `$10` and `$20`, whereas `$10` only helps `$20`!)"],
        "`{5,5,5,10,20} -> true`; `{5,5,10,10,20} -> false`.",
        ["Track only `five` and `ten` bill counts (`$20` bills are never used as change). On `$10`, give `$5`; on `$20`, greedily preserve `$5`s by spending `$10 + $5` whenever available."],
        [ap_obj("a1", "Greedy Register Counter (`$5` / `$10`)", "optimal", True, "Maintain `five` and `ten`; on `$20`, spend `ten + five` before falling back to `3 * five`.",
                "Because `$5` is strictly more flexible than `$10` for future customers, hoarding `$5` dominates.",
                ["`5`: `five++`.", "`10`: need `five--`, `ten++`.", "`20`: if `ten > 0 && five > 0`, `ten--, five--`; else if `five >= 3`, `five -= 3`; else `false`."],
                c257, "true\nfalse",
                make_trace("p257-d1", "[5, 5, 5, 10, 20]", ["bill", "five", "ten", "Action"], [
                    ["5,5,5", 3, 0, "collect"], [10, 2, 1, "give 5"], [20, 1, 0, "give 10+5 -> true"],
                ]), "O(N)", "O(1)", "Single linear scan with two integer counters.", "Fixed denominations `{5, 10, 20}`.", vis="array")],
        "For `$20`, spend `$10 + $5` BEFORE `3 x $5` because `$5` bills can serve `$10` customers too.",
        "Sequential change simulation saving smaller flexible bills.",
        ["Giving `3 x $5` on `$20` first (fails `[5, 5, 5, 20, 10]`!) or trying to store `$20` count needlessly."],
        ["First customer pays 10 or 20 -> false immediately", "Empty bills -> true"],
        "Note why `twenty` doesn't even need a counter — `$20` is never given back as change for a `$5` item!",
        "Track `five` & `ten`; on `$20`, prioritize spending `ten + five` over `3 * five`.",
        [], [256]
    )

    # #258 Valid Parenthesis Checker (with '*')
    c258_b = INC + """bool validBruteRec(const string& s, int i, int open) {
    if (open < 0) return false;
    if (i == (int)s.size()) return open == 0;
    if (s[i] == '(') return validBruteRec(s, i + 1, open + 1);
    if (s[i] == ')') return validBruteRec(s, i + 1, open - 1);
    return validBruteRec(s, i + 1, open) ||
           validBruteRec(s, i + 1, open + 1) ||
           validBruteRec(s, i + 1, open - 1);
}

int main() {
    cout << (validBruteRec("(*))", 0, 0) ? "True" : "False") << "\\n";
    cout << (validBruteRec("*(()", 0, 0) ? "True" : "False") << "\\n";
    return 0;
}"""
    c258_o = INC + """bool checkValidString(const string& s) {
    int minOpen = 0, maxOpen = 0;
    for (char c : s) {
        if (c == '(') {
            minOpen++; maxOpen++;
        } else if (c == ')') {
            minOpen--; maxOpen--;
        } else { // '*'
            minOpen--; // as ')'
            maxOpen++; // as '('
        }
        if (maxOpen < 0) return false; // Even turning all '*' to '(' isn't enough!
        minOpen = max(minOpen, 0);     // Clamp invalid <0 branch (use '*' as empty instead)
    }
    return minOpen == 0;
}

int main() {
    cout << (checkValidString("(*))") ? "True" : "False") << "\\n";
    cout << (checkValidString("*(()") ? "True" : "False") << "\\n";
    cout << (checkValidString("(**(*))") ? "True" : "False") << "\\n";
    return 0;
}"""
    std_problem(
        258, "Interval / Range State Greedy", ["Open-Bracket Interval `[minOpen, maxOpen]`"],
        "Given string `s` of `'('`, `')'`, and wildcard `'*'` (which may become `'('`, `')'`, or `\"\"`), return whether `s` can form a valid balanced parentheses string.",
        "String `s` containing `(`, `)`, `*`.", "`True` or `False`.",
        ["Instead of branching `3^N` ways on `'*'`, maintain the contiguous interval `[minOpen, maxOpen]` of achievable valid open-parenthesis counts!", "If `maxOpen < 0`, return `false` immediately; always clamp `minOpen = max(0, minOpen)` (never commit `'*' -> ')'` when open count would turn negative!)"],
        "`\"(*))\" -> True`; `\"*(()\" -> False`; `\"(**(*))\" -> True`.",
        ["At every step, valid open-bracket counts always form a single contiguous integer interval `[minOpen, maxOpen]`.", "`'('` shifts both up by 1, `')'` shifts both down by 1, and `'*'` widens the interval `[minOpen - 1, maxOpen + 1]`. Clamping `minOpen >= 0` discards invalid negative paths while keeping `0 in [minOpen, maxOpen]` check exact at the end."],
        [
            ap_obj("a1", "3-Branch Recursion on `'*'` (`O(3^N)`)", "brute", True, "Branch on `\"\"`, `'('`, and `')'` whenever encountering `'*'`.",
                   "Explores all possible wildcard assignments.", ["Base: `open < 0 -> false`, `i == n -> open == 0`."],
                   c258_b, "True\nFalse", make_trace("p258-a1-d1", "\"(*))\"", ["branch", "Result"], [["*( -> '('", "True"]]),
                   "O(3^N)", "O(N)", "Exponential branching on wildcards.", "TLE when `N > 20`.", vis="array"),
            ap_obj("a2", "Greedy `[minOpen, maxOpen]` Range Tracking (`O(N), O(1)`)", "optimal", True, "Track `[minOpen, maxOpen]`; abort if `maxOpen < 0`, clamp `minOpen >= 0`, return `minOpen == 0`.",
                   "Because all achievable counts change by steps of `{-1, 0, +1}`, the reachable non-negative set is always a contiguous range `[minOpen, maxOpen]`.",
                   ["`'('`: `min++, max++`; `')'`: `min--, max--`; `'*'`: `min--, max++`.", "If `max < 0` return `false`; `min = max(min, 0)`.", "Return `min == 0`."],
                   c258_o, "True\nFalse\nTrue",
                   make_trace("p258-a2-d1", "s = \"(*))\"", ["char", "minOpen (clamped)", "maxOpen"], [
                       ["(", 1, 1], ["*", "max(0, 0) = 0", 2], [")", "max(-1, 0) = 0", 1], [")", "max(-1, 0) = 0", "0 -> minOpen==0 True!"],
                   ]), "O(N)", "O(1)", "Single linear scan with two integers.", "Check `maxOpen < 0` BEFORE returning at loop end!", vis="array"),
        ],
        "Track `[minOpen, maxOpen]`: `maxOpen < 0` fails immediately, clamp `minOpen = max(0, minOpen)`, check `minOpen == 0` at end.",
        "Balanced parentheses with `'*'` wildcards in O(1) space.",
        ["Forgetting `minOpen = max(minOpen, 0)` (allows negative count inside string to recover later with `'('` — e.g. `\")(\"` with `'*'` wouldn't catch unmatched `')'` prefix properly without clamping!).", "Checking `maxOpen < 0` ONLY at the end instead of inside the loop (misses `\")(\"`!)."],
        ["\")(\" -> false immediately at index 0 (`maxOpen = -1`)", "All stars `\"***\" -> true`"],
        "Always trace `\")(\"` (`maxOpen < 0` at index 0) AND `\"(**\"` (`minOpen = 0` at end) to prove both bounds!",
        "`[minOpen, maxOpen]` interval clamped at `0`, fail early if `maxOpen < 0`, finish `minOpen == 0`.",
        ["Replaced blocking `cin >> s` with self-contained verified test suite in `main()` and removed Hinglish comments."], [201]
    )

    # #259 N Meetings in One Room
    c259 = INC + """vector<int> maxMeetings(const vector<int>& start, const vector<int>& end) {
    int n = (int)start.size();
    vector<tuple<int, int, int>> meetings;
    meetings.reserve(n);
    for (int i = 0; i < n; i++) meetings.push_back({end[i], start[i], i + 1});
    sort(meetings.begin(), meetings.end());
    vector<int> order;
    int lastEnd = INT_MIN;
    for (const auto& [e, s, id] : meetings) {
        if (s > lastEnd) {
            order.push_back(id);
            lastEnd = e;
        }
    }
    return order;
}

int main() {
    auto res = maxMeetings({1, 3, 0, 5, 8, 5}, {2, 4, 5, 7, 9, 9});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        259, "Interval Scheduling", ["Earliest Finish Time Greedy"],
        "Given `N` meetings `(start[i], end[i])` sharing one conference room (strictly non-overlapping: next meeting starts strictly after `lastEnd`), find the maximum number of meetings and print their 1-based schedule order.",
        "Arrays `start` and `end`.", "1-based indices of scheduled meetings.",
        ["Activity Selection greedy theorem: ALWAYS pick the meeting that **ends earliest** (`end[i]` ascending) to leave maximum remaining timeline for future meetings!"],
        "`start={1,3,0,5,8,5}, end={2,4,5,7,9,9}` -> `1 2 4 5` (4 meetings).",
        ["Sorting by start time or duration fails on long early meetings or short overlapping bridges. Sorting by ascending finish time guarantees the earliest free slot for all remaining meetings."],
        [ap_obj("a1", "Sort by Earliest End Time (`O(N log N)`)", "optimal", True, "Sort `(end, start, 1-based id)` tuples ascending and greedily pick meetings with `start > lastEnd`.",
                "Exchange argument: replacing the first meeting with the earliest-ending one never reduces remaining capacity.",
                ["Build tuples `{end[i], start[i], i + 1}`.", "Sort ascending by finish time.", "Pick whenever `start > lastEnd` and update `lastEnd = end`."],
                c259, "1 2 4 5",
                make_trace("p259-d1", "Sorted by end", ["(start, end, id)", "lastEnd", "Pick?"], [
                    ["(1, 2, id 1)", "-inf", "1 > -inf -> pick 1, lastEnd=2"],
                    ["(3, 4, id 2)", 2, "3 > 2 -> pick 2, lastEnd=4"],
                    ["(0, 5, id 3)", 4, "0 <= 4 -> skip"],
                    ["(5, 7, id 4)", 4, "5 > 4 -> pick 4, lastEnd=7"],
                    ["(8, 9, id 5)", 7, "8 > 7 -> pick 5, lastEnd=9"],
                ]), "O(N log N)", "O(N)", "Sorting `(end, start, id)` dominates linear scan.", "Check whether start == lastEnd is allowed (GFG N-Meetings disallows `==`; LC Non-overlapping Intervals allows `==`).", stl=["sort"], vis="array")],
        "Sort by ascending **end time** and greedily take meetings with `start > lastEnd`.",
        "Maximum non-overlapping activities in 1 room.",
        ["Sorting by *start time* or *shortest duration* (both counterexamples exist!) or initializing `lastEnd = -1` when negative timestamps could appear (`INT_MIN` is safer)."],
        ["All overlapping -> 1 meeting", "Adjacent `end == nextStart` (check problem strict vs inclusive inequality!)"],
        "Contrast N Meetings (`>` strict, pick earliest end) vs Non-overlapping Intervals (`>=` allowed, remove `start < prevEnd` #269)!",
        "Sort by end time ascending, pick `start > lastEnd`.",
        ["Initialized `lastEnd = INT_MIN` cleanly (handles timestamp 0 or negative starts) and removed trailing space."], [269]
    )

    # #260 Jump Game - I
    c260 = INC + """bool canJump(const vector<int>& nums) {
    int n = (int)nums.size(), maxReach = 0;
    for (int i = 0; i < n; i++) {
        if (i > maxReach) return false;
        maxReach = max(maxReach, i + nums[i]);
        if (maxReach >= n - 1) return true;
    }
    return true;
}

int main() {
    cout << (canJump({2, 3, 1, 0, 4}) ? "True" : "False") << "\\n";
    cout << (canJump({3, 2, 1, 0, 4}) ? "True" : "False") << "\\n";
    return 0;
}"""
    std_problem(
        260, "Greedy Reach Horizon", ["Farthest Reachable Index"],
        "Starting at index `0` of `nums` where `nums[i]` is max forward jump length from `i`, determine whether index `n - 1` is reachable.",
        "Non-negative integer array `nums`.", "`True` or `False`.",
        ["If index `i` itself exceeds `maxReach`, no prior element could step to or past `i` -> stuck (`return false`)!"],
        "`{2,3,1,0,4} -> True`; `{3,2,1,0,4} -> False`.",
        ["Maintain the single farthest index `maxReach` attainable from `0..i-1`. Walk left to right: if `i > maxReach` return `false`, otherwise expand `maxReach = max(maxReach, i + nums[i])`."],
        [ap_obj("a1", "Linear Farthest-Horizon Scan (`O(N), O(1)`)", "optimal", True, "Track `maxReach`; return `false` if `i > maxReach`, update `max(maxReach, i + nums[i])`.",
                "Every index `0..maxReach` is reachable, so reachability is fully captured by the prefix maximum.",
                ["Init `maxReach = 0`.", "Loop `i = 0..n-1`: if `i > maxReach` return `false`; update `maxReach`; early exit if `maxReach >= n - 1`."],
                c260, "True\nFalse",
                make_trace("p260-d1", "[3, 2, 1, 0, 4]", ["i", "nums[i]", "maxReach"], [
                    [0, 3, 3], [1, 2, 3], [2, 1, 3], [3, 0, 3], [4, 4, "4 > maxReach(3) -> False!"],
                ]), "O(N)", "O(1)", "Single linear scan with constant state.", "Early break when `maxReach >= n - 1` avoids trailing zero checks.", vis="array")],
        "Maintain `maxReach`: if `i > maxReach` return `false`; else `maxReach = max(maxReach, i + nums[i])`.",
        "Reachability of array end under max-step jumps.",
        ["Writing DP `O(N^2)` when a 4-line `O(N)` horizon variable suffices."],
        ["Single element `[0] -> True`", "Zero at index 0 `[0, 2] -> False`"],
        "Point out `[0]` (size 1): `i = 0 <= maxReach(0)` and loop finishes returning `True` cleanly!",
        "Walk `i`: fail if `i > maxReach`, expand `maxReach = max(maxReach, i + nums[i])`.",
        ["Added early exit `if (maxReach >= n - 1) return true;` cleanly."], [261]
    )

    # #261 Jump Game 2
    c261_b = INC + """int jumpRec(const vector<int>& nums, int pos) {
    int n = (int)nums.size();
    if (pos >= n - 1) return 0;
    int best = INT_MAX;
    for (int step = 1; step <= nums[pos]; step++) {
        int sub = jumpRec(nums, pos + step);
        if (sub != INT_MAX) best = min(best, 1 + sub);
    }
    return best;
}

int main() {
    cout << jumpRec({2, 3, 1, 1, 4}, 0) << "\\n";
    return 0;
}"""
    c261_dp = INC + """int jumpDP(const vector<int>& nums) {
    int n = (int)nums.size();
    vector<int> dp(n, INT_MAX);
    dp[0] = 0;
    for (int i = 0; i < n; i++) {
        if (dp[i] == INT_MAX) continue;
        for (int j = 1; j <= nums[i] && i + j < n; j++) {
            dp[i + j] = min(dp[i + j], dp[i] + 1);
        }
    }
    return dp[n - 1];
}

int main() {
    cout << jumpDP({2, 3, 1, 1, 4}) << "\\n";
    return 0;
}"""
    c261_o = INC + """int jumpMinGreedy(const vector<int>& nums) {
    int n = (int)nums.size();
    if (n <= 1) return 0;
    int jumps = 0, currentEnd = 0, farthest = 0;
    for (int i = 0; i < n - 1; i++) {
        farthest = max(farthest, i + nums[i]);
        if (i == currentEnd) {
            jumps++;
            currentEnd = farthest;
            if (currentEnd >= n - 1) break;
        }
    }
    return jumps;
}

int main() {
    cout << jumpMinGreedy({2, 3, 1, 1, 4}) << "\\n";
    cout << jumpMinGreedy({2, 3, 0, 1, 4}) << "\\n";
    cout << jumpMinGreedy({5}) << "\\n";
    return 0;
}"""
    std_problem(
        261, "Greedy Reach Horizon", ["Implicit BFS Level Window (`currentEnd`, `farthest`)"],
        "Given `nums` where index `n - 1` is reachable from `0`, return the **minimum** number of jumps needed to reach `n - 1`.",
        "Integer array `nums`.", "Minimum jump count.",
        ["Loop ONLY up to `i < n - 1` (if you stop ON `n - 1`, `i == currentEnd` triggers a false extra jump!)", "Greedy horizon acts like implicit BFS: `[l, currentEnd]` is the current jump distance level, and `farthest` is the end of the next jump level!"],
        "`{2,3,1,1,4} -> 2`; `{2,3,0,1,4} -> 2`; `{5} -> 0`.",
        ["Instead of exponential recursion or `O(N^2)` DP, view each jump as exploring an entire reachable BFS range `[0..currentEnd]`. Scanning through `currentEnd` tracks the farthest index `farthest` reachable in one more jump; upon hitting `i == currentEnd`, commit `jumps++, currentEnd = farthest`."],
        [
            ap_obj("a1", "Exponential Jump Recursion", "brute", True, "Try all `1..nums[pos]` jump sizes recursively and take minimum.",
                   "Explores entire decision tree.", ["Return `min(1 + jump(pos + step))`."],
                   c261_b, "2", make_trace("p261-a1-d1", "[2,3,1,1,4]", ["Path", "Jumps"], [["0 -> 1 -> 4", 2]]),
                   "O(2^N)", "O(N)", "Exponential calls without memoization.", "TLE for `N > 25`.", vis="array"),
            ap_obj("a2", "1D Tabulation DP (`dp[i]`)", "better", True, "Maintain `dp[i]` = min jumps to reach `i`, relaxing forward `i + 1..i + nums[i]`.",
                   "Guarantees shortest path over DAG.", ["Init `dp[0] = 0`, relax `dp[i + j] = min(..., dp[i] + 1)`."],
                   c261_dp, "2", make_trace("p261-a2-d1", "[2,3,1,1,4]", ["i", "Updated dp"], [[0, "dp[1]=1, dp[2]=1"], [1, "dp[4]=2"]]),
                   "O(N^2)", "O(N)", "Quadratic relaxations worst case.", "Too slow for `N = 10^4..10^5`.", vis="dp"),
            ap_obj("a3", "Greedy BFS-Level Window (`O(N), O(1)`)", "optimal", True, "Loop `i < n - 1` updating `farthest`; whenever `i == currentEnd`, advance level `jumps++, currentEnd = farthest`.",
                   "Equivalent to breadth-first shortest path levels on the implicit interval graph in `O(1)` space.",
                   ["Guard `n <= 1 -> 0`.", "Loop `i = 0..n-2`: update `farthest`; when `i == currentEnd`, `jumps++; currentEnd = farthest`."],
                   c261_o, "2\n2\n0",
                   make_trace("p261-a3-d1", "[2, 3, 1, 1, 4] (n=5)", ["i", "nums[i]", "farthest", "i==currentEnd?", "jumps"], [
                       [0, 2, 2, "0==0 -> currentEnd=2", 1],
                       [1, 3, 4, "no", 1],
                       [2, 1, 4, "2==2 -> currentEnd=4 (>=4 break!)", 2],
                   ]), "O(N)", "O(1)", "Single pass touching each index once.", "Check `i < n - 1` carefully (`n == 1` returns `0` cleanly).", vis="array"),
        ],
        "Loop `i = 0 .. n - 2` updating `farthest`; every time `i == currentEnd`, commit `jumps++, currentEnd = farthest` -> O(N), O(1).",
        "Minimum jumps to reach last index in O(N).",
        ["Looping `i < n` instead of `i < n - 1` (double-counts an extra jump if `currentEnd` lands right on `n - 1`!)."],
        ["Single element `[5] -> 0`", "Already past end (`currentEnd >= n - 1` break)"],
        "Explain the BFS-level intuition visually: `(l..currentEnd)` is distance `jumps`, and `farthest` builds distance `jumps + 1`!",
        "Scan `0..n-2`: expand `farthest`; on `i == currentEnd` commit jump & advance `currentEnd`.",
        ["Added `n <= 1` and `currentEnd >= n - 1` early-break guards cleanly."], [260]
    )

    # #262 Minimum number of platforms required for a railway
    c262_b = INC + """int minPlatformsBrute(const vector<int>& arr, const vector<int>& dep) {
    int n = (int)arr.size(), ans = 0;
    for (int i = 0; i < n; i++) {
        int count = 1;
        for (int j = i + 1; j < n; j++) {
            if ((arr[i] >= arr[j] && arr[i] <= dep[j]) || (arr[j] >= arr[i] && arr[j] <= dep[i])) {
                count++;
            }
        }
        ans = max(ans, count);
    }
    return ans;
}

int main() {
    cout << minPlatformsBrute({900, 945, 955, 1100, 1500, 1800}, {920, 1200, 1130, 1150, 1900, 2000}) << "\\n";
    return 0;
}"""
    c262_o = INC + """int minPlatforms(vector<int> arr, vector<int> dep) {
    int n = (int)arr.size();
    if (n == 0) return 0;
    sort(arr.begin(), arr.end());
    sort(dep.begin(), dep.end());
    int i = 1, j = 0, platforms = 1, maxPlatforms = 1;
    while (i < n && j < n) {
        if (arr[i] <= dep[j]) { // Equal arrival & departure needs separate platform!
            platforms++;
            i++;
        } else {
            platforms--;
            j++;
        }
        maxPlatforms = max(maxPlatforms, platforms);
    }
    return maxPlatforms;
}

int main() {
    cout << minPlatforms({900, 945, 955, 1100, 1500, 1800}, {920, 1200, 1130, 1150, 1900, 2000}) << "\\n";
    return 0;
}"""
    std_problem(
        262, "Sweep-Line / Two-Pointer Sorting", ["Sort Arrivals & Departures Separately"],
        "Given train arrival `arr[]` and departure `dep[]` times, compute the minimum number of railway platforms needed simultaneously (inclusive overlap: a train arriving at the exact same minute another departs needs a second platform).",
        "Arrays `arr` and `dep`.", "Minimum platform count.",
        ["Sort `arr[]` and `dep[]` **independently**! You don't care WHICH specific train leaves at `dep[j]` — only that ONE platform freed up before `arr[i]`!", "Use `arr[i] <= dep[j]` (`<=` increments first so same-minute arrival + departure requires 2 platforms)"],
        "`arr={900,945,955,1100,1500,1800}, dep={920,1200,1130,1150,1900,2000}` -> `3`.",
        ["Think of a chronological clock sweeping across all arrivals and departures: every arrival increments active platforms `+1` and every departure decrements `-1`. Sorting `arr` and `dep` separately lets two pointers advance chronologically in `O(N log N)` time and `O(1)` extra space."],
        [
            ap_obj("a1", "Pairwise Interval Overlap Count", "brute", True, "Note: counting pairwise overlaps for each `i` checks static intervals `(arr[i], dep[i])`.",
                   "Counts overlapping trains per anchor.", ["Check interval intersection per pair."],
                   c262_b, "3", make_trace("p262-a1-d1", "train 1 (945..1200)", ["Overlaps with"], [["955..1130 and 1100..1150 -> count 3"]]),
                   "O(N^2)", "O(1)", "Quadratic interval comparisons.", "Fails subtle non-pairwise-clique edge? Actually max clique in interval graph equals max point depth — still `O(N^2)` slow!", vis="array"),
            ap_obj("a2", "Two-Pointer Event Sweep (`sort arr`, `sort dep`)", "optimal", True, "Sort `arr` and `dep` independently; walk `i` and `j`, bumping `platforms++` when `arr[i] <= dep[j]`, else `platforms--`.",
                   "Maximum active count over sorted chronological arrival/departure events equals maximum overlapping trains.",
                   ["Guard `n == 0 -> 0`.", "Sort `arr` and `dep` ascending.", "While `i < n && j < n`: if `arr[i] <= dep[j]` `platforms++, i++`, else `platforms--, j++`; track `maxPlatforms`."],
                   c262_o, "3",
                   make_trace("p262-a2-d1", "sorted events", ["Time", "Event", "platforms", "maxPlatforms"], [
                       [900, "arr[0]", 1, 1],
                       [920, "dep[0] < 945", 0, 1],
                       ["945,955,1100", "arr[1],arr[2],arr[3] <= 1130", 3, 3],
                       ["1130..2000", "departures then arrivals", "<= 2", 3],
                   ]), "O(N log N)", "O(1) aux (O(N) if preserving inputs)", "Two sorts + linear pointer sweep.", "Confirm whether `arr == dep` is inclusive (`<=`) or exclusive (`<`) in problem statement.", stl=["sort"], vis="array"),
        ],
        "Sort `arr` and `dep` independently; sweep chronologically with `if (arr[i] <= dep[j]) platforms++; else platforms--;` -> O(N log N).",
        "Minimum simultaneous resources (platforms / meeting rooms II).",
        ["Trying to keep `(arr[i], dep[i])` paired up while sorting ONLY `arr` (you'd then need a Min-Heap of departures!), whereas sorting BOTH `arr` and `dep` independently eliminates the heap completely!", "Handling `n == 0` poorly (`platforms = 1` wrong for empty!)."],
        ["n == 0 -> 0", "arr[i] == dep[j] same timestamp -> needs 2 platforms (`<=`)"],
        "Highlight the exact equivalence to LeetCode 253 (Meeting Rooms II): two sorted pointers beats Min-Heap on auxiliary space (`O(1)` vs `O(N)`)!",
        "Sort arrivals and departures independently; two-pointer event sweep tracks peak overlap.",
        ["Note source Brute Force inner loop `j = i + 1` relies on an interval graph max-overlap property relative to `arr[i]`'s window, and added `n == 0 -> 0` guard in Optimal."], [259, 268]
    )

    # #263 Job Sequencing Problem
    c263 = INC + """struct Job {
    int id, dead, profit;
};

pair<int, int> jobScheduling(vector<Job> jobs) {
    if (jobs.empty()) return {0, 0};
    sort(jobs.begin(), jobs.end(), [](const Job& a, const Job& b) {
        return a.profit > b.profit;
    });
    int maxDead = 0;
    for (const auto& j : jobs) maxDead = max(maxDead, j.dead);
    vector<int> slot(maxDead + 1, -1);
    int cnt = 0, profit = 0;
    for (const auto& jb : jobs) {
        for (int t = jb.dead; t >= 1; t--) {
            if (slot[t] == -1) {
                slot[t] = jb.id;
                cnt++;
                profit += jb.profit;
                break;
            }
        }
    }
    return {cnt, profit};
}

int main() {
    auto r1 = jobScheduling({{1, 4, 20}, {2, 1, 10}, {3, 1, 40}, {4, 1, 30}});
    cout << r1.first << " " << r1.second << "\\n";
    auto r2 = jobScheduling({{1, 4, 20}, {2, 1, 10}, {3, 2, 40}, {4, 2, 30}});
    cout << r2.first << " " << r2.second << "\\n";
    return 0;
}"""
    std_problem(
        263, "Deadline Scheduling Greedy", ["Profit-Descending + Latest Free Slot"],
        "Given `N` unit-time jobs `(id, deadline, profit)`, schedule a subset of jobs (1 per time slot `1..deadline`) to maximize total profit; return `(jobsDone, maxProfit)`.",
        "List of `Job(id, dead, profit)`.", "Pair `(countJobs, totalProfit)`.",
        ["Take highest-profit jobs first, placing each in the **latest** free slot `<= deadline` so earlier slots `[1..t-1]` remain available for tighter-deadline jobs!", "Bonus DSU optimization: path-compressed Disjoint Set (`parent[t] = find(t - 1)`) eliminates the inner slot search for `O(N log N + N * alpha(D))`!"],
        "`{(1,4,20),(2,1,10),(3,1,40),(4,1,30)} -> 2 60`; `{(1,4,20),(2,1,10),(3,2,40),(4,2,30)} -> 3 90`.",
        ["Every unit job takes 1 slot. Greedily sort descending by `profit` and place each job as late as possible before its deadline (`t = dead` down to `1`), maximizing profit via matroid greedy."],
        [ap_obj("a1", "Sort by Profit Descending + Latest-Available Slot", "optimal", True, "Sort jobs by decreasing profit and place each in the largest free slot `t` in `[1..dead]`.",
                "Deferring each chosen job as late as possible strictly preserves flexibility for subsequent tight-deadline jobs.",
                ["Sort descending by `profit`.", "Allocate `slot(maxDead + 1, -1)`.", "For each job, walk `t = dead` down to `1`; occupy first `-1` slot and add profit."],
                c263, "2 60\n3 90",
                make_trace("p263-d1", "Sorted {(3,2,40), (4,2,30), (1,4,20), (2,1,10)}", ["Job", "Latest Free Slot", "Profit"], [
                    ["(3, dead=2, 40)", "slot 2", 40],
                    ["(4, dead=2, 30)", "slot 1", 70],
                    ["(1, dead=4, 20)", "slot 4", "90 (total 3 jobs)"],
                    ["(2, dead=1, 10)", "none", 90],
                ]), "O(N log N + N * maxDead)", "O(maxDead)", "Linear slot scan per job; Disjoint Set Union upgrades lookup to `O(alpha(D))`.", "Avoid non-standard VLAs `int slot[maxi + 1]` by using `vector<int>`.", stl=["sort"], vis="array")],
        "Sort descending by `profit` and assign each job to the **latest** empty slot `<= deadline` (DSU optimizes slot lookup!).",
        "Maximize profit of unit-time jobs with deadlines.",
        ["Placing jobs in the *earliest* slot `t = 1` first (blocks a deadline-1 job that arrives later!).", "Using GCC VLAs `int slot[maxi+1]; Job arr[n];` (fails `-pedantic`!)."],
        ["Empty jobs -> (0, 0)", "Large maxDead -> DSU slot compression"],
        "Mention Disjoint Set Union (`parent[slot] = find(slot - 1)`) — drops `O(N * maxDead)` to `O(N log N)` for `N = 10^5`!",
        "Sort profit descending; schedule each job in its latest available slot `<= deadline`.",
        ["Replaced both source C99 VLAs (`int slot[maxi+1]` and `Job arr[n]`) with `std::vector` cleanly."], [259]
    )

    # #264 Candy
    c264_2p = INC + """int candyTwoPass(const vector<int>& ratings) {
    int n = (int)ratings.size();
    vector<int> candies(n, 1);
    for (int i = 1; i < n; i++) {
        if (ratings[i] > ratings[i - 1]) candies[i] = candies[i - 1] + 1;
    }
    for (int i = n - 2; i >= 0; i--) {
        if (ratings[i] > ratings[i + 1]) candies[i] = max(candies[i], candies[i + 1] + 1);
    }
    return accumulate(candies.begin(), candies.end(), 0);
}

int main() {
    cout << candyTwoPass({1, 0, 5}) << "\\n";
    return 0;
}"""
    c264_o = INC + """int candySlope(const vector<int>& ratings) {
    int n = (int)ratings.size();
    int candies = n, i = 1;
    while (i < n) {
        if (ratings[i] == ratings[i - 1]) { i++; continue; }
        int peak = 0;
        while (i < n && ratings[i] > ratings[i - 1]) {
            peak++;
            candies += peak;
            i++;
        }
        int valley = 0;
        while (i < n && ratings[i] < ratings[i - 1]) {
            valley++;
            candies += valley;
            i++;
        }
        candies -= min(peak, valley); // Peak only needs max(peak, valley) + 1 total
    }
    return candies;
}

int main() {
    cout << candySlope({1, 0, 5}) << "\\n";
    cout << candySlope({1, 3, 6, 8, 9, 5, 3}) << "\\n";
    return 0;
}"""
    std_problem(
        264, "Two-Pass / Slope Greedy", ["Left-Right + Right-Left Pass", "O(1)-Space Mountain Slope"],
        "Given `N` children with `ratings[]`, distribute minimum candies such that every child gets `>= 1` candy and any child with a strictly higher rating than an adjacent neighbor receives strictly more candies.",
        "Integer array `ratings`.", "Minimum total candies.",
        ["Two-Pass (`O(N)` space): satisfy left-neighbors going L->R, then take `max(cur, right + 1)` going R->L", "Slope Greedy (`O(1)` space): sum rising `1+2+...+peak` and falling `1+2+...+valley` steps above baseline `n`, then subtract `min(peak, valley)` so the peak holds `max(peak, valley) + 1`!"],
        "`{1, 0, 5} -> 5`; `{1, 3, 6, 8, 9, 5, 3} -> 18`.",
        ["Two directional passes cleanly decouple left-increasing and right-increasing constraints via `max`.", "Treating the ratings array as a chain of ascending/descending slopes solves it in strict `O(N)` time and `O(1)` auxiliary space!"],
        [
            ap_obj("a1", "Two-Pass Left & Right Greedy (`O(N)` Space)", "better", True, "Sweep L->R enforcing left neighbor constraint, then sweep R->L enforcing `max(c[i], c[i+1]+1)`.",
                   "Taking `max` on the reverse pass preserves the left-pass inequality while enforcing the right-pass inequality simultaneously.",
                   ["Init `candies(n, 1)`.", "L->R: if `r[i] > r[i-1]`, `c[i] = c[i-1] + 1`.", "R->L: if `r[i] > r[i+1]`, `c[i] = max(c[i], c[i+1] + 1)`."],
                   c264_2p, "5", make_trace("p264-a1-d1", "[1,0,5]", ["Pass", "candies"], [["Init", "[1,1,1]"], ["L->R", "[1,1,2]"], ["R->L", "[2,1,2] -> 5"]]),
                   "O(N)", "O(N)", "Two passes + candies vector.", "Uses O(N) auxiliary array.", stl=["accumulate"], vis="array"),
            ap_obj("a2", "Single-Pass Peak/Valley Slope (`O(N), O(1)`)", "optimal", True, "Start at `candies = n`; add `1..peak` on up-slopes and `1..valley` on down-slopes, subtracting `min(peak, valley)`.",
                   "The peak at the crest was credited `+peak` going up AND `+valley` coming down, when it only needs `max(peak, valley) = peak + valley - min(peak, valley)`.",
                   ["Init `candies = n`, `i = 1`.", "Skip equal plateaus (`r[i] == r[i-1]`).", "Accumulate up-slope `peak` and down-slope `valley`, subtract `min(peak, valley)`."],
                   c264_o, "5\n18",
                   make_trace("p264-a2-d1", "[1,3,6,8,9,5,3] (base n=7)", ["Segment", "peak / valley", "candies"], [
                       ["1->3->6->8->9", "peak = 4", "7 + (1+2+3+4) = 17"],
                       ["9->5->3", "valley = 2", "17 + (1+2) = 20"],
                       ["Subtract min(4,2)", "2", "20 - 2 = 18!"],
                   ]), "O(N)", "O(1)", "Each index inspected once without extra array.", "Careful with flat plateaus (`r[i] == r[i-1]` resets slope cleanly).", vis="array"),
        ],
        "Either Two-Pass `max` (`O(N)` space) OR Peak/Valley Slope math subtracting `min(peak, valley)` (`O(1)` space)!",
        "Minimum candy distribution satisfying strict neighbor inequalities.",
        ["Enforcing strict > on *equal* ratings (`[1, 2, 2]` only requires `[1, 2, 1] = 4`, NOT `[1, 2, 2] = 5`!)."],
        ["Flat ratings `[2, 2, 2] -> 3`", "Plateau after peak `[1, 2, 2, 1] -> 6` (`1,2,2,1` -> `peak=1, plateau, valley=1`, no shared peak subtract!)"],
        "Explain BOTH Two-Pass (easiest bug-free code) and Peak/Valley Slope (`O(1)` follow-up) smoothly!",
        "Two-pass L->R/R->L `max` OR single-pass up/down slope minus `min(peak, valley)`.",
        [], [214]
    )

    # #265 Shortest Job First (SJF) CPU Scheduling
    c265 = INC + """double averageWaitingTimeSJF(vector<int> jobs) {
    if (jobs.empty()) return 0.0;
    sort(jobs.begin(), jobs.end());
    long long waitSum = 0, elapsed = 0;
    for (int dur : jobs) {
        waitSum += elapsed;
        elapsed += dur;
    }
    return (double)waitSum / jobs.size();
}

int main() {
    cout << averageWaitingTimeSJF({3, 1, 4, 2, 5}) << "\\n";
    cout << averageWaitingTimeSJF({4, 3, 7, 1, 2}) << "\\n";
    return 0;
}"""
    std_problem(
        265, "Scheduling Greedy", ["Shortest Processing Time First (SJF)"],
        "Given burst durations of `N` non-preemptive CPU jobs all arriving at time `0`, schedule them via Shortest Job First (SJF) and return the average waiting time.",
        "Integer durations `jobs[]`.", "Average waiting time (`double`).",
        ["Each job's duration delays EVERY job queued behind it -> putting shorter jobs first minimizes total waiting time by exchange argument!", "Use `long long` for `waitSum` / `elapsed` to prevent overflow on large burst lists"],
        "`{3,1,4,2,5} -> 4`; `{4,3,7,1,2} -> 4`.",
        ["Sort durations ascending. Track running `elapsed` completion time: each job waits `elapsed` before starting, then adds its duration to `elapsed`."],
        [ap_obj("a1", "Sort Ascending + Prefix Waiting Time", "optimal", True, "Sort durations ascending, accumulate `waitSum += elapsed; elapsed += dur;`, divide by `N`.",
                "Because `job[k]` waits for `sum(job[0..k-1])`, weighting earlier items by `(N - 1 - k)` is minimized strictly by sorting smallest first.",
                ["Guard `jobs.empty()`.", "Sort ascending.", "Sum `elapsed` before adding each `dur`; return `(double)waitSum / jobs.size()`."],
                c265, "4\n4",
                make_trace("p265-d1", "sorted [1, 2, 3, 4, 5]", ["dur", "Wait (elapsed)", "elapsed after"], [
                    [1, 0, 1], [2, 1, 3], [3, 3, 6], [4, 6, 10], [5, 10, "15 -> avg 20/5 = 4"],
                ]), "O(N log N)", "O(1) aux", "Sorting dominates linear prefix accumulation.", "Assumes all jobs arrive at `t = 0` (nonzero arrival times require a Min-Heap by duration!).", stl=["sort"], vis="array")],
        "Sort burst times ascending (`O(N log N)`) and average prefix sums (`waitSum / N`) using `long long`.",
        "Minimize average waiting time in non-preemptive scheduling.",
        ["Dividing `int waitTime / n` (integer truncation!) or using 32-bit `int` / `float` precision for huge sums."],
        ["Empty jobs -> 0.0", "Large sums -> `long long` + `double`"],
        "Mention what changes if jobs have different *arrival times*: use a Min-Heap of `(burst, id)` feeding available jobs as `currentTime` advances!",
        "Sort bursts ascending, sum prefix `elapsed` times, divide by `N`.",
        ["Upgraded `float`/`int` accumulators to `long long` + `double` and guarded empty `jobs` against divide-by-zero."], [254]
    )

    # #266 LRU Page Replacement Algorithm
    c266 = INC + """class LRUCachePage {
    struct Node {
        int key, val;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), prev(nullptr), next(nullptr) {}
    };
    int cap;
    unordered_map<int, Node*> mp;
    Node *head, *tail;

    void addFront(Node* node) {
        Node* nxt = head->next;
        node->next = nxt; node->prev = head;
        head->next = node; nxt->prev = node;
    }
    void removeNode(Node* node) {
        node->prev->next = node->next;
        node->next->prev = node->prev;
    }
public:
    LRUCachePage(int capacity) : cap(capacity) {
        head = new Node(-1, -1);
        tail = new Node(-1, -1);
        head->next = tail; tail->prev = head;
    }
    ~LRUCachePage() {
        for (Node* c = head; c; ) { Node* nxt = c->next; delete c; c = nxt; }
    }
    int get(int key) {
        auto it = mp.find(key);
        if (it == mp.end()) return -1;
        Node* node = it->second;
        removeNode(node);
        addFront(node);
        return node->val;
    }
    void put(int key, int value) {
        if (cap <= 0) return;
        auto it = mp.find(key);
        if (it != mp.end()) {
            Node* node = it->second;
            node->val = value;
            removeNode(node);
            addFront(node);
            return;
        }
        if ((int)mp.size() == cap) {
            Node* lru = tail->prev;
            mp.erase(lru->key);
            removeNode(lru);
            delete lru;
        }
        Node* node = new Node(key, value);
        addFront(node);
        mp[key] = node;
    }
};

int main() {
    LRUCachePage cache(2);
    cache.put(1, 1); cache.put(2, 2);
    cout << cache.get(1) << " ";
    cache.put(3, 3);
    cout << cache.get(2) << " ";
    cache.put(4, 4);
    cout << cache.get(1) << " " << cache.get(3) << " " << cache.get(4) << "\\n";
    return 0;
}"""
    std_problem(
        266, "Page Replacement / Cache", ["HashMap + Doubly Linked List LRU"],
        "Implement Least Recently Used (LRU) Cache / Page Replacement supporting `O(1)` average `get(key)` and `put(key, value)` evicting the oldest unaccessed entry on overflow.",
        "Capacity and `get`/`put` operations.", "Returned values on sample accesses.",
        ["Identical O(1) design to #224: HashMap (`key -> Node*`) + Doubly Linked List (`head=MRU`, `tail=LRU`)"],
        "`cap=2: put(1,1), put(2,2), get(1)->1, put(3,3) [evicts 2], get(2)->-1, put(4,4) [evicts 1], get(1)->-1, get(3)->3, get(4)->4`.",
        ["Keep newly accessed/inserted pages at `head->next` and evict `tail->prev` whenever capacity is reached, deleting freed nodes properly."],
        [ap_obj("a1", "O(1) HashMap + Sentinel DLL", "optimal", True, "Move hit entries to MRU `head->next` and evict & `delete` LRU `tail->prev` on capacity overflow.",
                "Constant-time splice + hash map lookup satisfies OS/cache `O(1)` latency requirements.",
                ["Dummy `head <-> tail`.", "`get`: move found node to front.", "`put`: update & promote existing, else evict & delete `tail->prev` if full and insert front."],
                c266, "1 -1 -1 3 4",
                make_trace("p266-d1", "cap=2", ["Op", "MRU->LRU", "Out"], [
                    ["put(1,1), put(2,2)", "[2, 1]", "-"], ["get(1)", "[1, 2]", 1], ["put(3,3) evict 2", "[3, 1]", "-"], ["put(4,4) evict 1", "[4, 3]", "-"],
                ]), "O(1) avg `get` & `put`", "O(capacity)", "Constant pointer updates.", "Remember to `delete` evicted nodes to avoid memory leaks.", stl=["unordered_map"], vis="array")],
        "LRU Page Replacement = HashMap + sentinel DLL (MRU at head, evict & `delete` `tail->prev`).",
        "LRU Page Replacement / O(1) Cache.",
        ["Memory leaks in `LRUCache`: source `put()` unlinked `node` and `tail->prev` without `delete`ing either! Always free evicted nodes."],
        ["cap <= 0", "Updating existing key when cache full"],
        "Contrast with Page Fault counting variant (where a sequence of page IDs counts cache misses via HashSet + LRU DLL or Queue for FIFO).",
        "HashMap + Doubly Linked List (MRU head / LRU tail) with explicit `delete` on eviction.",
        ["Fixed memory leaks present in source `put()` on both duplicate-key removal and capacity eviction, plus added RAII destructor and `cap <= 0` guard."], [224]
    )

    # #267 Insert Interval
    c267_b = INC + """vector<vector<int>> insertIntervalSort(vector<vector<int>> intervals, const vector<int>& newInt) {
    intervals.push_back(newInt);
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> res;
    res.push_back(intervals[0]);
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] <= res.back()[1]) res.back()[1] = max(res.back()[1], intervals[i][1]);
        else res.push_back(intervals[i]);
    }
    return res;
}

int main() {
    for (const auto& iv : insertIntervalSort({{1,3},{4,5},{6,7},{8,10}}, {5,6})) {
        cout << "[" << iv[0] << "," << iv[1] << "] ";
    }
    cout << "\\n";
    return 0;
}"""
    c267_o = INC + """vector<vector<int>> insertInterval(const vector<vector<int>>& intervals, vector<int> newInterval) {
    vector<vector<int>> res;
    int i = 0, n = (int)intervals.size();
    while (i < n && intervals[i][1] < newInterval[0]) res.push_back(intervals[i++]);
    while (i < n && intervals[i][0] <= newInterval[1]) {
        newInterval[0] = min(newInterval[0], intervals[i][0]);
        newInterval[1] = max(newInterval[1], intervals[i][1]);
        i++;
    }
    res.push_back(newInterval);
    while (i < n) res.push_back(intervals[i++]);
    return res;
}

int main() {
    auto r1 = insertInterval({{1,3},{4,5},{6,7},{8,10}}, {5,6});
    for (size_t i = 0; i < r1.size(); i++) {
        cout << (i ? " " : "") << "[" << r1[i][0] << "," << r1[i][1] << "]";
    }
    cout << "\\n";
    auto r2 = insertInterval({}, {5,7});
    for (size_t i = 0; i < r2.size(); i++) {
        cout << (i ? " " : "") << "[" << r2[i][0] << "," << r2[i][1] << "]";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        267, "Interval Merging", ["Three-Phase Sorted Interval Merge"],
        "Given sorted non-overlapping `intervals` and a `newInterval`, insert `newInterval` and merge any overlapping intervals so the output remains sorted and non-overlapping.",
        "Sorted non-overlapping `intervals` and `newInterval`.", "Merged sorted intervals.",
        ["Because input is ALREADY sorted & disjoint, we skip sorting completely (`O(N)`!) using 3 phases: (1) strictly left `cur.end < new.start`, (2) overlapping `cur.start <= new.end`, (3) strictly right `rest`!"],
        "`{{1,3},{4,5},{6,7},{8,10}} + [5,6]` -> `[1,3] [4,7] [8,10]`.",
        ["Partition `intervals` in one linear pass relative to `newInterval`: push all disjoint left intervals, expand `[new[0], new[1]]` across all overlapping middle intervals, emit the merged `newInterval`, and append remaining right intervals."],
        [
            ap_obj("a1", "Append + Sort + Merge (`O(N log N)`)", "brute", True, "Push `newInterval`, sort all intervals, and merge overlapping neighbors.",
                   "Reduces to Merge Intervals (#268).", ["Push, `sort`, linear merge."],
                   c267_b, "[1,3] [4,7] [8,10]", make_trace("p267-a1-d1", "+[5,6]", ["Sorted", "Merged"], [["[1,3],[4,5],[5,6],[6,7],[8,10]", "[1,3],[4,7],[8,10]"]]),
                   "O(N log N)", "O(N) output", "Sorts an already-sorted list.", "Throws away sorted input advantage.", stl=["sort"], vis="array"),
            ap_obj("a2", "Single-Pass 3-Phase Linear Merge (`O(N)`)", "optimal", True, "Copy strictly-before (`end < new.start`), coalesce overlapping (`start <= new.end`), emit `new`, copy remaining.",
                   "Touching intervals like `[4,5]` and `[5,6]` overlap (`4 <= 6` and `5 <= 5`) -> cleanly merged into `[4,7]`!",
                   ["While `intervals[i][1] < newInterval[0]` push directly.", "While `intervals[i][0] <= newInterval[1]` expand `min(start)` and `max(end)`.", "Push `newInterval`, then copy tail."],
                   c267_o, "[1,3] [4,7] [8,10]\n[5,7]",
                   make_trace("p267-a2-d1", "{{1,3},{4,5},{6,7},{8,10}} + [5,6]", ["Phase", "Intervals", "res"], [
                       ["1. Strictly left (end < 5)", "[1,3]", "[[1,3]]"],
                       ["2. Overlap (start <= 6)", "[4,5], [6,7] -> merge [4,7]", "[[1,3], [4,7]]"],
                       ["3. Strictly right", "[8,10]", "[[1,3], [4,7], [8,10]]"],
                   ]), "O(N)", "O(1) aux (O(N) output)", "One pass without sorting.", "Assumes input `intervals` is already sorted and non-overlapping.", vis="array")],
        "3 linear phases without sorting: left (`end < new[0]`) -> merge (`start <= new[1]`) -> emit `new` -> copy rest.",
        "Insert and coalesce interval into sorted disjoint list in O(N).",
        ["Using `<` instead of `<=` in Phase 2 (`intervals[i][0] <= newInterval[1]` must merge touching endpoints like `[4,5]` and `[5,6]`!).", "Forgetting empty `intervals` input (`[[5,7]]`)."],
        ["Empty intervals `{}` -> `[newInterval]`", "`newInterval` before all or after all intervals", "Touching endpoints `[1,5] & [5,7]`"],
        "Always check empty input AND touching endpoints (`<=` vs `<`) cleanly!",
        "Three linear phases: `end < new[0]`, merge `start <= new[1]`, emit `new`, copy tail.",
        [], [268, 269]
    )

    # #268 Merge Overlapping Sub-intervals
    c268_o = INC + """vector<vector<int>> mergeIntervals(vector<vector<int>> intervals) {
    if (intervals.empty()) return {};
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> merged;
    merged.push_back(intervals[0]);
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] <= merged.back()[1]) {
            merged.back()[1] = max(merged.back()[1], intervals[i][1]);
        } else {
            merged.push_back(intervals[i]);
        }
    }
    return merged;
}

int main() {
    auto r1 = mergeIntervals({{1, 3}, {2, 6}, {8, 10}, {15, 18}});
    for (size_t i = 0; i < r1.size(); i++) {
        cout << (i ? " " : "") << "[" << r1[i][0] << "," << r1[i][1] << "]";
    }
    cout << "\\n";
    auto r2 = mergeIntervals({{1, 4}, {2, 3}});
    for (size_t i = 0; i < r2.size(); i++) {
        cout << (i ? " " : "") << "[" << r2[i][0] << "," << r2[i][1] << "]";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        268, "Interval Merging", ["Sort by Start + Extend Last End"],
        "Given possibly unsorted `intervals[i] = [start, end]`, merge all overlapping intervals and return the consolidated non-overlapping intervals.",
        "List of `[start, end]` intervals.", "Merged non-overlapping intervals.",
        ["Sort ascending by start time FIRST!", "Extend `merged.back()[1] = max(merged.back()[1], cur[1])` — NEVER overwrite without `max(...)` in case `[1, 4]` completely encloses `[2, 3]`!"],
        "`{{1,3},{2,6},{8,10},{15,18}} -> [1,6] [8,10] [15,18]`; `{{1,4},{2,3}} -> [1,4]`.",
        ["Sorting by `start` ensures any interval that overlaps an earlier group MUST overlap the *last* merged interval `merged.back()`. Either extend its end (`max`) or start a new interval."],
        [ap_obj("a1", "Sort by Start + Single Linear Merge (`O(N log N)`)", "optimal", True, "Sort intervals ascending by start; coalesce into `merged.back()` whenever `cur[0] <= merged.back()[1]`.",
                "Monotonic start times make overlap transitive with only the latest active interval.",
                ["Guard empty `intervals`.", "Sort ascending.", "Push first interval; for `i = 1..n-1`: if `cur[0] <= merged.back()[1]`, update `max(end)`, else push `cur`."],
                c268_o, "[1,6] [8,10] [15,18]\n[1,4]",
                make_trace("p268-d1", "{{1,3},{2,6},{8,10},{15,18}}", ["cur", "cur[0] <= back[1]?", "merged"], [
                    ["[1,3]", "-", "[[1,3]]"],
                    ["[2,6]", "2 <= 3 Yes", "[[1,6]]"],
                    ["[8,10]", "8 <= 6 No", "[[1,6],[8,10]]"],
                    ["[15,18]", "15 <= 10 No", "[[1,6],[8,10],[15,18]]"],
                ]), "O(N log N)", "O(1) aux (O(N) output)", "Sorting takes O(N log N); merging is strictly O(N).", "Source Brute Force (`i = j`) ALSO ran in O(N log N) despite claiming O(N^2).", stl=["sort"], vis="array")],
        "Sort by start time, compare against `merged.back()[1]`, extend with `max(merged.back()[1], cur[1])`.",
        "Merge all overlapping intervals.",
        ["Setting `merged.back()[1] = cur[1]` without `max()` -> breaks `{[1, 4], [2, 3]}` into `[1, 3]` instead of `[1, 4]`!"],
        ["Nested interval `[1, 4]` enclosing `[2, 3]`", "Empty input"],
        "Notice this is identical to #57 (Arrays) — great cross-topic reinforcement; also note source Brute Force `i = j` actually had `O(N log N)` runtime!",
        "Sort by start ascending, merge into `merged.back()` using `max(end)`.",
        ["Added empty input guard and noted source Approach 1 with `i = j` actually ran in `O(N log N)` rather than `O(N^2)`."], [57, 267, 269]
    )

    # #269 Non-overlapping Intervals
    c269_b = INC + """int eraseOverlapBrute(vector<vector<int>> intervals) {
    int n = (int)intervals.size(), maxKeep = 0;
    for (int mask = 0; mask < (1 << n); mask++) {
        vector<vector<int>> sub;
        for (int i = 0; i < n; i++) if (mask & (1 << i)) sub.push_back(intervals[i]);
        sort(sub.begin(), sub.end());
        bool ok = true;
        for (int i = 1; i < (int)sub.size(); i++) {
            if (sub[i][0] < sub[i - 1][1]) { ok = false; break; }
        }
        if (ok) maxKeep = max(maxKeep, (int)sub.size());
    }
    return n - maxKeep;
}

int main() {
    cout << eraseOverlapBrute({{1, 2}, {2, 3}, {3, 4}, {1, 3}}) << "\\n";
    return 0;
}"""
    c269_o = INC + """int eraseOverlapIntervals(vector<vector<int>> intervals) {
    int n = (int)intervals.size();
    if (n <= 1) return 0;
    sort(intervals.begin(), intervals.end(), [](const vector<int>& a, const vector<int>& b) {
        return a[1] < b[1];
    });
    int removals = 0, prevEnd = intervals[0][1];
    for (int i = 1; i < n; i++) {
        if (intervals[i][0] < prevEnd) removals++; // Overlap -> drop current (which ends later!)
        else prevEnd = intervals[i][1];
    }
    return removals;
}

int main() {
    cout << eraseOverlapIntervals({{1, 2}, {2, 3}, {3, 4}, {1, 3}}) << "\\n";
    cout << eraseOverlapIntervals({{1, 3}, {2, 4}, {3, 5}, {1, 2}}) << "\\n";
    return 0;
}"""
    std_problem(
        269, "Interval Scheduling", ["Inverse N-Meetings (Earliest End Keep)"],
        "Given `intervals[i] = [start, end]`, return the **minimum** number of intervals to remove so the rest are non-overlapping (touching endpoints `[1,2]` and `[2,3]` do NOT overlap).",
        "List of `[start, end]` intervals.", "Minimum removals count.",
        ["Minimizing removals == Maximizing non-overlapping kept intervals (exact complement of N Meetings #259)! Sort by ascending **end** time and drop whenever `cur[0] < prevEnd`!"],
        "`{{1,2},{2,3},{3,4},{1,3}} -> 1`; `{{1,3},{2,4},{3,5},{1,2}} -> 2`.",
        ["Sort intervals by finishing time `a[1] < b[1]`. Keeping the interval that finishes earliest always leaves the maximum space for subsequent intervals; any later interval whose start `< prevEnd` must be removed."],
        [
            ap_obj("a1", "Bitmask Subset Verification (`O(2^N)`)", "brute", True, "Check every subset of intervals, sort, verify no `sub[i][0] < sub[i-1][1]`, return `n - maxKeep`.",
                   "Exhaustively tests all subsets.", ["Bitmask `0..(1<<n)-1`, sort subset, check overlap."],
                   c269_b, "1", make_trace("p269-a1-d1", "n=4", ["Best kept subset", "Removals"], [["[1,2],[2,3],[3,4] (3)", "4 - 3 = 1"]]),
                   "O(N log N * 2^N)", "O(N)", "Exponential subsets.", "Only feasible for N <= 20.", stl=["sort"], vis="array"),
            ap_obj("a2", "Sort by End Time Greedy (`O(N log N), O(1)`)", "optimal", True, "Sort by ascending `end`, track `prevEnd`; if `start < prevEnd` remove (`count++`), else update `prevEnd = end`.",
                   "Dual of Activity Selection (#259): keeping earliest-ending maximizes kept intervals, hence minimizes removals.",
                   ["Guard `n <= 1 -> 0`.", "Sort by `a[1] < b[1]`.", "Track `prevEnd = intervals[0][1]`; for `i = 1..n-1`: if `intervals[i][0] < prevEnd` `removals++`, else `prevEnd = intervals[i][1]`."],
                   c269_o, "1\n2",
                   make_trace("p269-a2-d1", "sorted [[1,2],[1,3],[2,3],[3,4]]", ["Interval", "prevEnd", "Action"], [
                       ["[1,2]", 2, "keep first"],
                       ["[1,3]", 2, "1 < 2 overlap -> remove (count=1)"],
                       ["[2,3]", 2, "2 >= 2 ok -> keep, prevEnd=3"],
                       ["[3,4]", 3, "3 >= 3 ok -> keep -> return 1"],
                   ]), "O(N log N)", "O(1) aux", "Sorting dominates linear removal sweep.", "Verify whether touching boundaries count as overlap (here `[1,2]` and `[2,3]` do NOT, so `< prevEnd`).", stl=["sort"], vis="array"),
        ],
        "Minimum removals = `N - maxNonOverlapping`: sort ascending by **end time**, drop if `cur[0] < prevEnd`.",
        "Minimum interval removals to make remaining disjoint.",
        ["Sorting by *start time* instead of *end time* (`[1, 100], [2, 3], [4, 5]` — sorting by start keeps `[1, 100]` unless you explicitly drop longer end!) or using `<=` instead of `<` on touching intervals."],
        ["Empty or 1 interval -> 0", "Touching `[1, 2], [2, 3]` -> 0 removals"],
        "Always highlight how #259 (N Meetings) and #269 (Erase Overlap) are the EXACT SAME algorithm (`N - kept = removed`)!",
        "Sort by `end` ascending; increment `removals` if `start < prevEnd`, else `prevEnd = end`.",
        ["Added `n <= 1` empty guard (source accessed `intervals[0][1]` unconditionally)."], [259, 268]
    )


if __name__ == "__main__":
    GREEDY_PATTERNS = [
        {"clue": "Maximum non-overlapping intervals / minimum interval removals", "technique": "Sort ascending by **end time** (`a[1] < b[1]`) and track `prevEnd`.", "seenIn": "#259, #269"},
        {"clue": "Merge overlapping intervals or insert into sorted intervals", "technique": "Sort by **start time**, coalesce if `cur[0] <= prev[1]` taking `max(end)` (3-phase O(N) when pre-sorted).", "seenIn": "#267, #268"},
        {"clue": "Simultaneous platforms / meeting rooms needed", "technique": "Sort `arr[]` and `dep[]` independently; two-pointer chronological event sweep.", "seenIn": "#262"},
        {"clue": "Jump reachability / minimum jumps", "technique": "Track `maxReach` horizon; commit `jumps++, currentEnd = farthest` on `i == currentEnd` (BFS levels).", "seenIn": "#260, #261"},
        {"clue": "Wildcard `'*'` balanced parentheses or neighbor candy slope", "technique": "Track reachable interval `[minOpen, maxOpen]` (#258) or Two-Pass / Peak-Valley Slope (#264).", "seenIn": "#258, #264"},
        {"clue": "Job sequencing, fractional knapsack, SJF, matching", "technique": "Sort by value/density/profit/duration and apply exchange-argument greedy assignment.", "seenIn": "#254-#257, #263, #265"},
    ]
    build_greedy()
    finalize_chapter(254, 269, "greedy-algorithms", GREEDY_PATTERNS, "Greedy Algorithms")
