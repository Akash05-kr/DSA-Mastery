import json
from pathlib import Path

ROOT = Path(r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery")
CONTENT_DIR = ROOT / "src" / "content"
PROBLEMS_DIR = CONTENT_DIR / "problems"
CPP_DIR = ROOT / "cpp"

INC = "#include <bits/stdc++.h>\nusing namespace std;\n\n"


def steps_from_rows(headers, rows):
    steps = []
    for idx, row in enumerate(rows, 1):
        padded = [str(c) for c in row] + [""] * max(0, len(headers) - len(row))
        variables = {headers[i]: padded[i] for i in range(len(headers))}
        steps.append({
            "stepNumber": idx,
            "iteration": padded[0] if padded[0] else str(idx),
            "variables": variables,
            "dataStructureState": " | ".join(f"{k}: {v}" for k, v in variables.items()),
            "action": padded[-2] if len(padded) >= 2 else padded[0],
            "explanation": padded[-1],
            "currentResult": padded[-1],
        })
    return steps


def make_trace(tid, title, headers, rows):
    return {
        "id": tid,
        "title": title,
        "headers": headers,
        "rows": [[str(c) for c in r] for r in rows],
        "steps": steps_from_rows(headers, rows),
    }


def extract_fn(full_code):
    idx = full_code.find("int main(")
    if idx != -1:
        head = full_code[:idx].strip()
        lines = [
            ln for ln in head.splitlines()
            if not ln.strip().startswith("#include") and ln.strip() != "using namespace std;"
        ]
        return "\n".join(lines).strip()
    return full_code.strip()


def save_problem(pid, payload):
    pfile = PROBLEMS_DIR / f"p{pid:03d}.json"
    doc = json.loads(pfile.read_text(encoding="utf-8"))
    doc.update(payload)
    pfile.write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")
    for idx, ap in enumerate(doc["approaches"], 1):
        (CPP_DIR / f"p{pid}_a{idx}.cpp").write_text(ap["executableCppCode"].strip() + "\n", encoding="utf-8")


def ap_obj(aid, name, role, src, idea, why, algo, code, expect, dry, time_cx, space_cx, why_cx, limit, stl=None, tricky=None, vis="table"):
    return {
        "id": aid,
        "name": name,
        "classification": role,
        "sourceType": "source" if src else "supplementary",
        "intuition": idea,
        "correctnessExplanation": why,
        "algorithmSteps": algo,
        "cppCode": extract_fn(code),
        "executableCppCode": code,
        "expectedOutput": expect.strip(),
        "codeExplanation": tricky or [],
        "stlUsed": stl or [],
        "timeComplexity": time_cx,
        "spaceComplexity": space_cx,
        "complexityCases": [{"caseLabel": "Time", "complexity": time_cx}, {"caseLabel": "Auxiliary space", "complexity": space_cx}],
        "complexityExplanation": why_cx,
        "advantages": [why],
        "limitations": [limit],
        "dryRuns": [dry],
        "visualizationType": vis,
        "testCases": [{"id": f"tc-{aid}", "name": "Verified suite", "input": "", "expectedOutput": expect.strip(), "category": "normal"}],
        "verificationStatus": "tested",
    }


def std_problem(pid, subtopic, patterns, stmt, inp, out, constraints, example, intuition, approaches, key, clues, mistakes, edges, tip, one, corrections=None, related=None, kind="problem"):
    opt = [a for a in approaches if a["classification"] == "optimal"] or [approaches[-1]]
    best = opt[-1]
    cmp_rows = [
        {
            "approach": {"brute": "Brute Force", "better": "Better", "optimal": "Optimal", "neutral": "Standard"}[a["classification"]] + (" (Supp.)" if a["sourceType"] == "supplementary" else ""),
            "technique": a["name"],
            "time": a["timeComplexity"],
            "space": a["spaceComplexity"],
            "advantage": a["advantages"][0].split(".")[0],
            "limitation": a["limitations"][0].split(".")[0],
        }
        for a in approaches
    ]
    save_problem(pid, {
        "subtopic": subtopic,
        "kind": kind,
        "difficulty": "Theory" if kind == "theory" else "Unverified",
        "patterns": patterns,
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": stmt,
        "whatToCalculate": out,
        "inputFormat": inp,
        "outputFormat": out,
        "constraints": constraints,
        "observations": [key],
        "examples": [{"input": inp, "output": example, "explanation": example}],
        "intuition": intuition,
        "approaches": approaches,
        "comparison": cmp_rows,
        "keyTakeaway": key,
        "patternClues": clues,
        "edgeCases": edges,
        "commonMistakes": mistakes,
        "interviewTips": [tip],
        "stlFunctions": sorted({s for a in approaches for s in a["stlUsed"]}),
        "quickRevision": {
            "pattern": ", ".join(patterns),
            "oneLineStatement": stmt,
            "keyObservation": key,
            "bestApproach": best["name"],
            "shortAlgorithm": " -> ".join(best["algorithmSteps"][:4]),
            "importantCode": best["cppCode"],
            "timeComplexity": best["timeComplexity"],
            "spaceComplexity": best["spaceComplexity"],
            "edgeCases": edges[:4],
            "commonMistake": mistakes[0] if mistakes else "Check empty string and edge cases.",
            "oneLineTakeaway": one,
        },
        "relatedProblems": related or [],
        "corrections": corrections or [],
    })


def build_strings():
    # #99 Remove Outermost Parentheses
    c99 = INC + """string removeOuterParentheses(const string& s) {
    string result;
    result.reserve(s.size());
    int level = 0;
    for (char ch : s) {
        if (ch == '(') {
            if (level > 0) result += ch;
            level++;
        } else if (ch == ')') {
            level--;
            if (level > 0) result += ch;
        }
    }
    return result;
}

int main() {
    cout << removeOuterParentheses("((()))") << "\\n";
    cout << removeOuterParentheses("()(()())(())") << "\\n";
    cout << removeOuterParentheses("()()") << "\\n";
    return 0;
}"""
    std_problem(
        99, "Basic String & Parentheses", ["Parentheses Depth Counter"],
        "Given a valid parentheses string `s`, decompose it into primitive valid parentheses substrings and remove the outermost `(` and `)` of every primitive.",
        "Valid parentheses string `s`.", "Resulting string after stripping outermost parentheses of each primitive.",
        ["`s` is a valid balanced parentheses string", "Empty primitives like `\"()\"` become `\"\"`"],
        "`\"()(()())(())\"` -> `\"()()()\"` (from `\"()\" -> \"\"`, `\"(()())\" -> \"()()\"`, `\"(())\" -> \"()\"`).",
        ["Track nesting depth `level`. A primitive begins when `level` moves `0 -> 1` and ends when `level` drops `1 -> 0`.", "Therefore, skip `(` when `level == 0` and skip `)` after decrementing to `level == 0`."],
        [ap_obj("a1", "Nesting Level Counter", "optimal", True, "Track open parentheses depth; append only characters inside depth > 0.",
                "Outermost `(` occurs at pre-increment level 0; outermost `)` occurs at post-decrement level 0.",
                ["Initialize `level = 0`, `result = \"\"`.", "On `'('`: if `level > 0` append `'('`; then `level++`.", "On `')'`: `level--`; if `level > 0` append `')'`."],
                c99, "(())\n()()()",
                make_trace("p99-d1", "s = \"(()())\"", ["Idx", "Char", "Level Before", "Level After", "Action / Output"], [
                    [0, "(", 0, 1, "outermost -> skip; res=\"\""],
                    [1, "(", 1, 2, "inner -> append; res=\"(\""],
                    [2, ")", 2, 1, "inner -> append; res=\"()\""],
                    [3, "(", 1, 2, "inner -> append; res=\"()(\""],
                    [4, ")", 2, 1, "inner -> append; res=\"()()\""],
                    [5, ")", 1, 0, "outermost -> skip; res=\"()()\""],
                ]), "O(N)", "O(1) auxiliary (O(N) output)", "Single pass with constant integer depth counter.", "Assumes valid parentheses input.")],
        "Skip '(' when level == 0 before incrementing, and skip ')' when level == 0 after decrementing.",
        "Remove outermost parentheses / primitive decomposition.",
        ["Checking `level > 0` BEFORE decrementing on `')'` (keeps the closing outer bracket!)."],
        ["Empty string", "\"()()\"", "Deeply nested \"((()))\""],
        "Mention why a stack isn't needed: only the depth integer matters.",
        "Depth counter: append '(' if level++ > 0, append ')' if --level > 0.",
        ["Added `result.reserve(s.size())` and `else if (ch == ')')` guard.", "Source Example 2 explanation writes `\"\" + \"()()\" + \"()\"` but prints `\"(()())()\"` on the next line; the true result is `\"()()()\"`."], [107, 114]
    )

    # #100 Reverse Words in a String
    c100_b = INC + """string reverseWordsBrute(const string& s) {
    vector<string> words;
    string word;
    for (char ch : s) {
        if (ch != ' ') word += ch;
        else if (!word.empty()) { words.push_back(word); word.clear(); }
    }
    if (!word.empty()) words.push_back(word);
    reverse(words.begin(), words.end());
    string res;
    for (size_t i = 0; i < words.size(); i++) {
        if (i) res += ' ';
        res += words[i];
    }
    return res;
}

int main() {
    cout << "[" << reverseWordsBrute("welcome to the jungle") << "]\\n";
    cout << "[" << reverseWordsBrute("  amazing   coding skills  ") << "]\\n";
    return 0;
}"""
    c100_o = INC + """string reverseWords(const string& s) {
    string res;
    int i = (int)s.size() - 1;
    while (i >= 0) {
        while (i >= 0 && s[i] == ' ') i--;
        if (i < 0) break;
        int end = i;
        while (i >= 0 && s[i] != ' ') i--;
        if (!res.empty()) res += ' ';
        res.append(s, i + 1, end - i);
    }
    return res;
}

int main() {
    cout << "[" << reverseWords("welcome to the jungle") << "]\\n";
    cout << "[" << reverseWords("  amazing   coding skills  ") << "]\\n";
    return 0;
}"""
    std_problem(
        100, "Word & Space Manipulation", ["Two Pointers", "Right-to-Left Scan"],
        "Given a string `s` of words separated by one or more spaces, reverse the word order with single spaces and no leading/trailing spaces.",
        "String `s` with spaces, letters, and digits.", "Space-normalized string with words in reverse order.",
        ["Multiple spaces collapse to a single space", "Empty or all-spaces string returns `\"\"`"],
        "`\"  amazing coding skills  \"` -> `\"skills coding amazing\"`.",
        ["Tokenize into a list of words and reverse, or scan from the right end extracting words directly into the answer."],
        [
            ap_obj("a1", "Extract Words + Reverse", "brute", True, "Collect words into a vector, reverse it, and join with single spaces.",
                   "Splitting skips all extra spaces cleanly.", ["Scan left-to-right building tokens.", "Reverse vector and join with `' '`."],
                   c100_b, "[jungle the to welcome]\n[skills coding amazing]",
                   make_trace("p100-a1-d1", "s = \" a  b \"", ["Step", "Words", "Result"], [[1, "[\"a\", \"b\"]", "tokenized"], [2, "[\"b\", \"a\"]", "reversed -> \"b a\""]]),
                   "O(N)", "O(N)", "Stores all words in a vector.", "O(N) auxiliary space.", stl=["reverse"]),
            ap_obj("a2", "Right-to-Left Scan", "optimal", True, "Scan backward from the end, extract each word slice, and append directly.",
                   "Scanning from the right naturally encounters words in reversed order.",
                   ["Start `i = n - 1`.", "Skip trailing spaces; find word bounds `(i+1 .. end)`.", "Append space if `res` non-empty, then append word."],
                   c100_o, "[jungle the to welcome]\n[skills coding amazing]",
                   make_trace("p100-a2-d1", "s = \" a  b \"", ["end", "i (after word)", "Word", "Result"], [[4, 3, "b", "\"b\""], [1, 0, "a", "\"b a\""]]),
                   "O(N)", "O(1) auxiliary (O(N) output)", "Each index visited once.", "Returns a new string (see #113 for in-place O(1) mutation).", tricky=["`res.append(s, i + 1, end - i)` avoids creating temporary `substr` copies."])
        ],
        "Scan right-to-left skipping spaces to append words directly in reverse order.",
        "Reverse words while normalizing multiple/leading/trailing spaces.",
        ["Unsigned underflow in `s.size() - 1` when string is empty (cast to `int`)."],
        ["Empty string", "All spaces", "Single word", "Multiple spaces between words"],
        "Mention both the right-to-left builder and the in-place double-reversal technique (#113).",
        "Scan right-to-left, skip spaces, append word slices with single spaces.",
        ["Cast `(int)s.size() - 1` and used `res.append(...)` to avoid extra substring allocations."], [113]
    )

    # #101 Largest Odd Number in a String
    c101 = INC + """string largestOddNumber(const string& s) {
    int ind = -1;
    for (int i = (int)s.size() - 1; i >= 0; i--) {
        if ((s[i] - '0') % 2 == 1) {
            ind = i;
            break;
        }
    }
    if (ind == -1) return "";
    int start = 0;
    while (start <= ind && s[start] == '0') start++;
    return s.substr(start, ind - start + 1);
}

int main() {
    cout << largestOddNumber("5347") << "\\n";
    cout << largestOddNumber("0214638") << "\\n";
    cout << largestOddNumber("4206") << "\\n";
    return 0;
}"""
    std_problem(
        101, "Greedy String Construction", ["Greedy"],
        "Given a numeric string `s` (possibly with leading zeros), return the largest-valued odd integer substring (with no leading zeros), or `\"\"` if none exists.",
        "Digit string `s`.", "Largest odd integer substring without leading zeros.",
        ["A number is odd iff its last digit is odd", "Longer digit length (without leading zeros) always yields a larger value"],
        "`\"0214638\"` -> `\"21463\"`.",
        ["Any odd substring must end at an odd digit. Maximizing value means choosing the **rightmost** odd digit as the end and starting as far left as possible after skipping leading `'0'`s."],
        [ap_obj("a1", "Rightmost Odd Digit + Trim Leading Zeros", "optimal", True, "Find the last odd digit from the right, then skip leading zeros from the left.",
                "More digits always beats fewer digits (no leading zeros), so the widest span ending at an odd digit is optimal.",
                ["Scan right-to-left for the last odd digit `ind`.", "If none, return `\"\"`.", "Advance `start` past leading `'0'`s and return `s[start..ind]`."],
                c101, "5347\n21463\n",
                make_trace("p101-d1", "s = \"0214638\"", ["Step", "Pointer", "Value", "Decision"], [
                    ["Right scan", "i=6", "'8'", "even -> continue"],
                    ["Right scan", "i=5", "'3'", "odd -> ind = 5"],
                    ["Trim zeros", "start=0->1", "'0'->'2'", "non-zero -> substring \"21463\""],
                ]), "O(N)", "O(1) auxiliary", "At most two linear passes.", "Input must contain ASCII digits `'0'..'9'`.")],
        "Pick the rightmost odd digit and strip leading zeros from the prefix.",
        "Largest odd integer substring from digit string.",
        ["Forgetting to strip leading `'0'`s when the input can start with `'0'`."],
        ["All even digits -> \"\"", "Leading zeros like \"0003\"", "Single odd digit"],
        "State why length dominates digit magnitude once leading zeros are stripped.",
        "Last odd digit from right + skip leading zeros from left.",
        ["Cast `(int)s.size() - 1` cleanly."], [100]
    )

    # #102 Longest Common Prefix
    c102 = INC + """string longestCommonPrefix(vector<string> strs) {
    if (strs.empty()) return "";
    sort(strs.begin(), strs.end());
    const string& first = strs.front();
    const string& last = strs.back();
    size_t i = 0, limit = min(first.size(), last.size());
    while (i < limit && first[i] == last[i]) i++;
    return first.substr(0, i);
}

int main() {
    cout << longestCommonPrefix({"flower", "flow", "flight"}) << "\\n";
    cout << "[" << longestCommonPrefix({"apple", "banana", "grape"}) << "]\\n";
    cout << longestCommonPrefix({"interview", "internet", "internal", "interval"}) << "\\n";
    return 0;
}"""
    std_problem(
        102, "Prefix & Sorting", ["Sorting + Boundary Comparison"],
        "Find the longest common prefix string shared among all strings in an array `strs`, or `\"\"` if none exists.",
        "Vector of strings `strs`.", "Longest common prefix string.",
        ["Empty vector returns `\"\"`", "Sorting lexicographically places the two most divergent strings at index 0 and `n-1`"],
        "`[\"flower\", \"flow\", \"flight\"]` -> `\"fl\"`.",
        ["After sorting lexicographically, every middle string lies between `strs[0]` and `strs[n-1]`, so comparing only `first` and `last` suffices."],
        [ap_obj("a1", "Sort and Compare First vs Last", "optimal", True, "Sort the strings and compare characters between the first and last strings.",
                "Lexicographic order guarantees any prefix shared by `strs.front()` and `strs.back()` is shared by all intermediate strings.",
                ["Return `\"\"` if empty.", "Sort `strs`.", "Compare `strs[0]` and `strs.back()` character-by-character until mismatch."],
                c102, "fl\n[]\ninter",
                make_trace("p102-d1", "[\"flower\",\"flow\",\"flight\"]", ["Step", "Data", "Result"], [
                    [1, "Sort", "[\"flight\", \"flow\", \"flower\"]"],
                    [2, "Compare \"flight\" vs \"flower\"", "match 'f', 'l', mismatch 'i' != 'o' -> \"fl\""],
                ]), "O(N log N * M)", "O(N * M) copy / O(1) in-place", "Sorting N strings of length M takes O(N log N * M) character comparisons.", "Horizontal/vertical scanning avoids sorting if O(N * M) without sort is preferred.", stl=["sort"])],
        "Sort the strings and match only the first and last string.",
        "Longest common prefix across an array of strings.",
        ["Forgetting empty input guard or claiming sort is O(N log N) ignoring string comparison length M."],
        ["Empty vector", "Single string", "Contains empty string \"\"", "No common prefix"],
        "Mention vertical scanning (O(S) total characters) as an alternative that avoids sorting.",
        "Sort strings lexicographically; LCP(all) = LCP(first, last).",
        ["Pass `strs` by value so caller's array order is preserved; clarify `O(N log N * M)` complexity."], [426]
    )

    # #103 Isomorphic String
    c103 = INC + """bool isIsomorphic(const string& s, const string& t) {
    if (s.size() != t.size()) return false;
    int m1[256] = {0}, m2[256] = {0};
    for (size_t i = 0; i < s.size(); i++) {
        unsigned char c1 = (unsigned char)s[i];
        unsigned char c2 = (unsigned char)t[i];
        if (m1[c1] != m2[c2]) return false;
        m1[c1] = (int)i + 1;
        m2[c2] = (int)i + 1;
    }
    return true;
}

int main() {
    cout << isIsomorphic("paper", "title") << "\\n";
    cout << isIsomorphic("foo", "bar") << "\\n";
    cout << isIsomorphic("ab", "aa") << "\\n";
    return 0;
}"""
    std_problem(
        103, "Character Mapping & Hashing", ["Hashing", "Bijection Check"],
        "Check if two strings `s` and `t` are isomorphic: characters in `s` can be one-to-one mapped to characters in `t` preserving order (no two chars map to the same char).",
        "Two strings `s` and `t`.", "`true` if isomorphic, else `false`.",
        ["Mapping must be a bijection (both `s -> t` and `t -> s` unique)", "Lengths must match"],
        "`\"paper\"` and `\"title\"` -> `true`; `\"foo\"` and `\"bar\"` -> `false`.",
        ["Two strings are isomorphic iff at every position `i`, `s[i]` and `t[i]` were **last seen at the exact same previous index** (0 if unseen, or `i + 1` after seeing)."],
        [ap_obj("a1", "Last-Seen Index Pattern Arrays", "optimal", True, "Compare last-seen index+1 of `s[i]` and `t[i]` in two 256-entry arrays.",
                "If both characters share identical last-seen position at every step, a valid bijection exists.",
                ["Check `s.size() == t.size()`.", "If `m1[s[i]] != m2[t[i]]` return false.", "Set both to `i + 1`."],
                c103, "1\n0\n0",
                make_trace("p103-d1", "s=\"foo\", t=\"bar\"", ["i", "s[i], t[i]", "m1, m2 before", "Decision"], [
                    [0, "f, b", "0, 0", "match -> set both = 1"],
                    [1, "o, a", "0, 0", "match -> set both = 2"],
                    [2, "o, r", "2, 0", "2 != 0 -> return false"],
                ]), "O(N)", "O(1) (2 x 256 ints)", "Single pass using fixed ASCII lookup arrays.", "Assumes single-byte ASCII characters.")],
        "Store `i + 1` as last-seen index in two 256-arrays; any mismatch breaks bijection.",
        "One-to-one character mapping / isomorphic strings.",
        ["Checking only `s -> t` without `t -> s` (fails on `\"ab\"` vs `\"aa\"`).", "Storing `0`-based index so index 0 collides with uninitialized 0."],
        ["\"ab\" vs \"aa\"", "Different lengths", "Empty strings", "Non-lowercase ASCII"],
        "Explain why `i + 1` avoids the sentinel collision at index 0.",
        "Compare last-seen positions (i+1) in two 256-element arrays.",
        ["Cast to `unsigned char` before array indexing to avoid negative-index UB."], [105]
    )

    # #104 Check if One String is Rotation of Another
    c104_b = INC + """bool rotateStringBrute(const string& s, const string& goal) {
    if (s.size() != goal.size()) return false;
    if (s.empty()) return true;
    for (size_t i = 0; i < s.size(); i++) {
        if (s.substr(i) + s.substr(0, i) == goal) return true;
    }
    return false;
}

int main() {
    cout << rotateStringBrute("rotation", "tionrota") << "\\n";
    cout << rotateStringBrute("hello", "lohelx") << "\\n";
    return 0;
}"""
    c104_o = INC + """bool rotateString(const string& s, const string& goal) {
    if (s.size() != goal.size()) return false;
    return (s + s).find(goal) != string::npos;
}

int main() {
    cout << rotateString("rotation", "tionrota") << "\\n";
    cout << rotateString("hello", "lohelx") << "\\n";
    cout << rotateString("", "") << "\\n";
    return 0;
}"""
    std_problem(
        104, "Substring & Rotation Tricks", ["String Doubling (`s + s`)"],
        "Given strings `s` and `goal`, determine if `s` can become `goal` after some number of left rotations.",
        "Two strings `s` and `goal`.", "`true` if `goal` is a rotation of `s`, else `false`.",
        ["Lengths must be equal", "Every rotation of `s` is a length-`N` window inside `s + s`"],
        "`s = \"rotation\"`, `goal = \"tionrota\"` -> `true`.",
        ["Concatenating `s + s` places every cyclic shift of `s` as a contiguous substring of length `N`."],
        [
            ap_obj("a1", "Try All N Rotations", "brute", True, "Construct each rotation `s.substr(i) + s.substr(0, i)` and compare with `goal`.",
                   "Exhaustively checks all cyclic shifts.", ["Check equal length.", "Loop `i = 0..n-1`, build rotated string, compare."],
                   c104_b, "1\n0",
                   make_trace("p104-a1-d1", "s=\"abc\", goal=\"cab\"", ["i", "Rotated", "Matches goal?"], [
                       [0, "abc", "no"], [1, "bca", "no"], [2, "cab", "yes -> return true"],
                   ]), "O(N^2)", "O(N)", "N rotations of cost O(N) each.", "Quadratic time."),
            ap_obj("a2", "Substring Search in `s + s`", "optimal", True, "Check `s.size() == goal.size()` and whether `goal` appears in `s + s`.",
                   "`s + s` contains all cyclic shifts of length `N`.", ["If lengths differ return false.", "Return `(s + s).find(goal) != string::npos`."],
                   c104_o, "1\n0\n1",
                   make_trace("p104-a2-d1", "s=\"rotation\", goal=\"tionrota\"", ["Step", "Value", "Result"], [
                       [1, "doubled = \"rotationrotation\"", "contains \"tionrota\" at index 4 -> true"],
                   ]), "O(N) average (O(N) guaranteed with KMP)", "O(N)", "Doubled string has length 2N.", "`std::string::find` can be O(N^2) worst-case; use KMP for strict worst-case O(N).")
        ],
        "`goal` is a rotation of `s` iff `s.size() == goal.size()` and `goal` is a substring of `s + s`.",
        "Cyclic shift / string rotation.",
        ["Forgetting `s.size() == goal.size()` (e.g., `s=\"ab\", goal=\"ba\"` ok, but `s=\"ab\", goal=\"a\"` must be false!)."],
        ["Empty strings \"\", \"\"", "Different lengths", "Repeated characters"],
        "Mention KMP/Z-function if the interviewer asks for guaranteed O(N) worst-case substring search.",
        "Equal length + `goal` inside `s + s`.",
        ["Added empty-string handling in brute force (`if (s.empty()) return true`)."], [118, 119]
    )

    # #105 Check if Two Strings Are Anagrams
    c105_b = INC + """bool isAnagramSort(string a, string b) {
    if (a.size() != b.size()) return false;
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());
    return a == b;
}

int main() {
    cout << isAnagramSort("CAT", "ACT") << "\\n";
    cout << isAnagramSort("RULES", "LESRT") << "\\n";
    return 0;
}"""
    c105_o = INC + """bool isAnagram(const string& a, const string& b) {
    if (a.size() != b.size()) return false;
    int freq[256] = {0};
    for (unsigned char c : a) freq[c]++;
    for (unsigned char c : b) freq[c]--;
    for (int count : freq) if (count != 0) return false;
    return true;
}

int main() {
    cout << isAnagram("CAT", "ACT") << "\\n";
    cout << isAnagram("rules", "lesrt") << "\\n";
    return 0;
}"""
    std_problem(
        105, "Character Mapping & Hashing", ["Frequency Counting"],
        "Determine whether two strings `a` and `b` are anagrams (contain the exact same characters with identical multiplicities).",
        "Two strings `a` and `b`.", "`true` if anagrams, else `false`.",
        ["Lengths must match", "Works for both uppercase and lowercase ASCII using a 256-entry count table"],
        "`\"CAT\"`, `\"ACT\"` -> `true`.",
        ["Sorting puts identical multisets into identical canonical order in O(N log N).", "Counting frequencies with +1 for `a` and -1 for `b` checks equality in O(N)."],
        [
            ap_obj("a1", "Sort Both Strings", "brute", True, "Sort both copies and compare.",
                   "Anagrams have identical sorted character sequences.", ["If sizes differ return false.", "Sort both and compare."],
                   c105_b, "1\n0",
                   make_trace("p105-a1-d1", "\"CAT\", \"ACT\"", ["Step", "a", "b", "Result"], [[1, "ACT", "ACT", "equal -> true"]]),
                   "O(N log N)", "O(N) copies / O(1) in-place", "Dominated by sorting.", "Slower than linear frequency counting.", stl=["sort"]),
            ap_obj("a2", "Frequency Balance Array", "optimal", True, "Increment counts for `a`, decrement for `b`, verify all counts are 0.",
                   "Every character added by `a` must be cancelled by `b`.", ["Check equal lengths.", "Use 256-int array: +1 on `a`, -1 on `b`.", "Verify all zeros."],
                   c105_o, "1\n0",
                   make_trace("p105-a2-d1", "\"CAT\", \"ACT\"", ["Step", "Non-zero counts", "Status"], [
                       ["+CAT", "C:1, A:1, T:1", "counted a"],
                       ["-ACT", "all 0", "balanced -> return true"],
                   ]), "O(N)", "O(1) (fixed 256 array)", "Single pass over each string + 256 check.", "Assumes ASCII bytes (use `unordered_map` for Unicode).")
        ],
        "Increment frequency for string 1, decrement for string 2, verify all zeros.",
        "Anagram / permutation of characters.",
        ["Source code hardcoded `c - 'A'` which crashes with out-of-bounds write on lowercase letters."],
        ["Different lengths", "Lowercase vs uppercase", "Empty strings"],
        "Mention using `256` (or `unordered_map` for Unicode) instead of assuming uppercase-only.",
        "Equal length + zeroed frequency difference array.",
        ["Replaced `freq[c - 'A']` (crashes on lowercase) with safe `unsigned char` 256-entry table."], [103, 106]
    )

    # #106 Sort Characters by Frequency
    c106 = INC + """vector<char> frequencySort(const string& s) {
    array<pair<int, char>, 26> freq{};
    for (int i = 0; i < 26; i++) freq[i] = {0, (char)('a' + i)};
    for (char c : s) {
        if (c >= 'a' && c <= 'z') freq[c - 'a'].first++;
    }
    sort(freq.begin(), freq.end(), [](const auto& x, const auto& y) {
        if (x.first != y.first) return x.first > y.first;
        return x.second < y.second;
    });
    vector<char> ans;
    for (const auto& [cnt, ch] : freq) {
        if (cnt > 0) ans.push_back(ch);
    }
    return ans;
}

int main() {
    for (char c : frequencySort("tree")) cout << c << " ";
    cout << "\\n";
    for (char c : frequencySort("raaaajj")) cout << c << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        106, "Character Mapping & Hashing", ["Frequency Counting + Custom Sort"],
        "Given a lowercase string `s`, return its unique characters sorted by **descending frequency**, breaking ties alphabetically.",
        "Lowercase string `s`.", "Vector of unique characters ordered by frequency desc, char asc.",
        ["Tie-break: smaller character first (`a` before `b`)", "Assumes lowercase `'a'..'z'`"],
        "`\"tree\"` -> `['e', 'r', 't']`.",
        ["Count frequencies in a fixed 26-bucket array of `(count, char)` pairs and sort the 26 buckets with a custom comparator."],
        [ap_obj("a1", "26-Bucket Frequency + Custom Comparator Sort", "optimal", True, "Count each letter, sort the 26 (count, char) pairs, collect positive counts.",
                "Sorting only 26 pairs takes O(26 log 26) = O(1) after the O(N) count.",
                ["Initialize 26 pairs `{0, 'a'+i}`.", "Count characters.", "Sort by `count` desc, then `char` asc.", "Collect where `count > 0`."],
                c106, "e r t \na j r",
                make_trace("p106-d1", "s = \"tree\"", ["Step", "Counts", "Sorted Unique"], [
                    [1, "e:2, r:1, t:1", "counted"],
                    [2, "sort desc freq, asc char", "['e', 'r', 't']"],
                ]), "O(N + 26 log 26) = O(N)", "O(1) (fixed 26 buckets)", "Linear frequency count + constant-size sort.", "For general ASCII/Unicode, use `unordered_map` + bucket sort.", stl=["sort", "array"])],
        "Count in 26 buckets and sort `(freq desc, char asc)`.",
        "Sort distinct characters by frequency.",
        ["Comparator violating strict weak ordering if `>=` or `<=` is used."],
        ["Empty string", "All identical chars", "Ties in frequency"],
        "Note the two problem variants: unique chars (this problem) vs repeating each char `freq` times (LeetCode 451).",
        "26-bucket count + custom sort (freq desc, char asc).",
        ["Added bounds check `c >= 'a' && c <= 'z'` and C++17 `std::array`."], [105]
    )

    # #107 Maximum Nesting Depth of Parenthesis
    c107 = INC + """int maxDepth(const string& s) {
    int depth = 0, best = 0;
    for (char c : s) {
        if (c == '(') {
            depth++;
            best = max(best, depth);
        } else if (c == ')') {
            depth--;
        }
    }
    return best;
}

int main() {
    cout << maxDepth("(1+(2*3)+((8)/4))+1") << "\\n";
    cout << maxDepth("(1)+((2))+(((3)))") << "\\n";
    cout << maxDepth("((a)+(b))") << "\\n";
    return 0;
}"""
    std_problem(
        107, "Basic String & Parentheses", ["Parentheses Depth Counter"],
        "Given a valid parentheses expression `s`, return the maximum nesting depth of parentheses.",
        "Valid parentheses string `s`.", "Maximum number of simultaneously open `'('`.",
        ["Ignore non-parenthesis characters", "Input is valid parentheses"],
        "`\"(1+(2*3)+((8)/4))+1\"` -> `3`.",
        ["Each `'('` steps one level deeper and each `')'` steps back up; the peak depth reached is the answer."],
        [ap_obj("a1", "Running Depth Tracker", "optimal", True, "Increment `depth` on `'('`, update `best`, decrement on `')'`.",
                "Valid parentheses depth equals active unmatched `'('` count at every index.",
                ["Initialize `depth = 0, best = 0`.", "On `'('`: `depth++`, `best = max(best, depth)`.", "On `')'`: `depth--`."],
                c107, "3\n3\n2",
                make_trace("p107-d1", "s = \"((a)+(b))\"", ["Char", "depth", "maxDepth"], [
                    ["(", 1, 1], ["(", 2, 2], ["a", 2, 2], [")", 1, 2], ["+", 1, 2], ["(", 2, 2], ["b", 2, 2], [")", 1, 2], [")", 0, 2],
                ]), "O(N)", "O(1)", "Single scan with two scalar ints.", "Assumes valid parentheses.")],
        "Track running `'('` count and take its maximum.",
        "Maximum nesting depth of valid parentheses.",
        ["Returning final `depth` (always 0) instead of `maxDepth`."],
        ["No parentheses -> 0", "Empty string -> 0", "Deeply nested"],
        "Point out that depth tracking avoids O(N) stack space.",
        "Increment on '(', update max, decrement on ')'.",
        [], [99, 114]
    )

    # #108 Roman Numerals to Integer
    c108 = INC + """int romanVal(char c) {
    switch (c) {
        case 'I': return 1; case 'V': return 5; case 'X': return 10;
        case 'L': return 50; case 'C': return 100; case 'D': return 500;
        case 'M': return 1000; default: return 0;
    }
}

int romanToInt(const string& s) {
    int res = 0, n = (int)s.size();
    for (int i = 0; i < n; i++) {
        int cur = romanVal(s[i]);
        if (i + 1 < n && cur < romanVal(s[i + 1])) res -= cur;
        else res += cur;
    }
    return res;
}

int main() {
    cout << romanToInt("LVIII") << "\\n";
    cout << romanToInt("MCMXCIV") << "\\n";
    return 0;
}"""
    std_problem(
        108, "Parsing & Conversions", ["Lookahead Parsing"],
        "Convert a valid Roman numeral string `s` (`I, V, X, L, C, D, M`) into its integer value.",
        "Roman numeral string `s`.", "Integer value.",
        ["Subtractive pairs (IV, IX, XL, XC, CD, CM) always place a smaller symbol immediately before a larger one."],
        "`\"MCMXCIV\"` -> `1994`.",
        ["Normally numerals add left-to-right; whenever `val(s[i]) < val(s[i+1])`, `s[i]` is part of a subtractive pair so we subtract it instead of adding."],
        [ap_obj("a1", "Single-Pass Lookahead Comparison", "optimal", True, "Subtract `val(s[i])` when strictly smaller than `val(s[i+1])`, otherwise add it.",
                "In valid Roman numerals, a smaller numeral precedes a larger one iff it is subtractive.",
                ["For `i = 0..n-1`: compare `val(s[i])` and `val(s[i+1])`.", "If smaller, `res -= cur`; else `res += cur`."],
                c108, "58\n1994",
                make_trace("p108-d1", "s = \"MCMXCIV\"", ["i", "Char", "Value", "Next", "Action", "Result"], [
                    [0, "M", 1000, "C(100)", "add", 1000],
                    [1, "C", 100, "M(1000)", "subtract", 900],
                    [2, "M", 1000, "X(10)", "add", 1900],
                    [3, "X", 10, "C(100)", "subtract", 1890],
                    [4, "C", 100, "I(1)", "add", 1990],
                    [5, "I", 1, "V(5)", "subtract", 1989],
                    [6, "V", 5, "-", "add", 1994],
                ]), "O(N)", "O(1)", "One pass with switch lookup.", "Assumes valid Roman numeral.")],
        "If `val(s[i]) < val(s[i+1])` subtract, else add.",
        "Roman numeral to integer conversion.",
        ["Checking `s[i + 1]` without `i + 1 < n` guard."],
        ["Single symbol", "Purely additive \"LVIII\"", "Multiple subtractions \"MCMXCIV\""],
        "Use a `switch` helper instead of `unordered_map` to avoid heap allocations.",
        "Compare each numeral with its right neighbor: < subtracts, >= adds.",
        ["Replaced `unordered_map` lookup with zero-overhead `switch` helper."], [109]
    )

    # #109 Implement atoi
    c109 = INC + """int myAtoi(const string& s) {
    size_t i = 0, n = s.size();
    while (i < n && s[i] == ' ') i++;
    int sign = 1;
    if (i < n && (s[i] == '+' || s[i] == '-')) {
        if (s[i] == '-') sign = -1;
        i++;
    }
    long long res = 0;
    while (i < n && isdigit((unsigned char)s[i])) {
        res = res * 10 + (s[i] - '0');
        if (sign == 1 && res > INT_MAX) return INT_MAX;
        if (sign == -1 && -res < INT_MIN) return INT_MIN;
        i++;
    }
    return (int)(sign * res);
}

int main() {
    cout << myAtoi("   -42") << "\\n";
    cout << myAtoi("4193 with words") << "\\n";
    cout << myAtoi("words and 987") << "\\n";
    cout << myAtoi("91283472332") << "\\n";
    cout << myAtoi("-91283472332") << "\\n";
    return 0;
}"""
    std_problem(
        109, "Parsing & Conversions", ["State Machine / Early Clamp"],
        "Implement `myAtoi(s)`: skip leading spaces, read optional `+`/`-`, parse digits until a non-digit, and clamp to `[INT_MIN, INT_MAX]`.",
        "Input string `s`.", "Clamped 32-bit signed integer.",
        ["Clamp immediately per digit to avoid 64-bit overflow on huge digit strings", "Cast to `unsigned char` when calling `std::isdigit`"],
        "`\"   -42\"` -> `-42`; `\"91283472332\"` -> `2147483647`.",
        ["Follow the 4 deterministic parsing phases in strict order, clamping at each digit so `res` never overflows."],
        [ap_obj("a1", "Linear Parser with Per-Digit Clamping", "optimal", True, "Skip spaces, read sign, accumulate in `long long` and clamp immediately if exceeding 32-bit limits.",
                "Checking bounds inside the loop prevents overflowing even 64-bit integers on 100-digit inputs.",
                ["Skip `' '`.", "Read optional `'+'` or `'-'`.", "While `isdigit`: `res = res * 10 + d`, clamp to `INT_MAX` / `INT_MIN`."],
                c109, "-42\n4193\n0\n2147483647\n-2147483648",
                make_trace("p109-d1", "s = \"   -42\"", ["Phase", "Index / Char", "sign", "res", "Action"], [
                    ["Spaces", "0..2 (' ')", 1, 0, "skip spaces"],
                    ["Sign", "3 ('-')", -1, 0, "sign = -1"],
                    ["Digit", "4 ('4')", -1, 4, "res = 4"],
                    ["Digit", "5 ('2')", -1, 42, "end -> return -42"],
                ]), "O(N)", "O(1)", "Single scan with scalar state.", "Only skips ASCII `' '` per problem spec.")],
        "Parse spaces -> sign -> digits, clamping per digit inside the loop.",
        "String to 32-bit integer (`atoi`).",
        ["Using `long` on Windows (32-bit LLP64!) instead of `long long`.", "Clamping only after parsing all digits (overflows 64-bit on long strings)."],
        ["\"   -42\"", "\"words and 987\"", "\"> INT_MAX\"", "\"< INT_MIN\"", "\"+-12\" -> 0"],
        "Mention `long` vs `long long` portability on LLP64 platforms and per-digit overflow clamping.",
        "Spaces -> sign -> digits with immediate 32-bit clamping.",
        ["Fixed source `long res` (only 32-bit on Windows!) to `long long` and cast `isdigit((unsigned char)s[i])`."], [2, 152]
    )

    # #110 Count Number of Substrings with Exactly K Distinct Characters
    c110 = INC + """long long atMostKDistinct(const string& s, int k) {
    if (k <= 0) return 0;
    int freq[256] = {0};
    int distinct = 0, left = 0;
    long long res = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        unsigned char rc = (unsigned char)s[right];
        if (freq[rc]++ == 0) distinct++;
        while (distinct > k) {
            unsigned char lc = (unsigned char)s[left++];
            if (--freq[lc] == 0) distinct--;
        }
        res += (right - left + 1);
    }
    return res;
}

long long countSubstringsExactK(const string& s, int k) {
    return atMostKDistinct(s, k) - atMostKDistinct(s, k - 1);
}

int main() {
    cout << countSubstringsExactK("pqpqs", 2) << "\\n";
    cout << countSubstringsExactK("abcbaa", 3) << "\\n";
    return 0;
}"""
    std_problem(
        110, "Sliding Window on Strings", ["Sliding Window", "AtMost(K) - AtMost(K-1)"],
        "Count the number of contiguous substrings of `s` containing **exactly** `k` distinct characters.",
        "String `s` and integer `k`.", "Count of substrings with exactly `k` distinct characters (`long long`).",
        ["Substrings count up to `N*(N+1)/2` -> use `long long`", "Returns 0 if `k <= 0`"],
        "`s = \"pqpqs\", k = 2` -> `7`.",
        ["Exact-K cannot shrink greedily in a single window because dropping a duplicate might keep `distinct == k` while missing earlier starts.", "Counting `atMost(k) - atMost(k - 1)` restores monotonicity."],
        [ap_obj("a1", "Sliding Window AtMost(K) - AtMost(K-1)", "optimal", True, "Compute substrings with <= k distinct minus substrings with <= k-1 distinct.",
                "Every valid window `[left..right]` contributes `right - left + 1` valid substrings ending at `right`.",
                ["Write `atMostKDistinct(s, k)` with a frequency array and `distinct` counter.", "Shrink `left` while `distinct > k`.", "Return `atMost(k) - atMost(k-1)`."],
                c110, "7\n8",
                make_trace("p110-d1", "s=\"pqpqs\", atMost(2) vs atMost(1)", ["Call", "Result", "Meaning"], [
                    ["atMostKDistinct(2)", 12, "substrings with 1 or 2 distinct chars"],
                    ["atMostKDistinct(1)", 5, "substrings with 1 distinct char"],
                    ["Difference", 7, "substrings with exactly 2 distinct chars"],
                ]), "O(N)", "O(1) (fixed 256 table)", "Two O(N) sliding window passes.", "Assumes single-byte characters.", vis="array")],
        "`exactly(K) = atMost(K) - atMost(K - 1)` using a sliding window.",
        "Exactly K distinct characters / integers in substrings/subarrays.",
        ["Using `int` for the count (`N*(N+1)/2` overflows 32-bit `int` for N >= 65536).", "Missing `k <= 0` guard."],
        ["k == 1", "k > distinct chars -> 0", "k <= 0 -> 0", "All identical chars"],
        "Show why direct single-window fails and why `atMost(K) - atMost(K-1)` makes it monotonic.",
        "Exactly(K) = AtMost(K) - AtMost(K - 1).",
        ["Upgraded result to `long long`, replaced `unordered_map` with O(1) 256-int array, and added `k <= 0` guard.", "Source Example 2 (`\"abcbaa\", k=3`) lists only 5 substrings and omits `\"abcbaa\"`, `\"bcbaa\"`, and `\"cba\"`; true count is 8."], [234, 235]
    )

    # #111 Longest Palindromic Substring
    c111 = INC + """int expandCenter(const string& s, int l, int r) {
    int n = (int)s.size();
    while (l >= 0 && r < n && s[l] == s[r]) { l--; r++; }
    return r - l - 1;
}

string longestPalindrome(const string& s) {
    if (s.empty()) return "";
    int start = 0, bestLen = 1;
    for (int i = 0; i < (int)s.size(); i++) {
        int len = max(expandCenter(s, i, i), expandCenter(s, i, i + 1));
        if (len > bestLen) {
            bestLen = len;
            start = i - (len - 1) / 2;
        }
    }
    return s.substr(start, bestLen);
}

int main() {
    cout << longestPalindrome("babad") << "\\n";
    cout << longestPalindrome("cbbd") << "\\n";
    return 0;
}"""
    std_problem(
        111, "Palindromes", ["Expand Around Center"],
        "Find the longest palindromic substring in `s`.",
        "String `s`.", "Longest palindromic substring.",
        ["Empty string returns `\"\"`", "Check both odd centers `(i, i)` and even centers `(i, i + 1)`"],
        "`\"cbbd\"` -> `\"bb\"`.",
        ["Every palindrome mirrors around a center (either a single character or a pair of adjacent characters). Expanding outward from all `2N - 1` centers takes O(N^2) time and O(1) extra space."],
        [ap_obj("a1", "Expand Around Center (Odd + Even)", "optimal", True, "Try every index as an odd and even palindrome center and expand while characters match.",
                "Total centers = 2N - 1; each expansion takes O(N) worst-case.",
                ["For `i = 0..n-1`: expand `(i, i)` and `(i, i+1)`.", "Update `start = i - (len - 1) / 2` whenever `len > bestLen`.", "Return `s.substr(start, bestLen)`."],
                c111, "bab\nbb",
                make_trace("p111-d1", "s = \"cbbd\"", ["Center i", "Odd len", "Even len", "Best Substring"], [
                    [0, 1, 0, "\"c\""], [1, 1, 2, "\"bb\""], [2, 1, 0, "\"bb\""], [3, 1, 0, "\"bb\""],
                ]), "O(N^2)", "O(1)", "2N - 1 centers, up to N expansion steps each.", "Manacher's algorithm achieves O(N) if strict linear time is needed.")],
        "Expand outward from both `(i, i)` (odd) and `(i, i+1)` (even) centers.",
        "Longest palindromic substring.",
        ["Forgetting even-length centers `(i, i + 1)`.", "Empty string crash when `bestLen = 1`."],
        ["Empty string", "Single character", "All characters equal", "Even vs odd palindrome"],
        "Note Manacher's O(N) algorithm exists, though Expand-Around-Center is standard in interviews.",
        "Expand around 2N-1 centers (odd + even) in O(N^2) time, O(1) space.",
        ["Added empty-string guard and simplified `bestLen` tracking cleanly."], [120]
    )

    # #112 Sum of Beauty of All Substrings
    c112 = INC + """int beautySum(const string& s) {
    int n = (int)s.size(), ans = 0;
    for (int i = 0; i < n; i++) {
        int freq[26] = {0};
        for (int j = i; j < n; j++) {
            freq[s[j] - 'a']++;
            int maxi = 0, mini = INT_MAX;
            for (int k = 0; k < 26; k++) {
                if (freq[k] > 0) {
                    maxi = max(maxi, freq[k]);
                    mini = min(mini, freq[k]);
                }
            }
            ans += (maxi - mini);
        }
    }
    return ans;
}

int main() {
    cout << beautySum("xyx") << "\\n";
    cout << beautySum("aabcbaa") << "\\n";
    return 0;
}"""
    std_problem(
        112, "Substring Frequency Enumeration", ["Incremental Frequency Enumeration"],
        "Beauty of a string is `(max frequency - min non-zero frequency)`. Return the sum of beauties of all substrings of lowercase string `s`.",
        "Lowercase string `s`.", "Integer sum of substring beauties.",
        ["Ignore characters with 0 frequency when computing `mini`", "Alphabet size 26 makes inner scan O(1)"],
        "`\"xyx\"` -> `1`, `\"aabcbaa\"` -> `17`.",
        ["Fix start index `i` and grow end index `j` incrementally, keeping a 26-letter frequency array so each substring's beauty is computed in 26 steps."],
        [ap_obj("a1", "Incremental 26-Bucket Substring Scan", "optimal", True, "Fix start `i`, extend `j`, maintain `freq[26]`, add `max - min_nonzero`.",
                "Reusing `freq` as `j` grows avoids recounting substrings from scratch.",
                ["For `i = 0..n-1`: zero `freq[26]`.", "For `j = i..n-1`: increment `freq[s[j]-'a']`, scan 26 slots for `maxi` and `mini > 0`, add `maxi - mini`."],
                c112, "1\n17",
                make_trace("p112-d1", "s = \"xyx\"", ["Substring", "freq", "maxi - mini", "Running Sum"], [
                    ["\"x\", \"y\", \"x\"", "single char", "0", 0],
                    ["\"xy\", \"yx\"", "1, 1", "0", 0],
                    ["\"xyx\"", "x:2, y:1", "2 - 1 = 1", 1],
                ]), "O(26 * N^2) = O(N^2)", "O(1)", "Nested loops over substrings with constant 26-letter scan.", "N <= 500-1000 typically.")],
        "Grow `[i..j]` incrementally with a 26-entry array; ignore 0 counts in `mini`.",
        "Sum of frequency property over all substrings.",
        ["Including 0-frequency characters in `mini` (always gives 0!)."],
        ["Length 1 string -> 0", "All identical chars -> 0"],
        "Mention why O(26 * N^2) is acceptable for N <= 500.",
        "Incremental freq[26] over `[i..j]`; add (max - min nonzero).",
        [], [106]
    )

    # #113 Reverse Every Word in a String (in-place double-reverse)
    c113_b = INC + """string reverseWordsCopy(const string& s) {
    vector<string> words;
    int n = (int)s.size(), i = 0;
    while (i < n) {
        while (i < n && s[i] == ' ') i++;
        if (i >= n) break;
        int start = i;
        while (i < n && s[i] != ' ') i++;
        words.push_back(s.substr(start, i - start));
    }
    reverse(words.begin(), words.end());
    string ans;
    for (size_t k = 0; k < words.size(); k++) {
        if (k) ans += ' ';
        ans += words[k];
    }
    return ans;
}

int main() {
    cout << "[" << reverseWordsCopy(" amazing coding skills ") << "]\\n";
    return 0;
}"""
    c113_o = INC + """string reverseWordsInPlace(string s) {
    int n = (int)s.size();
    reverse(s.begin(), s.end());
    int write = 0, read = 0;
    while (read < n) {
        while (read < n && s[read] == ' ') read++;
        if (read >= n) break;
        if (write > 0) s[write++] = ' ';
        int wordStart = write;
        while (read < n && s[read] != ' ') s[write++] = s[read++];
        reverse(s.begin() + wordStart, s.begin() + write);
    }
    s.resize(write);
    return s;
}

int main() {
    cout << "[" << reverseWordsInPlace(" amazing coding skills ") << "]\\n";
    cout << "[" << reverseWordsInPlace("   ") << "]\\n";
    return 0;
}"""
    std_problem(
        113, "Word & Space Manipulation", ["Two Pointers", "In-Place Double Reversal"],
        "Reverse the order of words in string `s` in-place (O(1) auxiliary space), collapsing multiple spaces and trimming edges.",
        "String `s`.", "Space-normalized string with reversed words.",
        ["Notice this is the same task as #100, presenting the true in-place `O(1)`-space double-reversal method."],
        "`\" amazing coding skills \"` -> `\"skills coding amazing\"`.",
        ["Reversing the whole string puts words in reversed order (each word backwards).", "Compacting words leftward with a write pointer and reversing each word restores the letters inside every word."],
        [
            ap_obj("a1", "Tokenize & Join", "brute", True, "Collect words in a vector, reverse, and join.", "Simple tokenization.", ["Extract non-space slices.", "Reverse and join."],
                   c113_b, "[skills coding amazing]",
                   make_trace("p113-a1-d1", "s=\" a b \"", ["Step", "Words", "Output"], [[1, "[\"a\", \"b\"]", "\"b a\""]]),
                   "O(N)", "O(N)", "Stores extracted words.", "Uses O(N) extra vector space.", stl=["reverse"]),
            ap_obj("a2", "In-Place Reverse All + Reverse Each Word", "optimal", True, "Reverse entire string, shift words left with single space separator, reverse each word, resize.",
                   "Since `read >= write` always holds, overwriting in-place never corrupts unread characters.",
                   ["Reverse `s`.", "Compact words using `write`/`read` pointers, adding `' '` before words after the first.", "Reverse `[wordStart..write)` and `s.resize(write)`."],
                   c113_o, "[skills coding amazing]\n[]",
                   make_trace("p113-a2-d1", "s=\" ab cd \"", ["Step", "String State", "write"], [
                       ["Reverse all", "\" dc ba \"", 0],
                       ["Word 1", "\"cd ...\"", 2],
                       ["Word 2", "\"cd ab...\"", 5],
                       ["Resize", "\"cd ab\"", 5],
                   ]), "O(N)", "O(1) auxiliary", "Mutates string buffer in place.", "Requires mutable string.", stl=["reverse"])
        ],
        "Reverse entire string -> compact words & reverse each word in-place -> resize.",
        "Reverse words in-place in O(1) extra space.",
        ["Appending trailing space and forgetting `write > 0` check on empty/all-space strings."],
        ["All spaces -> \"\"", "Leading/trailing spaces", "Multiple internal spaces"],
        "Explain why `read >= write` invariant makes in-place compaction safe.",
        "Reverse whole string, compact and reverse each word, resize.",
        ["Translated Hinglish comment into English and used clean `s.resize(write)` instead of trailing-space `i--` hack."], [100]
    )

    # #114 Minimum Bracket Reversals
    c114 = INC + """int minReversalsToBalance(const string& expr) {
    if (expr.size() % 2 != 0) return -1;
    int openBrackets = 0, closeBrackets = 0;
    for (char ch : expr) {
        if (ch == '(') openBrackets++;
        else if (openBrackets > 0) openBrackets--;
        else closeBrackets++;
    }
    return (openBrackets + 1) / 2 + (closeBrackets + 1) / 2;
}

int main() {
    cout << minReversalsToBalance(")(())(((") << "\\n";
    cout << minReversalsToBalance("(()((()(())((") << "\\n";
    cout << minReversalsToBalance("}}{{") << "\\n";
    return 0;
}"""
    std_problem(
        114, "Parentheses Balancing", ["Greedy Counting"],
        "Given a string of `'('` and `')'`, find the minimum number of bracket reversals needed to balance it, or `-1` if impossible.",
        "Bracket string `expr`.", "Minimum reversals or `-1`.",
        ["Odd string length is always impossible (`-1`)", "After cancelling all matched `()`, unmatched brackets have the form `)))...(((`"],
        "`\")(())(((\"` -> `3`.",
        ["Cancel every valid `()` pair on the fly. Remaining unmatched brackets are `c` closing `')'` followed by `o` opening `'('`.", "Each pair of same-type brackets costs 1 reversal; if both `c` and `o` are odd, the final `)(` costs 2 reversals -> `ceil(c/2) + ceil(o/2)`."],
        [ap_obj("a1", "Unmatched Open/Close Counter", "optimal", True, "Cancel valid pairs and compute `(open + 1) / 2 + (close + 1) / 2`.",
                "Fixing two same-direction brackets takes 1 flip; fixing `)(` takes 2 flips, matching `(open+1)/2 + (close+1)/2`.",
                ["If length is odd return -1.", "Count unmatched `open` and `close`.", "Return `(open+1)/2 + (close+1)/2`."],
                c114, "3\n-1\n2",
                make_trace("p114-d1", "expr=\")(())(((\"", ["Char", "open", "close", "Action"], [
                    [")", 0, 1, "unmatched )"], ["(", 1, 1, "open++"], ["(", 2, 1, "open++"], [")", 1, 1, "matched"], [")", 0, 1, "matched"], ["(((", 3, 1, "open=3 -> ceil(3/2)+ceil(1/2)=3"],
                ]), "O(N)", "O(1)", "Single linear pass with two counters.", "Assumes only `'('` and `')'` (or matched character pair).")],
        "Cancel valid pairs; answer is `(open + 1) / 2 + (close + 1) / 2` (or `-1` if odd length).",
        "Minimum bracket reversals to make parentheses balanced.",
        ["Computing `(open + close) / 2` (wrong for `\")(\"` which needs 2 flips, not 1!)."],
        ["Odd length -> -1", "\")(\" -> 2", "Already balanced -> 0", "Empty string -> 0"],
        "Demonstrate `\")(\"` needing 2 reversals to justify `ceil(open/2) + ceil(close/2)`.",
        "Cancel valid pairs, then `(open+1)/2 + (close+1)/2`.",
        ["Added early odd-length return at function entry."], [99, 107]
    )

    # #115 Count and Say
    c115 = INC + """string countAndSay(int n) {
    if (n <= 0) return "";
    string res = "1";
    for (int i = 1; i < n; i++) {
        string next;
        int cnt = 1;
        for (size_t j = 1; j < res.size(); j++) {
            if (res[j] == res[j - 1]) cnt++;
            else {
                next += to_string(cnt) + res[j - 1];
                cnt = 1;
            }
        }
        next += to_string(cnt) + res.back();
        res = move(next);
    }
    return res;
}

int main() {
    for (int k = 1; k <= 5; k++) cout << k << ": " << countAndSay(k) << "\\n";
    return 0;
}"""
    std_problem(
        115, "Run-Length Encoding", ["Simulation / Run-Length Encoding"],
        "Generate the `n`-th term of the Count-and-Say sequence starting from `\"1\"`, where each term run-length encodes the previous term.",
        "Positive integer `n`.", "`n`-th Count-and-Say string.",
        ["`countAndSay(1) = \"1\"`", "Guard `n <= 0` -> `\"\"`"],
        "`n = 4` -> `\"1211\"` (`1 -> 11 -> 21 -> 1211`).",
        ["Each step scans the current string, counts consecutive equal digits, and emits `count + digit`."],
        [ap_obj("a1", "Iterative Run-Length Encoding", "optimal", True, "Iterate n-1 times applying run-length encoding to the current string.",
                "Direct simulation of the sequence definition.",
                ["Start with `res = \"1\"`.", "For `n - 1` rounds, scan runs of equal chars and append `to_string(cnt) + char`."],
                c115, "1: 1\n2: 11\n3: 21\n4: 1211\n5: 111221",
                make_trace("p115-d1", "n = 4", ["Term", "Previous", "Run-Length Output"], [
                    [1, "-", "1"], [2, "1", "11 (one 1)"], [3, "11", "21 (two 1s)"], [4, "21", "1211 (one 2, one 1)"],
                ]), "O(2^n) worst-case (Conway growth ~1.303^n)", "O(2^n) / string length", "Output string grows exponentially across terms.", "Exponential length limits practical `n` (~30).")],
        "Run-length encode consecutive equal characters `n - 1` times starting from `\"1\"`.",
        "Count and say / iterative run-length encoding.",
        ["Forgetting to flush the final character run after the inner loop ends."],
        ["n == 1", "n <= 0", "Final group flush"],
        "Mention flushing the last run (`res.back()`) cleanly after the loop.",
        "Iterate n-1 times: count consecutive equal chars, emit count+digit.",
        ["Added `n <= 0` guard and used `move(next)`."], []
    )

    # #116 Hashing in Strings (Theory + Demo)
    c116 = INC + """long long polynomialHash(const string& s, long long p = 31, long long m = 1000000009LL) {
    long long hashVal = 0, pPow = 1;
    for (char c : s) {
        long long val = (c - 'a' + 1);
        hashVal = (hashVal + val * pPow) % m;
        pPow = (pPow * p) % m;
    }
    return hashVal;
}

int main() {
    cout << "hash(abc) = " << polynomialHash("abc") << "\\n";
    cout << "hash(abd) = " << polynomialHash("abd") << "\\n";
    return 0;
}"""
    std_problem(
        116, "String Hashing Theory", ["Polynomial Rolling Hash"],
        "Understand Polynomial Rolling Hash: mapping strings to integers modulo a large prime `m` using a prime base `p` for O(1) substring/string comparisons.",
        "String `s`, base `p` (e.g., 31 or 53), prime modulus `m` (e.g., 1e9+7 or 1e9+9).", "Polynomial hash value in `[0, m-1]`.",
        ["Map `'a'` to `1` (not `0`!) so `\"a\"` and `\"aa\"` have different hashes", "Use large prime `m` (or double hashing) to minimize collisions"],
        "`s = \"abc\"` (`p=31, m=1e9+9`): `1*1 + 2*31 + 3*961 = 2946`.",
        ["Treat a string as a base-`p` number modulo `m`: `H(s) = sum((s[i]-'a'+1) * p^i) mod m`.", "Using `long long` at every multiplication step avoids 32-bit overflow before taking `% m`."],
        [ap_obj("a1", "Polynomial Rolling Hash (Theory Demo)", "neutral", True, "Compute sum of `(c - 'a' + 1) * p^i mod m` using 64-bit arithmetic.",
                "Polynomial representation distinguishes permutations and lengths (`'a' = 1`).",
                ["Initialize `hashVal = 0, pPow = 1`.", "For each char: `hashVal = (hashVal + (c-'a'+1) * pPow) % m`, `pPow = (pPow * p) % m`."],
                c116, "hash(abc) = 2946\nhash(abd) = 3907",
                make_trace("p116-d1", "s = \"abc\", p = 31", ["i", "Char (val)", "p^i", "hashVal"], [
                    [0, "'a' (1)", 1, 1], [1, "'b' (2)", 31, 63], [2, "'c' (3)", 961, 2946],
                ]), "O(N)", "O(1)", "Single pass computing powers iteratively.", "Hash collisions are possible; verify or use double hashing.")],
        "Map `'a'..'z'` to `1..26` and accumulate `val * p^i mod m` in `long long`.",
        "Fast string equality, rolling hash, duplicate string detection.",
        ["Mapping `'a' -> 0` (makes `\"a\"`, `\"aa\"`, `\"aaa\"` all hash to 0!).", "Multiplying in `int` before `% m`."],
        ["\"a\" vs \"aa\"", "Collisions (birthday paradox -> use double hashing)"],
        "Explain why double hashing with two `(p, m)` pairs makes collision probability negligible in contests.",
        "Polynomial hash: map 'a'=1, sum val * p^i mod prime using long long.",
        ["Added verified C++17 demonstration program (source section had theory & math example without code)."], [117], kind="theory"
    )

    # #117 Rabin Karp Algorithm
    c117 = INC + """vector<int> rabinKarp(const string& text, const string& pattern) {
    vector<int> res;
    int n = (int)text.size(), m = (int)pattern.size();
    if (m == 0 || m > n) return res;
    const long long base = 256, mod = 1000000007LL;
    long long patHash = 0, winHash = 0, h = 1;
    for (int i = 0; i < m - 1; i++) h = (h * base) % mod;
    for (int i = 0; i < m; i++) {
        patHash = (patHash * base + (unsigned char)pattern[i]) % mod;
        winHash = (winHash * base + (unsigned char)text[i]) % mod;
    }
    for (int i = 0; i <= n - m; i++) {
        if (patHash == winHash) {
            if (text.compare(i, m, pattern) == 0) res.push_back(i);
        }
        if (i < n - m) {
            winHash = (winHash - (unsigned char)text[i] * h) % mod;
            if (winHash < 0) winHash += mod;
            winHash = (winHash * base + (unsigned char)text[i + m]) % mod;
        }
    }
    return res;
}

int main() {
    for (int idx : rabinKarp("ababcabcababc", "abc")) cout << idx << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        117, "Pattern Searching", ["Rolling Hash (Rabin-Karp)"],
        "Find all 0-based starting indices where `pattern` occurs inside `text` using the Rabin-Karp rolling hash algorithm.",
        "Strings `text` and `pattern`.", "List of 0-based match indices.",
        ["Always confirm a hash match by comparing characters to prevent false positives from collisions", "Guard `m == 0` and `m > n`"],
        "`text = \"ababcabcababc\", pattern = \"abc\"` -> `[2, 5, 10]`.",
        ["Compute the hash of `pattern` and the first `M`-length window of `text`. Slide the window in O(1) by subtracting the outgoing left character's contribution and adding the incoming right character."],
        [ap_obj("a1", "Rabin-Karp Rolling Hash", "optimal", True, "Slide an M-character rolling hash across `text` and verify character equality on hash hits.",
                "Rolling update computes the next window hash in O(1) instead of O(M).",
                ["If `m == 0 || m > n` return `{}`.", "Precompute `h = base^(m-1) % mod`.", "Compare hashes; on equality verify `text.compare(i, m, pattern) == 0`.", "Roll hash forward."],
                c117, "2 5 10",
                make_trace("p117-d1", "text=\"ababc\", pat=\"abc\"", ["Window i", "Substring", "Hash Match?", "Action"], [
                    [0, "\"aba\"", "no", "roll window"],
                    [1, "\"bab\"", "no", "roll window"],
                    [2, "\"abc\"", "yes", "verify chars -> push index 2"],
                ]), "O(N + M) average, O(N * M) worst-case", "O(1) auxiliary", "Rolling updates are O(1); worst-case collisions trigger full checks.", "Use KMP or Z-function for strict O(N + M) worst-case.")],
        "Maintain an O(1) rolling hash window and verify exact match only when hashes collide.",
        "Multiple-pattern or rolling-hash string search.",
        ["Not fixing negative modulo (`if (winHash < 0) winHash += mod`).", "Skipping exact verification after a hash match."],
        ["Empty pattern", "pattern longer than text", "Hash collisions"],
        "Mention `mod = 1e9 + 7` with `long long` instead of tiny `mod = 101`.",
        "Slide rolling hash in O(1); verify string only on hash match.",
        ["Upgraded `mod = 101` to `1000000007LL` with `long long` arithmetic and added `m == 0` guard."], [116, 118, 119]
    )

    # #118 Z Function
    c118 = INC + """vector<int> computeZArray(const string& s) {
    int n = (int)s.size();
    vector<int> z(n, 0);
    int left = 0, right = 0;
    for (int i = 1; i < n; i++) {
        if (i <= right) z[i] = min(right - i + 1, z[i - left]);
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) z[i]++;
        if (i + z[i] - 1 > right) { left = i; right = i + z[i] - 1; }
    }
    return z;
}

vector<int> zFunctionSearch(const string& text, const string& pattern) {
    vector<int> res;
    if (pattern.empty() || pattern.size() > text.size()) return res;
    string combined = pattern + '\x01' + text;
    vector<int> z = computeZArray(combined);
    int m = (int)pattern.size();
    for (int i = m + 1; i < (int)combined.size(); i++) {
        if (z[i] == m) res.push_back(i - m - 1);
    }
    return res;
}

int main() {
    for (int idx : zFunctionSearch("xyzabxyzabxyz", "xyz")) cout << idx << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        118, "Pattern Searching", ["Z-Function (Z-Box)"],
        "Find all 0-based occurrences of `pattern` in `text` in strict O(N + M) time using the Z-function.",
        "Strings `text` and `pattern`.", "List of 0-based match indices.",
        ["Sentinel separator must not occur in `pattern` or `text`", "`Z[i]` = length of longest substring starting at `i` that matches a prefix of `s`"],
        "`text = \"xyzabxyzabxyz\", pattern = \"xyz\"` -> `[0, 5, 10]`.",
        ["Maintain the rightmost `[left, right]` interval matching a prefix (Z-box). Inside it, `z[i]` starts at `min(right - i + 1, z[i - left])` instead of 0."],
        [ap_obj("a1", "Z-Algorithm on `pattern + sep + text`", "optimal", True, "Compute Z-array on combined string; any index with `z[i] == m` marks a match at `i - m - 1`.",
                "`right` advances at most `N + M` times across the entire run, guaranteeing linear time.",
                ["Form `combined = pattern + sep + text`.", "Maintain `[left, right]` Z-box and compute `z[i]`.", "Collect `i - m - 1` wherever `z[i] == m`."],
                c118, "0 5 10",
                make_trace("p118-d1", "pat=\"xyz\", text=\"xyzabxyz\"", ["i", "Char", "Z[i]", "Z-box [L,R] / Match"], [
                    [4, "x", 3, "match at text index 4-3-1 = 0"],
                    [9, "x", 3, "match at text index 9-3-1 = 5"],
                ]), "O(N + M)", "O(N + M)", "Combined string and Z-array have length N + M + 1.", "Uses O(N + M) space vs KMP's O(M) space.")],
        "Build Z-array on `pattern + sep + text` using the Z-box `[left, right]`; matches have `Z[i] == m`.",
        "Linear-time pattern matching / prefix-substring matching.",
        ["Choosing separator `'$'` when `text` or `pattern` might contain `'$'`."],
        ["Empty pattern", "Overlapping matches \"aaaa\" / \"aa\"", "Pattern longer than text"],
        "Explain why `right` only moves forward so the inner `while` loop executes at most `N+M` total increments.",
        "Z-box `[left, right]` reuses prefix matches -> `z[i] == m` gives all matches in O(N+M).",
        ["Used non-printable `\\x01` separator (safer than `'$'` for general text) and added empty-pattern guard."], [117, 119]
    )

    # #119 KMP Algorithm or LPS Array
    c119 = INC + """vector<int> computeLPS(const string& pattern) {
    int m = (int)pattern.size();
    vector<int> lps(m, 0);
    int len = 0, i = 1;
    while (i < m) {
        if (pattern[i] == pattern[len]) {
            lps[i++] = ++len;
        } else if (len != 0) {
            len = lps[len - 1];
        } else {
            lps[i++] = 0;
        }
    }
    return lps;
}

vector<int> KMP(const string& text, const string& pattern) {
    vector<int> res;
    if (pattern.empty() || pattern.size() > text.size()) return res;
    vector<int> lps = computeLPS(pattern);
    int i = 0, j = 0, n = (int)text.size(), m = (int)pattern.size();
    while (i < n) {
        if (text[i] == pattern[j]) { i++; j++; }
        if (j == m) {
            res.push_back(i - j);
            j = lps[j - 1];
        } else if (i < n && text[i] != pattern[j]) {
            if (j != 0) j = lps[j - 1];
            else i++;
        }
    }
    return res;
}

int main() {
    auto r1 = KMP("abracadabra", "abra");
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = KMP("aaaaa", "aa");
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        119, "Pattern Searching", ["KMP / LPS Array"],
        "Find all 0-based starting indices where `pattern` occurs in `text` in `O(N + M)` worst-case time and `O(M)` extra space using Knuth-Morris-Pratt.",
        "Strings `text` and `pattern`.", "Ascending list of 0-based match indices.",
        ["`lps[i]` = length of longest proper prefix of `pattern[0..i]` that is also a suffix", "Text pointer `i` never moves backward"],
        "`text = \"abracadabra\", pattern = \"abra\"` -> `[0, 7]`.",
        ["When a mismatch happens at `pattern[j]`, `lps[j - 1]` tells us the longest prefix of `pattern` already matched at the end of `text[..i-1]`, so we shift `j` without ever rewinding `i`."],
        [ap_obj("a1", "KMP with LPS Prefix Function", "optimal", True, "Precompute `lps` of length M, then scan `text` jumping `j = lps[j - 1]` on mismatches.",
                "Because `i` never decrements and `j` decreases bounded by increases, total steps <= 2N.",
                ["Build `lps` for `pattern`.", "Scan `text` with `i`, `pattern` with `j`.", "On `j == m`, record `i - j` and set `j = lps[j - 1]`."],
                c119, "0 7\n0 1 2 3",
                make_trace("p119-d1", "pat=\"abra\", lps=[0,0,0,1]", ["i", "j", "text[i] vs pat[j]", "Action"], [
                    ["0..3", "0..3", "match", "j==4 -> push 0, j=lps[3]=1"],
                    [4, 1, "'c' != 'b'", "j = lps[0] = 0"],
                    ["7..10", "0..3", "match", "j==4 -> push 7, j=lps[3]=1"],
                ]), "O(N + M)", "O(M)", "LPS takes O(M), search takes O(N); only LPS array of size M stored.", "Requires O(M) preprocessing space.")],
        "Precompute `lps` on `pattern` so mismatches fall back to `j = lps[j - 1]` without rewinding `i`.",
        "Guaranteed O(N + M) pattern matching / LPS / longest happy prefix.",
        ["Forgetting `j = lps[j - 1]` after finding a full match (misses overlapping matches like `\"aa\"` in `\"aaaaa\"`).", "Empty pattern guard."],
        ["Overlapping matches", "Empty pattern", "No match"],
        "Compare KMP (O(M) space) vs Z-function (O(N+M) space) vs Rabin-Karp (O(N*M) worst-case).",
        "LPS fallback keeps `i` monotonic: O(N + M) worst-case time, O(M) space.",
        ["Added empty-pattern guard and explicit `int` casts for sizes."], [118, 121]
    )

    # #120 Shortest Palindromic Substring
    c120_b = INC + """string shortestPalindromeBrute(const string& s) {
    if (s.empty()) return "";
    int n = (int)s.size();
    string best;
    auto consider = [&](const string& cand) {
        if (cand.empty()) return;
        if (best.empty() || cand.size() < best.size() || (cand.size() == best.size() && cand < best))
            best = cand;
    };
    for (int i = 0; i < n; i++) {
        for (int parity = 0; parity < 2; parity++) {
            int l = i, r = i + parity;
            while (l >= 0 && r < n && s[l] == s[r]) {
                consider(s.substr(l, r - l + 1));
                l--; r++;
            }
        }
    }
    return best;
}

int main() {
    cout << shortestPalindromeBrute("abab") << "\\n";
    cout << shortestPalindromeBrute("geeksforgeeks") << "\\n";
    return 0;
}"""
    c120_o = INC + """string shortestPalindrome(const string& s) {
    if (s.empty()) return "";
    char minChar = *min_element(s.begin(), s.end());
    return string(1, minChar);
}

int main() {
    cout << shortestPalindrome("abab") << "\\n";
    cout << shortestPalindrome("geeksforgeeks") << "\\n";
    cout << shortestPalindrome("zyzz") << "\\n";
    return 0;
}"""
    std_problem(
        120, "Palindromes", ["Greedy Observation"],
        "Find the shortest non-empty palindromic substring of `s` (breaking ties by lexicographically smallest).",
        "Non-empty string `s`.", "Shortest lexicographically smallest palindromic substring.",
        ["Every single character is a palindrome of length 1", "Therefore the minimum non-empty palindrome length is always 1"],
        "`\"abab\"` -> `\"a\"`; `\"geeksforgeeks\"` -> `\"e\"`.",
        ["Since every 1-character substring is itself a palindrome, no length >= 2 palindrome can ever be shorter.", "Among all length-1 substrings, the lexicographically smallest is simply the minimum character in `s`."],
        [
            ap_obj("a1", "Expand All Centers", "brute", True, "Generate all palindromic substrings and pick shortest (tie-break lexicographically).",
                   "Exhaustively enumerates all palindromes.", ["Expand odd/even centers.", "Track shortest, lexicographically smallest."],
                   c120_b, "a\ne",
                   make_trace("p120-a1-d1", "s = \"abab\"", ["Centers", "Length-1 Found", "Best"], [[0, "\"a\",\"b\"", "\"a\""]]),
                   "O(N^2)", "O(N) temp", "Checks all centers.", "Needlessly slow when length 1 always wins."),
            ap_obj("a2", "Minimum Character Observation", "optimal", True, "Return the lexicographically smallest single character of `s`.",
                   "Every single character is a palindrome of length 1.",
                   ["Guard empty string.", "Find `min_element(s.begin(), s.end())` and return it as a 1-char string."],
                   c120_o, "a\ne\ny",
                   make_trace("p120-a2-d1", "s = \"zyzz\"", ["Step", "Scan chars", "Min char"], [[1, "'z','y','z','z'", "\"y\""]]),
                   "O(N)", "O(1)", "Single scan with `min_element`.", "Note: distinct from LeetCode 214 (prepend chars to make palindrome).", stl=["min_element"])
        ],
        "Every single character is a length-1 palindrome, so the answer is always the minimum character in `s`.",
        "Shortest non-empty palindromic substring.",
        ["Source brute force accidentally built reversed half strings (`ans1 += s[l]`), and Approach 2 read `s[0]` without an empty check."],
        ["Empty string", "Single character", "All identical characters"],
        "Always check whether trivial length-1 cases dominate min-length substring questions!",
        "Shortest non-empty palindrome has length 1 -> return `min_element(s)`.",
        ["Fixed source Approach 1 `ans1 += s[l]` bug (was storing half-palindrome instead of `s.substr`), and added empty-string guard in Approach 2."], [111]
    )

    # #121 Longest Happy Prefix
    c121_b = INC + """string longestPrefixBrute(const string& s) {
    int n = (int)s.size();
    for (int len = n - 1; len > 0; len--) {
        if (s.compare(0, len, s, n - len, len) == 0) return s.substr(0, len);
    }
    return "";
}

int main() {
    cout << longestPrefixBrute("ababab") << "\\n";
    cout << longestPrefixBrute("levellevel") << "\\n";
    return 0;
}"""
    c121_o = INC + """string longestPrefix(const string& s) {
    int n = (int)s.size();
    if (n <= 1) return "";
    vector<int> lps(n, 0);
    int len = 0, i = 1;
    while (i < n) {
        if (s[i] == s[len]) {
            lps[i++] = ++len;
        } else if (len != 0) {
            len = lps[len - 1];
        } else {
            lps[i++] = 0;
        }
    }
    return s.substr(0, lps.back());
}

int main() {
    cout << longestPrefix("ababab") << "\\n";
    cout << longestPrefix("levellevel") << "\\n";
    cout << "[" << longestPrefix("a") << "]\\n";
    return 0;
}"""
    std_problem(
        121, "Pattern Searching", ["KMP / LPS Array"],
        "Find the longest proper prefix of string `s` that is also a proper suffix (longest happy prefix), or `\"\"` if none exists.",
        "String `s`.", "Longest happy prefix string.",
        ["Must be a **proper** prefix/suffix (length strictly `< n`)", "Guard empty/single-char strings -> `\"\"`"],
        "`\"ababab\"` -> `\"abab\"`; `\"levellevel\"` -> `\"level\"`.",
        ["By definition, `lps[n - 1]` in the KMP prefix function equals the length of the longest proper prefix of `s` that is also a suffix."],
        [
            ap_obj("a1", "Check Lengths `n-1` Down to `1`", "brute", True, "Compare `s[0..len-1]` with `s[n-len..n-1]` from largest `len` down.",
                   "Returning at the first match guarantees longest length.",
                   ["Loop `len = n-1` down to 1.", "Compare prefix and suffix; return first match."],
                   c121_b, "abab\nlevel",
                   make_trace("p121-a1-d1", "s=\"ababab\"", ["len", "Prefix", "Suffix", "Match?"], [[5, "ababa", "babab", "no"], [4, "abab", "abab", "yes -> \"abab\""]]),
                   "O(N^2)", "O(1) auxiliary", "Up to N comparisons of length O(N).", "Quadratic worst-case (e.g. `\"aaaa...b\"`)."),
            ap_obj("a2", "KMP LPS Array (`lps.back()`)", "optimal", True, "Compute the KMP LPS array and return `s.substr(0, lps.back())`.",
                   "`lps[n - 1]` directly stores the longest proper prefix == suffix length.",
                   ["Guard `n <= 1 -> \"\"`.", "Compute `lps` in O(N).", "Return `s.substr(0, lps.back())`."],
                   c121_o, "abab\nlevel\n[]",
                   make_trace("p121-a2-d1", "s=\"aaaa\"", ["i", "s[i]", "len", "lps"], [
                       [1, "a", 1, "[0,1,0,0]"], [2, "a", 2, "[0,1,2,0]"], [3, "a", 3, "[0,1,2,3] -> \"aaa\""],
                   ]), "O(N)", "O(N)", "Standard KMP prefix computation.", "Uses O(N) LPS array.")
        ],
        "Longest happy prefix = `s.substr(0, lps[n - 1])` from KMP's LPS builder.",
        "Longest proper prefix that is also a suffix.",
        ["Using `s.substr(...)` inside brute loop (allocates O(N^2) garbage) or omitting empty guard before `lps[s.length()-1]`."],
        ["Empty string", "Single character -> \"\"", "All identical chars \"aaaa\" -> \"aaa\""],
        "Connect directly to KMP preprocessing (#119) — it's literally `lps.back()`.",
        "Compute KMP LPS array; answer is `s.substr(0, lps.back())`.",
        ["Added `n <= 1` guard, replaced `i--` loop hack with standard `while (i < n)` LPS builder, and used `s.compare` in brute force."], [119]
    )

    # #122 Count Palindromic Subsequences
    c122_b = INC + """bool isPal(const string& s) {
    int l = 0, r = (int)s.size() - 1;
    while (l < r) if (s[l++] != s[r--]) return false;
    return true;
}

long long countRec(const string& s, string& cur, int idx) {
    if (idx == (int)s.size()) return (!cur.empty() && isPal(cur)) ? 1 : 0;
    cur.push_back(s[idx]);
    long long inc = countRec(s, cur, idx + 1);
    cur.pop_back();
    long long exc = countRec(s, cur, idx + 1);
    return inc + exc;
}

long long countPalSubseqBrute(const string& s) {
    string cur;
    return countRec(s, cur, 0);
}

int main() {
    cout << countPalSubseqBrute("aab") << "\\n";
    cout << countPalSubseqBrute("abcd") << "\\n";
    return 0;
}"""
    c122_memo = INC + """long long solveMemo(const string& s, int i, int j, vector<vector<long long>>& dp) {
    if (i > j) return 0;
    if (i == j) return 1;
    if (dp[i][j] != -1) return dp[i][j];
    if (s[i] == s[j]) {
        return dp[i][j] = solveMemo(s, i + 1, j, dp) + solveMemo(s, i, j - 1, dp) + 1;
    }
    return dp[i][j] = solveMemo(s, i + 1, j, dp) + solveMemo(s, i, j - 1, dp) - solveMemo(s, i + 1, j - 1, dp);
}

long long countPalSubseqMemo(const string& s) {
    int n = (int)s.size();
    if (n == 0) return 0;
    vector<vector<long long>> dp(n, vector<long long>(n, -1));
    return solveMemo(s, 0, n - 1, dp);
}

int main() {
    cout << countPalSubseqMemo("aab") << "\\n";
    cout << countPalSubseqMemo("abcd") << "\\n";
    return 0;
}"""
    c122_tab = INC + """long long countPalSubseqTab(const string& s) {
    int n = (int)s.size();
    if (n == 0) return 0;
    vector<vector<long long>> dp(n, vector<long long>(n, 0));
    for (int i = 0; i < n; i++) dp[i][i] = 1;
    for (int len = 2; len <= n; len++) {
        for (int i = 0; i <= n - len; i++) {
            int j = i + len - 1;
            if (s[i] == s[j]) dp[i][j] = dp[i + 1][j] + dp[i][j - 1] + 1;
            else dp[i][j] = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1];
        }
    }
    return dp[0][n - 1];
}

int main() {
    cout << countPalSubseqTab("aab") << "\\n";
    cout << countPalSubseqTab("abcd") << "\\n";
    return 0;
}"""
    std_problem(
        122, "String Dynamic Programming", ["Interval DP"],
        "Count all non-empty palindromic subsequences in string `s` (note: see Source Review regarding duplicate-counting vs distinct subsequences).",
        "String `s`.", "Total count of non-empty palindromic subsequences (`long long`).",
        ["Counts grow exponentially -> use `long long` (or modulo 1e9+7 in large constraints)", "Empty string returns `0`"],
        "`\"aab\"` -> `4` (`\"a\"`, `\"a\"`, `\"b\"`, `\"aa\"`).",
        ["For substring `[i..j]`, inclusion-exclusion combines `[i+1..j]` and `[i..j-1]`.", "When `s[i] == s[j]`, the `dp[i+1][j-1]` overlap cancels against wrapped palindromes formed with `(s[i], s[j])`, leaving `+ 1` for the new pair `s[i]s[j]`."],
        [
            ap_obj("a1", "Recursive Subsequence Enumeration", "brute", True, "Generate all 2^N subsequences and count palindromes.",
                   "Direct definition check.", ["Include/exclude each index.", "Check palindrome at base case."],
                   c122_b, "4\n4",
                   make_trace("p122-a1-d1", "s=\"aab\"", ["Subsequence", "Palindrome?", "Count"], [
                       ["\"a\" (idx 0), \"a\" (idx 1), \"b\" (idx 2)", "yes", 3], ["\"aa\"", "yes", 4],
                   ]), "O(N * 2^N)", "O(N)", "2^N subsequences, each checked in O(N).", "Exponential time.", vis="dp"),
            ap_obj("a2", "Top-Down Range DP (Memoization)", "better", True, "Memoize `dp[i][j]` over substring intervals `[i..j]`.",
                   "Avoids recomputing overlapping subintervals.", ["Base: `i > j -> 0`, `i == j -> 1`.", "Transition based on `s[i] == s[j]`."],
                   c122_memo, "4\n4",
                   make_trace("p122-a2-d1", "s=\"aab\"", ["State [i,j]", "Match?", "Value"], [
                       ["[0,0],[1,1],[2,2]", "base", "1, 1, 1"], ["[0,1] (aa)", "a==a", "1+1+1 = 3"], ["[1,2] (ab)", "a!=b", "1+1-0 = 2"], ["[0,2] (aab)", "a!=b", "2+3-1 = 4"],
                   ]), "O(N^2)", "O(N^2)", "N^2 states, O(1) each.", "Uses recursion stack.", vis="dp"),
            ap_obj("a3", "Bottom-Up Interval DP (Tabulation)", "optimal", True, "Fill `dp[i][j]` by increasing interval length `len = 2..n`.",
                   "Bottom-up order ensures shorter subintervals are ready before `len`.",
                   ["Initialize `dp[i][i] = 1`.", "Loop `len = 2..n`, `i = 0..n-len`, `j = i+len-1`.", "Return `dp[0][n-1]`."],
                   c122_tab, "4\n4",
                   make_trace("p122-a3-d1", "s=\"aab\" DP table", ["len", "Interval", "dp[i][j]"], [
                       [1, "[0,0],[1,1],[2,2]", "1, 1, 1"], [2, "[0,1]=3, [1,2]=2", "3, 2"], [3, "[0,2]", 4],
                   ]), "O(N^2)", "O(N^2)", "Double loop over intervals of size up to N.", "Requires O(N^2) DP table.", vis="dp"),
        ],
        "`s[i] == s[j] -> dp[i+1][j] + dp[i][j-1] + 1`; else subtract `dp[i+1][j-1]`.",
        "Count palindromic subsequences on `[i..j]`.",
        ["Confusing *all* palindromic subsequences (GFG classic, handled by this recurrence) with *distinct* palindromic subsequences (LeetCode 730)."],
        ["Empty string -> 0", "All unique chars -> N", "Overflow without `long long`"],
        "Clarify immediately with the interviewer whether duplicate subsequences at different indices should be counted separately or deduplicated.",
        "Interval DP: equal ends add `dp[i+1][j] + dp[i][j-1] + 1`; unequal subtracts `dp[i+1][j-1]`.",
        ["Source prompt text says 'distinct palindromic subsequences' with example `'bccb' -> 6`, whereas all three source C++ implementations count ALL palindromic subsequences (including duplicates, `'aab' -> 4`, `'bccb' -> 9`). Preserved the source recurrence cleanly in `long long` and flagged this distinction honestly."], [111]
    )


if __name__ == "__main__":
    build_strings()
    # Sync inventory & progress
    inv = json.loads((CONTENT_DIR / "inventory.json").read_text(encoding="utf-8"))
    for entry in inv:
        if 99 <= entry["id"] <= 122:
            doc = json.loads((PROBLEMS_DIR / f"p{entry['id']:03d}.json").read_text(encoding="utf-8"))
            entry["contentStatus"] = doc["contentStatus"]
            entry["verificationStatus"] = doc["verificationStatus"]
            entry["approachesCount"] = len(doc["approaches"])
            entry["patterns"] = doc["patterns"]
            entry["subtopic"] = doc["subtopic"]
            entry["kind"] = doc["kind"]
            entry["difficulty"] = doc["difficulty"]
            entry["oneLineTakeaway"] = doc["quickRevision"]["oneLineTakeaway"]
    (CONTENT_DIR / "inventory.json").write_text(json.dumps(inv, indent=2, ensure_ascii=False), encoding="utf-8")

    # Add Binary Search #87-#98 + Strings Pattern Recognition Guides to topics.json
    topics = json.loads((CONTENT_DIR / "topics.json").read_text(encoding="utf-8"))
    for t in topics:
        if t["slug"] == "binary-search":
            existing_clues = {r["clue"] for r in t["patternGuide"]}
            bs_extra = [
                {"clue": "Maximize minimum distance / minimize maximum pages, sum, time", "technique": "Binary Search on Answer with greedy feasibility check (`long long` sums).", "seenIn": "#87-#90"},
                {"clue": "Minimize maximum gap on real coordinates", "technique": "Continuous binary search (`low = mid`, `high = mid`, stop at `high - low <= 1e-6`).", "seenIn": "#91"},
                {"clue": "Median or K-th element of two sorted arrays", "technique": "Binary search partition cut on the smaller array until `l1 <= r2 && l2 <= r1`.", "seenIn": "#92, #93"},
                {"clue": "2D matrix search / peak / median", "technique": "Row lower_bound (#94), virtual 1D index (#95), top-right staircase (#96), column-max BS (#97), value-space upper_bound (#98).", "seenIn": "#94-#98"},
            ]
            for r in bs_extra:
                if r["clue"] not in existing_clues:
                    t["patternGuide"].append(r)
        elif t["slug"] == "strings":
            t["patternGuide"] = [
                {"clue": "Valid parentheses depth or stripping outer brackets", "technique": "Maintain a scalar nesting `depth` counter instead of an O(N) stack.", "seenIn": "#99, #107"},
                {"clue": "Reverse words / normalize spaces in O(1) space", "technique": "Scan right-to-left or reverse whole string + compact + reverse each word.", "seenIn": "#100, #113"},
                {"clue": "Anagrams, isomorphism, character frequency sorting", "technique": "Fixed 256-entry (or 26-entry) count / last-seen index array.", "seenIn": "#103, #105, #106"},
                {"clue": "Check string rotation", "technique": "Equal length and `goal` is a substring of `s + s`.", "seenIn": "#104"},
                {"clue": "Exactly K distinct characters in substrings", "technique": "Sliding window `atMost(K) - atMost(K - 1)` with `long long` counts.", "seenIn": "#110"},
                {"clue": "Palindromic substrings or subsequences", "technique": "Expand around `2N - 1` centers (#111) or interval DP `dp[i][j]` (#122).", "seenIn": "#111, #120, #122"},
                {"clue": "Exact pattern search in O(N + M)", "technique": "KMP LPS array (#119, #121), Z-function (#118), or Rabin-Karp rolling hash (#116, #117).", "seenIn": "#116-#119, #121"},
            ]
    (CONTENT_DIR / "topics.json").write_text(json.dumps(topics, indent=2, ensure_ascii=False), encoding="utf-8")

    # Sync CONTENT_PROGRESS.json
    prog = {
        "schemaVersion": 1,
        "lastUpdated": "2026-12-01",
        "totalEntries": len(inv),
        "migratedEntries": sum(1 for e in inv if e["contentStatus"] == "migrated"),
        "newlyCreatedEntries": sum(1 for e in inv if e["contentStatus"] in ("created", "reviewed", "verified")),
        "verifiedEntries": sum(1 for e in inv if e["verificationStatus"] == "tested"),
        "pendingEntries": sum(1 for e in inv if e["contentStatus"] == "pending"),
        "nextPendingId": 123,
        "nextPendingTitle": "1. Insert at the Head of a Linked List (Linked Lists)",
        "topics": [],
    }
    for t in topics:
        items = [e for e in inv if e["topicSlug"] == t["slug"]]
        mig = sum(1 for e in items if e["contentStatus"] == "migrated")
        newc = sum(1 for e in items if e["contentStatus"] in ("created", "reviewed", "verified"))
        ver = sum(1 for e in items if e["verificationStatus"] == "tested")
        pend = sum(1 for e in items if e["contentStatus"] == "pending")
        prog["topics"].append({
            "id": t["slug"],
            "name": t["name"],
            "total": len(items),
            "migrated": mig,
            "newlyCreated": newc,
            "verified": ver,
            "pending": pend,
            "status": "Complete" if pend == 0 else ("In Progress" if mig + newc > 0 else "Pending"),
        })
    (ROOT / "CONTENT_PROGRESS.json").write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Generated Strings #99-#122! Ready:", prog["migratedEntries"] + prog["newlyCreatedEntries"], "Pending:", prog["pendingEntries"])
