from dsa_gen_helpers import INC, ap_obj, make_trace, std_problem


def build_rec_part2():
    # #165 Subset Sum - Sum of All Subsets
    c165_b = INC + """vector<int> subsetSumsBitmask(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> sums;
    sums.reserve(1 << n);
    for (int mask = 0; mask < (1 << n); mask++) {
        int s = 0;
        for (int i = 0; i < n; i++) if (mask & (1 << i)) s += arr[i];
        sums.push_back(s);
    }
    sort(sums.begin(), sums.end());
    return sums;
}

int main() {
    for (int x : subsetSumsBitmask({5, 2, 1})) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    c165_o = INC + """void subsetSumRec(int idx, int curSum, const vector<int>& arr, vector<int>& sums) {
    if (idx == (int)arr.size()) {
        sums.push_back(curSum);
        return;
    }
    subsetSumRec(idx + 1, curSum + arr[idx], arr, sums);
    subsetSumRec(idx + 1, curSum, arr, sums);
}

vector<int> subsetSums(const vector<int>& arr) {
    vector<int> sums;
    sums.reserve(1 << (int)arr.size());
    subsetSumRec(0, 0, arr, sums);
    sort(sums.begin(), sums.end());
    return sums;
}

int main() {
    auto v1 = subsetSums({5, 2, 1});
    for (size_t i = 0; i < v1.size(); i++) cout << (i ? " " : "") << v1[i];
    cout << "\\n";
    auto v2 = subsetSums({3, 1, 2});
    for (size_t i = 0; i < v2.size(); i++) cout << (i ? " " : "") << v2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        165, "Combination & Subset Backtracking", ["Pick / Not-Pick Running Sum"],
        "Given an array `arr` of size `N`, compute the sum of all `2^N` subsets and return them sorted in non-decreasing order.",
        "Integer array `arr` (`N <= 20`).", "Sorted list of `2^N` subset sums.",
        ["Keep duplicate sums (e.g. `{1,2}` and `{3}` both yield `3`)", "Empty subset contributes sum `0`"],
        "`{5, 2, 1}` -> `0 1 2 3 5 6 7 8`; `{3, 1, 2}` -> `0 1 2 3 3 4 5 6`.",
        ["Recursion avoids the extra `O(N)` bit-scanning loop inside bitmasking by maintaining a scalar `curSum` along root-to-leaf paths, generating all `2^N` sums in `O(2^N)` before sorting in `O(2^N log(2^N)) = O(N * 2^N)`."],
        [
            ap_obj("a1", "Bitmask Iteration", "brute", True, "Iterate `mask = 0..(1<<N)-1` summing set-bit positions, then sort.",
                   "Every bitmask maps uniquely to one subset.",
                   ["Loop `0..(1<<N)-1` summing elements at set bits.", "Sort sums vector."],
                   c165_b, "0 1 2 3 5 6 7 8",
                   make_trace("p165-a1-d1", "{5,2,1}", ["mask", "Subset", "Sum"], [[0, "[]", 0], ["4 (100)", "[1]", 1], ["7 (111)", "[5,2,1]", 8]]),
                   "O(N * 2^N)", "O(2^N)", "Bit check loops N times per subset.", "Extra inner loop vs scalar `curSum` recursion.", stl=["sort"], vis="recursion"),
            ap_obj("a2", "Pick / Not-Pick Recursion + Sort", "optimal", True, "Branch `(idx+1, curSum + arr[idx])` and `(idx+1, curSum)` down to `idx == N`, then sort.",
                   "Passing scalar `curSum` takes O(1) work per recursion call (`O(2^N)` to collect all sums, plus sorting).",
                   ["Recurse `idx + 1` with `curSum + arr[idx]` and `curSum`.", "At `idx == N`, push `curSum`.", "Sort `sums`."],
                   c165_o, "0 1 2 3 5 6 7 8\n0 1 2 3 3 4 5 6",
                   make_trace("p165-a2-d1", "{5, 2, 1}", ["idx", "Pick/Skip", "curSum at leaf"], [
                       [0, "skip all", 0], [0, "pick 1", 1], [0, "pick 5,2,1", 8],
                   ]), "O(2^N + 2^N log(2^N)) = O(N * 2^N)", "O(2^N) output + O(N) stack", "Generation is O(2^N); sorting `2^N` items takes `O(N * 2^N)`.", "Output vector size limits N <= 22.", stl=["sort"], vis="recursion"),
        ],
        "Maintain running `curSum` in Pick/Not-Pick recursion and sort the `2^N` collected leaf sums.",
        "All subset sums in increasing order (foundation for Subset II).",
        ["Deduplicating subset sums unintentionally (`{3}` and `{1,2}` must BOTH emit `3`)."],
        ["Empty array -> [0]", "Duplicates in input array"],
        "Clarify that total cost including sorting is `O(2^N + N * 2^N)`, whereas generation alone is `O(2^N)`.",
        "Pick/Not-Pick running sum -> collect at `idx == N` -> sort `2^N` sums.",
        [], [159, 166]
    )

    # #166 Subset II - Print All Unique Subsets
    c166_b = INC + """void findSubSet(int idx, const vector<int>& nums, vector<int>& ds, set<vector<int>>& st) {
    if (idx == (int)nums.size()) {
        st.insert(ds);
        return;
    }
    ds.push_back(nums[idx]);
    findSubSet(idx + 1, nums, ds, st);
    ds.pop_back();
    findSubSet(idx + 1, nums, ds, st);
}

vector<vector<int>> subsetsWithDupBrute(vector<int> nums) {
    sort(nums.begin(), nums.end());
    set<vector<int>> st;
    vector<int> ds;
    findSubSet(0, nums, ds, st);
    return vector<vector<int>>(st.begin(), st.end());
}

int main() {
    for (const auto& s : subsetsWithDupBrute({1, 2, 2})) {
        cout << "["; for (size_t i = 0; i < s.size(); i++) cout << (i ? "," : "") << s[i]; cout << "] ";
    }
    cout << "\\n";
    return 0;
}"""
    c166_o = INC + """void backtrackSub2(int start, const vector<int>& nums, vector<int>& cur, vector<vector<int>>& res) {
    res.push_back(cur);
    for (int i = start; i < (int)nums.size(); i++) {
        if (i > start && nums[i] == nums[i - 1]) continue;
        cur.push_back(nums[i]);
        backtrackSub2(i + 1, nums, cur, res);
        cur.pop_back();
    }
}

vector<vector<int>> subsetsWithDup(vector<int> nums) {
    sort(nums.begin(), nums.end());
    vector<vector<int>> res;
    vector<int> cur;
    backtrackSub2(0, nums, cur, res);
    return res;
}

int main() {
    for (const auto& s : subsetsWithDup({1, 2, 2})) {
        cout << "["; for (size_t i = 0; i < s.size(); i++) cout << (i ? "," : "") << s[i]; cout << "] ";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        166, "Combination & Subset Backtracking", ["Sort + Same-Level Duplicate Skip"],
        "Given an integer array `nums` that may contain duplicates, return all unique subsets (the duplicate-free power set).",
        "Integer array `nums`.", "List of all unique subsets.",
        ["Sort `nums` first so equal elements sit adjacent", "At every recursion entry, record `cur` immediately (`res.push_back(cur)`), then skip horizontal duplicates `i > start && nums[i] == nums[i - 1]`"],
        "`[1, 2, 2]` -> `[] [1] [1,2] [1,2,2] [2] [2,2]`.",
        ["By sorting first and skipping `nums[i] == nums[i - 1]` whenever `i > start` inside the size-extension loop, we never generate a duplicate subset in the first place — saving `O(log(2^N))` set overhead."],
        [
            ap_obj("a1", "Sort + Generate All + `std::set` Dedup", "brute", True, "Sort `nums`, generate all `2^N` subsets, and insert into a `std::set<vector<int>>`.",
                   "Relies on balanced BST set equality to eliminate duplicates.",
                   ["Sort `nums`.", "Generate all Pick/Not-Pick subsets and insert into `set`."],
                   c166_b, "[] [1] [1,2] [1,2,2] [2] [2,2]",
                   make_trace("p166-a1-d1", "[1,2,2]", ["Subset", "Set Size"], [["[], [1], [2], [1,2], [2,2], [1,2,2]", 6]]),
                   "O(N * 2^N * log(2^N)) = O(N^2 * 2^N)", "O(N * 2^N)", "Set insertion compares vectors of size O(N) across `2^N` items.", "Wastes time generating duplicates before discarding them.", stl=["set", "sort"], vis="recursion"),
            ap_obj("a2", "Loop Backtracking + Skip Horizontal Duplicates", "optimal", True, "Push `cur` on entry, loop `i = start..n-1`, skip `i > start && nums[i] == nums[i - 1]`, and recurse `i + 1`.",
                   "Every node in the recursion tree represents a distinct subset because repeated picks at the same index depth are skipped.",
                   ["Sort `nums`.", "Inside `backtrack(start)`: `res.push_back(cur)`.", "For `i = start..n-1`: skip duplicate if `i > start && nums[i] == nums[i - 1]`, push, recurse `i + 1`, pop."],
                   c166_o, "[] [1] [1,2] [1,2,2] [2] [2,2]",
                   make_trace("p166-a2-d1", "sorted [1, 2, 2]", ["start", "cur on entry", "Skipped?"], [
                       [0, "[]", "emit []; try i=0(1), i=1(2); skip i=2(2)"],
                       [1, "[1]", "emit [1]; try i=1(2); skip i=2(2)"],
                       [2, "[1,2]", "emit [1,2]; try i=2(2) -> emit [1,2,2]"],
                   ]), "O(N * 2^N)", "O(N) stack + O(N * 2^N) output", "Generates strictly unique subsets without `std::set`.", "Requires sorting input array first.", stl=["sort"], vis="recursion"),
        ],
        "Sort first -> push `cur` at every node -> skip `i > start && nums[i] == nums[i - 1]` -> recurse `i + 1`.",
        "Unique subsets when input has duplicates.",
        ["Skipping at `i > 0` instead of `i > start` (misses `[1, 2, 2]` and `[2, 2]`)."],
        ["Empty array -> [[]]", "All elements same `[2,2,2]` -> 4 subsets", "All distinct"],
        "Notice this uses the exact same `i > start && nums[i] == nums[i-1]` pattern as Combination Sum II (#164).",
        "Sort, push `cur` at entry, skip horizontal repeats (`i > start`), recurse `i + 1`.",
        [], [164, 165]
    )

    # #167 Combination Sum III
    c167 = INC + """void solveComb3(int start, int k, int rem, vector<int>& curr, vector<vector<int>>& ans) {
    if ((int)curr.size() == k) {
        if (rem == 0) ans.push_back(curr);
        return;
    }
    for (int i = start; i <= 9; i++) {
        if (i > rem) break; // Sorted pruning: larger i cannot sum to rem
        curr.push_back(i);
        solveComb3(i + 1, k, rem - i, curr, ans);
        curr.pop_back();
    }
}

vector<vector<int>> combinationSum3(int k, int n) {
    vector<vector<int>> ans;
    vector<int> curr;
    solveComb3(1, k, n, curr, ans);
    return ans;
}

int main() {
    auto res = combinationSum3(3, 9);
    for (auto& v : res) {
        for (int x : v) cout << x << " ";
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        167, "Combination & Subset Backtracking", ["Bounded Range Pruning"],
        "Find all valid combinations of `k` distinct numbers from `1` through `9` that sum up to `n`.",
        "Integers `k` (`1 <= k <= 9`) and `n` (`1 <= n <= 45`).", "All valid `k`-tuples summing to `n`.",
        ["Maximum sum using digits `1..9` is `45`", "Since digits `1..9` increase strictly, break early when `i > rem`"],
        "`k = 3, n = 9` -> `1 2 6`, `1 3 5`, `2 3 4`.",
        ["Loop choices `i` from `start` to `9` (ensuring strictly increasing order so no permutation duplicates occur). Stop immediately if `curr.size() == k` or `i > rem`."],
        [ap_obj("a1", "Pruned Backtracking on Digits `1..9`", "optimal", True, "Try strictly increasing digits `start..9`, pruning when `i > rem` or `curr.size() == k`.",
                "At most `C(9, k) <= 126` combinations exist, making search practically constant-bounded.",
                ["If `curr.size() == k`, add `curr` iff `rem == 0`, return.", "Loop `i = start..9`: break if `i > rem`, push `i`, recurse `i + 1, rem - i`, pop."],
                c167, "1 2 6 \n1 3 5 \n2 3 4 ",
                make_trace("p167-d1", "k = 3, n = 9", ["start", "curr", "rem", "Result"], [
                    [1, "[1,2,6]", 0, "size==3 && rem==0 -> push"],
                    [1, "[1,3,5]", 0, "push"],
                    [2, "[2,3,4]", 0, "push"],
                ]), "O(C(9, k) * k) <= O(k * 2^9)", "O(k)", "Search space bounded by 9 digits.", "Only valid for digits 1..9.", vis="recursion")],
        "Loop `i = start..9` with `i > rem` break and leaf check `(curr.size() == k && rem == 0)`.",
        "Select k distinct digits from 1..9 summing to n.",
        ["Forgetting `if (i > rem) break` or letting `curr.size()` grow beyond `k`."],
        ["k = 3, n = 7 -> [[1,2,4]]", "n > 45 -> []", "k = 1, n = 9 -> [[9]]"],
        "Point out the tiny fixed search bound `C(9, k) <= 126` (`k=4 or 5`) when discussing time complexity.",
        "Increasing digit loop `start..9` with size-k base case and `i > rem` pruning.",
        [], [163, 164]
    )

    # #168 Letter Combinations of a Phone Number
    c168 = INC + """void solvePhone(int idx, const string& digits, string& curr, vector<string>& ans, const string mp[]) {
    if (idx == (int)digits.size()) {
        ans.push_back(curr);
        return;
    }
    int d = digits[idx] - '0';
    for (char ch : mp[d]) {
        curr.push_back(ch);
        solvePhone(idx + 1, digits, curr, ans, mp);
        curr.pop_back();
    }
}

vector<string> letterCombinations(const string& digits) {
    if (digits.empty()) return {};
    static const string mp[10] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    vector<string> ans;
    string curr;
    solvePhone(0, digits, curr, ans, mp);
    return ans;
}

int main() {
    for (const auto& s : letterCombinations("34")) cout << s << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        168, "Combinatorial Generation", ["Cartesian Product Backtracking"],
        "Given a string containing digits `'2'-'9'`, return all possible letter combinations the number could represent on a telephone keypad.",
        "Digit string `digits`.", "All letter strings forming the Cartesian product.",
        ["Empty `digits` string must return `{}` (NOT `{\"\"}`!)", "Digits `7` (`pqrs`) and `9` (`wxyz`) map to 4 letters instead of 3"],
        "`\"34\"` -> `dg dh di eg eh ei fg fh fi`.",
        ["At position `idx`, iterate over the 3 or 4 characters mapped to `digits[idx]`, append, recurse to `idx + 1`, and pop on backtrack."],
        [ap_obj("a1", "Keypad Mapping DFS Backtracking", "optimal", True, "Map each digit `'2'-'9'` to its keypad letters and branch per index.",
                "Explores the exact Cartesian product of digit letter sets.",
                ["If `digits.empty()` return `{}`.", "Look up `mp[digits[idx] - '0']` and branch over each letter."],
                c168, "dg dh di eg eh ei fg fh fi",
                make_trace("p168-d1", "digits=\"34\"", ["idx (digit)", "Letter", "curr"], [
                    ["0 ('3')", "d", "\"d\""], ["1 ('4')", "g,h,i", "\"dg\",\"dh\",\"di\""], ["0 ('3')", "e,f", "\"eg\"..\"fi\""],
                ]), "O(N * 4^N)", "O(N) stack + output", "At most 4 choices per digit across length N.", "Output size grows exponentially (`4^N`).", vis="recursion")],
        "Guard empty input -> `{}`; iterate `mp[digit]` characters per index with `push_back`/`pop_back`.",
        "Cartesian product over mapped digit strings.",
        ["Returning `{\"\"}` on empty input `\"\"` instead of `{}`.", "Forgetting `'7'` (`pqrs`) and `'9'` (`wxyz`) have 4 letters."],
        ["Empty string -> {}", "Single digit \"3\"", "Digits 7 and 9 (4 letters)"],
        "Mention iterative BFS queue build as an alternative to DFS recursion.",
        "Empty check + DFS over `mp[digits[idx] - '0']` characters.",
        [], [163]
    )

    # #169 Palindrome Partitioning
    c169 = INC + """bool isPalRange(const string& s, int l, int r) {
    while (l < r) if (s[l++] != s[r--]) return false;
    return true;
}

void solvePartition(int idx, const string& s, vector<string>& path, vector<vector<string>>& ans) {
    if (idx == (int)s.size()) {
        ans.push_back(path);
        return;
    }
    for (int i = idx; i < (int)s.size(); i++) {
        if (isPalRange(s, idx, i)) {
            path.push_back(s.substr(idx, i - idx + 1));
            solvePartition(i + 1, s, path, ans);
            path.pop_back();
        }
    }
}

vector<vector<string>> partitionPalindrome(const string& s) {
    vector<vector<string>> ans;
    vector<string> path;
    solvePartition(0, s, path, ans);
    return ans;
}

int main() {
    for (const auto& part : partitionPalindrome("aab")) {
        cout << "["; for (size_t i = 0; i < part.size(); i++) cout << (i ? "," : "") << part[i]; cout << "]\\n";
    }
    return 0;
}"""
    std_problem(
        169, "Partitioning & Grid Backtracking", ["Prefix-Cut Backtracking"],
        "Partition string `s` into all possible lists of substrings such that every substring in the partition is a palindrome.",
        "String `s`.", "All palindrome partitions of `s`.",
        ["Every cut `[idx..i]` must be a palindrome before recursing on `i + 1`", "Optional optimization: precompute `isPal[i][j]` DP table in `O(N^2)` so palindrome checks are `O(1)`"],
        "`\"aab\"` -> `[\"a\",\"a\",\"b\"]`, `[\"aa\",\"b\"]`.",
        ["Try every possible split point `i >= idx`. Whenever `s[idx..i]` is a palindrome, push that substring onto `path`, recursively partition `s[i+1..]`, and pop on backtrack."],
        [ap_obj("a1", "Backtracking Prefix Cut + Palindrome Check", "optimal", True, "Try prefix `s[idx..i]`; if palindrome, append and recurse from `i + 1`.",
                "Every valid partition has a unique first cut point `i`, so branching over all palindrome prefixes covers all partitions.",
                ["Base `idx == s.size()`: push `path`.", "For `i = idx..n-1`: if `isPal(s, idx, i)`, push `s.substr(...)`, recurse `i + 1`, pop."],
                c169, "[a,a,b]\n[aa,b]",
                make_trace("p169-d1", "s = \"aab\"", ["idx", "Prefix [idx..i]", "Pal?", "path"], [
                    [0, "\"a\" [0..0]", "Yes", "[\"a\"] -> cut \"ab\""],
                    [1, "\"a\" [1..1]", "Yes", "[\"a\",\"a\",\"b\"]"],
                    [0, "\"aa\" [0..1]", "Yes", "[\"aa\",\"b\"]"],
                ]), "O(N * 2^N)", "O(N) stack + output", "There are `2^(N-1)` possible cut masks; each partition builds O(N) total substring length.", "Palindrome check adds O(N) factor unless memoized.", vis="recursion")],
        "Try every prefix cut `s[idx..i]`: only recurse to `i + 1` when `s[idx..i]` is a palindrome.",
        "Partition string into palindrome pieces.",
        ["Attempting DP alone when asked to return *all* partitions (min-cut count is DP, enumerating all partitions still requires backtracking!)."],
        ["Single char -> [[s]]", "All identical chars \"aaa\" -> 2^(N-1) = 4 partitions"],
        "Mention precomputing `isPal[l][r]` DP table as an interviewer-favorite speedup.",
        "Split every palindrome prefix `[idx..i]` and recurse on `i + 1`.",
        [], [122]
    )

    # #170 Word Search
    c170 = INC + """bool dfsWord(vector<vector<char>>& board, const string& word, int r, int c, int idx) {
    if (idx == (int)word.size()) return true;
    int rows = (int)board.size(), cols = (int)board[0].size();
    if (r < 0 || c < 0 || r >= rows || c >= cols || board[r][c] != word[idx]) return false;
    char saved = board[r][c];
    board[r][c] = '#';
    bool found = dfsWord(board, word, r + 1, c, idx + 1) ||
                 dfsWord(board, word, r - 1, c, idx + 1) ||
                 dfsWord(board, word, r, c + 1, idx + 1) ||
                 dfsWord(board, word, r, c - 1, idx + 1);
    board[r][c] = saved;
    return found;
}

bool exist(vector<vector<char>>& board, const string& word) {
    if (word.empty()) return true;
    if (board.empty() || board[0].empty()) return false;
    for (int i = 0; i < (int)board.size(); i++) {
        for (int j = 0; j < (int)board[0].size(); j++) {
            if (board[i][j] == word[0] && dfsWord(board, word, i, j, 0)) return true;
        }
    }
    return false;
}

int main() {
    vector<vector<char>> board = {
        {'A','B','C','E'},
        {'S','F','C','S'},
        {'A','D','E','E'}
    };
    cout << boolalpha << exist(board, "ABCCED") << "\\n";
    cout << boolalpha << exist(board, "SEE") << "\\n";
    cout << boolalpha << exist(board, "ABCB") << "\\n";
    return 0;
}"""
    std_problem(
        170, "Partitioning & Grid Backtracking", ["In-Place Grid DFS + Backtrack"],
        "Given an `M x N` character grid and string `word`, return `true` if `word` can be traced sequentially through horizontally/vertically adjacent cells without reusing any cell twice.",
        "2D `board` and string `word`.", "`true` or `false`.",
        ["Temporarily mark visited cell (`board[r][c] = '#'`) instead of allocating an `M x N` `visited` grid, then restore `saved` on backtrack!", "Check `idx == word.size()` BEFORE bounds check so a 1x1 board matches a 1-char word cleanly"],
        "`ABCCED` -> `true`, `SEE` -> `true`, `ABCB` -> `false`.",
        ["Launch 4-directional DFS from every cell matching `word[0]`. Mark the active path cell in-place with `'#'` so it cannot be reused, and restore the original letter before returning `false`."],
        [ap_obj("a1", "In-Place Visited Grid Backtracking", "optimal", True, "Try matching `word` from every starting cell, temporarily overwriting visited cells with `'#'`.",
                "In-place marking saves O(M*N) visited storage while ensuring each simple path visits any cell at most once.",
                ["Check `word[0]` match before starting DFS.", "In DFS: `idx == word.size() -> true`.", "Bounds & char check -> mark `'#'` -> explore 4 neighbors -> restore saved char."],
                c170, "true\ntrue\nfalse",
                make_trace("p170-d1", "word = \"ABCCED\"", ["(r, c)", "idx", "char", "Action"], [
                    ["(0,0)", 0, "A", "mark #, go (0,1)"],
                    ["(0,1)->(0,2)->(1,2)", "1..3", "B->C->C", "mark #, go (2,2)"],
                    ["(2,2)->(2,1)", "4..5", "E->D", "idx==6 -> true!"],
                ]), "O(M * N * 3^L)", "O(L) recursion stack", "After step 0, at most 3 unvisited neighbors remain per step (up to length L).", "Modifies `board` temporarily during search.", vis="recursion")],
        "Mark current grid cell `'#'`, explore 4 neighbors (effectively branching <= 3 ways after step 1), restore cell on backtrack.",
        "Find word path in 2D character grid without cell reuse.",
        ["Forgetting to restore `board[r][c] = saved` when returning `false`.", "Checking bounds BEFORE `idx == word.size()` (fails when word is length 1 and board is 1x1!)."],
        ["1x1 board matching 1-char word", "Empty word -> true", "Backtracking restores board properly for subsequent starts"],
        "Mention why branching factor is actually `4 * 3^(L-1)` (you never step immediately back onto your parent `#`), plus optional frequency pre-check pruning.",
        "Start at `word[0]`, mark `'#'` in-place, DFS 4 neighbors, restore character.",
        ["Added `board[i][j] == word[0]` pre-filter and empty board/word guards cleanly."], [172]
    )

    # #171 N-Queen Problem
    c171_b = INC + """bool isSafeQueen(int row, int col, const vector<string>& board, int n) {
    for (int j = 0; j < col; j++) if (board[row][j] == 'Q') return false;
    for (int i = row, j = col; i >= 0 && j >= 0; i--, j--) if (board[i][j] == 'Q') return false;
    for (int i = row, j = col; i < n && j >= 0; i++, j--) if (board[i][j] == 'Q') return false;
    return true;
}

void solveNQueensScan(int col, vector<string>& board, vector<vector<string>>& ans, int n) {
    if (col == n) { ans.push_back(board); return; }
    for (int row = 0; row < n; row++) {
        if (isSafeQueen(row, col, board, n)) {
            board[row][col] = 'Q';
            solveNQueensScan(col + 1, board, ans, n);
            board[row][col] = '.';
        }
    }
}

int main() {
    int n = 4;
    vector<string> board(n, string(n, '.'));
    vector<vector<string>> ans;
    solveNQueensScan(0, board, ans, n);
    cout << "Solutions for N=4: " << ans.size() << "\\n";
    return 0;
}"""
    c171_o = INC + """void solveNQHash(int col, vector<string>& board, int n,
                 vector<int>& leftRow, vector<int>& upperDiag, vector<int>& lowerDiag,
                 vector<vector<string>>& ans) {
    if (col == n) {
        ans.push_back(board);
        return;
    }
    for (int row = 0; row < n; row++) {
        if (leftRow[row] == 0 && lowerDiag[row + col] == 0 && upperDiag[n - 1 + col - row] == 0) {
            board[row][col] = 'Q';
            leftRow[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = 1;
            solveNQHash(col + 1, board, n, leftRow, upperDiag, lowerDiag, ans);
            board[row][col] = '.';
            leftRow[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = 0;
        }
    }
}

vector<vector<string>> solveNQueens(int n) {
    vector<vector<string>> ans;
    if (n <= 0) return ans;
    vector<string> board(n, string(n, '.'));
    vector<int> leftRow(n, 0), lowerDiag(2 * n - 1, 0), upperDiag(2 * n - 1, 0);
    solveNQHash(0, board, n, leftRow, upperDiag, lowerDiag, ans);
    return ans;
}

int main() {
    auto res = solveNQueens(4);
    for (const auto& b : res) {
        for (const auto& r : b) cout << r << "\\n";
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        171, "Constraint Satisfaction Backtracking", ["Column-by-Column + Diagonal Hashing"],
        "Place `n` chess queens on an `n x n` board so that no two queens share a row, column, or diagonal. Return all distinct valid boards.",
        "Integer `n >= 1`.", "All valid `n x n` configurations.",
        ["Placing column-by-column automatically guarantees 1 queen per column — we only check left row + upper-left diagonal + lower-left diagonal!", "Diagonal hash indices: `lowerDiag = row + col` (`0..2n-2`), `upperDiag = (n - 1) + col - row` (`0..2n-2`)"],
        "`n = 4` -> 2 distinct boards (`[\".Q..\",\"...Q\",\"Q...\",\"..Q.\"]` and mirror).",
        ["Column-by-column placement ensures one queen per column. Replacing the `O(N)` board ray-scan in `isSafe` with three boolean arrays drops safety validation from `O(N)` to `O(1)`."],
        [
            ap_obj("a1", "Column Backtracking with O(N) Ray Scan", "brute", True, "Scan left row and two left diagonals before placing each queen.",
                   "Only checks columns `< col` because columns `>= col` are empty.",
                   ["If `col == n` store board.", "For `row = 0..n-1`: scan left/up-left/down-left; place `'Q'`, recurse `col+1`, restore `'.'`."],
                   c171_b, "Solutions for N=4: 2",
                   make_trace("p171-a1-d1", "N = 4", ["col", "Scan check", "Outcome"], [[0, "row 1", "valid -> recurse col 1"]]),
                   "O(N! * N)", "O(N^2)", "Safety scan costs O(N) per placement attempt.", "Slower inner safety loop for larger N.", vis="recursion"),
            ap_obj("a2", "O(1) Row & Diagonal Hash Arrays", "optimal", True, "Use `leftRow[n]`, `lowerDiag[2n-1]` (`row+col`), and `upperDiag[2n-1]` (`n-1+col-row`) for instant O(1) conflict checks.",
                   "Every cell on a `/` diagonal has constant `row + col`, and every cell on a `\\` diagonal has constant `col - row` shifted by `n - 1`.",
                   ["Allocate `leftRow(n)`, `lowerDiag(2n-1)`, `upperDiag(2n-1)`.", "Check all 3 flags == 0 in O(1), mark `1`, recurse `col+1`, unmark `0`."],
                   c171_o, "..Q.\nQ...\n...Q\n.Q..\n\n.Q..\n...Q\nQ...\n..Q.",
                   make_trace("p171-a2-d1", "N = 4, Sol 1", ["col", "row", "row+col", "n-1+col-row"], [
                       [0, 1, 1, 2], [1, 3, 4, 1], [2, 0, 2, 5], [3, 2, 5, 4],
                   ]), "O(N!)", "O(N) aux flags (+ N^2 board)", "O(1) conflict check at each valid permutation step.", "Exponential solution space.", vis="recursion"),
        ],
        "Hash rows (`row`), `/` diagonals (`row + col`), and `\\` diagonals (`n - 1 + col - row`) for O(1) safety checks.",
        "N-Queens constraint satisfaction.",
        ["Checking all 8 directions or columns to the right (columns `>= col` haven't been filled yet).", "Negative index in `col - row` when forgetting the `+ (n - 1)` offset."],
        ["n == 1 -> [[\"Q\"]]", "n == 2, 3 -> [] (0 solutions)"],
        "Explain both formulas `row + col` and `(n - 1) + col - row` cleanly by plugging `(0, n-1)` and `(n-1, 0)`!",
        "Column-by-column DFS + 3 O(1) flags (`row`, `row+col`, `n-1+col-row`).",
        ["Added `main()` driver to Approach 1 and `n <= 0` guard in Approach 2."], [174, 175]
    )

    # #172 Rat in a Maze
    c172 = INC + """void solveMaze(int r, int c, int n, const vector<vector<int>>& maze,
               vector<vector<int>>& vis, string& path, vector<string>& res) {
    if (r == n - 1 && c == n - 1) {
        res.push_back(path);
        return;
    }
    static const int dr[4] = {1, 0, 0, -1};
    static const int dc[4] = {0, -1, 1, 0};
    static const char dir[4] = {'D', 'L', 'R', 'U'};
    vis[r][c] = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr >= 0 && nr < n && nc >= 0 && nc < n && maze[nr][nc] == 1 && !vis[nr][nc]) {
            path.push_back(dir[d]);
            solveMaze(nr, nc, n, maze, vis, path, res);
            path.pop_back();
        }
    }
    vis[r][c] = 0;
}

vector<string> findPath(const vector<vector<int>>& maze) {
    int n = (int)maze.size();
    if (n == 0 || maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return {};
    vector<vector<int>> vis(n, vector<int>(n, 0));
    vector<string> res;
    string path;
    solveMaze(0, 0, n, maze, vis, path, res);
    return res;
}

int main() {
    vector<vector<int>> grid = {
        {1, 0, 0, 0},
        {1, 1, 0, 1},
        {1, 1, 0, 0},
        {0, 1, 1, 1}
    };
    for (const auto& p : findPath(grid)) cout << p << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        172, "Partitioning & Grid Backtracking", ["Lexicographical 4-Dir DFS"],
        "Find all paths from `(0, 0)` to `(n-1, n-1)` in an `n x n` binary grid (`1` = open, `0` = wall) in lexicographical order without revisiting cells in the same path.",
        "`n x n` binary grid `maze`.", "Sorted list of direction strings (`D`, `L`, `R`, `U`).",
        ["Exploring directions strictly in `'D', 'L', 'R', 'U'` alphabetical order emits answers already sorted without needing `std::sort`!", "Guard BOTH `maze[0][0] == 0` AND `maze[n-1][n-1] == 0` at start"],
        "4x4 grid -> `DDRDRR DRDDRR`.",
        ["Mark `(r, c)` visited on entry, try the 4 neighbors in alphabetical `'D' < 'L' < 'R' < 'U'` order, and unmark `(r, c)` upon backtracking so other distinct paths can reuse that cell."],
        [ap_obj("a1", "Direction-Array D-L-R-U Backtracking", "optimal", True, "Traverse neighbors in D-L-R-U order using static offset arrays, toggling `vis[r][c]` around the loop.",
                "Alphabetical neighbor order + unmarking `vis[r][c] = 0` produces every simple path already sorted.",
                ["Guard empty / blocked start or blocked destination.", "At `(n-1, n-1)`, push `path`.", "Mark `vis[r][c]=1`, iterate `D, L, R, U`, recurse, `pop_back()`, unmark `vis[r][c]=0`."],
                c172, "DDRDRR DRDDRR",
                make_trace("p172-d1", "4x4 maze", ["Cell", "Move Tried", "path"], [
                    ["(0,0)", "D", "\"D\""], ["(1,0)->(2,0)", "D", "\"DD\" (dead after R)"], ["(1,0)->(1,1)", "R->D->D->R->R", "\"DRDDRR\""],
                ]), "O(4^(N^2))", "O(N^2)", "Up to 3 choices per unvisited cell across N^2 grid.", "Direction-array loop eliminates 4 copy-pasted `if` blocks.", vis="recursion")],
        "Iterate directions in alphabetical `D, L, R, U` order so paths emerge lexicographically sorted; always unmark `vis[r][c] = 0`.",
        "All simple grid paths in lexicographical order.",
        ["Forgetting `vis[r][c] = 0` on exit (blocks alternative paths through that cell!) or exploring `U, D, L, R` (unsorted output)."],
        ["Start `(0,0) == 0` -> []", "Destination `(n-1,n-1) == 0` -> []", "1x1 open grid -> [\"\"]"],
        "Point out how `dr/dc/dir` static arrays cleanly replace 4 duplicated directional `if` branches.",
        "D-L-R-U direction array DFS + `vis` unmarking yields sorted simple paths.",
        ["Consolidated 4 duplicated directional branches into `dr/dc/dir` loop, added `maze[n-1][n-1] == 0` fast guard, and added `main()`."], [170]
    )

    # #173 Word Break
    c173 = INC + """bool wordBreak(const string& s, const vector<string>& wordDict) {
    int n = (int)s.size();
    unordered_set<string> dict(wordDict.begin(), wordDict.end());
    int maxLen = 0;
    for (const string& w : wordDict) maxLen = max(maxLen, (int)w.size());
    vector<bool> dp(n + 1, false);
    dp[0] = true;
    for (int i = 1; i <= n; i++) {
        for (int j = max(0, i - maxLen); j < i; j++) {
            if (dp[j] && dict.count(s.substr(j, i - j))) {
                dp[i] = true;
                break;
            }
        }
    }
    return dp[n];
}

int main() {
    cout << boolalpha << wordBreak("takeuforward", {"take", "forward", "you", "u"}) << "\\n";
    cout << boolalpha << wordBreak("applepineapple", {"apple"}) << "\\n";
    return 0;
}"""
    std_problem(
        173, "Backtracking -> DP Bridge", ["Prefix Segmentation DP"],
        "Determine whether string `s` can be segmented into a sequence of one or more dictionary words from `wordDict` (words may be reused).",
        "String `s` and dictionary `wordDict`.", "`true` if segmentable, else `false`.",
        ["Plain recursion without memoization re-evaluates overlapping suffixes in `O(2^N)`", "Capping inner loop lookback by `maxLen` of dictionary words trims checks to `O(N * maxLen)` substring lookups"],
        "`\"takeuforward\"` with `{\"take\",\"forward\",\"you\",\"u\"}` -> `true`; `\"applepineapple\"` with `{\"apple\"}` -> `false`.",
        ["Define `dp[i] = true` if prefix `s[0..i-1]` is cleanly segmentable.", "To fill `dp[i]`, check split positions `j` within `maxLen` back: if `dp[j]` is true and `s[j..i-1]` is in the hash set, set `dp[i] = true`."],
        [ap_obj("a1", "Bottom-Up DP with `maxLen` Window + Hash Set", "optimal", True, "Compute `dp[i]` over prefixes using dictionary set and max-word-length lookback bound.",
                "Overlapping subproblems across suffix boundaries collapse from `2^N` recursion into `O(N * maxLen^2)`.",
                ["Insert dictionary into `unordered_set<string>` and find `maxLen`.", "Initialize `dp[0] = true`.", "For `i = 1..n`: check `j in [max(0, i - maxLen), i - 1]`; if `dp[j] && dict.count(s.substr(j, i - j))`, `dp[i] = true; break;`."],
                c173, "true\nfalse",
                make_trace("p173-d1", "s=\"takeuforward\", dict={take,forward,you,u}", ["i", "Matching Split j", "dp[i]"], [
                    [4, "j=0 (\"take\")", "true"], [5, "j=4 (\"u\")", "true"], [12, "j=5 (\"forward\")", "true!"],
                ]), "O(N * maxLen^2 + sum(|w|))", "O(N + total dict chars)", "Substring extraction costs O(maxLen) per split.", "Word Break II (printing all sentences) requires backtracking on top of `dp`.", stl=["unordered_set"], vis="dp")],
        "`dp[i] = true` iff some `j >= i - maxLen` has `dp[j]` and `s[j..i-1] in dict`.",
        "Segment string using dictionary words.",
        ["Unbounded backtracking without memoization on `\"aaaaa...ab\"` -> `O(2^N)` TLE."],
        ["Empty string -> true", "Single char", "Unreachable end word"],
        "Mention Trie optimization to avoid allocating `s.substr(j, i - j)` inside the inner loop!",
        "Prefix DP `dp[i]` checking dictionary hash splits bounded by `maxLen`.",
        ["Added `main()` driver cleanly cleanly matching PDF examples."], [169, 371]
    )

    # #174 M-Coloring Problem
    c174 = INC + """bool isSafeColor(int node, const vector<int>& color, const vector<vector<int>>& adj, int c) {
    for (int nei : adj[node]) {
        if (color[nei] == c) return false;
    }
    return true;
}

bool solveColoring(int node, int m, int n, vector<int>& color, const vector<vector<int>>& adj) {
    if (node == n) return true;
    for (int c = 1; c <= m; c++) {
        if (isSafeColor(node, color, adj, c)) {
            color[node] = c;
            if (solveColoring(node + 1, m, n, color, adj)) return true;
            color[node] = 0;
        }
    }
    return false;
}

bool graphColoring(int n, int m, const vector<pair<int, int>>& edges) {
    vector<vector<int>> adj(n);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> color(n, 0);
    return solveColoring(0, m, n, color, adj);
}

int main() {
    cout << graphColoring(4, 3, {{0,1},{1,2},{2,3},{3,0},{0,2}}) << "\\n";
    cout << graphColoring(3, 2, {{0,1},{1,2},{0,2}}) << "\\n";
    return 0;
}"""
    std_problem(
        174, "Constraint Satisfaction Backtracking", ["Graph Vertex Coloring DFS"],
        "Given an undirected graph with `N` vertices and `M` available colors, return whether every vertex can be assigned a color in `1..M` so no two adjacent vertices share the same color.",
        "Vertex count `N`, max colors `M`, and edge list.", "`1` if M-colorable, `0` otherwise.",
        ["Always return `true` immediately as soon as vertex `N` is reached (only one valid coloring needed)", "Replace non-standard C++ VLA `int color[n]` with `vector<int> color(n, 0)`!"],
        "4-node chordal cycle (`M=3`) -> `1`; Triangle `K_3` (`M=2`) -> `0`.",
        ["Assign colors `1..M` to vertices `0..N-1` sequentially via backtracking. Before assigning color `c` to `node`, verify none of `adj[node]` currently hold `c`."],
        [ap_obj("a1", "Backtracking Vertex-by-Vertex Coloring", "optimal", True, "Try colors `1..M` per vertex if no neighbor uses that color; return `true` on completing all `N` vertices.",
                "Pruning invalid colors at neighbor check guarantees every leaf assignment at `node == N` is a proper M-coloring.",
                ["Build adjacency list `adj`.", "At `node == n` return `true`.", "Try `c = 1..m`; if safe, set `color[node]=c`, recurse `node+1`; reset `color[node]=0` on fail."],
                c174, "1\n0",
                make_trace("p174-d1", "Triangle (N=3, M=2)", ["node", "Neighbors Colored", "Try Colors", "Outcome"], [
                    [0, "-", "1", "color[0]=1"],
                    [1, "1", "2", "color[1]=2"],
                    [2, "1, 2", "1(bad), 2(bad)", "backtrack all -> 0 (false)"],
                ]), "O(M^N * deg)", "O(N + E)", "Worst-case tries M choices across N vertices.", "NP-complete decision problem for general M >= 3 (M = 2 is linear BFS bipartite check!).", vis="recursion")],
        "Assign colors `1..M` sequentially with neighbor check; reset `color[node] = 0` on backtrack.",
        "Decision version of graph M-coloring.",
        ["Using GCC VLA `int color[n]` (fails strict ISO C++ `-pedantic`!).", "Forgetting to check `adj` symmetry or uncoloring `color[node] = 0` before trying next color."],
        ["M >= N -> always true", "M == 2 -> bipartite graph check in O(V+E)!", "Disconnected components"],
        "Great bonus answer: `M = 2` doesn't need `2^N` backtracking — it's literally Bipartite Check in `O(V + E)`!",
        "Try colors `1..M` per vertex with neighbor conflict pruning.",
        ["Replaced non-standard C99 VLA `int color[n]` + fixed `101x101` matrix with standard C++17 `vector<int>` + adjacency list, and added `K_3, M=2` example."], [171, 336]
    )

    # #175 Sudoku Solver
    c175 = INC + """bool isValidCell(const vector<vector<char>>& board, int row, int col, char c) {
    for (int i = 0; i < 9; i++) {
        if (board[i][col] == c) return false;
        if (board[row][i] == c) return false;
        if (board[3 * (row / 3) + i / 3][3 * (col / 3) + i % 3] == c) return false;
    }
    return true;
}

bool solveSudoku(vector<vector<char>>& board) {
    for (int r = 0; r < 9; r++) {
        for (int c = 0; c < 9; c++) {
            if (board[r][c] == '.') {
                for (char ch = '1'; ch <= '9'; ch++) {
                    if (isValidCell(board, r, c, ch)) {
                        board[r][c] = ch;
                        if (solveSudoku(board)) return true;
                        board[r][c] = '.';
                    }
                }
                return false; // No digit works -> trigger backtrack!
            }
        }
    }
    return true; // All cells filled
}

int main() {
    vector<vector<char>> board = {
        {'9','5','7','.','1','3','.','8','4'},
        {'4','8','3','.','5','7','1','.','6'},
        {'.','1','2','.','4','9','5','3','7'},
        {'1','7','.','3','.','4','9','.','2'},
        {'5','.','4','9','7','.','3','6','.'},
        {'3','.','9','5','.','8','7','.','1'},
        {'8','4','5','7','9','.','6','1','3'},
        {'.','9','1','.','3','6','.','7','5'},
        {'7','.','6','1','8','5','4','.','9'}
    };
    solveSudoku(board);
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) cout << board[i][j] << (j < 8 ? " " : "");
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        175, "Constraint Satisfaction Backtracking", ["Grid Constraint Backtracking"],
        "Solve a partially filled `9 x 9` Sudoku board in-place by replacing `'.'` cells with digits `'1'-'9'` satisfying row, column, and `3 x 3` sub-box uniqueness.",
        "`9 x 9` `vector<vector<char>>` board.", "Solved `9 x 9` board printed cleanly.",
        ["Sub-box cell indexing: `3 * (row / 3) + i / 3`, `3 * (col / 3) + i % 3` covers all 9 cells in a single `0..8` loop", "Returning `false` immediately after trying `'1'..'9'` on an empty cell with no valid fit prevents scanning further empty cells!"],
        "Partially filled `9x9` board -> unique solved `9x9` grid starting with `9 5 7 6 1 3 2 8 4`.",
        ["Scan for the next `'.'` cell. Try `'1'..'9'`; if valid across row, col, and 3x3 box, place and recurse. If all 9 digits fail, `return false` immediately to backtrack; if no `'.'` remains, `return true`."],
        [ap_obj("a1", "Single-Loop Constraint Check + Backtracking", "optimal", True, "Pick first empty cell, test `'1'..'9'` across row/col/box, place and recurse, returning early on first full solve.",
                "Short-circuiting with `return false` inside the first empty cell guarantees dead boards unwind immediately.",
                ["Find first `board[r][c] == '.'`.", "Try `'1'..'9'` passing `isValidCell`.", "Recurse `solveSudoku(board)`; if `true` propagate `true`, else restore `'.'`.", "If all digits fail return `false`; if board full return `true`."],
                c175, "9 5 7 6 1 3 2 8 4\n4 8 3 2 5 7 1 9 6\n6 1 2 8 4 9 5 3 7\n1 7 8 3 6 4 9 5 2\n5 2 4 9 7 1 3 6 8\n3 6 9 5 2 8 7 4 1\n8 4 5 7 9 2 6 1 3\n2 9 1 4 3 6 8 7 5\n7 3 6 1 8 5 4 2 9",
                make_trace("p175-d1", "Cell (0, 3)", ["Used in Row 0 / Col 3 / Box (0,1)", "Try '1'..'9'", "First Valid"], [
                    ["{9,5,7,1,3,8,4} & col {3,5,7}", "1..5 blocked", "'6' -> place & recurse to (0,6)"],
                ]), "O(9^E) worst where E = empty cells (bounded 9x9)", "O(E) recursion stack (<= 81)", "Up to 9 choices per empty cell on fixed 9x9 board.", "Bitmasking row/col/box into three `int[9]` arrays makes `isValid` O(1) instead of loop of 9.", vis="recursion")],
        "Fill next `'.'`, try `'1'..'9'` via `3*(r/3)+i/3` box index; `return false` inside empty cell when all 9 fail.",
        "Classic 9x9 constraint satisfaction solver.",
        ["Forgetting `return false;` after the `'1'..'9'` loop (keeps walking to next `.` instead of backtracking!)."],
        ["Already solved board", "Minimum-clue boards"],
        "Mention the three `int rowMask[9], colMask[9], boxMask[9]` optimization to speed up `isValid` from 9 iterations to 1 bitwise `&`.",
        "First `.` -> try `1..9` -> recurse -> restore `.` -> `return false` if stuck.",
        [], [171, 174]
    )

    # #176 Expression Add Operators
    c176 = INC + """void dfsExpr(const string& num, long long target, int start,
             long long curVal, long long lastOp,
             const string& expr, vector<string>& res) {
    if (start == (int)num.size()) {
        if (curVal == target) res.push_back(expr);
        return;
    }
    for (int i = start; i < (int)num.size(); i++) {
        if (i > start && num[start] == '0') break; // Disallow multi-digit leading zeros
        string part = num.substr(start, i - start + 1);
        long long val = stoll(part);
        if (start == 0) {
            dfsExpr(num, target, i + 1, val, val, part, res);
        } else {
            dfsExpr(num, target, i + 1, curVal + val, val, expr + "+" + part, res);
            dfsExpr(num, target, i + 1, curVal - val, -val, expr + "-" + part, res);
            dfsExpr(num, target, i + 1, curVal - lastOp + lastOp * val, lastOp * val, expr + "*" + part, res);
        }
    }
}

vector<string> addOperators(const string& num, int target) {
    vector<string> res;
    if (num.empty()) return res;
    dfsExpr(num, target, 0, 0, 0, "", res);
    return res;
}

int main() {
    auto p1 = addOperators("123", 6);
    for (size_t i = 0; i < p1.size(); i++) cout << (i ? " " : "") << p1[i];
    cout << "\\n";
    auto p2 = addOperators("232", 8);
    for (size_t i = 0; i < p2.size(); i++) cout << (i ? " " : "") << p2[i];
    cout << "\\n";
    auto p3 = addOperators("105", 5);
    for (size_t i = 0; i < p3.size(); i++) cout << (i ? " " : "") << p3[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        176, "Hard Expression Backtracking", ["Precedence Undo (`lastOp`) + Leading Zero Guard"],
        "Given digit string `num` and integer `target`, insert binary operators `+`, `-`, `*` between digits (without reordering or leading-zero multi-digit numbers) to form all expressions evaluating to `target`.",
        "Digit string `num` (`len <= 10`) and integer `target`.", "All valid expression strings.",
        ["Track `lastOp` (signed previous term) so `*` can undo `+`/`-` precedence: `curVal - lastOp + lastOp * val`, and update new `lastOp = lastOp * val`!", "Break immediately if `i > start && num[start] == '0'` (multi-digit leading zero like `\"05\"` is forbidden, while single `\"0\"` is allowed)"],
        "`\"123\", 6` -> `1+2+3 1*2*3`; `\"232\", 8` -> `2+3*2 2*3+2`; `\"105\", 5` -> `1*0+5 10-5`.",
        ["Split prefixes `part = num[start..i]`, stopping before multi-digit `'0...'` terms. Evaluate incrementally in `long long` while carrying `lastOp` so multiplication cleanly reverses the prior `+` or `-` term on the fly!"],
        [ap_obj("a1", "On-the-Fly Precedence Backtracking", "optimal", True, "Branch on multi-digit operand splits and `+`, `-`, `*` while carrying `lastOp` to adjust multiplication precedence.",
                "Tracking `lastOp` eliminates building/parsing an AST or operator-precedence stack at leaves.",
                ["Base `start == n`: emit `expr` iff `curVal == target`.", "Loop `i = start..n-1`: break if `i > start && num[start] == '0'`.", "On `start == 0` push raw number; else try `+`, `-` (`lastOp = -val`), and `*` (`curVal - lastOp + lastOp * val`)."],
                c176, "1+2+3 1*2*3\n2+3*2 2*3+2\n1*0+5 10-5",
                make_trace("p176-d1", "num=\"232\", target=8", ["expr", "curVal", "lastOp", "Next '*2' update"], [
                    ["2", 2, 2, "-"],
                    ["2+3", 5, 3, "5 - 3 + (3 * 2) = 8 -> valid!"],
                    ["2*3", 6, 6, "6 + 2 = 8 -> valid!"],
                ]), "O(N * 4^N)", "O(N) stack", "4 choices between positions (concat, +, -, *) across length N.", "Uses `long long` arithmetic to prevent 32-bit overflow (e.g., `" + '"2147483648"' + "`).", vis="recursion")],
        "For `*`, undo previous term and multiply: `(curVal - lastOp + lastOp * val)` with new `lastOp = lastOp * val`; block `0X` splits.",
        "Insert +, -, * between digits to hit target with precedence.",
        ["Forgetting leading zero rule (`\"05\"` -> `if (i > start && num[start] == '0') break;`).", "Forgetting `lastOp = -val` on `-` (breaks `a - b * c`!).", "Using `int` instead of `long long` when digits form > `2^31 - 1`."],
        ["Leading zeros (`\"105\", 5`)", "`\"00\", 0 -> [\"0+0\", \"0-0\", \"0*0\"]`", "10-digit operands -> `long long`"],
        "Walk through `2 - 3 * 2`: after `2 - 3`, `curVal = -1, lastOp = -3`; then `* 2` computes `-1 - (-3) + (-3)*2 = -4`, matching `2 - 6`!",
        "Carry `lastOp` (signed) to reverse +/- for `*`, and break on multi-digit `'0'` prefix.",
        ["Added empty `num` guard and included `" + '"105", 5' + "` leading-zero test case."], [169]
    )
