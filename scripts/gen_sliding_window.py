from dsa_gen_helpers import INC, ap_obj, finalize_chapter, make_trace, std_problem


def build_sliding_window():
    # #226 Length of Longest Substring without any Repeating Character
    c226_b = INC + """int lengthOfLongestSubstringBrute(const string& s) {
    int n = (int)s.size(), maxLen = 0;
    for (int i = 0; i < n; i++) {
        bool seen[256] = {false};
        for (int j = i; j < n; j++) {
            unsigned char ch = (unsigned char)s[j];
            if (seen[ch]) break;
            seen[ch] = true;
            maxLen = max(maxLen, j - i + 1);
        }
    }
    return maxLen;
}

int main() {
    cout << lengthOfLongestSubstringBrute("abcddabac") << "\\n";
    return 0;
}"""
    c226_o = INC + """int lengthOfLongestSubstring(const string& s) {
    int n = (int)s.size();
    int lastSeen[256];
    fill(begin(lastSeen), end(lastSeen), -1);
    int left = 0, maxLen = 0;
    for (int right = 0; right < n; right++) {
        unsigned char ch = (unsigned char)s[right];
        if (lastSeen[ch] != -1) {
            left = max(left, lastSeen[ch] + 1);
        }
        lastSeen[ch] = right;
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << lengthOfLongestSubstring("abcddabac") << "\\n";
    cout << lengthOfLongestSubstring("aaabbbccc") << "\\n";
    cout << lengthOfLongestSubstring("abba") << "\\n";
    return 0;
}"""
    std_problem(
        226, "Variable Window + Last-Seen Jump", ["Sliding Window with Last-Seen Index"],
        "Find the length of the longest contiguous substring of `s` containing zero duplicate characters.",
        "String `s`.", "Integer length of longest unique-character substring.",
        ["MUST use `left = max(left, lastSeen[ch] + 1)` — plain `left = lastSeen[ch] + 1` jumps BACKWARD on `" + '"abba"' + "` when seeing the second `'a'` after `left` already jumped to index 2!"],
        "`\"abcddabac\"` -> `4` (`\"abcd\"`); `\"aaabbbccc\"` -> `2`; `\"abba\"` -> `2`.",
        ["Instead of shrinking `left` step-by-step in an inner `while` loop, store each character's last seen index and jump `left` immediately past `lastSeen[ch]` whenever `lastSeen[ch] >= left`."],
        [
            ap_obj("a1", "Substrings Starting at Each `i`", "brute", True, "Try every start index `i` and break on first repeated ASCII character.",
                   "Exhaustive start check.", ["Check `seen[s[j]]`, stop on repeat."],
                   c226_b, "4", make_trace("p226-a1-d1", "abcdd", ["i=0..3", "j=4 ('d')"], [["abcd len 4", "seen['d']==true -> break"]]),
                   "O(N^2)", "O(1) (256 bools)", "Nested scans up to duplicate.", "Quadratic on all-unique strings.", vis="array"),
            ap_obj("a2", "Single-Pass Jump Sliding Window (`lastSeen[256]`)", "optimal", True, "Update `left = max(left, lastSeen[ch] + 1)` on every character in one linear sweep.",
                   "Clamping with `max(left, ...)` guarantees `left` never moves backward even when encountering stale characters outside `[left, right]`.",
                   ["Init `lastSeen[256] = {-1}`, `left = 0`.", "For each `right`: `left = max(left, lastSeen[s[right]] + 1)`, update `lastSeen[s[right]] = right`, update `maxLen`."],
                   c226_o, "4\n2\n2",
                   make_trace("p226-a2-d1", "s = \"abba\"", ["right (ch)", "lastSeen[ch]", "left = max(left, last+1)", "maxLen"], [
                       ["0 (a)", -1, 0, 1], ["1 (b)", -1, 0, 2], ["2 (b)", 1, 2, 2], ["3 (a)", 0, "max(2, 0+1) = 2 (no jump back!)", 2],
                   ]), "O(N)", "O(1) (256 ints)", "Exact single pass `O(N)` without inner `while` loop.", "Assumes extended ASCII (`unsigned char` cast prevents negative index UB).", vis="array"),
        ],
        "Jump `left = max(left, lastSeen[s[right]] + 1)` so stale duplicates before `left` never pull `left` backward.",
        "Longest substring without repeating characters.",
        ["Writing `left = lastSeen[ch] + 1` without `max(left, ...)` (fails `" + '"abba"' + "`!).", "Indexing `hash[s[r]]` directly without `(unsigned char)`."],
        ["Empty string -> 0", "\"abba\" (stale index jump-back test)", "Non-ASCII / negative char cast"],
        "Always dry-run `" + '"abba"' + "`! It proves why `max(left, lastSeen[ch] + 1)` is mandatory.",
        "Store `lastSeen[256]`, jump `left = max(left, lastSeen[ch] + 1)`, maximize `right - left + 1`.",
        ["Cast `(unsigned char)s[right]` safely before indexing `lastSeen[256]` and added `" + '"abba"' + "` test."], [234]
    )

    # #227 Max Consecutive Ones III
    c227_b = INC + """int longestOnesBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size(), maxLen = 0;
    for (int i = 0; i < n; i++) {
        int zeros = 0;
        for (int j = i; j < n; j++) {
            if (nums[j] == 0) zeros++;
            if (zeros > k) break;
            maxLen = max(maxLen, j - i + 1);
        }
    }
    return maxLen;
}

int main() {
    cout << longestOnesBrute({1,1,1,0,0,0,1,1,1,1,0}, 3) << "\\n";
    return 0;
}"""
    c227_bet = INC + """int longestOnesWhile(const vector<int>& nums, int k) {
    int left = 0, zeros = 0, maxLen = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (nums[right] == 0) zeros++;
        while (zeros > k) {
            if (nums[left++] == 0) zeros--;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << longestOnesWhile({1,1,1,0,0,0,1,1,1,1,0}, 3) << "\\n";
    return 0;
}"""
    c227_o = INC + """int longestOnes(const vector<int>& nums, int k) {
    int left = 0, zeros = 0, maxLen = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (nums[right] == 0) zeros++;
        if (zeros > k) {
            if (nums[left++] == 0) zeros--;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << longestOnes({1,1,1,0,0,0,1,1,1,1,0}, 3) << "\\n";
    cout << longestOnes({0,0,1,1,1,0,1,1,1,0,0,0,0,1,1,1,1}, 3) << "\\n";
    return 0;
}"""
    std_problem(
        227, "At-Most Budget Sliding Window", ["Non-Shrinking Window (`if` vs `while`)"],
        "Given binary array `nums` and integer `k`, return the maximum length of contiguous `1`s achievable by flipping at most `k` zeros.",
        "Binary array `nums` and integer `k`.", "Maximum subarray length with `<= k` zeros.",
        ["Non-shrinking window trick: once a max window of size `L` is found, we never need to shrink below `L` — shifting `left++` by 1 (`if (zeros > k)`) keeps window size monotonic in strict `O(N)` without an inner `while`!"],
        "`[1,1,1,0,0,0,1,1,1,1,0], k=3` -> `10`; `k=3` ex 2 -> `9`.",
        ["Finding the longest subarray with at most `k` zeros expands `right` step by step. Replacing `while (zeros > k)` with `if (zeros > k)` slides the window smoothly without decreasing its peak length, ensuring `O(N)` strictly once per element."],
        [
            ap_obj("a1", "Nested Zero Count", "brute", True, "Try every start index `i` and stop extending `j` when `zeros > k`.", "Direct subarray check.", ["Stop when zero count exceeds `k`."],
                   c227_b, "10", make_trace("p227-a1-d1", "k=3", ["i..j", "zeros", "len"], [["[1..10]", 3, 10]]),
                   "O(N^2)", "O(1)", "Quadratic loops.", "TLE for N = 10^5.", vis="array"),
            ap_obj("a2", "Standard `while`-Shrink Sliding Window", "better", True, "Maintain valid window invariant (`zeros <= k`) strictly via `while (zeros > k) left++`.",
                   "Amortized O(2N) = O(N) because `left` moves forward at most N times.", ["Expand `right`, shrink `left` in `while` loop until valid, update `maxLen`."],
                   c227_bet, "10", make_trace("p227-a2-d1", "k=3", ["right", "zeros", "left after while", "len"], [[10, "4>3", 1, 10]]),
                   "O(2N) = O(N)", "O(1)", "Each pointer visits elements once.", "Up to 2N pointer moves.", vis="array"),
            ap_obj("a3", "Monotonic Window Width (`if` Instead of `while`)", "optimal", True, "Only advance `left` by 1 whenever `zeros > k` so window width never shrinks.",
                   "Because we only seek maximum length, if current window is invalid we hold its length flat until enough zeros exit to make a *strictly valid* larger/equal window.",
                   ["Expand `right`, increment `zeros` on `0`.", "If `zeros > k`, decrement `zeros` if `nums[left] == 0` and increment `left` ONCE.", "Answer is `right - left + 1` (or `n - left` at end)."],
                   c227_o, "10\n9",
                   make_trace("p227-a3-d1", "[1,1,1,0,0,0,1], k=2", ["right", "zeros", "left", "width"], [
                       ["4 (0)", 2, 0, 5], ["5 (0)", "3>2 -> shift left=1", 1, "5 (held flat)"], ["6 (1)", 3, 2, "5 -> maxLen=5"],
                   ]), "O(N)", "O(1)", "Single pass `N` steps without inner loop.", "Caution: `if` trick ONLY finds *max length*, NOT shortest window or subarray count!", vis="array"),
        ],
        "Maximize subarray with `zeros <= k`: either shrink with `while (zeros > k)` (`O(2N)`) or slide once with `if (zeros > k)` (`O(N)`).",
        "Longest contiguous sequence after at most K flips.",
        ["Using the `if (zeros > k)` trick when asked to COUNT subarrays or find MINIMUM window — `if` leaves temporary invalid windows and ONLY works for *maximum length*!"],
        ["k == 0 (pure max consecutive 1s)", "k >= total zeros -> N"],
        "Always explain WHY `if` trick is valid ONLY for maximizing length and invalid for counting subarrays!",
        "Window with `zeros <= k`: `if (zeros > k)` preserves peak width in O(N).",
        [], [229]
    )

    # #228 Fruit Into Baskets
    c228_b = INC + """int totalFruitBrute(const vector<int>& fruits) {
    int n = (int)fruits.size(), best = 0;
    for (int i = 0; i < n; i++) {
        unordered_map<int, int> mp;
        for (int j = i; j < n; j++) {
            mp[fruits[j]]++;
            if (mp.size() > 2) break;
            best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    cout << totalFruitBrute({1, 2, 1}) << "\\n";
    return 0;
}"""
    c228_map = INC + """int totalFruitMap(const vector<int>& fruits) {
    unordered_map<int, int> mp;
    int left = 0, best = 0;
    for (int right = 0; right < (int)fruits.size(); right++) {
        mp[fruits[right]]++;
        if (mp.size() > 2) {
            mp[fruits[left]]--;
            if (mp[fruits[left]] == 0) mp.erase(fruits[left]);
            left++;
        }
        best = max(best, right - left + 1);
    }
    return best;
}

int main() {
    cout << totalFruitMap({1, 2, 3, 2, 2}) << "\\n";
    return 0;
}"""
    c228_o = INC + """int totalFruit(const vector<int>& fruits) {
    int last = -1, secondLast = -1;
    int lastStreak = 0, cur = 0, best = 0;
    for (int f : fruits) {
        if (f == last || f == secondLast) cur++;
        else cur = lastStreak + 1;
        if (f == last) lastStreak++;
        else {
            lastStreak = 1;
            secondLast = last;
            last = f;
        }
        best = max(best, cur);
    }
    return best;
}

int main() {
    cout << totalFruit({1, 2, 1}) << "\\n";
    cout << totalFruit({1, 2, 3, 2, 2}) << "\\n";
    cout << totalFruit({1, 2, 1, 2, 3}) << "\\n";
    return 0;
}"""
    std_problem(
        228, "At-Most-K Distinct Window", ["At Most 2 Distinct Types", "Two-State Streak Tracker"],
        "Find the length of the longest contiguous subarray containing at most `2` distinct fruit types.",
        "Integer array `fruits`.", "Maximum number of fruits collectable.",
        ["Literally 'Longest Subarray with At Most 2 Distinct Elements'!", "State-machine optimization drops hash-map overhead completely by tracking only `lastFruit`, `secondLastFruit`, and consecutive `lastStreak`"],
        "`[1, 2, 1] -> 3`; `[1, 2, 3, 2, 2] -> 4`; `[1, 2, 1, 2, 3] -> 4`.",
        ["Maintain an `atMost(2)` sliding window with a frequency map (`O(N)` time, `O(1)` 3-entry map), OR track the last two types directly: when a third type arrives, the surviving suffix starts with the trailing consecutive streak of `lastFruit` plus `1`."],
        [
            ap_obj("a1", "Brute Force Distinct Check", "brute", True, "Try every subarray breaking once `basket.size() > 2`.", "Enumerates all starts.", ["Break at 3rd fruit type."],
                   c228_b, "3", make_trace("p228-a1-d1", "[1,2,1]", ["i..j", "size"], [["0..2", 3]]),
                   "O(N^2)", "O(1)", "Quadratic starts.", "TLE for large inputs.", vis="array"),
            ap_obj("a2", "Sliding Window with Frequency Map", "better", True, "Expand `right`; when `mp.size() > 2` erase/decrement `fruits[left]` once and shift `left`.",
                   "Generalizes cleanly to any `K` distinct types (#234).", ["Keep frequency map of window, `if (mp.size() > 2)` shrink once."],
                   c228_map, "4", make_trace("p228-a2-d1", "[1,2,3,2,2]", ["right", "mp keys", "best"], [[4, "{2,3}", 4]]),
                   "O(N)", "O(1) (<= 3 map keys)", "Hash operations per step.", "Slight hash map constant factor vs pure registers.", stl=["unordered_map"], vis="array"),
            ap_obj("a3", "Zero-Map Streak Tracker (`O(N), O(1)` Registers)", "optimal", True, "Track `last`, `secondLast`, and `lastStreak` to reset window in `O(1)` when a 3rd fruit appears.",
                   "Dropping a 3rd type only preserves the trailing run of the immediately preceding fruit (`lastStreak`) + 1.",
                   ["If `f == last || f == secondLast` `cur++`; else `cur = lastStreak + 1`.", "Update `lastStreak`, `secondLast`, `last`.", "Maximize `cur`."],
                   c228_o, "3\n4\n4",
                   make_trace("p228-a3-d1", "[1, 2, 1, 2, 3]", ["fruit", "last / 2nd", "lastStreak", "cur"], [
                       [1, "1 / -1", 1, 1], [2, "2 / 1", 1, 2], [1, "1 / 2", 1, 3], [2, "2 / 1", 1, 4], [3, "3 / 2", 1, "1 + 1 = 2 (best=4)"],
                   ]), "O(N)", "O(1)", "Zero heap allocations or hashing.", "Specialized to `K = 2` (for general `K` use #234 map).", vis="array"),
        ],
        "Equivalent to Longest Subarray with At Most 2 Distinct Types; map window generalizes to `K`, `lastStreak` solves `K=2` in registers.",
        "Longest subarray with at most 2 distinct values.",
        ["Assuming `fruits[left] == 0` check alone in map without `mp.erase(...)` (`mp.size()` still counts zero-valued keys!)."],
        ["Fewer than 2 types -> N", "Alternating 2 types -> N"],
        "Always point out `if (mp[x] == 0) mp.erase(x);` — `mp.size()` doesn't drop unless zero entries are erased!",
        "At-most-2 distinct window (map for general K, `lastStreak + 1` for K=2).",
        [], [234]
    )

    # #229 Longest Repeating Character Replacement
    c229_b = INC + """int characterReplacementBrute(const string& s, int k) {
    int n = (int)s.size(), best = 0;
    for (int i = 0; i < n; i++) {
        int freq[26] = {0}, maxF = 0;
        for (int j = i; j < n; j++) {
            maxF = max(maxF, ++freq[s[j] - 'A']);
            if ((j - i + 1) - maxF <= k) best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    cout << characterReplacementBrute("AABABBA", 1) << "\\n";
    return 0;
}"""
    c229_o = INC + """int characterReplacement(const string& s, int k) {
    int freq[26] = {0};
    int left = 0, maxCount = 0, maxLen = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        maxCount = max(maxCount, ++freq[s[right] - 'A']);
        if ((right - left + 1) - maxCount > k) {
            freq[s[left] - 'A']--;
            left++;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << characterReplacement("AABABBA", 1) << "\\n";
    cout << characterReplacement("BAABAABBBAAA", 2) << "\\n";
    return 0;
}"""
    std_problem(
        229, "At-Most Budget Sliding Window", ["Window Length - MaxFreq <= K"],
        "Given uppercase string `s` and integer `k`, replace at most `k` characters to maximize the length of a substring containing one identical repeating letter.",
        "Uppercase string `s` and integer `k`.", "Maximum repeating-character substring length.",
        ["Replacements needed in `[left..right]` = `(right - left + 1) - maxFreqInWindow`", "Why no need to recompute/decrement `maxCount` when shrinking? A larger answer requires strictly increasing `maxCount` later, so keeping stale `maxCount` never inflates `maxLen`!"],
        "`\"AABABBA\", k=1 -> 4`; `\"BAABAABBBAAA\", k=2 -> 6`.",
        ["A window of length `W` can become uniform with `<= k` edits iff `W - maxFreq <= k`.", "Expanding `right` and sliding `left` by 1 (`if`) whenever `W - maxCount > k` finds the answer in `O(N)` with a 26-int array and zero inner rescanning of the alphabet!"],
        [
            ap_obj("a1", "Substring Frequency Scan", "brute", True, "Try all `[i..j]` checking `(j - i + 1) - maxFreq <= k`.", "Checks every substring.", ["Update `maxF` incrementally inside `j` loop."],
                   c229_b, "4", make_trace("p229-a1-d1", "AABABBA, k=1", ["[i..j]", "maxF", "len - maxF"], [["[2..5] BABB", 3, "4-3=1 <= 1"]]),
                   "O(N^2)", "O(1) (26 ints)", "Nested loops over substrings.", "Quadratic on long strings.", vis="array"),
            ap_obj("a2", "Non-Shrinking Window (`freq[26]` + Monotonic `maxCount`)", "optimal", True, "Never decrement `maxCount`; advance `left` by 1 whenever `(right - left + 1) - maxCount > k`.",
                   "To beat current best length `L = maxCount + k`, a window MUST achieve strictly larger `maxCount' > maxCount` — so stale `maxCount` cannot create a false larger window!",
                   ["Increment `freq[s[right] - 'A']` and update `maxCount`.", "If `windowLen - maxCount > k`, decrement `freq[s[left++] - 'A']` once.", "Update `maxLen = max(maxLen, right - left + 1)`."],
                   c229_o, "4\n6",
                   make_trace("p229-a2-d1", "AABABBA, k=1", ["right", "s[r]", "maxCount", "left", "maxLen"], [
                       ["0..3", "A,A,B,A", "3 (A)", 0, 4],
                       [4, "B", "3", "4-0+1-3=2>1 -> left=1", 4],
                       [5, "B", "3", "5-1+1-3=2>1 -> left=2", 4],
                       [6, "A", "3", "left=3", 4],
                   ]), "O(N)", "O(1) (26 ints)", "Zero 26-letter max rescan and no `while` loop.", "Handles uppercase `'A'..'Z'` cleanly.", vis="array"),
        ],
        "`windowLen - maxCount <= k`; keep `maxCount` monotonic (no rescan needed) and shift `left` once when exceeded -> O(N).",
        "Longest uniform substring with at most K character replacements.",
        ["Scanning all 26 buckets after `left++` unnecessarily (drops `O(26 * N)` down to `O(N)` with monotonic `maxCount`) or forgetting to explain WHY keeping stale `maxCount` stays exact!"],
        ["k == 0 (longest identical run)", "k >= n -> n"],
        "Always prepare the 2-sentence proof for WHY `maxCount` doesn't need to shrink — interviewers ask that almost every time!",
        "`(right - left + 1) - maxCount <= k` with monotonic `maxCount` in O(N).",
        [], [227]
    )

    # #230 Binary Subarray With Sum
    c230_p = INC + """int numSubarraysPrefixMap(const vector<int>& nums, int goal) {
    unordered_map<int, int> mp;
    mp[0] = 1;
    int sum = 0, count = 0;
    for (int x : nums) {
        sum += x;
        if (mp.count(sum - goal)) count += mp[sum - goal];
        mp[sum]++;
    }
    return count;
}

int main() {
    cout << numSubarraysPrefixMap({1, 0, 1, 0, 1}, 2) << "\\n";
    return 0;
}"""
    c230_o = INC + """int atMostBinarySum(const vector<int>& nums, int k) {
    if (k < 0) return 0;
    int left = 0, sum = 0, count = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        sum += nums[right];
        while (sum > k) sum -= nums[left++];
        count += (right - left + 1);
    }
    return count;
}

int numSubarraysWithSum(const vector<int>& nums, int goal) {
    return atMostBinarySum(nums, goal) - atMostBinarySum(nums, goal - 1);
}

int main() {
    cout << numSubarraysWithSum({1, 0, 0, 1, 1, 0}, 2) << "\\n";
    cout << numSubarraysWithSum({0, 0, 0, 0, 0, 0}, 0) << "\\n";
    return 0;
}"""
    std_problem(
        230, "Exact-K via `atMost(K) - atMost(K - 1)`", ["atMost(K) - atMost(K - 1) Trick"],
        "Given a binary array `nums` (`0`s and `1`s) and integer `goal`, count how many non-empty contiguous subarrays sum to `goal`.",
        "Binary array `nums` and integer `goal`.", "Count of subarrays with sum == `goal`.",
        ["Because all elements are `>= 0`, `atMost(goal) - atMost(goal - 1)` runs in `O(N)` time and `O(1)` space (beating `O(N)` prefix-sum map space!)", "For EVERY valid window `[left..right]` with sum <= k, ALL `(right - left + 1)` suffixes ending at `right` also have sum <= k!"],
        "`[1,0,0,1,1,0], goal=2 -> 7` (source PDF omitted `[0,1,1,0]`); `[0,0,0,0,0,0], goal=0 -> 21`.",
        ["Shrinking a single sliding window directly on `sum == goal` misses leading/trailing zeros cleanly unless handled carefully. Instead, counting `sum <= k` is monotonic (`count += right - left + 1`), so `exact(goal) = atMost(goal) - atMost(goal - 1)` in `O(1)` space!"],
        [
            ap_obj("a1", "Prefix Sum + Hash Map", "better", True, "Tally prefix sums in `unordered_map` and add `mp[sum - goal]` at each index.",
                   "Works even if the array contained negative numbers.", ["Init `mp[0] = 1`; accumulate `mp[sum - goal]`."],
                   c230_p, "4", make_trace("p230-a1-d1", "[1,0,1,0,1], goal=2", ["prefix sum", "sum-goal=0/1 count", "ans"], [[3, "+1,+1,+2", 4]]),
                   "O(N) avg", "O(N)", "Stores up to N prefix sums.", "Uses O(N) auxiliary memory.", stl=["unordered_map"], vis="array"),
            ap_obj("a2", "`atMost(goal) - atMost(goal - 1)` Window", "optimal", True, "Compute subarrays with `sum <= goal` minus subarrays with `sum <= goal - 1`.",
                   "Monotonic window holds because adding `nums[right] >= 0` can never reduce window sum.",
                   ["Guard `if (k < 0) return 0;` inside `atMost`.", "Expand `right`, shrink `while (sum > k)`, add `right - left + 1`."],
                   c230_o, "7\n21",
                   make_trace("p230-a2-d1", "[1,0,0,1,1,0], goal=2", ["Call", "Count"], [
                       ["atMost(2)", 16], ["atMost(1)", 9], ["exact(2) = 16 - 9", 7],
                   ]), "O(2N) = O(N)", "O(1)", "Two linear sweeps using only integer counters.", "ONLY works when all array elements are `>= 0` (negatives require Prefix Map!).", vis="array"),
        ],
        "`exact(K) = atMost(K) - atMost(K - 1)` with `count += right - left + 1` drops space from `O(N)` map to `O(1)`!",
        "Count non-negative subarrays with exact sum K.",
        ["Forgetting `if (k < 0) return 0;` in `atMost` when `goal == 0` (passes `k = -1` into `atMost`!)."],
        ["goal == 0 with all-zeros `[0,0,0] -> 6`", "Negative numbers -> CANNOT use `atMost`! Use Hash Map (#39)"],
        "Explicitly highlight the constraint dividing #39 (`Prefix Map` for arbitrary +/- numbers) and #230 (`atMost` O(1) space for `>= 0` numbers).",
        "`atMost(goal) - atMost(goal - 1)` counts `(right - left + 1)` per step in O(1) space.",
        ["Fixed source PDF Example 1 arithmetic error: `[1,0,0,1,1,0], goal = 2` has 7 valid subarrays (source listed 6, omitting `[0,1,1,0]` at indices `2..5`)."], [231, 235]
    )

    # #231 Count Number of Nice Subarrays
    c231_b = INC + """int niceBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size(), cnt = 0;
    for (int i = 0; i < n; i++) {
        int odd = 0;
        for (int j = i; j < n; j++) {
            if (nums[j] % 2 != 0) odd++;
            if (odd > k) break;
            if (odd == k) cnt++;
        }
    }
    return cnt;
}

int main() {
    cout << niceBrute({1, 1, 2, 1, 1}, 3) << "\\n";
    return 0;
}"""
    c231_o = INC + """int atMostOdd(const vector<int>& nums, int k) {
    if (k < 0) return 0;
    int left = 0, odds = 0, res = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (nums[right] & 1) odds++;
        while (odds > k) {
            if (nums[left++] & 1) odds--;
        }
        res += (right - left + 1);
    }
    return res;
}

int numberOfSubarrays(const vector<int>& nums, int k) {
    return atMostOdd(nums, k) - atMostOdd(nums, k - 1);
}

int main() {
    cout << numberOfSubarrays({1, 1, 2, 1, 1}, 3) << "\\n";
    cout << numberOfSubarrays({4, 8, 2}, 1) << "\\n";
    return 0;
}"""
    std_problem(
        231, "Exact-K via `atMost(K) - atMost(K - 1)`", ["Parity Reduction + atMost(K)"],
        "Count the number of contiguous subarrays in `nums` that contain **exactly** `k` odd integers.",
        "Integer array `nums` and integer `k`.", "Count of nice subarrays.",
        ["Replace every integer conceptually with `num & 1` (`1` if odd, `0` if even) — identical to Binary Subarray With Sum (#230)!"],
        "`[1, 1, 2, 1, 1], k = 3 -> 2`; `[4, 8, 2], k = 1 -> 0`.",
        ["Notice `odd -> 1, even -> 0` reduces this problem verbatim to Binary Subarray With Sum (#230). Apply `atMostOdd(k) - atMostOdd(k - 1)` in `O(1)` space."],
        [
            ap_obj("a1", "Nested Odd-Count Scan", "brute", True, "Try every start `i` stopping once odd count exceeds `k`.", "Direct count.", ["Count odds per subarray."],
                   c231_b, "2", make_trace("p231-a1-d1", "[1,1,2,1,1], k=3", ["Valid Subarrays"], [["[1,1,2,1], [1,2,1,1] -> 2"]]),
                   "O(N^2)", "O(1)", "Quadratic loops.", "TLE on large arrays.", vis="array"),
            ap_obj("a2", "`atMostOdd(k) - atMostOdd(k - 1)` (`O(N), O(1)`)", "optimal", True, "Transform parity via `(num & 1)` and subtract `atMostOdd(k - 1)` from `atMostOdd(k)`.",
                   "Identical parity mapping to Binary Subarray With Sum (#230).",
                   ["In `atMostOdd(k)`: track `odds`, shrink while `odds > k`, add `right - left + 1`.", "Return `atMostOdd(k) - atMostOdd(k - 1)`."],
                   c231_o, "2\n0",
                   make_trace("p231-a2-d1", "[1,1,2,1,1], k=3", ["Call", "Count"], [["atMost(3)", 14], ["atMost(2)", 12], ["exact(3)", 2]]),
                   "O(N)", "O(1)", "Two linear sweeps with O(1) space.", "Beats `O(N)` prefix-odd map cleanly.", vis="array"),
        ],
        "Reduce numbers to `num & 1` -> identical to Binary Subarray With Sum: `atMostOdd(k) - atMostOdd(k - 1)`.",
        "Count subarrays with exactly K odd numbers.",
        ["Case typo (`K--` vs `k--` in source PDF) or using `num % 2 == 1` (broken on negative odds — use `num & 1`!)."],
        ["k == 0 (all-even subarrays)", "No odd elements -> 0", "Negative integers (`& 1` safe!)"],
        "Always recognize `odd/even` binary reduction to #230 right away in interviews!",
        "Map each number to `x & 1`, then run `atMost(k) - atMost(k - 1)` in O(1) space.",
        ["Fixed source `K--` uppercase typo on line 1191, used `(x & 1)` cleanly, and added `k < 0` guard."], [230, 235]
    )

    # #232 Number of Substrings Containing All Three Characters
    c232_b = INC + """int numSubstringsBrute(const string& s) {
    int n = (int)s.size(), cnt = 0;
    for (int i = 0; i < n; i++) {
        int freq[3] = {0};
        for (int j = i; j < n; j++) {
            freq[s[j] - 'a']++;
            if (freq[0] > 0 && freq[1] > 0 && freq[2] > 0) cnt++;
        }
    }
    return cnt;
}

int main() {
    cout << numSubstringsBrute("abcba") << "\\n";
    return 0;
}"""
    c232_o = INC + """long long numberOfSubstrings(const string& s) {
    int n = (int)s.size();
    int freq[3] = {0};
    int left = 0;
    long long res = 0;
    for (int right = 0; right < n; right++) {
        freq[s[right] - 'a']++;
        while (freq[0] > 0 && freq[1] > 0 && freq[2] > 0) {
            res += (n - right);
            freq[s[left] - 'a']--;
            left++;
        }
    }
    return res;
}

int main() {
    cout << numberOfSubstrings("abcba") << "\\n";
    cout << numberOfSubstrings("ccabcc") << "\\n";
    return 0;
}"""
    std_problem(
        232, "At-Least Sliding Window", ["Count Suffix Extensions `(n - right)`"],
        "Given string `s` consisting only of `'a'`, `'b'`, and `'c'`, count how many substrings contain at least one `'a'`, one `'b'`, and one `'c'`.",
        "String `s` of `'a'..'c'`.", "Count of substrings containing all three letters.",
        ["Whenever window `[left..right]` is valid (`a,b,c` all present), extending `right` to ANY index `right .. n-1` stays valid — adding `(n - right)` substrings in `O(1)` before shrinking `left`!"],
        "`\"abcba\" -> 5`; `\"ccabcc\" -> 8`.",
        ["Wait until `[left..right]` holds all 3 characters. Because adding characters cannot remove `'a'/'b'/'c'`, EVERY suffix `[left..right]`, `[left..right+1]`, ..., `[left..n-1]` is valid (`n - right` of them), so add `n - right` and shrink `left` until invalid."],
        [
            ap_obj("a1", "Nested Substring Counter", "brute", True, "Check every `[i..j]` substring incrementing when all 3 frequencies > 0.", "Direct check.", ["Nested loop adding 1 per valid end."],
                   c232_b, "5", make_trace("p232-a1-d1", "abcba", ["Valid", "Total"], [["abc,abcb,abcba,bcba,cba", 5]]),
                   "O(N^2)", "O(1)", "Quadratic scans.", "TLE for `N = 50000`.", vis="array"),
            ap_obj("a2", "Shrink-While-Valid Adding `(n - right)`", "optimal", True, "Whenever window has `a,b,c`, add `n - right` and advance `left++` until one disappears.",
                   "Each left boundary adds all valid extensions ending at or past `right` in one addition.",
                   ["Increment `freq[s[right]-'a']`.", "While all 3 > 0: `res += (n - right); freq[s[left++] - 'a']--;`."],
                   c232_o, "5\n8",
                   make_trace("p232-a2-d1", "s = \"abcba\" (n=5)", ["right", "left", "Window", "+ (n - right)", "res"], [
                       [2, 0, "abc", "+(5-2)=3", 3],
                       [3, 1, "bcb (invalid)", "-", 3],
                       [4, 1, "bcba -> +1", "+1", 4],
                       [4, 2, "cba -> +1", "+1", 5],
                   ]), "O(2N) = O(N)", "O(1)", "Single `left` and `right` sweep.", "Alternatively track `lastSeen[3]` and add `1 + min({last[0], last[1], last[2]})` per `right`!", vis="array"),
        ],
        "Once `[left..right]` has all 3 letters, every extension through `n - 1` is valid -> `res += (n - right); left++;`.",
        "Count substrings containing at least one of every target char.",
        ["Adding `(n - right)` ONLY once per `right` outside the `while` loop (must add inside `while` for EVERY valid `left`!)."],
        ["Length < 3 -> 0", "Missing one character -> 0", "Large N = 50000 -> use `long long`"],
        "Bonus O(N) one-liner: track `last[3] = {-1,-1,-1}` and add `1 + min({last[0], last[1], last[2]})` at every `right` — zero `while` loop!",
        "Shrink while all 3 present, adding `(n - right)` substrings for each `left`.",
        ["Promoted `result` to `long long` so `N = 50000` (`1.25e9`+) never risks overflow."], [236]
    )

    # #233 Maximum Points You Can Obtain from Cards
    c233_b = INC + """int maxScoreBrute(const vector<int>& cardPoints, int k) {
    int n = (int)cardPoints.size(), best = 0;
    for (int i = 0; i <= k; i++) {
        int cur = 0;
        for (int j = 0; j < i; j++) cur += cardPoints[j];
        for (int j = 0; j < k - i; j++) cur += cardPoints[n - 1 - j];
        best = max(best, cur);
    }
    return best;
}

int main() {
    cout << maxScoreBrute({1, 2, 3, 4, 5, 6}, 3) << "\\n";
    return 0;
}"""
    c233_o = INC + """int maxScore(const vector<int>& cardPoints, int k) {
    int n = (int)cardPoints.size();
    long long curSum = 0;
    for (int i = 0; i < k; i++) curSum += cardPoints[i];
    long long maxSum = curSum;
    for (int i = 0; i < k; i++) {
        curSum -= cardPoints[k - 1 - i];
        curSum += cardPoints[n - 1 - i];
        maxSum = max(maxSum, curSum);
    }
    return (int)maxSum;
}

int main() {
    cout << maxScore({1, 2, 3, 4, 5, 6}, 3) << "\\n";
    cout << maxScore({5, 4, 1, 8, 7, 1, 3}, 3) << "\\n";
    return 0;
}"""
    std_problem(
        233, "Fixed Window / Two-End Prefix-Suffix", ["Prefix + Suffix Fixed-Size Window"],
        "Pick exactly `k` cards from either the beginning or end of `cardPoints` in each step to maximize the total score.",
        "Integer array `cardPoints` and integer `k`.", "Maximum obtainable score.",
        ["Taking `k` cards from the two ends is ALWAYS equivalent to choosing `i` from the front + `k - i` from the back (`0 <= i <= k`), or leaving a contiguous `(n - k)` window in the middle!"],
        "`[1,2,3,4,5,6], k=3 -> 15`; `[5,4,1,8,7,1,3], k=3 -> 12`.",
        ["Start with all `k` cards from the left (`0..k-1`). Then in `k` steps, swap the rightmost picked front card (`k - 1 - i`) out for the next back card (`n - 1 - i`), tracking max sum in `O(k)` time!"],
        [
            ap_obj("a1", "Recompute Front/Back Splits", "brute", True, "Loop `i = 0..k`, summing `i` left elements and `k - i` right elements from scratch.",
                   "Tries all `k + 1` prefix/suffix splits.", ["Sum `0..i-1` and `n-(k-i)..n-1`."],
                   c233_b, "15", make_trace("p233-a1-d1", "[1..6], k=3", ["i front / k-i back", "Sum"], [["0 / 3", "4+5+6 = 15"]]),
                   "O(k^2)", "O(1)", "Recomputes k sums each iteration.", "Quadratic when `k ~ N`.", vis="array"),
            ap_obj("a2", "Incremental Front-Out / Back-In Slide (`O(k), O(1)`)", "optimal", True, "Sum first `k` elements, then slide `i = 0..k-1`: subtract `cardPoints[k-1-i]` and add `cardPoints[n-1-i]`.",
                   "Runs in strictly `O(k)` even when `k << N` (doesn't touch middle elements!).",
                   ["Sum `0..k-1` into `curSum`.", "For `i = 0..k-1`: drop `k-1-i`, add `n-1-i`, maximize `maxSum`."],
                   c233_o, "15\n12",
                   make_trace("p233-a2-d1", "[5,4,1,8,7,1,3], k=3", ["Split (L / R)", "Dropped", "Added", "curSum"], [
                       ["3 / 0 ([5,4,1])", "-", "-", 10],
                       ["2 / 1 ([5,4] + [3])", "1 (idx 2)", "3 (idx 6)", "12!"],
                       ["1 / 2 ([5] + [1,3])", "4 (idx 1)", "1 (idx 5)", 9],
                       ["0 / 3 ([7,1,3])", "5 (idx 0)", "7 (idx 4)", 11],
                   ]), "O(2k) = O(k)", "O(1)", "Only touches `2k` end elements (`O(k) <= O(N)`).", "Equivalently minimize contiguous middle window of size `n - k`.", vis="array"),
        ],
        "Start with `k` front cards; in `k` steps drop `k-1-i` and add `n-1-i` -> O(k) time, O(1) space.",
        "Maximize score picking K elements from ends.",
        ["Trying greedy `max(left, right)` per turn (fails `[1, 100, 3, 2], k = 2`: greedy picks `2` then `3` = 5 instead of `1 + 100 = 101`!)."],
        ["k == N (sum whole array)", "Greedy trap where bigger middle card sits behind smaller end card"],
        "Point out immediately why step-by-step greedy fails and why prefix+suffix fixed-size slide is O(k) optimal.",
        "Slide `i = 0..k-1`: swap `cardPoints[k-1-i]` out for `cardPoints[n-1-i]`.",
        [], [221]
    )

    # #234 Longest Substring with At Most K Distinct Characters
    c234_b = INC + """int kDistinctBrute(const string& s, int k) {
    int n = (int)s.size(), best = 0;
    for (int i = 0; i < n; i++) {
        unordered_map<char, int> freq;
        for (int j = i; j < n; j++) {
            freq[s[j]]++;
            if ((int)freq.size() > k) break;
            best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    cout << kDistinctBrute("aababbcaacc", 2) << "\\n";
    return 0;
}"""
    c234_o = INC + """int lengthOfLongestSubstringKDistinct(const string& s, int k) {
    if (k <= 0 || s.empty()) return 0;
    unordered_map<char, int> freq;
    int left = 0, maxLen = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        freq[s[right]]++;
        if ((int)freq.size() > k) {
            freq[s[left]]--;
            if (freq[s[left]] == 0) freq.erase(s[left]);
            left++;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << lengthOfLongestSubstringKDistinct("aababbcaacc", 2) << "\\n";
    cout << lengthOfLongestSubstringKDistinct("abcddefg", 3) << "\\n";
    return 0;
}"""
    std_problem(
        234, "At-Most-K Distinct Window", ["Frequency Map Sliding Window"],
        "Find the length of the longest substring of `s` containing at most `k` distinct characters.",
        "String `s` and integer `k`.", "Maximum substring length.",
        ["Erase keys from `freq` when their count hits `0` so `freq.size()` reflects actual distinct count inside the window!", "Using `if ((int)freq.size() > k)` instead of `while` keeps window size monotonic in strict `O(N)`"],
        "`\"aababbcaacc\", k=2 -> 6` (`\"aababb\"`); `\"abcddefg\", k=3 -> 4`.",
        ["Maintain a character frequency map on `[left..right]`. Expand `right`; whenever distinct key count exceeds `k`, decrement `s[left]` (erasing at `0`) and step `left`."],
        [
            ap_obj("a1", "Nested Substring Map", "brute", True, "Try every start `i` and stop extending once `freq.size() > k`.", "Checks every start.", ["Break when `freq.size() > k`."],
                   c234_b, "6", make_trace("p234-a1-d1", "aababbcaacc, k=2", ["Longest prefix", "len"], [["\"aababb\"", 6]]),
                   "O(N^2)", "O(k)", "Quadratic loops.", "TLE for large strings.", vis="array"),
            ap_obj("a2", "Sliding Window with Frequency Map (`erase` on 0)", "optimal", True, "Expand `right`; if `freq.size() > k` shrink `left` (erasing zero-count keys).",
                   "Distinct key count stays accurate only when zero counts are erased (or tracked via scalar `distinct` counter).",
                   ["Guard `k <= 0 || s.empty()`.", "Increment `freq[s[right]]`.", "If `(int)freq.size() > k`: decrement `s[left]`, erase if 0, `left++`.", "Update `maxLen`."],
                   c234_o, "6\n4",
                   make_trace("p234-a2-d1", "aababbcaacc, k=2", ["right (ch)", "freq keys", "left", "maxLen"], [
                       ["0..5 (aababb)", "{a:3, b:3}", 0, 6],
                       ["6 (c)", "{a:2, b:3, c:1} -> drop a", 1, 6],
                       ["7..10 (aacc)", "...", "...", 6],
                   ]), "O(N)", "O(k) (<= 256)", "Each character enters once; `freq` holds at most `k + 1` keys.", "Fixed `int freq[256]` + `distinct` scalar avoids hash overhead completely.", stl=["unordered_map"], vis="array"),
        ],
        "Erase zero-count keys (`if (freq[ch] == 0) freq.erase(ch)`) so `freq.size() <= k` tracks distinct count accurately.",
        "Longest substring with at most K distinct chars.",
        ["Decrementing `freq[s[left]]` without erasing `0`-count entries (leaves `freq.size()` stuck > `k` forever!)."],
        ["k == 0 -> 0", "k >= unique chars -> N"],
        "Mention fixed `int freq[256]` + `int distinct` counter as an allocation-free speed optimization over `unordered_map`.",
        "Track distinct count via erasing 0-count map keys in sliding window.",
        ["Upgraded `while` to non-shrinking `if` window and guarded `k < 0` cleanly."], [228, 235]
    )

    # #235 Subarray with K Different Integers
    c235_b = INC + """int subarraysKDistinctBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size(), cnt = 0;
    for (int i = 0; i < n; i++) {
        unordered_map<int, int> freq;
        for (int j = i; j < n; j++) {
            freq[nums[j]]++;
            if ((int)freq.size() == k) cnt++;
            if ((int)freq.size() > k) break;
        }
    }
    return cnt;
}

int main() {
    cout << subarraysKDistinctBrute({1, 2, 1, 2, 3}, 2) << "\\n";
    return 0;
}"""
    c235_o = INC + """int atMostKDistinct(const vector<int>& nums, int k) {
    if (k <= 0) return 0;
    unordered_map<int, int> freq;
    int left = 0, distinct = 0, count = 0;
    for (int right = 0; right < (int)nums.size(); right++) {
        if (freq[nums[right]]++ == 0) distinct++;
        while (distinct > k) {
            if (--freq[nums[left]] == 0) distinct--;
            left++;
        }
        count += (right - left + 1);
    }
    return count;
}

int subarraysWithKDistinct(const vector<int>& nums, int k) {
    return atMostKDistinct(nums, k) - atMostKDistinct(nums, k - 1);
}

int main() {
    cout << subarraysWithKDistinct({1, 2, 1, 2, 3}, 2) << "\\n";
    cout << subarraysWithKDistinct({1, 2, 1, 3, 4}, 3) << "\\n";
    return 0;
}"""
    std_problem(
        235, "Exact-K via `atMost(K) - atMost(K - 1)`", ["atMost(K) - atMost(K - 1) Distinct Count"],
        "Count the number of contiguous subarrays of `nums` that contain **exactly** `k` distinct integers.",
        "Integer array `nums` and integer `k`.", "Count of subarrays with exactly `k` distinct ints.",
        ["Counting exact `K` directly with 2 pointers fails because shrinking `left` misses valid prefixes; decompose into `atMost(k) - atMost(k - 1)` cleanly!", "Using an explicit `distinct` counter avoids calling `freq.erase(...)` inside the hot loop"],
        "`[1, 2, 1, 2, 3], k=2 -> 7`; `[1, 2, 1, 3, 4], k=3 -> 3`.",
        ["Count subarrays with `<= k` distinct integers using standard sliding window (`count += right - left + 1`), then subtract `atMost(k - 1)` to isolate strictly `== k` distinct integers."],
        [
            ap_obj("a1", "Nested Subarray Distinct Scan", "brute", True, "For each start `i`, track distinct count up to `j` incrementing on `== k` and breaking past `k`.",
                   "Direct enumeration.", ["Loop `i`, `j` checking map size."],
                   c235_b, "7", make_trace("p235-a1-d1", "[1,2,1,2,3], k=2", ["Good Subarrays", "Count"], [["[1,2],[2,1],[1,2],[2,3],[1,2,1],[2,1,2],[1,2,1,2]", 7]]),
                   "O(N^2)", "O(k)", "Quadratic loops.", "TLE for `N = 20000`.", stl=["unordered_map"], vis="array"),
            ap_obj("a2", "`atMostK(k) - atMostK(k - 1)` Sliding Window", "optimal", True, "Subtract subarrays with `<= k - 1` distinct integers from those with `<= k` distinct integers.",
                   "At each `right`, shrinking `while (distinct > k)` yields `right - left + 1` valid subarrays ending at `right`.",
                   ["Guard `if (k <= 0) return 0;`.", "Track `distinct` count on `freq[x]++ == 0` and `--freq[x] == 0`.", "Add `right - left + 1` per step; return `atMost(k) - atMost(k - 1)`."],
                   c235_o, "7\n3",
                   make_trace("p235-a2-d1", "[1, 2, 1, 2, 3], k=2", ["Call", "Total Subarrays"], [
                       ["atMost(2)", 12], ["atMost(1)", 5], ["exact(2) = 12 - 5", 7],
                   ]), "O(N) avg", "O(N)", "Two linear sliding passes.", "One-pass 3-pointer alternative (`leftNear`, `leftFar`) also achieves single pass.", stl=["unordered_map"], vis="array"),
        ],
        "`exact(K) = atMost(K) - atMost(K - 1)` with `distinct` counter (`++ == 0` / `-- == 0`) runs in O(N).",
        "Count subarrays with exact K distinct values.",
        ["Attempting to count exact `K` in one 2-pointer loop without either 3 pointers or `atMost(K) - atMost(K-1)`."],
        ["k == 1 -> atMost(0) = 0", "k > unique elements -> 0"],
        "Notice how `freq[x]++ == 0` and `--freq[x] == 0` keeps `distinct` exact without costly hash node `erase()` calls!",
        "`atMost(k) - atMost(k-1)` with `distinct` counter computes exact K distinct subarrays.",
        ["Added `k <= 0` guard cleanly (fixing `atMost(0)` when `k = 1`)."], [230, 234]
    )

    # #236 Smallest Window in a String Containing All Characters of Another String
    c236_b = INC + """string minWindowBrute(const string& s, const string& p) {
    if (p.empty() || s.size() < p.size()) return "";
    int n = (int)s.size(), minLen = INT_MAX, startIdx = -1;
    for (int i = 0; i < n; i++) {
        int need[256] = {0}, missing = 0;
        for (unsigned char c : p) if (need[c]++ == 0) missing++;
        for (int j = i; j < n; j++) {
            unsigned char c = (unsigned char)s[j];
            if (--need[c] == 0) missing--;
            if (missing == 0) {
                if (j - i + 1 < minLen) { minLen = j - i + 1; startIdx = i; }
                break;
            }
        }
    }
    return startIdx == -1 ? "" : s.substr(startIdx, minLen);
}

int main() {
    cout << minWindowBrute("timetopractice", "toc") << "\\n";
    return 0;
}"""
    c236_o = INC + """string smallestWindow(const string& s, const string& p) {
    int n = (int)s.size(), m = (int)p.size();
    if (m == 0 || n < m) return "";
    int countP[256] = {0}, countS[256] = {0};
    for (unsigned char c : p) countP[c]++;
    int left = 0, startIdx = -1, minLen = INT_MAX, matched = 0;
    for (int right = 0; right < n; right++) {
        unsigned char rc = (unsigned char)s[right];
        countS[rc]++;
        if (countP[rc] > 0 && countS[rc] <= countP[rc]) matched++;
        while (matched == m) {
            if (right - left + 1 < minLen) {
                minLen = right - left + 1;
                startIdx = left;
            }
            unsigned char lc = (unsigned char)s[left];
            countS[lc]--;
            if (countP[lc] > 0 && countS[lc] < countP[lc]) matched--;
            left++;
        }
    }
    return startIdx == -1 ? "" : s.substr(startIdx, minLen);
}

int main() {
    cout << smallestWindow("timetopractice", "toc") << "\\n";
    cout << smallestWindow("zoomlazapzo", "oza") << "\\n";
    cout << "[" << smallestWindow("abc", "z") << "]\\n";
    return 0;
}"""
    std_problem(
        236, "Minimum-Length Window Matching", ["Expand Until Valid, Shrink Left While Valid"],
        "Find the smallest contiguous substring of `s` containing every character of `p` (with required multiplicity); return `\"\"` if none exists.",
        "Strings `s` and `p`.", "Minimum window substring (ties broken by leftmost).",
        ["Track `matched` character count up to `p.size()`: only increment `matched` when `countS[c] <= countP[c]` so surplus copies don't over-credit!", "Once `matched == m`, shrink `left` in a `while (matched == m)` loop, updating `minLen` on every valid contraction!"],
        "`\"timetopractice\", \"toc\" -> \"toprac\"`; `\"zoomlazapzo\", \"oza\" -> \"apzo\"`.",
        ["Unlike fixed-width windows, finding a *minimum* window requires a `while (matched == m)` inner loop: expand `right` until all required characters of `p` are covered, then contract `left` as tightly as possible before invalidating `matched == m`."],
        [
            ap_obj("a1", "Nested Incremental Needed-Count", "brute", True, "Try each start `i`, scanning `j` forward decrementing `need` until `missing == 0`.",
                   "First `j` hitting `missing == 0` is minimal for start `i`.", ["Break on `missing == 0`."],
                   c236_b, "toprac", make_trace("p236-a1-d1", "timetopractice, p=toc", ["i", "First valid window"], [[4, "toprac (len 6)"]]),
                   "O(N^2)", "O(1)", "Quadratic starts.", "TLE for `N = 10^5`.", vis="array"),
            ap_obj("a2", "Two-Pointer Expand/Shrink (`matched == m`)", "optimal", True, "Count required chars in `countP`; expand `right` until `matched == m`, then shrink `left` while `matched == m` updating minimum span.",
                   "Storing `(startIdx, minLen)` and calling `substr` ONCE at the end avoids `O(N^2)` string copies!",
                   ["Guard empty `p` or `n < m`.", "Expand `right`: increment `matched` iff `countS[rc] <= countP[rc]`.", "While `matched == m`: update best `(startIdx, minLen)`, advance `left`, drop `matched` iff `countS[lc] < countP[lc]`."],
                   c236_o, "toprac\napzo\n[]",
                   make_trace("p236-a2-d1", "s=\"timetopractice\", p=\"toc\"", ["right", "left", "Window", "matched", "best"], [
                       [9, 0, "\"timetoprac\"", "3/3", "\"timetoprac\" (10)"],
                       [9, 4, "\"toprac\" (dropped 'time')", "3/3", "\"toprac\" (6!)"],
                       [13, 5, "shrinks fail/longer", "...", "\"toprac\""],
                   ]), "O(2N + M) = O(N + M)", "O(1) (256 buckets)", "Each char enters and exits window at most once.", "Also cast `(unsigned char)` cleanly for array indexing.", vis="array"),
        ],
        "Expand `right` until `matched == p.size()`, then `while (matched == p.size())` update `minLen` & shrink `left`; extract `substr` once at end.",
        "Minimum Window Substring covering all chars + multiplicities of P.",
        ["Updating `minLen` *outside* the shrink loop cleanly misses tighter shrink steps, or calling `s.substr(...)` inside the loop turns `O(N)` into `O(N^2)`!"],
        ["p.empty() or s.size() < p.size() -> \"\"", "Duplicate chars in p (`p = \"aa\"`)", "No match -> \"\""],
        "Always check WHY storing `(startIdx, minLen)` instead of updating `ans = s.substr(...)` inside the loop keeps time `O(N)` instead of `O(N^2)`!",
        "Expand to cover P (`matched == m`), then `while (matched == m)` tighten `left` and track `(startIdx, minLen)`.",
        ["Unified `while (matched == m)` shrink loop, guarded empty `p`, and used `(unsigned char)` indexing cleanly."], [232, 237]
    )

    # #237 Minimum Window Subsequence
    c237_b = INC + """string minWindowSubseqTwoPtr(const string& s1, const string& s2) {
    int n = (int)s1.size(), m = (int)s2.size();
    if (m == 0 || n < m) return "";
    string ans;
    int minLen = INT_MAX, i = 0;
    while (i < n) {
        int j = 0;
        while (i < n && j < m) {
            if (s1[i] == s2[j]) j++;
            i++;
        }
        if (j < m) break;
        int endIdx = i - 1;
        j = m - 1;
        while (j >= 0) {
            if (s1[endIdx] == s2[j]) j--;
            endIdx--;
        }
        int start = endIdx + 1;
        if (i - start < minLen) {
            minLen = i - start;
            ans = s1.substr(start, minLen);
        }
        i = start + 1; // Resume right after minimal start!
    }
    return ans;
}

int main() {
    cout << minWindowSubseqTwoPtr("abcdebdde", "bde") << "\\n";
    return 0;
}"""
    c237_o = INC + """string minWindowSubsequence(const string& s1, const string& s2) {
    int n = (int)s1.size(), m = (int)s2.size();
    if (m == 0 || n < m) return "";
    vector<vector<int>> nextPos(n + 1, vector<int>(26, -1));
    for (int i = n - 1; i >= 0; i--) {
        nextPos[i] = nextPos[i + 1];
        nextPos[i][s1[i] - 'a'] = i;
    }
    int bestStart = -1, minLen = INT_MAX;
    for (int start = 0; start < n; start++) {
        if (s1[start] != s2[0]) continue;
        int idx = start;
        bool ok = true;
        for (int j = 0; j < m; j++) {
            if (idx > n || (idx = nextPos[idx][s2[j] - 'a']) == -1) { ok = false; break; }
            idx++;
        }
        if (ok) {
            int len = idx - start;
            if (len < minLen) { minLen = len; bestStart = start; }
        }
    }
    return bestStart == -1 ? "" : s1.substr(bestStart, minLen);
}

int main() {
    cout << minWindowSubsequence("abcdebdde", "bde") << "\\n";
    cout << "[" << minWindowSubsequence("jmeqksfrsdcmsiwvaovztaqenprpvnbstl", "u") << "]\\n";
    return 0;
}"""
    std_problem(
        237, "Minimum-Length Window Matching", ["Forward/Backward Two Pointers", "Next-Occurrence Jump Table (`nextPos`)"],
        "Find the smallest contiguous substring of lowercase `s1` such that `s2` is a **subsequence** inside it (order matters! Ties broken by leftmost; `\"\"` if impossible).",
        "Lowercase strings `s1` and `s2`.", "Smallest contiguous substring containing `s2` as subsequence.",
        ["Unlike #236 (any character order), here `s2` must appear in exact left-to-right subsequence order", "Two-Pointer forward+backward shrinks greedily from matched end; `nextPos[i][c]` precomputes next index of `c` at or after `i` for strict `O(N * M)` jumps!"],
        "`s1 = \"abcdebdde\", s2 = \"bde\"` -> `\"bcde\"` (not `\"bdde\"`, which is length 4 too — ties pick leftmost!).",
        ["Forward scan matches `s2` left-to-right to locate the earliest end, then backward scan from that end finds the tightest latest start (`start`), tightening `[start..end]` cleanly.", "Equivalently, precomputing `nextPos[i][26]` jumps directly between characters of `s2` in `O(M)` per candidate start."],
        [
            ap_obj("a1", "Forward Match + Backward Tighten Two Pointers", "better", True, "Scan forward until `s2` matches completely, walk backward to find tightest `start`, record window, and resume from `start + 1`.",
                   "Backward scan finds the rightmost valid start for each matched endpoint.",
                   ["Match `s2` forward ending at `i - 1`.", "Match `s2` backward from `i - 1` down to `start`.", "Update `(start, i - start)` and continue from `i = start + 1`."],
                   c237_b, "bcde", make_trace("p237-a1-d1", "abcdebdde, bde", ["Fwd end", "Bwd tighten", "Window"], [["idx 4 ('e')", "4->3('d')->1('b')", "\"bcde\" (4)"]]),
                   "O(N * M) worst, very fast avg", "O(1)", "Zero table allocation; resets `i = start + 1`.", "Can re-scan overlapping blocks in worst case.", vis="array"),
            ap_obj("a2", "`nextPos` Subsequence Automaton (`O(N * M)`)", "optimal", True, "Build `nextPos[i][c]` backward so matching `s2` from any `start` jumps directly across indices in `M` lookups.",
                   "Guarantees strictly `O(N * 26 + N * M)` worst-case time without quadratic rescanning.",
                   ["Build `nextPos[i] = nextPos[i+1]; nextPos[i][s1[i]-'a'] = i;`.", "For each `start` matching `s2[0]`, chain `idx = nextPos[idx][s2[j]-'a'] + 1`.", "Track `(bestStart, minLen)`."],
                   c237_o, "bcde\n[]",
                   make_trace("p237-a2-d1", "s1=\"abcdebdde\", s2=\"bde\"", ["start", "j=0('b')", "j=1('d')", "j=2('e')", "Span"], [
                       [1, 1, "3", "4", "1..4 = \"bcde\" (len 4)"],
                       [5, 5, "6", "-1 (fail)", "no match"],
                   ]), "O(26*N + N*M)", "O(26 * N)", "Automaton jump matches `s2` in `O(M)` per candidate start.", "Uses `O(26 * N)` jump table; assumes lowercase `'a'..'z'`.", vis="array"),
        ],
        "Distinguish Minimum Window *Substring* (#236: any char order) from *Subsequence* (#237: ordered forward+backward or `nextPos` automaton).",
        "Smallest window containing S2 in exact subsequence order.",
        ["Using #236 frequency counts (ignores character order!).", "Off-by-one `end` vs `end + 1` after backward loop in Two Pointers."],
        ["s2.empty() or n < m -> \"\"", "Tie-break smallest start index (`\"bcde\"` vs `\"bdde\"`)"],
        "Always highlight how `\"abcdebdde\" / \"bde\"` tests BOTH order AND leftmost tie-breaking (`\"bcde\"` vs `\"bdde\"`)!",
        "Forward+backward tighten OR `nextPos[i][26]` automaton finds smallest ordered subsequence window.",
        ["Removed intermediate `substr` allocations inside loops (extracting `substr` once at end) and fixed `(int)` casts."], [236]
    )


if __name__ == "__main__":
    SW_PATTERNS = [
        {"clue": "Longest subarray/substring with <= K violations or <= K distinct types", "technique": "Expand `right`; advance `left` with `while` (`O(2N)`) or non-shrinking `if` (`O(N)` max-length only).", "seenIn": "#226-#229, #234"},
        {"clue": "Count subarrays with EXACTLY K (sum or distinct items) on >= 0 values", "technique": "`atMost(K) - atMost(K - 1)` summing `right - left + 1` per step in `O(1)` or `O(K)` space.", "seenIn": "#230, #231, #235"},
        {"clue": "Pick K elements from either front or back", "technique": "Take first `k`, then slide `i = 0..k-1` swapping `k-1-i` out for `n-1-i` in `O(k)`.", "seenIn": "#233"},
        {"clue": "Smallest window covering chars or subsequence", "technique": "Expand until valid, shrink `while (valid)` updating best `(start, len)`; ordered subseq uses forward+backward or `nextPos`.", "seenIn": "#232, #236, #237"},
    ]
    build_sliding_window()
    finalize_chapter(226, 237, "sliding-window-two-pointers", SW_PATTERNS, "Sliding Window and Two Pointers")
