import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem, finalize_chapter

TRIE_GUIDE = [
    {
        "clue": "Dictionary insert, exact search, prefix lookup, or word/prefix frequency + safe deletion",
        "technique": "26-way zero-initialized child array `links[26] = {nullptr}` with `flag` or `cntPrefix`/`cntEndWith` counters and `~Node()` cleanup.",
        "seenIn": "#426, #427",
    },
    {
        "clue": "Longest word with all prefixes present or distinct substring counting",
        "technique": "Check `node->isEnd()` at EVERY prefix step (#428), or count newly allocated Trie nodes while inserting all suffixes (`+ 1` for empty string, #429).",
        "seenIn": "#428, #429",
    },
    {
        "clue": "Maximum XOR of pair in array, or offline queries bounded by `arr[j] <= Ai`",
        "technique": "Bitwise Trie walking MSB `31 -> 0` using unsigned masks `(1U << i)`, greedily preferring `1 - bit`; sort `arr` & queries by `Ai` ascending for incremental insertion.",
        "seenIn": "#430, #431, #432",
    },
]

problems = {}

# #426 Implement Trie - 1
problems[426] = std_problem(
    426,
    subtopic="Prefix Tree Fundamentals",
    patterns=["Trie", "Prefix Tree", "String Matching"],
    stmt=(
        "Design and implement a **Trie (Prefix Tree)** supporting three operations on lowercase English words:\n"
        "- `insert(word)`: Inserts `word` into the Trie.\n"
        "- `search(word)`: Returns `true` if `word` was previously inserted as a complete word, otherwise `false`.\n"
        "- `startsWith(prefix)`: Returns `true` if any inserted word starts with `prefix`."
    ),
    inp="Sequence of operations `insert`, `search`, `startsWith` with lowercase strings.",
    out="Boolean results (`true`/`false`) for each `search` and `startsWith` query.",
    constraints="`1 <= word.length, prefix.length <= 2000`; lowercase `'a'..'z'`; up to `3 * 10^4` calls.",
    example=(
        "**Input**: `insert(\"striver\"), insert(\"striving\"), search(\"striver\"), search(\"striv\"), startsWith(\"striv\")`\n"
        "**Output**: `true, false, true`"
    ),
    intuition=(
        "Instead of hashing entire strings or scanning a list, share common prefixes along a 26-ary tree where each edge corresponds to one character `'a'..'z'`. "
        "Each node stores `links[26]` and a terminal boolean `flag` distinguishing full words from mere prefixes."
    ),
    approaches=[
        ap_obj(
            "a1",
            "26-Way Array Trie with RAII Cleanup",
            "optimal",
            True,
            "Navigate character by character from root using `links[ch - 'a']`, allocating missing nodes on `insert` and checking `node->isEnd()` at word termination.",
            "Every operation visits at most `L = word.length` nodes, making prefix queries optimal `O(L)` without hash collisions.",
            [
                "Define `Node` with `Node* links[26] = {nullptr}` and `bool flag = false`.",
                "For `insert(word)`: walk from `root`; create child node when `links[ch - 'a'] == nullptr`; mark `node->setEnd()` at the end.",
                "For `search(word)`: return `false` if any character link is missing, otherwise return `node->isEnd()`.",
                "For `startsWith(prefix)`: return `false` if any link is missing, otherwise `true`.",
                "Add recursive cleanup in `~Trie()` so dynamic nodes are freed cleanly."
            ],
            INC + """struct Node {
    Node* links[26] = {nullptr};
    bool flag = false;

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    Node* get(char ch) const { return links[ch - 'a']; }
    void setEnd() { flag = true; }
    bool isEnd() const { return flag; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(const string& word) {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) node->put(ch, new Node());
            node = node->get(ch);
        }
        node->setEnd();
    }

    bool search(const string& word) const {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) return false;
            node = node->get(ch);
        }
        return node->isEnd();
    }

    bool startsWith(const string& prefix) const {
        Node* node = root;
        for (char ch : prefix) {
            if (!node->containsKey(ch)) return false;
            node = node->get(ch);
        }
        return true;
    }
};

int main() {
    Trie* obj = new Trie();
    obj->insert("striver");
    obj->insert("striving");
    cout << boolalpha;
    cout << obj->search("striver") << "\\n";
    cout << obj->search("striv") << "\\n";
    cout << obj->startsWith("striv") << "\\n";
    cout << obj->startsWith("stri") << "\\n";
    delete obj;
    return 0;
}
""",
            "true\nfalse\ntrue\ntrue",
            make_trace(
                "d1",
                "Insert & Search Trace",
                ["Operation", "Path Walked", "Terminal Flag", "Result"],
                [
                    ["insert(\"striver\")", "s->t->r->i->v->e->r", "r.flag = true", "-"],
                    ["insert(\"striving\")", "shared striv -> i->n->g", "g.flag = true", "-"],
                    ["search(\"striver\")", "root..r", "r.flag == true", "true"],
                    ["search(\"striv\")", "root..v", "v.flag == false", "false"],
                    ["startsWith(\"striv\")", "root..v exists", "ignored", "true"],
                ],
            ),
            "O(L) per operation",
            "O(N * L) total characters across distinct prefixes",
            "Each call touches `L` characters once in constant time per node (`26` array slots).",
            "Fixed `26` pointers per node assumes lowercase ASCII `'a'..'z'`; large alphabets use an ordered/hash map.",
            stl=["boolalpha"],
            tricky="Distinguish `search` (requires `flag == true`) from `startsWith` (only requires node reachability).",
            vis="trie",
        )
    ],
    key="Store terminal flag separately from edge existence so prefixes of longer words don't falsely report as full words.",
    clues=["Exact word lookup + prefix check", "Common prefixes shared"],
    mistakes=["Returning `true` in `search` without checking `flag`", "Leaving `links[26]` uninitialized"],
    edges=["Empty word or single-character word", "Prefix that matches an earlier longer word"],
    tip="Initialize `links[26] = {nullptr}` in-class so no garbage pointer checks happen.",
    one="Walk 26-way character links; check `flag` for exact words and reachability for prefixes.",
)

# #427 Implement Trie - 2 (Prefix & Word Frequency)
problems[427] = std_problem(
    427,
    subtopic="Prefix Tree With Counters",
    patterns=["Trie", "Frequency Counters", "Deletion"],
    stmt=(
        "Implement a **Trie** supporting multiset word insertions and deletions:\n"
        "- `insert(word)`: Inserts one occurrence of `word`.\n"
        "- `countWordsEqualTo(word)`: Returns how many times `word` is currently stored.\n"
        "- `countWordsStartingWith(prefix)`: Returns how many stored words start with `prefix`.\n"
        "- `erase(word)`: Removes one occurrence of `word` (assume valid word or safely ignore if absent)."
    ),
    inp="Sequence of `insert`, `countWordsEqualTo`, `countWordsStartingWith`, and `erase` operations.",
    out="Integer counts returned by each query operation.",
    constraints="`1 <= word.length, prefix.length <= 2000`; lowercase `'a'..'z'`.",
    example=(
        "**Input**: `insert(\"apple\"), insert(\"apple\"), countWordsEqualTo(\"apple\"), countWordsStartingWith(\"app\"), erase(\"apple\")`\n"
        "**Output**: `2, 2, ...` (after erase: equal count becomes `1`)"
    ),
    intuition=(
        "A single boolean cannot track duplicates or support `erase` when multiple copies exist. "
        "Replace `flag` with two integer counters on every node: `cntPrefix` (words passing through/ending here) and `cntEndWith` (words terminating exactly here)."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Trie with cntPrefix and cntEndWith Counters",
            "optimal",
            True,
            "Increment `cntPrefix` at every node visited during `insert` and `cntEndWith` at the end; decrement them during `erase` only if `word` actually exists.",
            "Maintaining prefix and terminal counts directly on nodes avoids DFS subtree summations on every query.",
            [
                "Store `Node* links[26] = {nullptr}`, `int cntEndWith = 0`, `int cntPrefix = 0`.",
                "On `insert(word)`: create missing children, move forward, and increment `cntPrefix`; after loop increment `cntEndWith`.",
                "On `countWordsEqualTo(word)`: walk path; return `0` if link missing, else `node->cntEndWith`.",
                "On `countWordsStartingWith(prefix)`: walk path; return `0` if link missing, else `node->cntPrefix`.",
                "On `erase(word)`: verify `countWordsEqualTo(word) > 0` first so absent words don't corrupt counts; then walk path decrementing `cntPrefix` and finally `cntEndWith`."
            ],
            INC + """struct Node {
    Node* links[26] = {nullptr};
    int cntEndWith = 0;
    int cntPrefix = 0;

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    Node* get(char ch) const { return links[ch - 'a']; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    void increaseEnd() { cntEndWith++; }
    void increasePrefix() { cntPrefix++; }
    void deleteEnd() { cntEndWith--; }
    void reducePrefix() { cntPrefix--; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(const string& word) {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) node->put(ch, new Node());
            node = node->get(ch);
            node->increasePrefix();
        }
        node->increaseEnd();
    }

    int countWordsEqualTo(const string& word) const {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) return 0;
            node = node->get(ch);
        }
        return node->cntEndWith;
    }

    int countWordsStartingWith(const string& prefix) const {
        Node* node = root;
        for (char ch : prefix) {
            if (!node->containsKey(ch)) return 0;
            node = node->get(ch);
        }
        return node->cntPrefix;
    }

    void erase(const string& word) {
        if (countWordsEqualTo(word) == 0) return;
        Node* node = root;
        for (char ch : word) {
            node = node->get(ch);
            node->reducePrefix();
        }
        node->deleteEnd();
    }
};

int main() {
    Trie trie;
    trie.insert("apple");
    trie.insert("apple");
    cout << trie.countWordsEqualTo("apple") << "\\n";
    cout << trie.countWordsStartingWith("app") << "\\n";
    trie.erase("apple");
    cout << trie.countWordsEqualTo("apple") << "\\n";
    cout << trie.countWordsStartingWith("app") << "\\n";
    return 0;
}
""",
            "2\n2\n1\n1",
            make_trace(
                "d1",
                "Counter Updates on apple",
                ["Operation", "Node 'p2'", "Node 'e' (cntPrefix / cntEndWith)", "Query Return"],
                [
                    ["insert(\"apple\") #1", "cntPrefix=1", "1 / 1", "-"],
                    ["insert(\"apple\") #2", "cntPrefix=2", "2 / 2", "-"],
                    ["countWordsEqualTo(\"apple\")", "-", "reads 2", "2"],
                    ["countWordsStartingWith(\"app\")", "reads 2", "-", "2"],
                    ["erase(\"apple\")", "cntPrefix=1", "1 / 1", "-"],
                    ["countWordsEqualTo(\"apple\")", "-", "reads 1", "1"],
                ],
            ),
            "O(L) per operation",
            "O(N * L) total Trie nodes",
            "Each method iterates linearly over the string's characters.",
            "Does not physically reclaim zero-count nodes on `erase` (freed on destruction).",
            tricky="Guard `erase` against deleting words not present so `cntPrefix` never turns negative.",
            vis="trie",
        )
    ],
    key="Keep `cntPrefix` on every traversed child node and `cntEndWith` only at the final node.",
    clues=["Duplicate insertions", "Prefix counts + deletion (`erase`)"],
    mistakes=["Incrementing `cntPrefix` on `root` instead of the child", "Calling `erase` when word is absent"],
    edges=["Erasing an uninserted word", "Multiple identical strings followed by partial erase"],
    tip="In `erase`, check `countWordsEqualTo(word) > 0` first before mutating any counter along the path.",
    one="Track `cntPrefix` per node along paths and `cntEndWith` at terminals for `O(L)` counts and safe deletion.",
    corrections=[
        "Source PDF `erase(word)` assumed caller validity and returned unconditionally if missing; added explicit `countWordsEqualTo(word) == 0` pre-check and destructor cleanup."
    ],
)

# #428 Longest Word With All Prefixes
problems[428] = std_problem(
    428,
    subtopic="Complete String Search",
    patterns=["Trie", "Sorting", "Rolling Hash"],
    stmt=(
        "Given an array `nums` of `N` lowercase strings, find the **complete string** with the maximum length—meaning a word where **every non-empty prefix** of the word is also present in `nums`. "
        "If multiple complete strings tie for maximum length, return the lexicographically smallest one; if none exists, return `\"None\"`."
    ),
    inp="Vector of strings `nums` of size `N`.",
    out="Longest complete string (tie-break: lexicographically smallest), or `\"None\"`.",
    constraints="`1 <= N <= 10^5`; total character count across all words `<= 10^5`.",
    example=(
        "**Input**: `[\"n\", \"ni\", \"nin\", \"ninj\", \"ninja\", \"ninga\"]`\n"
        "**Output**: `\"ninja\"` (`\"n\"`, `\"ni\"`, `\"nin\"`, `\"ninj\"`, `\"ninja\"` all exist; `\"ninga\"` misses `\"ning\"`)."
    ),
    intuition=(
        "A word is complete if and only if walking its path in a Trie built from all words encounters `flag == true` at **every** character node along the path—no un-terminated intermediate prefixes allowed."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Sorting and Prefix Binary Search",
            "brute",
            True,
            "Sort words lexicographically so binary search can test each prefix of every word.",
            "Simple baseline without building a Trie or hashing data structures.",
            [
                "Sort `nums` ascending.",
                "For each word `w`, verify every prefix `w.substr(0, len)` exists via `binary_search`.",
                "Keep the longest valid word (tie-breaking on `<`)."
            ],
            INC + """class Solution {
public:
    string completeString(vector<string>& nums) {
        sort(nums.begin(), nums.end());
        string ans = "";
        for (const string& word : nums) {
            bool allPresent = true;
            for (int i = 1; i <= (int)word.size(); i++) {
                if (!binary_search(nums.begin(), nums.end(), word.substr(0, i))) {
                    allPresent = false;
                    break;
                }
            }
            if (allPresent) {
                if (word.size() > ans.size() || (word.size() == ans.size() && word < ans))
                    ans = word;
            }
        }
        return ans.empty() ? "None" : ans;
    }
};

int main() {
    vector<string> nums = {"n", "ni", "nin", "ninj", "ninja", "ninga"};
    Solution sol;
    cout << sol.completeString(nums) << "\\n";
    return 0;
}
""",
            "ninja",
            make_trace(
                "d1",
                "Prefix Checks on Sorted List",
                ["Candidate", "Prefixes Tested", "Valid?", "Best Answer"],
                [
                    ["n", "n", "true", "n"],
                    ["ninja", "n, ni, nin, ninj, ninja", "true", "ninja"],
                    ["ninga", "n, ni, nin, ning(missing)", "false", "ninja"],
                ],
            ),
            "O(N * L^2 * log N)",
            "O(L) temporary substring allocation",
            "Each of `N` words checks `L` prefixes via `O(L log N)` string binary searches.",
            "Too slow for large word lengths compared to Trie or hashing.",
            vis="trie",
        ),
        ap_obj(
            "a2",
            "Double Rolling Hash + Set Lookup",
            "better",
            True,
            "Store double 64-bit hashes of all words in a sorted list / set, then check every prefix hash of each word in `O(L)` rolling updates.",
            "Eliminates `O(L)` substring slicing per prefix while keeping exact verification odds overwhelming via two prime moduli.",
            [
                "Compute double rolling polynomial hash `(h1, h2)` for each word and store in `unordered_set` (encoded as `uint64_t` pair or sorted vector).",
                "For each word, advance `(h1, h2)` character by character and test membership at every step.",
                "Track best word matching length and lexicographic rules."
            ],
            INC + """class Solution {
    static constexpr long long M1 = 1000000007LL;
    static constexpr long long M2 = 1000000009LL;
    static constexpr long long B = 31LL;

    uint64_t packHash(const string& s) {
        long long h1 = 0, h2 = 0;
        for (char ch : s) {
            int val = ch - 'a' + 1;
            h1 = (h1 * B + val) % M1;
            h2 = (h2 * B + val) % M2;
        }
        return (static_cast<uint64_t>(h1) << 32) | static_cast<uint64_t>(h2);
    }

public:
    string completeString(vector<string>& nums) {
        unordered_set<uint64_t> seen;
        seen.reserve(nums.size() * 2);
        for (const string& w : nums) seen.insert(packHash(w));

        string ans = "";
        for (const string& w : nums) {
            long long h1 = 0, h2 = 0;
            bool ok = true;
            for (char ch : w) {
                int val = ch - 'a' + 1;
                h1 = (h1 * B + val) % M1;
                h2 = (h2 * B + val) % M2;
                uint64_t key = (static_cast<uint64_t>(h1) << 32) | static_cast<uint64_t>(h2);
                if (!seen.count(key)) {
                    ok = false;
                    break;
                }
            }
            if (ok && (w.size() > ans.size() || (w.size() == ans.size() && w < ans))) {
                ans = w;
            }
        }
        return ans.empty() ? "None" : ans;
    }
};

int main() {
    vector<string> nums = {"n", "ni", "nin", "ninj", "ninja", "ninga"};
    Solution sol;
    cout << sol.completeString(nums) << "\\n";
    return 0;
}
""",
            "ninja",
            make_trace(
                "d2",
                "Rolling Hash Prefix Check",
                ["Word", "Prefix Rolled", "Hash In Set?", "Update Best"],
                [
                    ["ninja", "n -> ... -> ninja", "all 5 present", "ans = ninja"],
                    ["ninga", "n -> ni -> nin -> ning", "missing at 'g'", "skip"],
                ],
            ),
            "O(N * L)",
            "O(N) hash set storage",
            "Rolling hash takes `O(1)` per character across all `N` words of average length `L`.",
            "Theoretical hash collision possibility, though virtually zero with dual primes `10^9+7` and `10^9+9`.",
            vis="trie",
        ),
        ap_obj(
            "a3",
            "Trie Complete-Prefix Validation",
            "optimal",
            True,
            "Insert all words into a Trie, then verify `word` by checking that every node along its root-to-end path has `isEnd() == true`.",
            "Zero collisions, shares overlapping prefixes cleanly, and checks every prefix in a single downward walk.",
            [
                "Insert every string in `nums` into the Trie.",
                "Write `checkIfPrefixExists(word)` that breaks early returning `false` whenever any visited node lacks `flag == true`.",
                "Iterate over all words in `nums`; update `longest` whenever a word passes and is longer (or equal length & lexicographically smaller)."
            ],
            INC + """struct Node {
    Node* links[26] = {nullptr};
    bool flag = false;

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    Node* get(char ch) const { return links[ch - 'a']; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    void setEnd() { flag = true; }
    bool isEnd() const { return flag; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(const string& word) {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) node->put(ch, new Node());
            node = node->get(ch);
        }
        node->setEnd();
    }

    bool checkIfPrefixExists(const string& word) const {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) return false;
            node = node->get(ch);
            if (!node->isEnd()) return false;
        }
        return true;
    }
};

class Solution {
public:
    string completeString(vector<string>& nums) {
        Trie trie;
        for (const string& word : nums) trie.insert(word);
        string longest = "";
        for (const string& word : nums) {
            if (trie.checkIfPrefixExists(word)) {
                if (word.size() > longest.size() ||
                    (word.size() == longest.size() && word < longest)) {
                    longest = word;
                }
            }
        }
        return longest.empty() ? "None" : longest;
    }
};

int main() {
    vector<string> nums = {"n", "ni", "nin", "ninj", "ninja", "ninga"};
    Solution sol;
    cout << sol.completeString(nums) << "\\n";
    return 0;
}
""",
            "ninja",
            make_trace(
                "d3",
                "Trie Node End-Flag Path Walk",
                ["Word", "Path Nodes Checked", "First Missing End?", "Result"],
                [
                    ["ninja", "n(T)->i(T)->n(T)->j(T)->a(T)", "none", "valid -> ninja"],
                    ["ninga", "n(T)->i(T)->n(T)->g(F)", "at g", "rejected"],
                ],
            ),
            "O(N * L)",
            "O(N * L) Trie nodes",
            "Inserting and verifying every word touches each character at most twice.",
            "Lowercase ASCII `'a'..'z'` assumed.",
            tricky="Do not confuse checking `node->isEnd()` at the end only with checking it at EVERY step along the prefix path.",
            vis="trie",
        ),
    ],
    key="A word has all prefixes in the dictionary iff every node along its Trie path has its end-of-word flag set.",
    clues=["Every prefix of word must also exist in array", "Lexicographical tie-break"],
    mistakes=["Only checking `search(word)` instead of every intermediate node's `isEnd()`", "Forgetting `\"None\"` when answer stays empty"],
    edges=["No valid complete strings -> `\"None\"`", "Tie in length -> return lexicographically smaller"],
    tip="Remember to use `|| (word.size() == longest.size() && word < longest)` when updating the answer.",
    one="Insert all words in Trie, then keep the longest (tie: smallest) word whose every prefix node has `flag == true`.",
)

# #429 Number of Distinct Substrings in a String
problems[429] = std_problem(
    429,
    subtopic="Substring Deduplication via Trie",
    patterns=["Trie", "Substrings", "Space Compression"],
    stmt=(
        "Given a string `s` of length `N`, return the total number of **distinct substrings** of `s`, including the empty substring `\"\"`."
    ),
    inp="A lowercase string `s`.",
    out="Integer count of distinct substrings (including empty string).",
    constraints="`1 <= s.length <= 10^3`.",
    example=(
        "**Input**: `s = \"abab\"`\n"
        "**Output**: `8` (`\"\"`, `\"a\"`, `\"b\"`, `\"ab\"`, `\"ba\"`, `\"aba\"`, `\"bab\"`, `\"abab\"`)."
    ),
    intuition=(
        "Every substring of `s` is a **prefix of some suffix** of `s`. "
        "Inserting all suffixes `s[i..N-1]` into a Trie stores every distinct substring once—each newly allocated Trie node directly corresponds to one brand-new distinct substring!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Brute Force Substring Enumeration with Set",
            "brute",
            True,
            "Generate every substring `s[i..j]` across all `(i, j)` pairs and insert into a set to deduplicate.",
            "Easiest to reason about before eliminating explicit string allocations.",
            [
                "Create `unordered_set<string> st`.",
                "For `i = 0..n-1`, build substring incrementally and insert into `st`.",
                "Return `st.size() + 1` (accounting for empty string `\"\"`)."
            ],
            INC + """class Solution {
public:
    int countDistinctSubstrings(const string& s) {
        unordered_set<string> st;
        int n = s.size();
        for (int i = 0; i < n; i++) {
            string cur = "";
            for (int j = i; j < n; j++) {
                cur += s[j];
                st.insert(cur);
            }
        }
        return (int)st.size() + 1;
    }
};

int main() {
    Solution sol;
    cout << sol.countDistinctSubstrings("abab") << "\\n";
    return 0;
}
""",
            "8",
            make_trace(
                "d1",
                "Set Insertion on abab",
                ["Start i", "Generated Substrings", "Unique Set Size"],
                [
                    ["0", "a, ab, aba, abab", "4"],
                    ["1", "b, ba, bab", "7"],
                    ["2", "a(dup), ab(dup)", "7"],
                    ["3", "b(dup)", "7 + 1(\"\") = 8"],
                ],
            ),
            "O(N^3) worst case (hashing `O(N)` strings `O(N^2)` times)",
            "O(N^3) memory storing up to `O(N^2)` strings of average length `O(N)`",
            "Storing explicit substring copies uses cubic characters in the worst case.",
            "Memory heavy on longer strings.",
            vis="trie",
        ),
        ap_obj(
            "a2",
            "Trie Node Counting on All Suffixes",
            "optimal",
            True,
            "Insert every suffix `s[i..n-1]` into a Trie from `root`; increment `count` whenever creating a missing child node.",
            "Shared prefixes collapse duplicated substrings without allocating `O(N^3)` character copies.",
            [
                "Create root `Node` with `links[26] = {nullptr}` and initialize `count = 1` (for the empty string `\"\"`).",
                "For each starting index `i = 0..n-1`, reset `node = root` and walk `j = i..n-1`.",
                "Whenever `!node->containsKey(s[j])`, allocate a new node, increment `count`, and link it.",
                "Return `count`."
            ],
            INC + """struct Node {
    Node* links[26] = {nullptr};

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    Node* get(char ch) const { return links[ch - 'a']; }
};

int countDistinctSubstrings(const string& s) {
    Node* root = new Node();
    int count = 1; // empty substring ""
    int n = s.size();
    for (int i = 0; i < n; i++) {
        Node* node = root;
        for (int j = i; j < n; j++) {
            if (!node->containsKey(s[j])) {
                node->put(s[j], new Node());
                count++;
            }
            node = node->get(s[j]);
        }
    }
    delete root;
    return count;
}

int main() {
    cout << countDistinctSubstrings("abab") << "\\n";
    return 0;
}
""",
            "8",
            make_trace(
                "d2",
                "Trie Nodes Allocated for abab",
                ["Suffix Start i", "Characters Walked", "New Nodes Created", "Running Count"],
                [
                    ["init", "-", "-", "1 (empty \"\")"],
                    ["0 (abab)", "a, b, a, b", "4", "5"],
                    ["1 (bab)", "b, a, b", "3", "8"],
                    ["2 (ab)", "a(exists), b(exists)", "0", "8"],
                    ["3 (b)", "b(exists)", "0", "8"],
                ],
            ),
            "O(N^2)",
            "O(N^2) Trie nodes worst case (all distinct chars)",
            "All `N(N+1)/2` suffix steps take constant time per character transition.",
            "Lowercase ASCII `'a'..'z'`; for `N = 10^5` consider Suffix Automaton / Suffix Array (`O(N log N)`).",
            tricky="Count `+1` for the empty substring; always zero-initialize `links[26] = {nullptr}` to avoid undefined behavior.",
            vis="trie",
        ),
    ],
    key="Count new nodes created while inserting all suffixes into a Trie, then add 1 for the empty substring.",
    clues=["Distinct substrings", "Count without storing all strings"],
    mistakes=["Uninitialized `links[26]` array in `Node` causes UB on `containsKey`", "Forgetting to include `+ 1` for empty string"],
    edges=["All identical characters `\"aaaa\"` -> `N + 1 = 5`", "All distinct characters `\"striver\"` -> `7*8/2 + 1 = 29`"],
    tip="Note that for `'striver'` (7 distinct chars), total distinct substrings = `7*8/2 + 1 = 29` (every substring is distinct).",
    one="Each newly allocated Trie node across all suffix insertions equals one new distinct substring.",
    corrections=[
        "Source PDF Approach 2 (`Node* links[26];`) omitted `= {nullptr}` zero-initialization (critical UB fixed) and listed `" "\"striver\" -> 28`" "` (`7*8/2 = 28` omits `\"\"`; including empty string gives `29`, matching `+ 1` in its own code).",
    ],
)

# #430 Bit PreRequisites for TRIE Problems [Theory]
problems[430] = std_problem(
    430,
    kind="theory",
    subtopic="Binary Bit Operations for Bitwise Tries",
    patterns=["Bit Manipulation", "Binary Trie", "MSB-to-LSB"],
    stmt=(
        "Master the core bitwise operations needed before implementing Binary Tries for Maximum XOR problems:\n"
        "1. Represent non-negative integers in 32-bit binary indexed `0` (LSB) to `31` (MSB).\n"
        "2. Understand XOR (`^`): `1` when bits differ, `0` when identical; an odd count of `1`s yields `1`.\n"
        "3. Check if the `i`-th bit of `num` is set: `((unsigned)num >> i) & 1`.\n"
        "4. Turn on (set) the `i`-th bit of `num`: `num | (1U << i)`."
    ),
    inp="Sample integer `x` and bit index `i` (`0 <= i <= 31`).",
    out="Printed 32-bit representation, bit check result, and value after setting bit `i`.",
    constraints="`0 <= i <= 31`; use unsigned shift `1U << i` to prevent signed shift undefined behavior at bit `31`.",
    example=(
        "**Input**: `num = 9 (1001_2), i = 2`\n"
        "**Output**: `bit 2 is 0; setting bit 2 yields 13 (1101_2)`"
    ),
    intuition=(
        "Binary Tries treat every integer as a fixed-length 32-character binary string read from MSB (bit `31`) down to LSB (bit `0`). "
        "Because higher bits dominate value comparison (`2^k > 2^{k-1} + ... + 1`), deciding bit `i` via `((unsigned)x >> i) & 1` and setting bit `i` greedily builds the optimal XOR partner."
    ),
    approaches=[
        ap_obj(
            "a1",
            "32-Bit Check, Set, and XOR Primitives",
            "neutral",
            True,
            "Encapsulate MSB-to-LSB inspection and bit setting using unsigned shifts so all bit positions `0..31` behave deterministically.",
            "Prevents UB on `1 << 31` in C++17 while demonstrating how Binary Trie traversals extract and combine bits.",
            [
                "Extract `i`-th bit: `bool isSet = ((static_cast<unsigned int>(num) >> i) & 1U) != 0;`.",
                "Set `i`-th bit: `num = static_cast<int>(static_cast<unsigned int>(num) | (1U << i));`.",
                "MSB-to-LSB loop iterates `for (int i = 31; i >= 0; i--)` so higher-weight bits decide first."
            ],
            INC + """bool checkBit(int num, int i) {
    return ((static_cast<unsigned int>(num) >> i) & 1U) != 0;
}

int setBit(int num, int i) {
    return static_cast<int>(static_cast<unsigned int>(num) | (1U << i));
}

int main() {
    int num = 9;
    cout << "Bit 3 of 9: " << checkBit(num, 3) << "\\n";
    cout << "Bit 2 of 9: " << checkBit(num, 2) << "\\n";
    cout << "Set bit 2 of 9: " << setBit(num, 2) << "\\n";
    cout << "XOR parity (1^1^0): " << (1 ^ 1 ^ 0) << "\\n";
    return 0;
}
""",
            "Bit 3 of 9: 1\nBit 2 of 9: 0\nSet bit 2 of 9: 13\nXOR parity (1^1^0): 0",
            make_trace(
                "d1",
                "Bitwise Inspection on 9 (0b1001)",
                ["Bit Index i", "Expression", "Mask", "Result"],
                [
                    ["3", "(9U >> 3) & 1", "0b1000", "1"],
                    ["2", "(9U >> 2) & 1", "0b0100", "0"],
                    ["2 (set)", "9U | (1U << 2)", "0b1101", "13"],
                ],
            ),
            "O(1) per bitwise operation; O(32) full word scan",
            "O(1)",
            "Hardware bitwise shifts and masks execute in constant CPU cycles.",
            "Signed left-shift `1 << 31` is undefined behavior on 32-bit `int` in C++17; always use `1U << i`.",
            tricky="MSB = bit `31`, LSB = bit `0`: Binary Tries ALWAYS walk `31 -> 0`, never `0 -> 31`!",
            vis="bit",
        )
    ],
    key="In a Binary Trie, always inspect bits from MSB (31) down to LSB (0) using unsigned `1U << i` masks.",
    clues=["Bit prerequisites", "32-bit binary Trie indexing"],
    mistakes=["Walking bits from 0 to 31 (maximizing LSB instead of MSB)", "Writing `1 << 31` on signed `int` (UB)"],
    edges=["Bit position `i == 31` requires unsigned `1U`"],
    tip="Practice `((unsigned)x >> i) & 1` and `ans |= (1U << i)` until automatic before Binary Trie problems.",
    one="Inspect and set integer bits MSB (`31`) -> LSB (`0`) safely using unsigned masks.",
    corrections=[
        "Replaced signed shift `1 << 31` with unsigned `1U << i` to conform to C++17 strict aliasing/shift rules."
    ],
)

# #431 Maximum XOR of Two Numbers in an Array
problems[431] = std_problem(
    431,
    subtopic="Bitwise Trie Greedy Maximization",
    patterns=["Binary Trie", "XOR Maximization", "Greedy Bits"],
    stmt=(
        "Given a non-negative integer array `nums` of length `N`, find the **maximum possible value** of `nums[i] ^ nums[j]` over all valid index pairs `0 <= i, j < N`."
    ),
    inp="Integer array `nums`.",
    out="Maximum XOR value achievable between two array elements.",
    constraints="`1 <= N <= 2 * 10^5`; `0 <= nums[i] <= 2^31 - 1`.",
    example=(
        "**Input**: `nums = [3, 10, 5, 25, 2, 8]`\n"
        "**Output**: `28` (`5 ^ 25 = 28`)."
    ),
    intuition=(
        "To maximize `x ^ y`, at every bit position from MSB (`31`) down to LSB (`0`), we greedily want `y` to have the **opposite bit** `1 - bit(x, i)` so their XOR bit is `1`. "
        "A 2-child Binary Trie stores all numbers cleanly so finding the best partner `y` for any `x` takes `O(32)` time instead of scanning `O(N)` partners."
    ),
    approaches=[
        ap_obj(
            "a1",
            "Nested Pair Brute Force",
            "brute",
            False,
            "Evaluate `nums[i] ^ nums[j]` for every pair `(i, j)` and take the maximum.",
            "Shows quadratic baseline before optimizing bit-level lookup.",
            [
                "Initialize `best = 0`.",
                "Loop `i = 0..n-1` and `j = i..n-1`, updating `best = max(best, nums[i] ^ nums[j])`."
            ],
            INC + """int findMaximumXOR(const vector<int>& nums) {
    int best = 0;
    int n = nums.size();
    for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++) {
            best = max(best, nums[i] ^ nums[j]);
        }
    }
    return best;
}

int main() {
    vector<int> nums = {3, 10, 5, 25, 2, 8};
    cout << findMaximumXOR(nums) << "\\n";
    return 0;
}
""",
            "28",
            make_trace(
                "d1",
                "Pairwise Scan on [3, 10, 5, 25, 2, 8]",
                ["i", "j", "nums[i] ^ nums[j]", "best"],
                [
                    ["0 (3)", "3 (25)", "26", "26"],
                    ["2 (5)", "3 (25)", "28", "28"],
                ],
            ),
            "O(N^2)",
            "O(1)",
            "All `N(N+1)/2` pairs are checked.",
            "TLE for `N > 10^4`.",
            vis="trie",
        ),
        ap_obj(
            "a2",
            "Binary Bitwise Trie (MSB to LSB)",
            "optimal",
            True,
            "Insert every integer's 32 bits from MSB `31` down to `0` into a Binary Trie, then for each `x`, greedily pick branch `1 - bit` whenever present.",
            "Reduces best-partner search from `O(N)` to constant `32` bit probes.",
            [
                "Define `Node* links[2] = {nullptr}` with destructor cleanup.",
                "Insert every `num` from `i = 31` down to `0` using `bit = ((unsigned)num >> i) & 1U`.",
                "For each `num`, walk `i = 31..0`: if branch `1 - bit` exists, set `(1U << i)` in `maxNum` and take that branch; else take `bit`.",
                "Take maximum across all numbers."
            ],
            INC + """struct Node {
    Node* links[2] = {nullptr};
    ~Node() { delete links[0]; delete links[1]; }
    bool containsKey(int bit) const { return links[bit] != nullptr; }
    Node* get(int bit) const { return links[bit]; }
    void put(int bit, Node* node) { links[bit] = node; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(int num) {
        Node* node = root;
        for (int i = 31; i >= 0; i--) {
            int bit = (static_cast<unsigned int>(num) >> i) & 1U;
            if (!node->containsKey(bit)) node->put(bit, new Node());
            node = node->get(bit);
        }
    }

    int getMax(int num) const {
        Node* node = root;
        unsigned int maxNum = 0;
        for (int i = 31; i >= 0; i--) {
            int bit = (static_cast<unsigned int>(num) >> i) & 1U;
            if (node->containsKey(1 - bit)) {
                maxNum |= (1U << i);
                node = node->get(1 - bit);
            } else {
                node = node->get(bit);
            }
        }
        return static_cast<int>(maxNum);
    }
};

class Solution {
public:
    int findMaximumXOR(vector<int>& nums) {
        if (nums.empty()) return 0;
        Trie trie;
        for (int num : nums) trie.insert(num);
        int maxi = 0;
        for (int num : nums) maxi = max(maxi, trie.getMax(num));
        return maxi;
    }
};

int main() {
    Solution obj;
    vector<int> nums = {3, 10, 5, 25, 2, 8};
    cout << obj.findMaximumXOR(nums) << "\\n";
    return 0;
}
""",
            "28",
            make_trace(
                "d2",
                "Greedy MSB Selection for num = 5 (00101_2)",
                ["Bit i", "bit(5, i)", "Desired", "Chosen Branch", "XOR Bit Set?"],
                [
                    ["4 (16)", "0", "1", "1 (exists in 25)", "yes (+16)"],
                    ["3 (8)", "0", "1", "1 (exists in 25)", "yes (+8)"],
                    ["2 (4)", "1", "0", "0 (exists in 25)", "yes (+4)"],
                    ["1 (2)", "0", "1", "0 (only 0 under 25)", "no -> total 28"],
                ],
            ),
            "O(32 * N) = O(N)",
            "O(32 * N) Binary Trie nodes",
            "Each number makes at most 32 constant-time steps during insertion and 32 during lookup.",
            "Assumes non-negative 32-bit integers (`0 <= nums[i] <= 2^31 - 1`).",
            tricky="Use unsigned `(1U << i)` and `((unsigned)num >> i)` to prevent signed shift UB at `i == 31`.",
            vis="trie",
        ),
    ],
    key="Greedily pick the opposite bit `1 - bit` from MSB to LSB inside a Binary Trie.",
    clues=["Maximum XOR of pair in array", "`N <= 2 * 10^5` rules out `O(N^2)`"],
    mistakes=["Signed shift `1 << 31` in C++", "Iterating bits LSB-to-MSB instead of MSB-to-LSB"],
    edges=["Single element array `[7]` -> `7 ^ 7 = 0`", "All equal numbers -> `0`"],
    tip="Remember every number is guaranteed non-empty in the Trie once inserted, so `node->get(bit)` is always valid when `1 - bit` is absent.",
    one="Insert numbers into a 32-bit Binary Trie and walk MSB->LSB preferring opposite bits.",
    corrections=[
        "Source PDF used signed `(1 << i)` at `i == 31` (UB in C++17); replaced with unsigned `1U << i` and `static_cast<unsigned int>(num)` plus destructor memory cleanup."
    ],
)

# #432 Maximum XOR With an Element From Array (Offline Queries)
problems[432] = std_problem(
    432,
    subtopic="Offline Queries with Binary Trie",
    patterns=["Binary Trie", "Offline Queries", "Sorting"],
    stmt=(
        "Given an integer array `arr` and an array of queries `queries` where each query `(Xi, Ai)` asks for the **maximum value of `Xi ^ arr[j]`** over all elements such that `arr[j] <= Ai` (or `-1` if no element satisfies `arr[j] <= Ai`), return the answer for every query in original query order."
    ),
    inp="Integer vector `arr` and query pairs `(Xi, Ai)`.",
    out="Integer vector containing answers matching original query order.",
    constraints="`1 <= N, Q <= 10^5`; `0 <= arr[j], Xi, Ai <= 10^9`.",
    example=(
        "**Input**: `arr = [0,1,2,3,4], queries = [[3,1],[1,3],[5,6]]`\n"
        "**Output**: `3 3 7`"
    ),
    intuition=(
        "A single global Binary Trie includes elements larger than `Ai`. "
        "By **sorting both `arr` and the queries by threshold `Ai` ascending**, we insert elements incrementally whenever `arr[idx] <= Ai`—guaranteeing the Trie holds *precisely* the valid subset at every query!"
    ),
    approaches=[
        ap_obj(
            "a1",
            "Offline Sort + Incremental Binary Trie",
            "optimal",
            True,
            "Sort `arr` and `(Ai, Xi, originalIdx)` tuples ascending; advance pointer `i` to insert eligible elements before querying the Trie for `Xi`.",
            "Avoids rebuilding the Trie per query (`O(Q * N)`) and achieves `O((N + Q) log N + 32 * (N + Q))`.",
            [
                "Sort `arr` ascending.",
                "Pack queries as `(Ai, Xi, idx)` and sort by `Ai` ascending.",
                "Maintain pointer `i = 0` and an initially empty `Trie`.",
                "For each query `(m, x, qIdx)`: while `i < n && arr[i] <= m`, call `trie.insert(arr[i++])`.",
                "If `i == 0`, answer is `-1`; else answer at `qIdx` is `trie.findMax(x)`."
            ],
            INC + """struct Node {
    Node* links[2] = {nullptr};
    ~Node() { delete links[0]; delete links[1]; }
    bool containsKey(int bit) const { return links[bit] != nullptr; }
    Node* get(int bit) const { return links[bit]; }
    void put(int bit, Node* node) { links[bit] = node; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(int num) {
        Node* node = root;
        for (int i = 31; i >= 0; i--) {
            int bit = (static_cast<unsigned int>(num) >> i) & 1U;
            if (!node->containsKey(bit)) node->put(bit, new Node());
            node = node->get(bit);
        }
    }

    int findMax(int num) const {
        Node* node = root;
        unsigned int maxNum = 0;
        for (int i = 31; i >= 0; i--) {
            int bit = (static_cast<unsigned int>(num) >> i) & 1U;
            if (node->containsKey(1 - bit)) {
                maxNum |= (1U << i);
                node = node->get(1 - bit);
            } else {
                node = node->get(bit);
            }
        }
        return static_cast<int>(maxNum);
    }
};

class Solution {
public:
    vector<int> maximizeXor(vector<int>& arr, vector<vector<int>>& queries) {
        sort(arr.begin(), arr.end());
        vector<tuple<int, int, int>> offlineQueries;
        offlineQueries.reserve(queries.size());
        for (int idx = 0; idx < (int)queries.size(); idx++) {
            offlineQueries.emplace_back(queries[idx][1], queries[idx][0], idx);
        }
        sort(offlineQueries.begin(), offlineQueries.end());

        Trie trie;
        int n = arr.size(), i = 0;
        vector<int> ans(queries.size(), -1);
        for (const auto& [m, x, qIdx] : offlineQueries) {
            while (i < n && arr[i] <= m) {
                trie.insert(arr[i++]);
            }
            if (i != 0) ans[qIdx] = trie.findMax(x);
        }
        return ans;
    }
};

int main() {
    vector<int> arr = {0, 1, 2, 3, 4};
    vector<vector<int>> queries = {{3, 1}, {1, 3}, {5, 6}};
    Solution sol;
    vector<int> res = sol.maximizeXor(arr, queries);
    for (int i = 0; i < (int)res.size(); i++) {
        cout << res[i] << (i + 1 == (int)res.size() ? "" : " ");
    }
    cout << "\\n";
    return 0;
}
""",
            "3 3 7",
            make_trace(
                "d1",
                "Offline Threshold Sweep",
                ["Query (Xi, Ai)", "Inserted Up To Ai", "Trie Elements", "Max XOR"],
                [
                    ["(3, 1)", "arr[0..1]", "{0, 1}", "3 ^ 0 = 3"],
                    ["(1, 3)", "arr[2..3]", "{0, 1, 2, 3}", "1 ^ 2 = 3"],
                    ["(5, 6)", "arr[4]", "{0, 1, 2, 3, 4}", "5 ^ 2 = 7"],
                ],
            ),
            "O((N + Q) log N + 32 * (N + Q))",
            "O(32 * N + Q) Trie + offline tuples",
            "Sorting takes `O(N log N + Q log Q)` and each element enters the Trie once across all queries.",
            "Requires all queries upfront (offline); an online stream would need a persistent Binary Trie.",
            tricky="Sort offline queries by `Ai` (`queries[idx][1]`), NOT by `Xi` (`queries[idx][0]`), and store original `idx` before sorting.",
            vis="trie",
        )
    ],
    key="Sort `arr` and `(Ai, Xi, idx)` offline by `Ai` ascending so the Binary Trie grows monotonically with eligible elements.",
    clues=["Max XOR with upper bound constraint `<= Ai`", "Queries can be reordered"],
    mistakes=["Sorting queries by `Xi` instead of `Ai`", "Querying an empty Trie when `i == 0` instead of returning `-1`"],
    edges=["`Ai < min(arr)` -> return `-1` cleanly when `i == 0`"],
    tip="Whenever queries have a `<= limit` constraint and no updates exist, think **Offline Sorting + Monotonic Structure**.",
    one="Sort `arr` and queries by `Ai` ascending, insert `<= Ai` into Binary Trie incrementally, and answer greedily.",
    corrections=[
        "Fixed signed shift UB `(1 << i)` at `i == 31` with `(1U << i)` and added `~Trie()` memory cleanup."
    ],
)

if __name__ == "__main__":
    finalize_chapter(426, 432, "tries", TRIE_GUIDE, "Tries")
