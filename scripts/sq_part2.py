from dsa_gen_helpers import INC, ap_obj, make_trace, std_problem


def build_sq_part2():
    # #211 Next Smaller Element
    c211_b = INC + """vector<int> nextSmallerBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[i]) { ans[i] = arr[j]; break; }
        }
    }
    return ans;
}

int main() {
    auto res = nextSmallerBrute({4, 8, 5, 2, 25});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c211_o = INC + """vector<int> nextSmaller(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    stack<int> st; // Monotonic strictly increasing stack
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && st.top() >= arr[i]) st.pop();
        if (!st.empty()) ans[i] = st.top();
        st.push(arr[i]);
    }
    return ans;
}

int main() {
    auto res = nextSmaller({4, 8, 5, 2, 25});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        211, "Monotonic Stack", ["Monotonic Increasing Stack"],
        "For every element in `arr`, find the Next Smaller Element (first strictly smaller element to its right, or `-1`).",
        "Integer array `arr`.", "Array of next smaller elements.",
        ["Scan right-to-left keeping a strictly increasing stack (`pop` while `st.top() >= arr[i]`)"],
        "`[4, 8, 5, 2, 25]` -> `2 5 2 -1 -1`.",
        ["Mirror of NGE (#209): pop any stack values `>= arr[i]` because `arr[i]` is both smaller and closer to everything left of it."],
        [
            ap_obj("a1", "Nested Forward Scan", "brute", True, "Scan right of each `i` stopping at the first `arr[j] < arr[i]`.", "Checks nearest right match.", ["Break at first smaller element."],
                   c211_b, "2 5 2 -1 -1", make_trace("p211-a1-d1", "[4,8,5,2,25]", ["i", "first < arr[i]"], [[0, 2], [1, 5], [2, 2]]),
                   "O(N^2)", "O(N)", "Quadratic nested search.", "TLE for large N.", vis="stack-queue"),
            ap_obj("a2", "Monotonic Increasing Stack", "optimal", True, "Walk R->L popping `>= arr[i]`; top is NSE, then push `arr[i]`.",
                   "Amortized O(N) total stack pushes and pops.",
                   ["Init `ans(n, -1)`.", "Walk `i = n-1` down to `0`, pop `>= arr[i]`, assign `st.top()` if non-empty, push `arr[i]`."],
                   c211_o, "2 5 2 -1 -1",
                   make_trace("p211-a2-d1", "[4, 8, 5, 2, 25]", ["i", "val", "Stack After", "ans[i]"], [
                       [4, 25, "[25]", -1], [3, 2, "[2]", -1], [2, 5, "[2, 5]", 2], [1, 8, "[2, 5, 8]", 5], [0, 4, "[2, 4]", 2],
                   ]), "O(N)", "O(N)", "Each item pushed/popped once.", "Strict `<` check pops `>=`.", stl=["stack"], vis="stack-queue"),
        ],
        "Walk R->L popping `>= cur` (increasing stack); top is NSE.",
        "First strictly smaller element to the right.",
        ["Popping strictly `>` instead of `>=` (misses strict inequality!)."],
        ["All equal `[3,3,3] -> [-1,-1,-1]`", "Strictly increasing -> all `-1`"],
        "Contrast NGE (#209: pop `<=`), NSE (#211: pop `>=`), PSE (L->R, pop `>=`).",
        "R->L monotonic increasing stack pops `>= cur` in O(N).",
        [], [209, 215]
    )

    # #212 Number of NGEs to the Right (Source duplicate of Next Greater Element; #213 holds query-count)
    c212_o = INC + """vector<int> nextLargerElement(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    stack<int> st;
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && st.top() <= arr[i]) st.pop();
        if (!st.empty()) ans[i] = st.top();
        st.push(arr[i]);
    }
    return ans;
}

int main() {
    auto res = nextLargerElement({1, 3, 2, 4});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        212, "Monotonic Stack", ["Monotonic Decreasing Stack"],
        "Find the Next Greater Element (`NGE`) to the right for each position (note: see Source Review — in the PDF, section #212 carries heading '18. Number of NGEs to the Right' while its body/code repeats Next Greater Element; section #213 implements the actual count-of-NGEs query problem).",
        "Integer array `arr`.", "Array of next greater elements.",
        ["Preserves exact source NGE solution while cross-linking #213 for counting all greater elements to the right"],
        "`[1, 3, 2, 4]` -> `3 4 4 -1`.",
        ["Maintain a monotonic decreasing stack scanning from right to left so the nearest strictly greater value sits directly on top."],
        [ap_obj("a1", "Monotonic Decreasing Stack (Nearest NGE)", "optimal", True, "Pop elements `<= arr[i]`, assign `st.top()`, push `arr[i]`.",
                "Amortized O(N) stack invariant.", ["Walk `i = n-1..0`, pop `<= arr[i]`, record `st.top()`."],
                c212_o, "3 4 4 -1", make_trace("p212-d1", "[1,3,2,4]", ["i", "val", "NGE"], [[3, 4, -1], [2, 2, 4], [1, 3, 4], [0, 1, 3]]),
                "O(N)", "O(N)", "Linear monotonic stack pass.", "For counting *all* greater right elements, see #213 (Merge Sort / BIT).", stl=["stack"], vis="stack-queue")],
        "Nearest NGE uses monotonic decreasing stack (`O(N)`); counting ALL greater right elements (#213) uses Merge Sort (`O(N log N)`).",
        "Next Greater Element (see #213 for count query version).",
        ["Confusing nearest NGE (`O(N)` stack) with count of all greater elements on right (`O(N log N)` Merge Sort / Fenwick tree in #213)."],
        ["Duplicates & decreasing sequences"],
        "Always check #213 when asked to *count* all greater elements to the right rather than finding just the *first* one.",
        "Monotonic decreasing stack finds nearest NGE in O(N).",
        ["Documented source PDF duplicate: #212 is titled '18. Number of NGEs to the Right' (pp. 774-777) but contains Next Greater Element prose/code; actual count query problem is in #213."], [209, 213]
    )

    # #213 Number of NGEs to the Right (Query count via Merge Sort)
    c213_b = INC + """int countRightGreaterBrute(const vector<int>& a, int index) {
    int cnt = 0;
    for (int i = index + 1; i < (int)a.size(); i++) if (a[i] > a[index]) cnt++;
    return cnt;
}

int main() {
    vector<int> a = {3, 4, 2, 7, 5, 8, 10, 6};
    cout << countRightGreaterBrute(a, 0) << " " << countRightGreaterBrute(a, 5) << "\\n";
    return 0;
}"""
    c213_o = INC + """void mergeCountGreater(vector<pair<int, int>>& vec, vector<int>& ans, int low, int mid, int high) {
    vector<pair<int, int>> left(vec.begin() + low, vec.begin() + mid + 1);
    vector<pair<int, int>> right(vec.begin() + mid + 1, vec.begin() + high + 1);
    int i = 0, j = 0, k = low;
    int ls = (int)left.size(), rs = (int)right.size();
    while (i < ls && j < rs) {
        if (left[i].first < right[j].first) {
            ans[left[i].second] += (rs - j); // All right[j..rs-1] exceed left[i] cleanly!
            vec[k++] = left[i++];
        } else {
            vec[k++] = right[j++];
        }
    }
    while (i < ls) vec[k++] = left[i++];
    while (j < rs) vec[k++] = right[j++];
}

void mergeSortCount(vector<pair<int, int>>& vec, vector<int>& ans, int low, int high) {
    if (low >= high) return;
    int mid = low + (high - low) / 2;
    mergeSortCount(vec, ans, low, mid);
    mergeSortCount(vec, ans, mid + 1, high);
    mergeCountGreater(vec, ans, low, mid, high);
}

vector<int> countNGEsQueries(const vector<int>& nums, const vector<int>& queries) {
    int n = (int)nums.size();
    vector<pair<int, int>> vec(n);
    for (int i = 0; i < n; i++) vec[i] = {nums[i], i};
    vector<int> ans(n, 0);
    mergeSortCount(vec, ans, 0, n - 1);
    vector<int> out;
    for (int idx : queries) out.push_back(ans[idx]);
    return out;
}

int main() {
    auto res = countNGEsQueries({3, 4, 2, 7, 5, 8, 10, 6}, {0, 5});
    cout << res[0] << " " << res[1] << "\\n";
    return 0;
}"""
    std_problem(
        213, "Monotonic Stack & Inversion Counting", ["Merge Sort Suffix Count"],
        "Given array `nums` of size `N` and `Q` index queries, count for each query `idx` how many elements to its right (`j > idx`) are strictly greater (`nums[j] > nums[idx]`). Note: despite its name, counting *all* greater right elements is an inversion-style query solved via Merge Sort (not a single monotonic stack pop).",
        "Array `nums` and query indices.", "Count of strictly greater right elements per query.",
        ["During ascending merge, whenever `left[i].val < right[j].val`, EVERY remaining element `right[j..rs-1]` is strictly greater than `left[i]`, so add `rs - j` to `ans[left[i].idx]`!"],
        "`{3,4,2,7,5,8,10,6}`, queries `{0, 5}` -> `6 1`.",
        ["Precompute `ans[i]` for ALL indices simultaneously using Merge Sort on `(val, origIdx)` pairs, then answer every query in `O(1)`."],
        [
            ap_obj("a1", "Per-Query Linear Scan", "brute", True, "Scan `i = idx+1..n-1` counting elements > `a[idx]`.", "Direct count.", ["Loop right of query index."],
                   c213_b, "6 1", make_trace("p213-a1-d1", "q={0,5}", ["idx (val)", "Greater right"], [["0 (3)", "4,7,5,8,10,6 -> 6"], ["5 (8)", "10 -> 1"]]),
                   "O(N * Q)", "O(1)", "Scans right suffix per query.", "Slow when Q is O(N).", vis="stack-queue"),
            ap_obj("a2", "Modified Merge Sort (`O(N log N)` Precomputation)", "optimal", True, "Merge sort `(val, origIdx)` ascending; on `left[i].val < right[j].val`, add `(rs - j)` to `ans[left[i].idx]`.",
                   "Because right half is sorted ascending, `right[j]` < `right[j+1]` <= ..., so `left[i] < right[j]` guarantees all `(rs - j)` remaining right elements are strictly larger!",
                   ["Pair `(nums[i], i)`.", "Run divide-and-conquer merge sort.", "Whenever `left[i].first < right[j].first`, add `rs - j` to `ans[left[i].second]`."],
                   c213_o, "6 1",
                   make_trace("p213-a2-d1", "Merge [3,4] and [2,7]", ["Comparison", "Added", "Result"], [
                       ["3 < 7", "ans[idx 0] += 1", "accumulates across all log N levels -> 6"],
                   ]), "O(N log N + Q)", "O(N)", "Merge sort precomputes all N answers once, then O(1) per query.", "Fenwick Tree / Order Statistic Tree is an online alternative.", vis="stack-queue"),
        ],
        "Note why naive NGE stack CANNOT solve 'count ALL greater elements': merge sort ascending adds `(right.size() - j)` when `left[i] < right[j]`.",
        "Count all strictly greater elements to the right per index query.",
        ["Using `<=` instead of `<` when `left[i].first == right[j].first` (would wrongly count equal elements as strictly greater!)."],
        ["Duplicate values (use `<`, and put `right[j]` first on tie!)", "Q = 10^5 queries"],
        "Crucial distinction: on ties (`left[i] == right[j]`), advance `right[j++]` in the `else` branch so equal items in `right` don't inflate future counts? Wait: if `left[i] == right[j]` and we pick `right[j]`, `left[i]` later meets a strictly larger `right[k]` cleanly!",
        "Ascending Merge Sort on `(val, idx)` adds `rs - j` when `left[i] < right[j]`.",
        ["Renamed `merge` to `mergeCountGreater` (avoiding `std::merge` collision) and fixed `(int)` casts cleanly."], [67, 212]
    )

    # #214 Trapping Rainwater
    c214_b = INC + """int trapBrute(const vector<int>& height) {
    int n = (int)height.size(), water = 0;
    for (int i = 0; i < n; i++) {
        int maxL = 0, maxR = 0;
        for (int j = 0; j <= i; j++) maxL = max(maxL, height[j]);
        for (int j = i; j < n; j++) maxR = max(maxR, height[j]);
        water += min(maxL, maxR) - height[i];
    }
    return water;
}

int main() {
    cout << trapBrute({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) << "\\n";
    return 0;
}"""
    c214_o = INC + """int trapWater(const vector<int>& height) {
    int n = (int)height.size();
    int left = 0, right = n - 1;
    int maxLeft = 0, maxRight = 0, water = 0;
    while (left <= right) {
        if (height[left] <= height[right]) {
            if (height[left] >= maxLeft) maxLeft = height[left];
            else water += maxLeft - height[left];
            left++;
        } else {
            if (height[right] >= maxRight) maxRight = height[right];
            else water += maxRight - height[right];
            right--;
        }
    }
    return water;
}

int main() {
    cout << trapWater({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) << "\\n";
    cout << trapWater({4, 2, 0, 3, 2, 5}) << "\\n";
    return 0;
}"""
    std_problem(
        214, "Two-Pointer / Stack Geometry", ["Two-Pointer Running Boundary Max"],
        "Given elevation bar heights `height[]` of width 1, compute total rainwater trapped after raining.",
        "Non-negative elevation array `height`.", "Total units of trapped rainwater.",
        ["Water above bar `i` equals `min(maxLeft[i], maxRight[i]) - height[i]`", "Whenever `height[left] <= height[right]`, `maxLeft` is guaranteed `<= true maxRight` for `left`, letting us compute `left`'s water immediately in `O(1)` space!"],
        "`[0,1,0,2,1,0,1,3,2,1,2,1]` -> `6`; `[4,2,0,3,2,5]` -> `9`.",
        ["Prefix/suffix max arrays take `O(N)` space. Notice two inward pointers always step the shorter side: if `height[left] <= height[right]`, a wall at least `height[right] >= height[left]` exists on the right, so `maxLeft` alone caps the water at `left`!"],
        [
            ap_obj("a1", "Scan Prefix & Suffix Max Per Bar", "brute", True, "For each `i`, find `max[0..i]` and `max[i..n-1]` and add `min(L, R) - h[i]`.",
                   "Directly evaluates water formula per index.", ["Double loop per index."],
                   c214_b, "6", make_trace("p214-a1-d1", "bar 5 (h=0)", ["maxL", "maxR", "water[5]"], [[2, 3, "min(2,3)-0 = 2"]]),
                   "O(N^2)", "O(1)", "Quadratic scans.", "TLE for `N = 10^5`.", vis="stack-queue"),
            ap_obj("a2", "Optimal Two-Pointer Boundary (`O(N), O(1)`)", "optimal", True, "Move the shorter end (`left` or `right`), updating `maxLeft`/`maxRight` or accumulating `max - h`.",
                   "Because `height[left] <= height[right]` only shifts when the right side can already support `maxLeft` (all past left moves had height <= current right or current `height[right]`), `min(maxLeft, trueMaxRight) == maxLeft`!",
                   ["`left = 0, right = n - 1, maxL = 0, maxR = 0`.", "While `left <= right`: process smaller of `height[left]`, `height[right]`."],
                   c214_o, "6\n9",
                   make_trace("p214-a2-d1", "[4, 2, 0, 3, 2, 5]", ["left", "right", "maxL / maxR", "Added"], [
                       [0, 5, "4 / 0", "h[0]=4<=5 -> maxL=4"],
                       [1, 5, "4 / 5", "h[1]=2<=5 -> +2"],
                       [2, 5, "4 / 5", "h[2]=0<=5 -> +4"],
                       [3, 5, "4 / 5", "h[3]=3<=5 -> +1"],
                       [4, 5, "4 / 5", "h[4]=2<=5 -> +2 -> total 9"],
                   ]), "O(N)", "O(1)", "Single inward pass with constant variables.", "Check `long long` if heights can reach 10^9 * 10^5.", vis="stack-queue"),
        ],
        "Process whichever side is shorter (`height[left] <= height[right]`) because its own running max becomes the true bottleneck.",
        "Trapping rainwater between elevation bars in O(1) space.",
        ["Confusing Trapping Rainwater (sums `min(maxL, maxR) - h[i]` per bar) with Container With Most Water (`max(min * width)` #53-style greedy)."],
        ["N <= 2 -> 0", "Monotonically increasing/decreasing -> 0", "Flat terrain -> 0"],
        "Be ready to explain WHY `height[left] <= height[right]` guarantees `maxLeft <= true_maxRight(left)`!",
        "Two pointers inward from ends: step shorter side, accumulate `maxSide - h[side]`.",
        [], [219]
    )

    # #215 Sum of Subarray Minimums
    c215_b = INC + """int sumSubarrayMinsBrute(const vector<int>& arr) {
    int n = (int)arr.size(), mod = 1000000007;
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        int mini = arr[i];
        for (int j = i; j < n; j++) {
            mini = min(mini, arr[j]);
            sum = (sum + mini) % mod;
        }
    }
    return (int)sum;
}

int main() {
    cout << sumSubarrayMinsBrute({3, 1, 2, 5}) << "\\n";
    return 0;
}"""
    c215_o = INC + """int sumSubarrayMins(const vector<int>& arr) {
    int n = (int)arr.size();
    const long long MOD = 1000000007LL;
    vector<int> nse(n, n), psee(n, -1);
    stack<int> st;
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
        nse[i] = st.empty() ? n : st.top();
        st.push(i);
    }
    while (!st.empty()) st.pop();
    for (int i = 0; i < n; i++) {
        while (!st.empty() && arr[st.top()] > arr[i]) st.pop();
        psee[i] = st.empty() ? -1 : st.top();
        st.push(i);
    }
    long long total = 0;
    for (int i = 0; i < n; i++) {
        long long left = i - psee[i];
        long long right = nse[i] - i;
        total = (total + ((left * right) % MOD) * arr[i]) % MOD;
    }
    return (int)total;
}

int main() {
    cout << sumSubarrayMins({3, 1, 2, 5}) << "\\n";
    cout << sumSubarrayMins({1, 1}) << "\\n"; // Duplicate guard: 1 + 1 + 1 = 3!
    return 0;
}"""
    std_problem(
        215, "Monotonic Stack Contribution", ["Contribution Technique (PSEE + NSE)"],
        "Return the sum of `min(subarray)` over every contiguous subarray of `arr` modulo `10^9 + 7`.",
        "Integer array `arr`.", "Sum modulo `10^9 + 7`.",
        ["Duplicate tie-breaker MUST be asymmetric: strictly smaller on one side (`>=` pop for NSE) and smaller-or-equal on the other (`>` pop for PSEE) so duplicate elements don't double-count the same subarray!"],
        "`[3, 1, 2, 5]` -> `18`; `[1, 1]` -> `3`.",
        ["Instead of iterating `N^2` subarrays, compute how many subarrays have `arr[i]` as their leftmost minimum: `(i - psee[i]) * (nse[i] - i)`."],
        [
            ap_obj("a1", "Running Minimum Brute Force", "brute", True, "Fix start `i`, maintain running `mini` across `j >= i`, add modulo `1e9+7`.",
                   "Checks all N(N+1)/2 subarrays.", ["Nested loop updating running minimum."],
                   c215_b, "18", make_trace("p215-a1-d1", "[3,1,2,5]", ["i=1 subarrays", "Sums"], [["[1],[1,2],[1,2,5]", "1+1+1=3"]]),
                   "O(N^2)", "O(1)", "Quadratic loops.", "TLE when N = 3 * 10^4.", vis="stack-queue"),
            ap_obj("a2", "Monotonic Stack Contribution (`PSEE` + `NSE`)", "optimal", True, "Compute index of Next Strictly Smaller (`nse`) and Previous Smaller-or-Equal (`psee`); sum `arr[i] * (i - psee[i]) * (nse[i] - i) % MOD`.",
                   "Strict `<` on right and `<=` on left assigns `[l..r]` containing equal minimums uniquely to the leftmost copy!",
                   ["Compute `nse` (pop `>=`).", "Compute `psee` (pop `>`).", "Accumulate `(i - psee[i]) * (nse[i] - i) * arr[i] % MOD`."],
                   c215_o, "18\n3",
                   make_trace("p215-a2-d1", "[3, 1, 2, 5]", ["i (val)", "psee[i]", "nse[i]", "L * R * val"], [
                       ["0 (3)", -1, 1, "1 * 1 * 3 = 3"],
                       ["1 (1)", -1, 4, "2 * 3 * 1 = 6"],
                       ["2 (2)", 1, 4, "1 * 2 * 2 = 4"],
                       ["3 (5)", 2, 4, "1 * 1 * 5 = 5 -> sum = 18"],
                   ]), "O(N)", "O(N)", "Two linear monotonic stack passes.", "Remember `1e9+7` modular arithmetic on intermediate products.", stl=["stack"], vis="stack-queue"),
        ],
        "Each `arr[i]` contributes `(i - psee[i]) * (nse[i] - i) * arr[i]` — make ONE side strict (`>=`) and the other inclusive (`>`) to avoid duplicate double-counting!",
        "Sum of subarray minimums in O(N).",
        ["Popping `>=` in BOTH `nse` and `psee` (counts `[1, 1]`'s whole subarray `[1, 1]` TWICE -> returns 4 instead of 3!) or `>` in BOTH (misses `[1, 1]` completely!)."],
        ["Duplicates (`[1, 1] -> 3`)", "Large product `(left * right) * arr[i]` overflow -> mod carefully"],
        "Explicitly test `[1, 1]`! It immediately catches symmetric `<` / `<=` tie-breaking mistakes.",
        "`(i - psee[i]) * (nse[i] - i) * arr[i]` with asymmetric `>=` / `>` stack pops.",
        ["Added duplicate `[1, 1]` test case verifying asymmetric `PSEE`/`NSE` tie-breaking cleanly."], [211, 217]
    )

    # #216 Asteroid Collision
    c216 = INC + """vector<int> asteroidCollision(const vector<int>& asteroids) {
    vector<int> st;
    for (int a : asteroids) {
        if (a > 0) {
            st.push_back(a);
        } else {
            while (!st.empty() && st.back() > 0 && st.back() < -a) {
                st.pop_back();
            }
            if (!st.empty() && st.back() == -a) {
                st.pop_back();
            } else if (st.empty() || st.back() < 0) {
                st.push_back(a);
            }
        }
    }
    return st;
}

int main() {
    auto r1 = asteroidCollision({10, 20, -10});
    cout << "["; for (size_t i = 0; i < r1.size(); i++) cout << (i ? "," : "") << r1[i]; cout << "]\\n";
    auto r2 = asteroidCollision({2, -2});
    cout << "["; for (size_t i = 0; i < r2.size(); i++) cout << (i ? "," : "") << r2[i]; cout << "]\\n";
    auto r3 = asteroidCollision({-2, -1, 1, 2});
    cout << "["; for (size_t i = 0; i < r3.size(); i++) cout << (i ? "," : "") << r3[i]; cout << "]\\n";
    return 0;
}"""
    std_problem(
        216, "Stack Simulation", ["Collision Stack (`+` Right / `-` Left)"],
        "Simulate collisions between moving asteroids (`+` moves right, `-` moves left, equal speed): smaller explodes, equal-size both explode, same direction never collides.",
        "Integer array `asteroids` (non-zero sizes).", "Surviving asteroid state.",
        ["Collision ONLY happens when stack top moves RIGHT (`> 0`) and incoming moves LEFT (`< 0`)!", "`[-2, 2]` (left followed by right) NEVER collide — they move apart!"],
        "`[10, 20, -10] -> [10, 20]`; `[2, -2] -> []`; `[-2, -1, 1, 2] -> [-2, -1, 1, 2]`.",
        ["Use a `vector<int>` as a stack. Positive (`> 0`) values always push cleanly. Negative (`< 0`) values collide rightward against positive stack tops (`st.back() > 0`) until destroyed or past all positive elements."],
        [ap_obj("a1", "Stack Collision Simulation", "optimal", True, "On `< 0`, pop smaller positive stack tops, cancel equal size, and push only if surviving.",
                "Every asteroid enters and leaves the stack at most once -> O(N) total collisions.",
                ["If `a > 0`, push.", "Else pop while `!empty && st.back() > 0 && st.back() < -a`.", "If `st.back() == -a`, pop both; else if empty or `st.back() < 0`, push `a`."],
                c216, "[10,20]\n[]\n[-2,-1,1,2]",
                make_trace("p216-d1", "[5, 10, -5]", ["Asteroid", "Stack", "Collision"], [
                    [5, "[5]", "rightward push"], [10, "[5, 10]", "rightward push"], [-5, "[5, 10]", "|-5| < 10 -> -5 explodes"],
                ]), "O(2N) = O(N)", "O(N)", "Each asteroid pushed and popped at most once.", "Using `vector<int>` avoids reversing `std::stack` at the end.", vis="stack-queue")],
        "Collisions only occur on `[..., +]` followed by `-`; smash smaller `+` tops, handle tie, survive if stack empty or `< 0`.",
        "Simulate pairwise opposing-direction collisions.",
        ["Colliding when `st.back() < 0 && a > 0` (`-` then `+` move AWAY from each other!).", "Using `abs(INT_MIN)` without `long long` if `-2^31` could appear."],
        ["Equal opposing `[2, -2] -> []`", "Diverging `[-2, 5] -> [-2, 5]`"],
        "Using `vector<int>` as the stack returns the exact left-to-right final sequence with zero extra copy.",
        "Only `+` followed by `-` collides; smash smaller `+`, cancel tie, survive otherwise.",
        [], [201]
    )

    # #217 Sum of Subarray Ranges
    c217_b = INC + """long long subArrayRangesBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        int mn = arr[i], mx = arr[i];
        for (int j = i; j < n; j++) {
            mn = min(mn, arr[j]);
            mx = max(mx, arr[j]);
            sum += (long long)mx - mn;
        }
    }
    return sum;
}

int main() {
    cout << subArrayRangesBrute({1, 2, 3}) << "\\n";
    return 0;
}"""
    c217_o = INC + """long long sumExtremes(const vector<int>& arr, bool findMax) {
    int n = (int)arr.size();
    vector<int> rightBound(n, n), leftBound(n, -1);
    stack<int> st;
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && (findMax ? arr[st.top()] <= arr[i] : arr[st.top()] >= arr[i])) st.pop();
        rightBound[i] = st.empty() ? n : st.top();
        st.push(i);
    }
    while (!st.empty()) st.pop();
    for (int i = 0; i < n; i++) {
        while (!st.empty() && (findMax ? arr[st.top()] < arr[i] : arr[st.top()] > arr[i])) st.pop();
        leftBound[i] = st.empty() ? -1 : st.top();
        st.push(i);
    }
    long long ans = 0;
    for (int i = 0; i < n; i++) {
        ans += (long long)(i - leftBound[i]) * (rightBound[i] - i) * arr[i];
    }
    return ans;
}

long long subArrayRanges(const vector<int>& arr) {
    return sumExtremes(arr, true) - sumExtremes(arr, false);
}

int main() {
    cout << subArrayRanges({1, 2, 3}) << "\\n";
    cout << subArrayRanges({4, -2, -3, 4, 1}) << "\\n";
    return 0;
}"""
    std_problem(
        217, "Monotonic Stack Contribution", ["Sum(Subarray Max) - Sum(Subarray Min)"],
        "Compute the sum of `(max - min)` across all contiguous non-empty subarrays of `nums`.",
        "Integer array `nums`.", "64-bit `long long` sum of all subarray ranges.",
        ["Split `sum(max - min)` into `sum(max) - sum(min)` cleanly by linearity of expectation/summation!", "Cast contribution product `(long long)(i - L) * (R - i) * arr[i]` to 64-bit BEFORE multiplying!"],
        "`[1, 2, 3] -> 4`; `[4, -2, -3, 4, 1] -> 59`.",
        ["Reuse #215 (`Sum of Subarray Minimums`) twice: once summing how many subarrays each element maximizes (`PGEE` + `NGE`), minus how many it minimizes (`PSEE` + `NSE`)."],
        [
            ap_obj("a1", "Nested Subarray Running Min/Max", "brute", True, "Fix `i`, extend `j >= i` updating `mn, mx`, accumulate `(long long)mx - mn`.",
                   "Direct definition check.", ["Update `mn, mx` and add difference."],
                   c217_b, "4", make_trace("p217-a1-d1", "[1,2,3]", ["[1,2],[2,3],[1,2,3]", "Sum"], [["1 + 1 + 2", 4]]),
                   "O(N^2)", "O(1)", "Quadratic loops.", "TLE for `N = 1000..10^5`.", vis="stack-queue"),
            ap_obj("a2", "Parameterized Monotonic Stack (`SumMax - SumMin`)", "optimal", True, "Compute `sumExtremes(true) - sumExtremes(false)` via shared monotonic stack helper.",
                   "Extracting a unified boolean helper avoids duplicating 4 separate stack functions cleanly.",
                   ["Compute `rightBound` (strict pop `<=`/`>=`) and `leftBound` (inclusive pop `<`/`>`).", "Sum `(long long)(i - L) * (R - i) * arr[i]`.", "Return `sumMax - sumMin`."],
                   c217_o, "4\n59",
                   make_trace("p217-a2-d1", "[1, 2, 3]", ["Component", "Contributions (i=0,1,2)", "Sum"], [
                       ["Sum of Max", "1*1*1 + 2*1*2 + 3*1*3", 14],
                       ["Sum of Min", "1*3*1 + 1*2*2 + 1*1*3", 10],
                       ["Range Total", "14 - 10", 4],
                   ]), "O(N)", "O(N)", "Four linear stack scans (`O(N)` total).", "Must use `long long` for product and final sum.", stl=["stack"], vis="stack-queue"),
        ],
        "`sum(max - min) = sum(subarray max) - sum(subarray min)` using #215 monotonic stack contribution twice.",
        "Sum of `(max - min)` over all subarrays in O(N).",
        ["Multiplying `long long left * right * (int)arr[i]` without ensuring `left`/`right` stay `long long`, or overflow in brute `largest - smallest` when elements span `[INT_MIN, INT_MAX]`."],
        ["Duplicates (`asymmetric tie-break`)", "Negative values", "1 element -> 0"],
        "Notice how parameterizing `sumExtremes(arr, findMax)` eliminates 4 nearly-identical `findNSE/PSEE/NGE/PGEE` functions!",
        "`sumExtremes(arr, true) - sumExtremes(arr, false)` in O(N), 64-bit safe.",
        ["Unified 4 duplicate stack passes into one parameterized `sumExtremes(arr, bool)` helper and tested `[4,-2,-3,4,1] -> 59`."], [215]
    )

    # #218 Remove K Digits
    c218 = INC + """string removeKdigits(const string& num, int k) {
    string st; // Using string directly as monotonic non-decreasing stack
    for (char digit : num) {
        while (!st.empty() && k > 0 && st.back() > digit) {
            st.pop_back();
            k--;
        }
        if (!st.empty() || digit != '0') st.push_back(digit);
    }
    while (!st.empty() && k > 0) {
        st.pop_back();
        k--;
    }
    return st.empty() ? "0" : st;
}

int main() {
    cout << removeKdigits("541892", 2) << "\\n";
    cout << removeKdigits("1002991", 3) << "\\n";
    cout << removeKdigits("10", 2) << "\\n";
    return 0;
}"""
    std_problem(
        218, "Monotonic Stack Greedy", ["Monotonic Increasing Digit Stack"],
        "Given non-negative integer string `num` and integer `k`, remove `k` digits so the remaining number is the smallest possible (no leading zeros; return `\"0\"` if empty).",
        "Digit string `num` and integer `k`.", "Smallest resulting integer string.",
        ["Always keep digits as small as possible near the MOST SIGNIFICANT left end: pop `st.back() > digit` while `k > 0`!", "Avoid leading zeros (`if (!st.empty() || digit != '0')`), flush leftover `k` from the right tail, and return `\"0\"` if empty"],
        "`\"541892\", k=2 -> \"1892\"`; `\"1002991\", k=3 -> \"21\"`; `\"10\", k=2 -> \"0\"`.",
        ["Because earlier digits have 10x greater place value than later ones, greedily popping any larger left digit (`st.back() > digit`) whenever a smaller digit arrives makes the prefix minimal. Leftover `k` pops the largest digits at the right end."],
        [ap_obj("a1", "Greedy Monotonic Increasing Stack", "optimal", True, "Maintain a non-decreasing stack of digits removing up to `k` peaks from the left, then trim excess `k` from the tail and strip leading zeros.",
                "Left-to-right greedy peak removal minimizes the highest place values lexicographically.",
                ["Iterate `digit`: pop while `!st.empty() && k > 0 && st.back() > digit`.", "Push `digit` unless leading zero (`st.empty() && digit == '0'`).", "If `k > 0`, pop remaining `k` chars from back.", "Return `st.empty() ? \"0\" : st`."],
                c218, "1892\n21\n0",
                make_trace("p218-d1", "num=\"541892\", k=2", ["digit", "k rem", "st after"], [
                    ["5", 2, "\"5\""], ["4", 1, "pop 5 -> \"4\""], ["1", 0, "pop 4 -> \"1\""], ["8,9,2", 0, "\"1892\""],
                ]), "O(N)", "O(N)", "Each digit pushed and popped at most once.", "Using `string` directly as stack avoids building/reversing an explicit `std::stack`.", vis="stack-queue")],
        "Pop `st.back() > digit` while `k > 0`; skip leading zeros; pop remaining `k` from tail; return `\"0\"` if empty.",
        "Remove K digits to minimize integer value.",
        ["Forgetting leftover `k` on ascending inputs like `\"12345\", k = 2` (must pop `'5', '4'` from back!).", "Returning empty string `\"\"` instead of `\"0\"` when all digits are removed or only zeros remain."],
        ["k >= len -> \"0\"", "Already ascending \"1234\", k=2 -> \"12\"", "Leading zeros \"10200\", k=1 -> \"200\""],
        "Notice using `string st;` directly eliminates both `reverse()` and `std::stack` copying!",
        "Monotonic non-decreasing string-stack pops `> digit`, trims tail `k`, strips leading `'0'`.",
        ["Streamlined with `string` as direct stack + inline leading-zero suppression (note PDF #218 had mangled unnumbered heading)."], [211]
    )

    # #219 Area of Largest Rectangle in Histogram
    c219_b = INC + """int largestRectBrute(const vector<int>& h) {
    int n = (int)h.size(), maxArea = 0;
    for (int i = 0; i < n; i++) {
        int minH = INT_MAX;
        for (int j = i; j < n; j++) {
            minH = min(minH, h[j]);
            maxArea = max(maxArea, minH * (j - i + 1));
        }
    }
    return maxArea;
}

int main() {
    cout << largestRectBrute({2, 1, 5, 6, 2, 3}) << "\\n";
    return 0;
}"""
    c219_2p = INC + """int largestRectTwoPass(const vector<int>& h) {
    int n = (int)h.size();
    vector<int> left(n), right(n);
    stack<int> st;
    for (int i = 0; i < n; i++) {
        while (!st.empty() && h[st.top()] >= h[i]) st.pop();
        left[i] = st.empty() ? 0 : st.top() + 1;
        st.push(i);
    }
    while (!st.empty()) st.pop();
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && h[st.top()] >= h[i]) st.pop();
        right[i] = st.empty() ? n - 1 : st.top() - 1;
        st.push(i);
    }
    int maxA = 0;
    for (int i = 0; i < n; i++) maxA = max(maxA, h[i] * (right[i] - left[i] + 1));
    return maxA;
}

int main() {
    cout << largestRectTwoPass({2, 1, 5, 6, 2, 3}) << "\\n";
    return 0;
}"""
    c219_o = INC + """int largestRectangleArea(const vector<int>& histo) {
    int n = (int)histo.size(), maxA = 0;
    stack<int> st;
    for (int i = 0; i <= n; i++) {
        while (!st.empty() && (i == n || histo[st.top()] >= histo[i])) {
            int height = histo[st.top()];
            st.pop();
            int width = st.empty() ? i : (i - st.top() - 1);
            maxA = max(maxA, height * width);
        }
        st.push(i);
    }
    return maxA;
}

int main() {
    cout << largestRectangleArea({2, 1, 5, 6, 2, 3}) << "\\n";
    cout << largestRectangleArea({2, 4}) << "\\n";
    return 0;
}"""
    std_problem(
        219, "Monotonic Stack Geometry", ["Single-Pass Monotonic Increasing Stack", "PSE + NSE Boundaries"],
        "Find the area of the largest rectangle that fits inside a histogram of bar heights `heights[]` (each bar has width `1`).",
        "Non-negative bar heights array `heights`.", "Maximum rectangular area.",
        ["Bar `h` extends left to just after its Previous Smaller Element (`leftBound = st.top()`) and right to just before its Next Smaller Element (`rightBound = i`) -> width = `i - st.top() - 1` (or `i` if stack emptied)!", "Include sentinel `i == n` to flush every remaining bar at the end"],
        "`[2, 1, 5, 6, 2, 3]` -> `10` (`5 x 2`); `[2, 4]` -> `4`.",
        ["In a two-pass solution, precompute PSE and NSE bounds for every bar.", "In the optimal single-pass solution, maintain an increasing stack of bar indices: whenever `histo[i] <= histo[st.top()]`, `i` is the exact right boundary of the popped bar and the new `st.top()` underneath is its exact left boundary!"],
        [
            ap_obj("a1", "Subarray Running-Minimum Scan", "brute", True, "Try every `[i..j]` span tracking minimum height and `minH * (j - i + 1)`.",
                   "Checks all contiguous rectangles.", ["Double loop over `[i..j]`."],
                   c219_b, "10", make_trace("p219-a1-d1", "[2,1,5,6,2,3]", ["[i..j]", "minH", "Area"], [["[2..3]", 5, "5*2=10"]]),
                   "O(N^2)", "O(1)", "Quadratic bar pairs.", "TLE for N = 10^5.", vis="stack-queue"),
            ap_obj("a2", "Two-Pass Left/Right Smaller Arrays", "better", True, "Compute `left[i]` (PSE+1) and `right[i]` (NSE-1) arrays, then maximize `h[i] * (right[i] - left[i] + 1)`.",
                   "Explicitly materializes both boundaries.", ["Left-to-right stack for `left[i]`, right-to-left stack for `right[i]`."],
                   c219_2p, "10", make_trace("p219-a2-d1", "bar 2 (h=5)", ["left[2]", "right[2]", "Area"], [[2, 3, "5 * (3-2+1) = 10"]]),
                   "O(3N) = O(N)", "O(3N)", "Two stack passes + 2 boundary arrays.", "Uses 3x arrays vs 1 single-pass stack.", stl=["stack"], vis="stack-queue"),
            ap_obj("a3", "Single-Pass Monotonic Increasing Stack + Sentinel", "optimal", True, "Maintain increasing indices; when popped by smaller `histo[i]` (or `i == n`), compute area using `width = st.empty() ? i : i - st.top() - 1`.",
                   "Popping reveals BOTH right boundary `i` and left boundary (new `st.top()`) simultaneously in one pass!",
                   ["Loop `i = 0..n` (sentinel `i == n`).", "While `!st.empty() && (i == n || histo[st.top()] >= histo[i])`: pop `h`, compute `width`, update `maxA`.", "Push `i`."],
                   c219_o, "10\n4",
                   make_trace("p219-a3-d1", "[2, 1, 5, 6, 2, 3]", ["i (h[i])", "Popped h", "New top", "Width * h"], [
                       ["1 (1)", 2, "empty", "1 * 2 = 2"],
                       ["4 (2)", 6, "2 (val 5)", "(4 - 2 - 1) * 6 = 6"],
                       ["4 (2)", 5, "1 (val 1)", "(4 - 1 - 1) * 5 = 10!"],
                       ["6 (end)", "3, 2, 1", "...", "maxA = 10"],
                   ]), "O(2N) = O(N)", "O(N)", "One pass, single stack of indices.", "Core subroutine for Maximal Rectangle (#220).", stl=["stack"], vis="stack-queue"),
        ],
        "Pop bar when `histo[i] <= histo[st.top()]` (`i == n` flushes end); `width = st.empty() ? i : i - st.top() - 1`.",
        "Largest rectangular area under histogram in one O(N) pass.",
        ["Forgetting the `i == n` flush iteration (leaves increasing trailing bars uncomputed!).", "Confusing `width = i - st.top() - 1` vs `i - st.top()` (exclusive of both boundary bars!)."],
        ["Strictly increasing `[1,2,3,4]` (only flushed at `i == n`!)", "Zeros `[0, 0]` -> 0", "Single bar"],
        "Always trace `i == n` flush manually on `[1, 2, 3]` to verify widths `1, 2, 3`.",
        "Single-pass increasing stack + `i == n` sentinel: width `i - st.top() - 1`.",
        [], [211, 220]
    )

    # #220 Maximal Rectangles
    c220 = INC + """int histoMaxArea(const vector<int>& h) {
    int n = (int)h.size(), maxA = 0;
    stack<int> st;
    for (int i = 0; i <= n; i++) {
        while (!st.empty() && (i == n || h[st.top()] >= h[i])) {
            int height = h[st.top()];
            st.pop();
            int width = st.empty() ? i : (i - st.top() - 1);
            maxA = max(maxA, height * width);
        }
        st.push(i);
    }
    return maxA;
}

int maximalRectangle(const vector<vector<int>>& matrix) {
    if (matrix.empty() || matrix[0].empty()) return 0;
    int rows = (int)matrix.size(), cols = (int)matrix[0].size();
    vector<int> heights(cols, 0);
    int maxArea = 0;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            heights[c] = (matrix[r][c] == 1) ? heights[c] + 1 : 0;
        }
        maxArea = max(maxArea, histoMaxArea(heights));
    }
    return maxArea;
}

int main() {
    vector<vector<int>> mat = {
        {1, 0, 1, 0, 0},
        {1, 0, 1, 1, 1},
        {1, 1, 1, 1, 1},
        {1, 0, 0, 1, 0}
    };
    cout << maximalRectangle(mat) << "\\n";
    return 0;
}"""
    std_problem(
        220, "Monotonic Stack Geometry", ["Row-by-Row Histogram Compression"],
        "Given an `R x C` binary matrix of `0`s and `1`s, find the area of the largest sub-rectangle containing only `1`s.",
        "2D binary matrix `matrix`.", "Maximum rectangle area of `1`s.",
        ["Maintain just ONE 1D `heights[C]` array updated row by row (`matrix[r][c] == 1 ? heights[c] + 1 : 0`) -> drops space from `O(R * C)` down to `O(C)`!", "Feed each row's `heights` directly into Largest Rectangle in Histogram (#219)"],
        "`4 x 5` matrix -> `6` (height 2, width 3 on rows 1..2 cols 2..4).",
        ["Every rectangle ending on bottom row `r` sits inside a histogram whose bar heights equal consecutive `1`s vertically above `(r, c)`.", "Updating one 1D `heights` array row by row and running #219 solves the 2D problem in `O(R * C)` time and `O(C)` space!"],
        [ap_obj("a1", "1D Row Histogram Compression + #219 Stack", "optimal", True, "Maintain `heights[cols]` rolling across rows (`+1` on `1`, reset `0` on `0`) and run `histoMaxArea` per row.",
                "Rolling `heights` reduces 2D prefix storage from `O(R*C)` to `O(C)`.",
                ["Guard empty matrix.", "For each row `r`: update `heights[c]` (`+1` if `1`, `0` if `0`).", "Track `max(maxArea, histoMaxArea(heights))`."],
                c220, "6",
                make_trace("p220-d1", "4x5 binary matrix", ["Row r", "heights[0..4]", "Row Max Rect"], [
                    [0, "[1, 0, 1, 0, 0]", 1],
                    [1, "[2, 0, 2, 1, 1]", 3],
                    [2, "[3, 1, 3, 2, 2]", "6 (h=2, w=3!)"],
                    [3, "[4, 0, 0, 3, 0]", "max remains 6"],
                ]), "O(R * C)", "O(C)", "Each of R rows builds heights and runs O(C) histogram stack.", "Space-optimized O(C) beats full R x C prefix matrix.", stl=["stack"], vis="stack-queue")],
        "Accumulate consecutive vertical `1`s into `heights[C]` row by row (`0` resets column) and call Histogram #219.",
        "Largest all-1 rectangle in binary matrix.",
        ["Allocating an `R x C` prefix matrix unnecessarily (`O(C)` rolling array suffices) or forgetting to reset `heights[c] = 0` on `0`!"],
        ["Empty matrix -> 0", "All zeros -> 0", "All ones -> R * C"],
        "Mention #220 = row DP heights + #219 Histogram stack (`O(R*C)` time, `O(C)` space).",
        "Rolling column-height histogram per row -> #219 Largest Rectangle in O(R*C).",
        ["Space-optimized source `O(N*M)` prefix matrix down to `O(M)` rolling `heights` array and added empty-matrix guard."], [219]
    )

    # #221 Sliding Window Maximum
    c221_b = INC + """vector<int> maxSlidingBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size();
    vector<int> res;
    for (int i = 0; i <= n - k; i++) {
        int mx = nums[i];
        for (int j = i + 1; j < i + k; j++) mx = max(mx, nums[j]);
        res.push_back(mx);
    }
    return res;
}

int main() {
    auto r = maxSlidingBrute({4, 0, -1, 3, 5, 3, 6, 8}, 3);
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\\n";
    return 0;
}"""
    c221_o = INC + """vector<int> maxSlidingWindow(const vector<int>& nums, int k) {
    int n = (int)nums.size();
    if (n == 0 || k <= 0 || k > n) return {};
    deque<int> dq; // Decreasing indices: front holds current window max index
    vector<int> res;
    res.reserve(n - k + 1);
    for (int i = 0; i < n; i++) {
        if (!dq.empty() && dq.front() <= i - k) dq.pop_front();
        while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
        dq.push_back(i);
        if (i >= k - 1) res.push_back(nums[dq.front()]);
    }
    return res;
}

int main() {
    auto r = maxSlidingWindow({4, 0, -1, 3, 5, 3, 6, 8}, 3);
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        221, "Monotonic Deque", ["Sliding Window Monotonic Decreasing Deque"],
        "Given array `nums` and window size `k`, return the maximum element inside every contiguous window of length `k` as it slides left to right.",
        "Array `nums` and window size `k`.", "Array of `n - k + 1` window maximums.",
        ["Store *indices* in a `deque<int>` in strictly decreasing value order!", "Front expires when `dq.front() <= i - k`; back pops any elements `<= nums[i]` because newer larger elements dominate older smaller ones forever"],
        "`[4, 0, -1, 3, 5, 3, 6, 8], k = 3` -> `4 3 5 5 6 8`.",
        ["A heap takes `O(N log k)`, whereas a monotonic decreasing deque keeps ONLY potential future maximums (`<= k` indices). Expiring out-of-window front indices and popping `<= nums[i]` from the back yields `O(N)` amortized time."],
        [
            ap_obj("a1", "Per-Window Linear Scan", "brute", True, "Compute `max` over each `[i .. i+k-1]` slice independently.", "Simple window scan.", ["Nested `k`-scan per start index."],
                   c221_b, "4 3 5 5 6 8", make_trace("p221-a1-d1", "k=3", ["Window", "max"], [["[4,0,-1]", 4], ["[0,-1,3]", 3]]),
                   "O(N * K)", "O(1) aux", "Repeats K-1 comparisons every slide.", "TLE when K ~ N/2 (`O(N^2)`).", vis="stack-queue"),
            ap_obj("a2", "Monotonic Decreasing Deque", "optimal", True, "Evict expired `front <= i - k`, pop smaller/equal `back <= nums[i]`, push `i`, emit `nums[dq.front()]` once `i >= k - 1`.",
                   "Every index enters and leaves the deque at most once, keeping `dq.front()` strictly equal to the current window maximum.",
                   ["Pop front if `dq.front() <= i - k`.", "Pop back while `nums[dq.back()] <= nums[i]`.", "Push `i`; if `i >= k - 1`, record `nums[dq.front()]`."],
                   c221_o, "4 3 5 5 6 8",
                   make_trace("p221-a2-d1", "[4,0,-1,3,5,3,6,8], k=3", ["i (val)", "dq values", "Window Max"], [
                       ["0..2 (4,0,-1)", "[4, 0, -1]", 4],
                       ["3 (3)", "[3] (4 expired!)", 3],
                       ["4 (5)", "[5] (3 popped)", 5],
                       ["5 (3)", "[5, 3]", 5],
                       ["6 (6)", "[6]", 6],
                       ["7 (8)", "[8]", 8],
                   ]), "O(2N) = O(N)", "O(K)", "Deque holds at most `k` indices; amortized O(1) per slide.", "Requires storing indices (not values) so window expiry `dq.front() <= i - k` works!", stl=["deque"], vis="stack-queue"),
        ],
        "Monotonic decreasing `deque<int>` of **indices**: expire `front <= i - k`, pop `back <= cur`, read `nums[dq.front()]`.",
        "Maximum of every sliding window of size K in O(N).",
        ["Storing values instead of indices (cannot tell when `dq.front()` falls out of `[i-k+1..i]`!).", "Forgetting `k <= 0 || k > n` bounds."],
        ["k == 1 -> copy of nums", "k == n -> single max", "Strict `<=` vs `<` in back pop (both give max; `<=` expires duplicates earlier!)"],
        "Always point out `<=` vs `<` at back pop: popping `<= nums[i]` shrinks deque size cleanly on plateaus without changing max.",
        "Decreasing index `deque`: expire front (`<= i - k`), pop back (`<= cur`), answer is `front`.",
        ["Added `n == 0 || k <= 0 || k > n` guard and used `<= nums[i]` to evict stale equal duplicates earlier."], [209, 226]
    )

    # #222 Stock Span Problem
    c222_b = INC + """vector<int> stockSpanBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n);
    for (int i = 0; i < n; i++) {
        int span = 0;
        for (int j = i; j >= 0 && arr[j] <= arr[i]; j--) span++;
        ans[i] = span;
    }
    return ans;
}

int main() {
    auto r = stockSpanBrute({120, 100, 60, 80, 90, 110, 115});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\\n";
    return 0;
}"""
    c222_o = INC + """vector<int> stockSpan(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n);
    stack<int> st; // Decreasing prices (stores day indices)
    for (int i = 0; i < n; i++) {
        while (!st.empty() && arr[st.top()] <= arr[i]) st.pop();
        ans[i] = st.empty() ? (i + 1) : (i - st.top());
        st.push(i);
    }
    return ans;
}

int main() {
    auto r = stockSpan({120, 100, 60, 80, 90, 110, 115});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        222, "Monotonic Stack", ["Previous Greater Element (Online Span)"],
        "Compute the Stock Span for each day `i`: the maximum number of consecutive days immediately preceding `i` (including day `i`) with `price <= price[i]`.",
        "Daily price array `arr`.", "Span integer per day.",
        ["Equivalent to finding the index of the **Previous Strictly Greater Element** (`PGE`): `span = i - pgeIdx` (or `i + 1` if none exists)!"],
        "`[120, 100, 60, 80, 90, 110, 115]` -> `1 1 1 2 3 5 6`.",
        ["Maintain a monotonic decreasing stack of day indices (online streaming friendly!). Pop all past days with price `<= arr[i]`; the remaining top is the nearest day with strictly higher price, giving `span = i - st.top()`."],
        [
            ap_obj("a1", "Backward Streak Scan", "brute", True, "Walk backward from `i` counting consecutive prices `<= arr[i]`.",
                   "Counts consecutive qualifying days directly.", ["Break on first `arr[j] > arr[i]`."],
                   c222_b, "1 1 1 2 3 5 6", make_trace("p222-a1-d1", "day 5 (110)", ["Backward", "Span"], [["110>=90,80,60,100 (<120)", 5]]),
                   "O(N^2)", "O(1) aux", "Quadratic backward scans on ascending prices.", "Slow on monotonically rising streams.", vis="stack-queue"),
            ap_obj("a2", "Online Monotonic Decreasing Stack (`i - PGE`)", "optimal", True, "Pop indices with `arr[st.top()] <= arr[i]`, compute `st.empty() ? i + 1 : i - st.top()`, push `i`.",
                   "Only days strictly taller than all intermediate days can cap future spans.",
                   ["For each day `i`: pop while `arr[st.top()] <= arr[i]`.", "`ans[i] = st.empty() ? i + 1 : i - st.top()`.", "Push `i`."],
                   c222_o, "1 1 1 2 3 5 6",
                   make_trace("p222-a2-d1", "[120, 100, 60, 80, 90, 110, 115]", ["Day i (price)", "Popped", "Top idx", "Span"], [
                       ["0 (120)", "-", "empty", "0+1 = 1"],
                       ["1 (100)", "-", "0 (120)", "1-0 = 1"],
                       ["2 (60)", "-", "1 (100)", "2-1 = 1"],
                       ["5 (110)", "90,80,60,100", "0 (120)", "5-0 = 5"],
                   ]), "O(N)", "O(N)", "Amortized O(1) per streaming `next(price)` call.", "Naturally supports LeetCode 901 `StockSpanner` online class.", stl=["stack"], vis="stack-queue"),
        ],
        "Stock Span[i] = `i - PGE_index` (`i + 1` if stack empty) using L->R monotonic decreasing stack popping `<=`.",
        "Consecutive previous days <= current price (Previous Greater Element).",
        ["Popping strictly `<` instead of `<=` (stops early on equal prices instead of absorbing them into the span!)."],
        ["All equal `[50, 50, 50] -> [1, 2, 3]`", "Strictly increasing -> `[1, 2, ..., N]`"],
        "Mention LeetCode 901 `StockSpanner` online variant: store `{price, span}` pairs on stack and accumulate `span += st.top().second`!",
        "L->R monotonic decreasing stack pops `<=`: span = `i - st.top()` (or `i + 1`).",
        [], [209]
    )

    # #223 Celebrity Problem
    c223_b = INC + """int celebrityBrute(const vector<vector<int>>& M) {
    int n = (int)M.size();
    vector<int> iKnow(n, 0), knowMe(n, 0);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (i != j && M[i][j] == 1) { iKnow[i]++; knowMe[j]++; }
        }
    }
    for (int i = 0; i < n; i++) {
        if (knowMe[i] == n - 1 && iKnow[i] == 0) return i;
    }
    return -1;
}

int main() {
    cout << celebrityBrute({{0,1,1,0},{0,0,0,0},{1,1,0,0},{0,1,1,0}}) << "\\n";
    return 0;
}"""
    c223_o = INC + """int celebrity(const vector<vector<int>>& M) {
    int n = (int)M.size();
    if (n == 0) return -1;
    int top = 0, down = n - 1;
    while (top < down) {
        if (M[top][down] == 1) top++;
        else if (M[down][top] == 1) down--;
        else { top++; down--; }
    }
    if (top >= n) return -1;
    for (int i = 0; i < n; i++) {
        if (i != top && (M[top][i] == 1 || M[i][top] == 0)) return -1;
    }
    return top;
}

int main() {
    cout << celebrity({{0,1,1,0},{0,0,0,0},{1,1,0,0},{0,1,1,0}}) << "\\n";
    cout << celebrity({{0,0},{0,0}}) << "\\n";
    return 0;
}"""
    std_problem(
        223, "Two-Pointer Elimination", ["Pairwise Candidate Elimination"],
        "In a party of `N` people with `M[i][j] = 1` meaning `i` knows `j`, a celebrity is known by all `N - 1` others (`M[k][c] == 1`) and knows nobody (`M[c][k] == 0`). Find the celebrity index or `-1`.",
        "`N x N` matrix `M`.", "Celebrity index (`0..N-1`) or `-1`.",
        ["At most ONE celebrity can exist (because two celebrities would have to know and not know each other — contradiction!)", "Comparing any `(a, b)` ALWAYS eliminates at least one non-celebrity in `O(1)`!"],
        "4x4 matrix -> `1`; `{{0,0},{0,0}} -> -1`.",
        ["Start `top = 0, down = N - 1`. If `top` knows `down`, `top` isn't a celebrity; else if `down` knows `top`, `down` isn't a celebrity; if neither knows the other, NEITHER can be known by everyone!", "Verify the lone surviving candidate explicitly across row and column in `O(N)`."],
        [
            ap_obj("a1", "Indegree / Outdegree Matrix Count", "brute", True, "Tally `knowMe[j]` and `iKnow[i]` over all `N^2` entries and find `knowMe == N-1 && iKnow == 0`.",
                   "Direct graph degree check.", ["Scan entire matrix, check degrees."],
                   c223_b, "1", make_trace("p223-a1-d1", "4x4 M", ["i", "iKnow", "knowMe"], [[1, 0, "3 == N-1 -> celeb"]]),
                   "O(N^2)", "O(N)", "Reads entire matrix.", "Two pointers only queries `O(N)` cells!", vis="stack-queue"),
            ap_obj("a2", "Two-Pointer Elimination + Linear Verify", "optimal", True, "Shrink `[top, down]` by querying `M[top][down]` / `M[down][top]`, then verify the survivor.",
                   "Elimination proves only `top` *could* be a celebrity; verification checks whether they actually satisfy both rules.",
                   ["While `top < down`: eliminate based on `M[top][down]` and `M[down][top]`.", "If `top >= n` return `-1`.", "Verify for all `i != top`: `M[top][i] == 0 && M[i][top] == 1`."],
                   c223_o, "1\n-1",
                   make_trace("p223-a2-d1", "4x4 M", ["top", "down", "Query", "Eliminated"], [
                       [0, 3, "M[0][3]=0, M[3][0]=0", "neither -> top=1, down=2"],
                       [1, 2, "M[1][2]=0, M[2][1]=1", "down-- -> down=1 (cand=1)"],
                       ["verify 1", "-", "row 1 all 0, col 1 all 1", "return 1!"],
                   ]), "O(3N) = O(N)", "O(1)", "Eliminates 1 or 2 people per step, then 1 verification pass.", "Classic stack alternative pops two candidates `(a, b)` repeatedly with identical O(N) complexity.", vis="stack-queue"),
        ],
        "Pairwise eliminate in `[top, down]` using `M[a][b]` (O(N)), then verify survivor's row=0 and col=1.",
        "Find graph sink with in-degree `N-1`, out-degree `0` in O(N).",
        ["Skipping the final verification loop (returns a false candidate when NO celebrity exists!).", "Assuming diagonal `M[c][c]` matters in verification (`if (i != top)` handles both `M[c][c]=0` and `1`!)."],
        ["No celebrity (`{{0,0},{0,0}} -> -1`)", "Single person (`[[0]] -> 0`)"],
        "Mention the Stack equivalence too (`push 0..N-1`, pop two, push survivor) — two pointers simply removes the `O(N)` stack!",
        "Eliminate non-celebrities inward `(top, down)`, then verify survivor in O(N), O(1).",
        ["Added empty matrix & `top >= n` bounds check plus no-celebrity test case."], [201]
    )

    # #224 Implement LRU Cache
    c224 = INC + """class LRUCache {
    struct Node {
        int key, val;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), prev(nullptr), next(nullptr) {}
    };
    int cap;
    unordered_map<int, Node*> mp;
    Node *head, *tail;

    void addAfterHead(Node* node) {
        Node* nxt = head->next;
        node->next = nxt;
        node->prev = head;
        head->next = node;
        nxt->prev = node;
    }
    void removeNode(Node* node) {
        node->prev->next = node->next;
        node->next->prev = node->prev;
    }
public:
    LRUCache(int capacity) : cap(capacity) {
        head = new Node(-1, -1);
        tail = new Node(-1, -1);
        head->next = tail;
        tail->prev = head;
    }
    ~LRUCache() {
        for (Node* cur = head; cur != nullptr; ) {
            Node* nxt = cur->next;
            delete cur;
            cur = nxt;
        }
    }
    int get(int key) {
        auto it = mp.find(key);
        if (it == mp.end()) return -1;
        Node* node = it->second;
        removeNode(node);
        addAfterHead(node);
        return node->val;
    }
    void put(int key, int value) {
        if (cap <= 0) return;
        auto it = mp.find(key);
        if (it != mp.end()) {
            Node* node = it->second;
            node->val = value;
            removeNode(node);
            addAfterHead(node);
            return;
        }
        if ((int)mp.size() == cap) {
            Node* lru = tail->prev;
            mp.erase(lru->key);
            removeNode(lru);
            delete lru;
        }
        Node* node = new Node(key, value);
        addAfterHead(node);
        mp[key] = node;
    }
};

int main() {
    LRUCache cache(2);
    cache.put(1, 1); cache.put(2, 2);
    cout << cache.get(1) << " ";
    cache.put(3, 3);
    cout << cache.get(2) << " ";
    cache.put(4, 4);
    cout << cache.get(1) << " " << cache.get(3) << " " << cache.get(4) << "\\n";
    return 0;
}"""
    std_problem(
        224, "Cache Design (DLL + HashMap)", ["HashMap + Doubly Linked List"],
        "Design a Least Recently Used (LRU) Cache supporting `O(1)` average `get(key)` and `put(key, value)` with fixed capacity.",
        "Capacity and `get`/`put` operations.", "Return values for `get` sequence.",
        ["`unordered_map<int, Node*>` gives O(1) key lookup", "Doubly Linked List with sentinel `head` (MRU) and `tail` (LRU) gives O(1) unlinking + re-insertion at front without null edge cases!", "Always `delete` evicted nodes to avoid memory leaks!"],
        "`cap=2: put(1,1), put(2,2), get(1)->1, put(3,3) [evicts 2], get(2)->-1, put(4,4) [evicts 1], get(1)->-1, get(3)->3, get(4)->4`.",
        ["Combine an `unordered_map<int, Node*>` (for `O(1)` random lookup) with a Doubly Linked List flanked by sentinel `head` and `tail` nodes (for `O(1)` recency promotion and LRU tail eviction)."],
        [ap_obj("a1", "HashMap + Sentinel Doubly Linked List", "optimal", True, "Keep MRU right after `head` and LRU right before `tail`; move accessed nodes to front and evict `tail->prev` when full.",
                "Sentinel nodes eliminate null head/tail checks during `addAfterHead` and `removeNode`, guaranteeing true `O(1)` mutations.",
                ["Init dummy `head <-> tail`.", "`get`: lookup in map; if found, unlink & move after `head`.", "`put`: update & promote existing key, else evict & delete `tail->prev` if full, then insert new node after `head`."],
                c224, "1 -1 -1 3 4",
                make_trace("p224-d1", "cap=2", ["Op", "DLL Order (MRU->LRU)", "Out"], [
                    ["put(1,1), put(2,2)", "[2, 1]", "-"],
                    ["get(1) -> 1", "[1, 2]", 1],
                    ["put(3,3) evict 2", "[3, 1]", "-"],
                    ["get(2)", "[3, 1]", -1],
                    ["put(4,4) evict 1", "[4, 3]", "-"],
                ]), "O(1) avg `get` & `put`", "O(capacity)", "Hash map lookup + constant DLL pointer updates.", "In C++, `std::list` + `unordered_map<int, list<pair<int,int>>::iterator>` is an STL alternative via `splice()`.", stl=["unordered_map"], vis="stack-queue")],
        "HashMap (`key -> Node*`) for O(1) lookup + sentinel Doubly Linked List (`head=MRU`, `tail=LRU`) for O(1) recency move/evict.",
        "Design O(1) LRU Cache.",
        ["Leaking memory by calling `removeNode(lru)` without `delete lru` (fixed here!).", "Updating an existing key in `put` without updating its recency to MRU front."],
        ["Capacity <= 0", "`put` updating value of an *existing* key when cache is already at full capacity!"],
        "Mention `cap == 0` guard and updating `node->val = value` in-place without freeing & reallocating on existing keys.",
        "HashMap -> DLL Node* with dummy head(MRU)/tail(LRU) moves/evicts in O(1).",
        ["Added `delete lru` on eviction (source leaked evicted nodes), added RAII `~LRUCache()`, updated existing node value in place, and guarded `cap <= 0`."], [127, 225]
    )

    # #225 LFU Cache
    c225 = INC + """class LFUCache {
    struct Node {
        int key, val, cnt;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), cnt(1), prev(nullptr), next(nullptr) {}
    };
    struct FreqList {
        int size = 0;
        Node *head, *tail;
        FreqList() {
            head = new Node(0, 0);
            tail = new Node(0, 0);
            head->next = tail;
            tail->prev = head;
        }
        ~FreqList() {
            for (Node* c = head; c != nullptr; ) { Node* nxt = c->next; delete c; c = nxt; }
        }
        void addFront(Node* node) {
            Node* nxt = head->next;
            node->next = nxt; node->prev = head;
            head->next = node; nxt->prev = node;
            size++;
        }
        void removeNode(Node* node) {
            node->prev->next = node->next;
            node->next->prev = node->prev;
            size--;
        }
    };
    int maxSize, curSize = 0, minFreq = 0;
    unordered_map<int, Node*> keyNode;
    unordered_map<int, FreqList*> freqMap;

    void touch(Node* node) {
        freqMap[node->cnt]->removeNode(node);
        if (node->cnt == minFreq && freqMap[node->cnt]->size == 0) minFreq++;
        node->cnt++;
        if (!freqMap.count(node->cnt)) freqMap[node->cnt] = new FreqList();
        freqMap[node->cnt]->addFront(node);
    }
public:
    LFUCache(int capacity) : maxSize(capacity) {}
    ~LFUCache() { for (auto& [f, lst] : freqMap) delete lst; }

    int get(int key) {
        auto it = keyNode.find(key);
        if (it == keyNode.end()) return -1;
        touch(it->second);
        return it->second->val;
    }
    void put(int key, int value) {
        if (maxSize <= 0) return;
        auto it = keyNode.find(key);
        if (it != keyNode.end()) {
            it->second->val = value;
            touch(it->second);
            return;
        }
        if (curSize == maxSize) {
            FreqList* lst = freqMap[minFreq];
            Node* evict = lst->tail->prev;
            keyNode.erase(evict->key);
            lst->removeNode(evict);
            delete evict;
            curSize--;
        }
        curSize++;
        minFreq = 1;
        Node* node = new Node(key, value);
        if (!freqMap.count(1)) freqMap[1] = new FreqList();
        freqMap[1]->addFront(node);
        keyNode[key] = node;
    }
};

int main() {
    LFUCache cache(2);
    cache.put(1, 1); cache.put(2, 2);
    cout << cache.get(1) << " ";
    cache.put(3, 3);
    cout << cache.get(2) << " " << cache.get(3) << " ";
    cache.put(4, 4);
    cout << cache.get(1) << " " << cache.get(3) << " " << cache.get(4) << "\\n";
    return 0;
}"""
    std_problem(
        225, "Cache Design (DLL + HashMap)", ["Frequency Buckets of LRU DLLs"],
        "Design a Least Frequently Used (LFU) Cache supporting `O(1)` average `get(key)` and `put(key, value)`, breaking frequency ties by evicting the Least Recently Used (LRU) key.",
        "Capacity and `get`/`put` operations.", "Return values for sample sequence.",
        ["Use TWO hash maps: `keyNode[key]` -> `Node*` and `freqMap[freq]` -> `FreqList` (a DLL ordered MRU->LRU for that exact frequency!)", "Notice `minFreq` can only increment by `1` during `touch(node)` (when `node->cnt == minFreq` and old bucket becomes empty), and resets to `1` whenever a brand-new key enters!"],
        "`cap=2: put(1,1), put(2,2), get(1)->1, put(3,3) [evict 2], get(2)->-1, get(3)->3, put(4,4) [evict 1], get(1)->-1, get(3)->3, get(4)->4`.",
        ["Keep one DLL per frequency bucket (`freqMap`). Accessing or updating a key promotes its node from bucket `f` to `f + 1` (incrementing `minFreq` if bucket `f` empties out). Eviction simply deletes `freqMap[minFreq]->tail->prev` in `O(1)`!"],
        [ap_obj("a1", "Dual-Map (`keyNode` + `freq -> LRU DLL`) + `minFreq`", "optimal", True, "Map each frequency to an LRU doubly linked list and track `minFreq` across `touch` and `put`.",
                "Incrementing `node->cnt` by 1 means `minFreq` either increments by 1 (if its old bucket emptied) or resets to 1 on new insertion — never needing a heap!",
                ["`touch(node)`: remove from `freqMap[cnt]`, increment `minFreq` if `cnt == minFreq && size == 0`, add front of `freqMap[cnt + 1]`.", "`put` existing: update value and `touch`.", "`put` new: if full delete `freqMap[minFreq]->tail->prev`, insert in bucket `1` with `minFreq = 1`."],
                c225, "1 -1 3 -1 3 4",
                make_trace("p225-d1", "cap=2", ["Op", "Buckets (freq: [MRU..LRU])", "minFreq", "Out"], [
                    ["put(1,1), put(2,2)", "f1:[2, 1]", 1, "-"],
                    ["get(1)", "f1:[2], f2:[1]", 1, 1],
                    ["put(3,3) evict 2", "f1:[3], f2:[1]", 1, "-"],
                    ["get(3)", "f2:[3, 1] (f1 empty -> minFreq=2!)", 2, 3],
                    ["put(4,4) evict 1", "f1:[4], f2:[3]", 1, "-"],
                ]), "O(1) avg `get` & `put`", "O(capacity)", "No log N min-heap needed because frequency changes by +1 or resets to 1.", "Ensure evicted nodes are `delete`d properly.", stl=["unordered_map"], vis="stack-queue")],
        "Bucket nodes by frequency (`freq -> LRU DLL`); track `minFreq` (bumps by +1 when old bucket empties, resets to 1 on insert).",
        "Design O(1) LFU Cache with LRU tie-breaking.",
        ["Updating an existing key via `put` WITHOUT checking `maxSize == 0` or promoting its frequency.", "Forgetting to `delete evict` on eviction or `delete` buckets in destructor."],
        ["capacity == 0 -> all get return -1, put no-ops", "Tie-breaking between equal-freq items (evict LRU = tail->prev)"],
        "Be ready to prove WHY `minFreq++` never skips a gap on `touch` (`node` itself moved to `minFreq + 1`, so `minFreq + 1` is guaranteed non-empty!).",
        "HashMap + `freq -> LRU DLL` buckets + `minFreq` tracker runs in O(1).",
        ["Added `delete evict` on eviction (preventing memory leaks) and RAII destructors for `FreqList` and `LFUCache`."], [224]
    )
