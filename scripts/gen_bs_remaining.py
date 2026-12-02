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


def update_problem(pid, payload):
    pfile = PROBLEMS_DIR / f"p{pid:03d}.json"
    existing = json.loads(pfile.read_text(encoding="utf-8"))
    existing.update(payload)
    pfile.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    for idx, ap in enumerate(existing["approaches"], 1):
        (CPP_DIR / f"p{pid}_a{idx}.cpp").write_text(ap["executableCppCode"].strip() + "\n", encoding="utf-8")


# ---------------- Dry-run simulators ----------------
def sim_cows_bs(stalls, cows):
    s = sorted(stalls)
    lo, hi, ans = 1, s[-1] - s[0], 0
    rows = []
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        cnt, last = 1, s[0]
        for x in s[1:]:
            if x - last >= mid:
                cnt += 1
                last = x
        ok = cnt >= cows
        if ok:
            ans = mid
            rows.append([lo, hi, mid, f"placed {cnt} >= {cows} (feasible)", f"ans={mid}, lo={mid+1}"])
            lo = mid + 1
        else:
            rows.append([lo, hi, mid, f"placed {cnt} < {cows} (infeasible)", f"hi={mid-1}"])
            hi = mid - 1
    rows.append(["end", "-", "-", f"final ans = {ans}", f"return {ans}"])
    return rows


def sim_cows_brute(stalls, cows):
    s = sorted(stalls)
    max_d = s[-1] - s[0]
    rows = []
    best = 0
    for d in range(1, max_d + 1):
        cnt, last = 1, s[0]
        for x in s[1:]:
            if x - last >= d:
                cnt += 1
                last = x
        if cnt >= cows:
            best = d
            rows.append([d, cnt, f"{cnt} >= {cows}", f"feasible, best = {d}"])
        else:
            rows.append([d, cnt, f"{cnt} < {cows}", f"stop, return {best}"])
            break
    return rows


def sim_pages_bs(arr, m):
    lo, hi = max(arr), sum(arr)
    rows = []
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        students, cur = 1, 0
        for x in arr:
            if cur + x <= mid:
                cur += x
            else:
                students += 1
                cur = x
        if students > m:
            rows.append([lo, hi, mid, f"{students} > {m} students", f"too small, lo={mid+1}"])
            lo = mid + 1
        else:
            rows.append([lo, hi, mid, f"{students} <= {m} students", f"feasible, hi={mid-1}"])
            hi = mid - 1
    rows.append(["end", "-", "-", f"loop ends at lo={lo}", f"return {lo}"])
    return rows


def sim_gas_bs(arr, k):
    lo = 0.0
    hi = max(arr[i + 1] - arr[i] for i in range(len(arr) - 1))
    rows = []
    it = 1
    while hi - lo > 1e-6 and it <= 12:
        mid = (lo + hi) / 2.0
        cnt = 0
        for i in range(1, len(arr)):
            gap = arr[i] - arr[i - 1]
            st = int(gap / mid)
            if abs(gap - st * mid) < 1e-12:
                st -= 1
            cnt += max(0, st)
        if cnt > k:
            rows.append([it, f"{lo:.4f}", f"{hi:.4f}", f"{mid:.4f}", cnt, f"{cnt} > {k}, lo={mid:.4f}"])
            lo = mid
        else:
            rows.append([it, f"{lo:.4f}", f"{hi:.4f}", f"{mid:.4f}", cnt, f"{cnt} <= {k}, hi={mid:.4f}"])
            hi = mid
        it += 1
    rows.append(["...", f"{lo:.6f}", f"{hi:.6f}", "-", "-", f"converges to {hi:.6f}"])
    return rows


def sim_median_partition(a, b):
    if len(a) > len(b):
        a, b = b, a
    n1, n2 = len(a), len(b)
    lo, hi = 0, n1
    rows = []
    while lo <= hi:
        c1 = (lo + hi) // 2
        c2 = (n1 + n2 + 1) // 2 - c1
        l1 = "-inf" if c1 == 0 else a[c1 - 1]
        l2 = "-inf" if c2 == 0 else b[c2 - 1]
        r1 = "+inf" if c1 == n1 else a[c1]
        r2 = "+inf" if c2 == n2 else b[c2]
        l1v = -10**9 if c1 == 0 else a[c1 - 1]
        l2v = -10**9 if c2 == 0 else b[c2 - 1]
        r1v = 10**9 if c1 == n1 else a[c1]
        r2v = 10**9 if c2 == n2 else b[c2]
        if l1v <= r2v and l2v <= r1v:
            med = (max(l1v, l2v) + min(r1v, r2v)) / 2.0 if (n1 + n2) % 2 == 0 else max(l1v, l2v)
            rows.append([lo, hi, c1, c2, f"l1={l1},r1={r1} | l2={l2},r2={r2}", f"valid partition -> median = {med}"])
            break
        elif l1v > r2v:
            rows.append([lo, hi, c1, c2, f"l1={l1} > r2={r2}", f"too far right -> hi={c1-1}"])
            hi = c1 - 1
        else:
            rows.append([lo, hi, c1, c2, f"l2={l2} > r1={r1}", f"too far left -> lo={c1+1}"])
            lo = c1 + 1
    return rows


def build_bs_problems():
    # ---------------- #87 Aggressive Cows ----------------
    code87_brute = INC + """int canPlace(const vector<int>& stalls, int cows, long long d) {
    int count = 1;
    int lastPos = stalls[0];
    for (size_t i = 1; i < stalls.size(); i++) {
        if ((long long)stalls[i] - lastPos >= d) {
            count++;
            lastPos = stalls[i];
            if (count >= cows) return true;
        }
    }
    return false;
}

long long aggressiveCowsBrute(vector<int> stalls, int cows) {
    if (cows <= 1 || (int)stalls.size() < cows) return 0;
    sort(stalls.begin(), stalls.end());
    long long maxDist = (long long)stalls.back() - stalls.front();
    long long ans = 0;
    for (long long d = 1; d <= maxDist; d++) {
        if (canPlace(stalls, cows, d)) ans = d;
        else break;
    }
    return ans;
}

int main() {
    cout << aggressiveCowsBrute({0, 3, 4, 7, 10, 9}, 4) << "\\n";
    cout << aggressiveCowsBrute({4, 2, 1, 3, 6}, 2) << "\\n";
    cout << aggressiveCowsBrute({1, 2}, 3) << "\\n";
    return 0;
}"""
    code87_opt = INC + """bool canPlace(const vector<int>& stalls, int cows, long long d) {
    int count = 1;
    int lastPos = stalls[0];
    for (size_t i = 1; i < stalls.size(); i++) {
        if ((long long)stalls[i] - lastPos >= d) {
            count++;
            lastPos = stalls[i];
            if (count >= cows) return true;
        }
    }
    return false;
}

long long aggressiveCows(vector<int> stalls, int cows) {
    if (cows <= 1 || (int)stalls.size() < cows) return 0;
    sort(stalls.begin(), stalls.end());
    long long low = 1;
    long long high = (long long)stalls.back() - stalls.front();
    long long ans = 0;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (canPlace(stalls, cows, mid)) {
            ans = mid;
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return ans;
}

int main() {
    cout << aggressiveCows({0, 3, 4, 7, 10, 9}, 4) << "\\n";
    cout << aggressiveCows({4, 2, 1, 3, 6}, 2) << "\\n";
    cout << aggressiveCows({1, 2}, 3) << "\\n";
    return 0;
}"""
    update_problem(87, {
        "subtopic": "Binary Search on Answer Space",
        "patterns": ["Binary Search on Answer", "Greedy Placement"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given stall positions along a line and `k` aggressive cows, assign each cow to a stall so that the **minimum distance** between any two cows is as large as possible.",
        "whatToCalculate": "Maximum possible value of the minimum pairwise distance between placed cows.",
        "inputFormat": "Array `stalls` of N integer coordinates (possibly unsorted) and integer `cows` (k).",
        "outputFormat": "Maximum achievable minimum distance `d` (0 if `cows <= 1` or `cows > N`).",
        "constraints": ["N >= 2, cows >= 2 typically", "Stalls may be unsorted; sorting takes O(N log N)", "Coordinates can span up to 10^9 so use `long long` for differences"],
        "observations": ["If minimum distance `d` is achievable, every smaller distance `< d` is also achievable.", "Greedy placement from the leftmost stall maximizes remaining room for subsequent cows."],
        "examples": [{"input": "stalls = [0, 3, 4, 7, 10, 9], cows = 4", "output": "3", "explanation": "Sort to [0, 3, 4, 7, 9, 10]. Place cows at 0, 3, 7, 10 -> minimum gap = 3."}],
        "intuition": [
            "Choosing which `k` stalls out of `N` directly is combinatorial, so we flip the question: **given a candidate minimum distance `d`, can we place `k` cows?**",
            "Greedily placing the first cow at `stalls[0]` and each next cow at the first stall at least `d` away is always optimal.",
            "Because feasibility is monotonic (true for small `d`, false past the optimum), binary search over `d` in `[1, max - min]` finds the exact threshold."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Linear Search on Distance (Supplementary)", "classification": "brute", "sourceType": "supplementary",
                "intuition": "Try every distance d = 1, 2, ... until greedy placement fails.",
                "correctnessExplanation": "Monotonicity guarantees the last passing distance is the maximum feasible minimum distance.",
                "algorithmSteps": ["Sort stalls.", "For d from 1 to stalls.back() - stalls.front(): test canPlace(d).", "Return the largest passing d."],
                "cppCode": extract_fn(code87_brute), "executableCppCode": code87_brute,
                "expectedOutput": "3\n5\n0",
                "codeExplanation": ["`stalls` is taken by value so the caller's vector is not mutated unexpectedly."],
                "stlUsed": ["sort"],
                "timeComplexity": "O(N log N + N * maxDist)", "spaceComplexity": "O(N) copy / O(1) in-place",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N * (max - min))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Testing every integer distance up to 10^9 times out on large coordinates.",
                "advantages": ["Simple baseline to verify correctness."], "limitations": ["Too slow when coordinate span is large."],
                "dryRuns": [make_trace("p87-a1-d1", "stalls=[1,2,3,4,6], cows=2", ["d", "Placed", "Check", "Decision"], sim_cows_brute([1, 2, 3, 4, 6], 2))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-87-1", "name": "Default", "input": "", "expectedOutput": "3\n5\n0", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Binary Search on Answer + Greedy Placement", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search the minimum distance d in [1, stalls[n-1] - stalls[0]] using greedy feasibility.",
                "correctnessExplanation": "Always placing a cow at the earliest valid stall leaves maximum coordinate span for remaining cows.",
                "algorithmSteps": ["Sort stalls.", "Set low = 1, high = stalls.back() - stalls.front().", "While low <= high: check canPlace(mid); if true record ans = mid and go right (low = mid + 1); else high = mid - 1."],
                "cppCode": extract_fn(code87_opt), "executableCppCode": code87_opt,
                "expectedOutput": "3\n5\n0",
                "codeExplanation": ["Use `long long` for `stalls[i] - lastPos` and `high` to prevent signed overflow on extreme coordinates."],
                "stlUsed": ["sort"],
                "timeComplexity": "O(N log N + N log(maxDist))", "spaceComplexity": "O(1) auxiliary",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log N + N log(max - min))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Sorting takes O(N log N); binary search performs O(log(maxDist)) O(N) greedy scans.",
                "advantages": ["Handles stall coordinates up to 10^9 in ~30 iterations."], "limitations": ["Requires sorting stalls first."],
                "dryRuns": [make_trace("p87-a2-d1", "stalls=[0,3,4,7,9,10], cows=4", ["low", "high", "mid", "Feasibility", "Decision"], sim_cows_bs([0, 3, 4, 7, 10, 9], 4))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-87-2", "name": "Default", "input": "", "expectedOutput": "3\n5\n0", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Brute (Supp.)", "technique": "Linear scan on d", "time": "O(N * maxDist)", "space": "O(1)", "advantage": "Direct", "limitation": "TLE for large coordinate ranges"},
            {"approach": "Optimal", "technique": "Binary Search on Answer", "time": "O(N log N + N log(maxDist))", "space": "O(1)", "advantage": "Logarithmic search over answer space", "limitation": "Needs sorted stalls"},
        ],
        "keyTakeaway": "Sort stalls, then binary search the minimum gap d with greedy left-to-right cow placement.",
        "patternClues": "Maximize the minimum distance / separation across K placed items.",
        "edgeCases": ["Unsorted stalls input", "cows > stalls.size()", "cows == 2 (answer is max - min)", "Large coordinate difference overflowing int"],
        "commonMistakes": ["Forgetting to sort stalls before checking gaps", "Searching indices instead of distance space", "Using `high = mid - 1` when `canPlace` is true (this is maximization, so move `low = mid + 1`)"],
        "interviewTips": ["State clearly why greedy placement from stalls[0] is optimal via an exchange argument."],
        "stlFunctions": ["sort"],
        "quickRevision": {
            "pattern": "Binary Search on Answer (Maximize Minimum)",
            "oneLineStatement": "Place k cows in stalls to maximize the minimum distance between any two cows.",
            "keyObservation": "Feasibility(d) is monotonic: if gap d works, all gaps < d work.",
            "bestApproach": "Sort + Binary Search on distance [1, max-min]",
            "shortAlgorithm": "Sort stalls -> BS mid in [1, max-min] -> if canPlace(mid) ans=mid, lo=mid+1 else hi=mid-1",
            "importantCode": extract_fn(code87_opt),
            "timeComplexity": "O(N log N + N log(maxDist))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["Unsorted stalls", "cows > N", "2 cows", "Large coordinates"],
            "commonMistake": "Forgetting to sort stalls or moving high instead of low when feasible.",
            "oneLineTakeaway": "Maximize minimum separation = sort + binary search on distance + greedy placement.",
        },
        "relatedProblems": [88, 89, 90, 91],
        "corrections": ["Added guards for `cows <= 1` and `stalls.size() < cows`, fixed signed/unsigned loop comparison, and widened distance arithmetic to `long long`."],
    })

    # ---------------- #88 Allocate Minimum Number of Pages ----------------
    code88_brute = INC + """int countStudents(const vector<int>& arr, long long maxPages) {
    int students = 1;
    long long cur = 0;
    for (int p : arr) {
        if (cur + p <= maxPages) cur += p;
        else { students++; cur = p; }
    }
    return students;
}

long long findPagesBrute(const vector<int>& arr, int m) {
    if (m <= 0 || m > (int)arr.size() || arr.empty()) return -1;
    long long lo = *max_element(arr.begin(), arr.end());
    long long hi = accumulate(arr.begin(), arr.end(), 0LL);
    for (long long pages = lo; pages <= hi; pages++) {
        if (countStudents(arr, pages) <= m) return pages;
    }
    return -1;
}

int main() {
    cout << findPagesBrute({12, 34, 67, 90}, 2) << "\\n";
    cout << findPagesBrute({25, 46, 28, 49, 24}, 4) << "\\n";
    cout << findPagesBrute({10, 20}, 3) << "\\n";
    return 0;
}"""
    code88_opt = INC + """int countStudents(const vector<int>& arr, long long maxPages) {
    int students = 1;
    long long cur = 0;
    for (int p : arr) {
        if (cur + p <= maxPages) cur += p;
        else { students++; cur = p; }
    }
    return students;
}

long long findPages(const vector<int>& arr, int m) {
    if (m <= 0 || m > (int)arr.size() || arr.empty()) return -1;
    long long low = *max_element(arr.begin(), arr.end());
    long long high = accumulate(arr.begin(), arr.end(), 0LL);
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (countStudents(arr, mid) > m) low = mid + 1;
        else high = mid - 1;
    }
    return low;
}

int main() {
    cout << findPages({12, 34, 67, 90}, 2) << "\\n";
    cout << findPages({25, 46, 28, 49, 24}, 4) << "\\n";
    cout << findPages({10, 20}, 3) << "\\n";
    return 0;
}"""
    update_problem(88, {
        "subtopic": "Binary Search on Answer Space",
        "patterns": ["Binary Search on Answer", "Contiguous Partitioning"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given an array `arr` of book page counts and `m` students, allocate contiguous books so every student gets at least one book and the **maximum pages** assigned to any student is minimized. Return `-1` if impossible.",
        "whatToCalculate": "Minimum possible value of the maximum pages assigned to any student.",
        "inputFormat": "Vector `arr` of N positive integers and integer `m` students.",
        "outputFormat": "Minimized maximum pages (or -1 if `m > N` or `m <= 0`).",
        "constraints": ["Books assigned to a student must be contiguous", "Every student gets >= 1 book, so impossible when m > N", "Sum of pages can exceed 32-bit int -> use `long long`"],
        "observations": ["Search range is `[max(arr), sum(arr)]`.", "If `countStudents(limit) <= m`, limit is feasible (even if fewer than m students are used, we can split books further)."],
        "examples": [{"input": "arr = [12, 34, 67, 90], m = 2", "output": "113", "explanation": "[12, 34, 67] = 113 and [90] = 90 -> max is 113."}],
        "intuition": [
            "Instead of choosing `m-1` partition cuts, ask: **if each student reads at most `X` pages, how many students are needed?**",
            "Greedily packing books into the current student until adding the next book exceeds `X` gives the minimum students required for limit `X`.",
            "As `X` increases, required students monotonically decreases, enabling binary search on `[max(arr), sum(arr)]`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Linear Search on Page Limit (Supplementary)", "classification": "brute", "sourceType": "supplementary",
                "intuition": "Test every page cap from max(arr) to sum(arr) and return the first cap needing <= m students.",
                "correctnessExplanation": "First feasible cap in ascending order is the minimum possible maximum.",
                "algorithmSteps": ["Return -1 if m > n or m <= 0.", "Loop pages from max(arr) to sum(arr).", "Return first value with countStudents <= m."],
                "cppCode": extract_fn(code88_brute), "executableCppCode": code88_brute,
                "expectedOutput": "113\n71\n-1",
                "codeExplanation": ["`accumulate(..., 0LL)` avoids 32-bit overflow when summing pages."],
                "stlUsed": ["max_element", "accumulate"],
                "timeComplexity": "O(N * (sum - max))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N * (sum - max))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Linear scan over the answer range.",
                "advantages": ["Easy to verify."], "limitations": ["Too slow when sum(arr) is large."],
                "dryRuns": [make_trace("p88-a1-d1", "arr=[25,46,28,49,24], m=4", ["low", "high", "mid", "Students", "Decision"], sim_pages_bs([25, 46, 28, 49, 24], 4))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-88-1", "name": "Default", "input": "", "expectedOutput": "113\n71\n-1", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Binary Search on Answer Space", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search page limit X in [max(arr), sum(arr)] using countStudents(X) <= m.",
                "correctnessExplanation": "If students > m then X is too small (lo = mid + 1); else X is valid and we try smaller (hi = mid - 1).",
                "algorithmSteps": ["Guard m > n or m <= 0 -> -1.", "low = max(arr), high = sum(arr).", "Binary search and return low."],
                "cppCode": extract_fn(code88_opt), "executableCppCode": code88_opt,
                "expectedOutput": "113\n71\n-1",
                "codeExplanation": ["`high` uses `0LL` so large page totals do not overflow `int`."],
                "stlUsed": ["max_element", "accumulate"],
                "timeComplexity": "O(N log(sum - max))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log(sum(arr) - max(arr)))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Each of the O(log(sum - max)) iterations scans N books once.",
                "advantages": ["Optimal logarithmic search over page limits."], "limitations": ["Assumes non-negative book page counts."],
                "dryRuns": [make_trace("p88-a2-d1", "arr=[12,34,67,90], m=2", ["low", "high", "mid", "Students", "Decision"], sim_pages_bs([12, 34, 67, 90], 2))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-88-2", "name": "Default", "input": "", "expectedOutput": "113\n71\n-1", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Brute (Supp.)", "technique": "Linear scan [max, sum]", "time": "O(N * (sum - max))", "space": "O(1)", "advantage": "Simple", "limitation": "Fails for large page sums"},
            {"approach": "Optimal", "technique": "Binary Search on Answer", "time": "O(N log(sum - max))", "space": "O(1)", "advantage": "Fast O(N log S)", "limitation": "Needs 64-bit sums"},
        ],
        "keyTakeaway": "Binary search the page cap in [max(arr), sum(arr)]; minimize cap while countStudents <= m.",
        "patternClues": "Contiguous partition into K/M parts minimizing the maximum part sum.",
        "edgeCases": ["m > arr.size() (return -1)", "m == 1 (return sum)", "m == arr.size() (return max)", "Large sum overflowing 32-bit int"],
        "commonMistakes": ["Using `accumulate(..., 0)` instead of `0LL`", "Sorting the array (illegal because books must stay contiguous!)"],
        "interviewTips": ["Emphasize immediately that you must NOT sort `arr` because allocations must be contiguous."],
        "stlFunctions": ["max_element", "accumulate"],
        "quickRevision": {
            "pattern": "Binary Search on Answer (Minimize Maximum Contiguous Sum)",
            "oneLineStatement": "Partition contiguous books among m students minimizing the max pages per student.",
            "keyObservation": "Do NOT sort; search cap in [max(arr), sum(arr)].",
            "bestApproach": "Binary Search on cap + greedy student count",
            "shortAlgorithm": "lo=max, hi=sum -> if countStudents(mid) > m: lo=mid+1 else hi=mid-1 -> return lo",
            "importantCode": extract_fn(code88_opt),
            "timeComplexity": "O(N log(sum - max))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["m > N", "m == 1", "Large page sums"],
            "commonMistake": "Sorting the books array (breaks contiguity requirement).",
            "oneLineTakeaway": "Contiguous book allocation = BS on [max, sum] without sorting.",
        },
        "relatedProblems": [87, 89, 90],
        "corrections": ["Source uses `int high = accumulate(arr.begin(), arr.end(), 0);` which overflows 32-bit `int` when total pages > 2.14e9. Fixed using `long long` and `0LL`, plus added `m <= 0` and empty-array guards."],
    })

    # ---------------- #89 Split Array – Largest Sum ----------------
    code89_opt = INC + """int countPartitions(const vector<int>& a, long long maxSum) {
    int parts = 1;
    long long cur = 0;
    for (int x : a) {
        if (cur + x <= maxSum) cur += x;
        else { parts++; cur = x; }
    }
    return parts;
}

long long splitArray(const vector<int>& a, int k) {
    if (a.empty() || k <= 0 || k > (int)a.size()) return -1;
    long long low = *max_element(a.begin(), a.end());
    long long high = accumulate(a.begin(), a.end(), 0LL);
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (countPartitions(a, mid) > k) low = mid + 1;
        else high = mid - 1;
    }
    return low;
}

int main() {
    cout << splitArray({1, 2, 3, 4, 5}, 3) << "\\n";
    cout << splitArray({3, 5, 1}, 3) << "\\n";
    cout << splitArray({7, 2, 5, 10, 8}, 2) << "\\n";
    return 0;
}"""
    update_problem(89, {
        "subtopic": "Binary Search on Answer Space",
        "patterns": ["Binary Search on Answer", "Contiguous Partitioning"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Split an integer array `A` of size `N` into `K` non-empty contiguous subarrays so that the **largest sum** among the subarrays is minimized.",
        "whatToCalculate": "Minimized largest subarray sum.",
        "inputFormat": "Vector `A` of N non-negative integers and integer `K`.",
        "outputFormat": "Minimum possible largest subarray sum.",
        "constraints": ["Subarrays must be non-empty and contiguous", "Sum can exceed 32-bit `int` -> use `long long`"],
        "observations": ["Identical mathematical structure to Book Allocation (#88).", "Search range is `[max(A), sum(A)]`."],
        "examples": [{"input": "A = [1, 2, 3, 4, 5], K = 3", "output": "6", "explanation": "[1, 2, 3] | [4] | [5] gives sums 6, 4, 5; max is 6."}],
        "intuition": [
            "Recognize this as the exact same monotonic partitioning problem as Allocate Minimum Number of Pages (#88).",
            "For any candidate max subarray sum `mid`, greedily count the minimum contiguous partitions needed; shrink `high` whenever `partitions <= k`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Binary Search on Maximum Subarray Sum", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search maxSum in [max(A), sum(A)] using greedy partition counting.",
                "correctnessExplanation": "Monotonic feasibility: a larger cap never requires more partitions.",
                "algorithmSteps": ["Guard invalid k.", "low = max(A), high = sum(A).", "While low <= high: if countPartitions(mid) > k then low = mid + 1 else high = mid - 1.", "Return low."],
                "cppCode": extract_fn(code89_opt), "executableCppCode": code89_opt,
                "expectedOutput": "6\n5\n18",
                "codeExplanation": ["`long long` bounds and `0LL` accumulate prevent overflow."],
                "stlUsed": ["max_element", "accumulate"],
                "timeComplexity": "O(N log(sum - max))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log(sum - max))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Logarithmic binary search steps times O(N) greedy check.",
                "advantages": ["O(1) auxiliary space, optimal for non-negative arrays."], "limitations": ["Assumes non-negative array values."],
                "dryRuns": [make_trace("p89-a1-d1", "A=[1,2,3,4,5], k=3", ["low", "high", "mid", "Partitions", "Decision"], sim_pages_bs([1, 2, 3, 4, 5], 3))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-89-1", "name": "Default", "input": "", "expectedOutput": "6\n5\n18", "category": "normal"}], "verificationStatus": "tested",
            }
        ],
        "comparison": [
            {"approach": "Optimal", "technique": "Binary Search on Answer", "time": "O(N log(sum - max))", "space": "O(1)", "advantage": "Minimal space & fast", "limitation": "Requires non-negative values"},
        ],
        "keyTakeaway": "Split Array Largest Sum is identical to Book Allocation: binary search [max(A), sum(A)].",
        "patternClues": "Split array into K contiguous subarrays minimizing the maximum sum.",
        "edgeCases": ["k == 1", "k == N", "Zero elements in array", "Sum > INT_MAX"],
        "commonMistakes": ["Using int instead of long long for `high`", "Allowing k > N without guard"],
        "interviewTips": ["Point out the direct equivalence to Book Allocation (#88) and Painter's Partition (#90)."],
        "stlFunctions": ["max_element", "accumulate"],
        "quickRevision": {
            "pattern": "Binary Search on Answer (Contiguous Partitioning)",
            "oneLineStatement": "Split array into K contiguous subarrays minimizing maximum subarray sum.",
            "keyObservation": "Same predicate as Book Allocation: greedy partitions <= K.",
            "bestApproach": "Binary Search on [max(A), sum(A)]",
            "shortAlgorithm": "lo=max, hi=sum -> countPartitions(mid) > k ? lo=mid+1 : hi=mid-1",
            "importantCode": extract_fn(code89_opt),
            "timeComplexity": "O(N log(sum - max))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["k == 1", "k == N", "Overflow in accumulate"],
            "commonMistake": "Using 32-bit accumulate(a.begin(), a.end(), 0).",
            "oneLineTakeaway": "BS in [max, sum] with greedy partition counter.",
        },
        "relatedProblems": [88, 90],
        "corrections": ["Source uses `int high = accumulate(..., 0);` (32-bit overflow risk) and omits `k > a.size()` / empty guards. Fixed with `long long` and boundary checks."],
    })

    # ---------------- #90 Painter's Partition Problem ----------------
    code90_opt = INC + """int countPainters(const vector<int>& boards, long long limit) {
    int painters = 1;
    long long work = 0;
    for (int b : boards) {
        if (work + b <= limit) work += b;
        else { painters++; work = b; }
    }
    return painters;
}

long long painterPartition(const vector<int>& boards, int k) {
    if (boards.empty() || k <= 0) return -1;
    long long low = *max_element(boards.begin(), boards.end());
    long long high = accumulate(boards.begin(), boards.end(), 0LL);
    if (k >= (int)boards.size()) return low;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (countPainters(boards, mid) > k) low = mid + 1;
        else high = mid - 1;
    }
    return low;
}

int main() {
    cout << painterPartition({5, 5, 5, 5}, 2) << "\\n";
    cout << painterPartition({10, 20, 30, 40}, 2) << "\\n";
    cout << painterPartition({10, 20, 30}, 5) << "\\n";
    return 0;
}"""
    update_problem(90, {
        "subtopic": "Binary Search on Answer Space",
        "patterns": ["Binary Search on Answer", "Contiguous Partitioning"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given `N` boards of lengths `boards[i]` and `K` painters (each painting 1 unit per unit time, contiguous boards only), find the **minimum time** to paint all boards.",
        "whatToCalculate": "Minimum time required to finish painting all boards.",
        "inputFormat": "Vector `boards` and integer `K`.",
        "outputFormat": "Minimized maximum board-length sum assigned to any painter.",
        "constraints": ["Boards assigned to a painter must be contiguous", "If K >= N, answer is max(boards) (each painter paints at most 1 board)"],
        "observations": ["Notice unlike Book Allocation where every student must get >= 1 book, extra painters can stay idle when `k > n` -> answer is `max(boards)`."],
        "examples": [{"input": "boards = [10, 20, 30, 40], k = 2", "output": "60", "explanation": "[10, 20, 30] (60) and [40] (40) -> max = 60."}],
        "intuition": [
            "Time taken equals the maximum sum of contiguous boards painted by a single painter.",
            "Binary search the allowed time cap `T` in `[max(boards), sum(boards)]` using greedy painter counting."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Binary Search on Time Limit", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search time limit T in [max(boards), sum(boards)].",
                "correctnessExplanation": "Monotonic feasibility: increasing allowed time never increases painters needed.",
                "algorithmSteps": ["Handle k >= n -> max(boards).", "Binary search [max, sum] using countPainters(mid) <= k.", "Return low."],
                "cppCode": extract_fn(code90_opt), "executableCppCode": code90_opt,
                "expectedOutput": "10\n60\n30",
                "codeExplanation": ["Uses `long long` bounds and handles `k >= boards.size()` explicitly."],
                "stlUsed": ["max_element", "accumulate"],
                "timeComplexity": "O(N log(sum - max))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log(sum - max))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Binary search over [max, sum] with O(N) greedy check per step.",
                "advantages": ["Optimal O(N log S) time and O(1) space."], "limitations": ["Requires contiguous non-negative board lengths."],
                "dryRuns": [make_trace("p90-a1-d1", "boards=[10,20,30,40], k=2", ["low", "high", "mid", "Painters", "Decision"], sim_pages_bs([10, 20, 30, 40], 2))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-90-1", "name": "Default", "input": "", "expectedOutput": "10\n60\n30", "category": "normal"}], "verificationStatus": "tested",
            }
        ],
        "comparison": [
            {"approach": "Optimal", "technique": "Binary Search on Time", "time": "O(N log(sum - max))", "space": "O(1)", "advantage": "O(1) space", "limitation": "None for standard constraints"},
        ],
        "keyTakeaway": "Painter's Partition is Split Array Largest Sum where extra painters (k > N) simply stay idle.",
        "patternClues": "K workers/painters doing contiguous jobs in parallel; minimize total completion time.",
        "edgeCases": ["k >= N (return max(boards))", "k == 1 (return sum(boards))", "Large sum overflow"],
        "commonMistakes": ["Returning -1 when k > N (extra painters can stay idle, unlike Book Allocation)", "32-bit accumulate overflow"],
        "interviewTips": ["Clarify whether a painter is allowed to paint 0 boards when k > N."],
        "stlFunctions": ["max_element", "accumulate"],
        "quickRevision": {
            "pattern": "Binary Search on Answer (Parallel Contiguous Jobs)",
            "oneLineStatement": "Assign contiguous boards to K painters minimizing max time.",
            "keyObservation": "If k >= N, answer is max(boards). Otherwise BS [max, sum].",
            "bestApproach": "Binary Search on [max(boards), sum(boards)]",
            "shortAlgorithm": "lo=max, hi=sum -> countPainters(mid) > k ? lo=mid+1 : hi=mid-1",
            "importantCode": extract_fn(code90_opt),
            "timeComplexity": "O(N log(sum - max))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["k >= N", "k == 1", "Overflow in sum"],
            "commonMistake": "Returning -1 when k > N or using 32-bit int sum.",
            "oneLineTakeaway": "BS in [max, sum] for minimum time; return max(boards) if k >= N.",
        },
        "relatedProblems": [88, 89],
        "corrections": ["Source uses `int high = accumulate(..., 0);` (32-bit overflow) and does not guard empty arrays. Fixed with `long long` and `k >= n` handling."],
    })

    # ---------------- #91 Minimise Maximum Distance between Gas Stations ----------------
    code91_heap = INC + """double minimiseMaxDistanceHeap(const vector<int>& arr, int k) {
    int n = (int)arr.size();
    if (n <= 1) return 0.0;
    vector<int> howMany(n - 1, 0);
    priority_queue<pair<long double, int>> pq;
    for (int i = 0; i < n - 1; i++) {
        pq.push({(long double)(arr[i + 1] - arr[i]), i});
    }
    for (int gas = 0; gas < k; gas++) {
        auto top = pq.top();
        pq.pop();
        int idx = top.second;
        howMany[idx]++;
        long double iniDiff = (long double)(arr[idx + 1] - arr[idx]);
        long double newLen = iniDiff / (long double)(howMany[idx] + 1);
        pq.push({newLen, idx});
    }
    return (double)pq.top().first;
}

int main() {
    cout << fixed << setprecision(6);
    cout << minimiseMaxDistanceHeap({1, 2, 3, 4, 5}, 4) << "\\n";
    cout << minimiseMaxDistanceHeap({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 1) << "\\n";
    return 0;
}"""
    code91_opt = INC + """int numberOfGasStationsRequired(long double dist, const vector<int>& arr) {
    int cnt = 0;
    for (size_t i = 1; i < arr.size(); i++) {
        long double gap = (long double)arr[i] - arr[i - 1];
        int stations = (int)(gap / dist);
        if (gap == dist * stations) stations--;
        cnt += max(0, stations);
    }
    return cnt;
}

double minimiseMaxDistance(const vector<int>& arr, int k) {
    int n = (int)arr.size();
    if (n <= 1) return 0.0;
    long double low = 0, high = 0;
    for (int i = 0; i < n - 1; i++) {
        high = max(high, (long double)(arr[i + 1] - arr[i]));
    }
    const long double precision = 1e-6;
    while (high - low > precision) {
        long double mid = (low + high) / 2.0L;
        if (numberOfGasStationsRequired(mid, arr) > k) low = mid;
        else high = mid;
    }
    return (double)high;
}

int main() {
    cout << fixed << setprecision(6);
    cout << minimiseMaxDistance({1, 2, 3, 4, 5}, 4) << "\\n";
    cout << minimiseMaxDistance({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 1) << "\\n";
    return 0;
}"""
    update_problem(91, {
        "subtopic": "Binary Search on Answer Space (Real Values)",
        "patterns": ["Binary Search on Answer", "Greedy / Priority Queue"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given a sorted array `arr` of existing gas station positions and `k` new gas stations to place anywhere (including non-integer positions), minimize the **maximum distance** between adjacent gas stations.",
        "whatToCalculate": "Minimum achievable maximum adjacent gap (to 1e-6 precision).",
        "inputFormat": "Sorted array `arr` of N positions and integer `k` new stations.",
        "outputFormat": "Floating-point minimum maximum adjacent distance.",
        "constraints": ["`arr` is sorted in ascending order", "Stations can be placed at real coordinates", "Tolerance: `1e-6`"],
        "observations": ["Adding stations inside a gap of length L splits it into `(count + 1)` equal sub-gaps of length `L / (count + 1)`.", "Binary search runs on continuous `long double` values with stopping condition `high - low > 1e-6`."],
        "examples": [{"input": "arr = [1, 2, 3, 4, 5], k = 4", "output": "0.5", "explanation": "Place 1 station at the midpoint of each of the 4 gaps -> all gaps become 0.5."}],
        "intuition": [
            "A greedy priority queue always splits the current largest gap evenly, taking O((N + K) log N) — great when K is small, slow when K is huge.",
            "Instead, guess maximum allowed gap `D` via binary search: each existing gap `g` needs `ceil(g / D) - 1` new stations."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Max-Heap Greedy Placement (Supplementary)", "classification": "better", "sourceType": "supplementary",
                "intuition": "Always add the next station to the interval currently having the largest sub-segment length.",
                "correctnessExplanation": "Dividing a gap of length L among c+1 equal parts minimizes its maximum sub-segment.",
                "algorithmSteps": ["Push (gap, index) for all N-1 intervals into max-heap.", "Repeat k times: pop largest interval, increment count[idx], push L / (count[idx]+1).", "Return top length."],
                "cppCode": extract_fn(code91_heap), "executableCppCode": code91_heap,
                "expectedOutput": "0.500000\n1.000000",
                "codeExplanation": ["`howMany[idx]` tracks stations added to interval `idx` without ever losing precision from repeated divisions."],
                "stlUsed": ["priority_queue"],
                "timeComplexity": "O(N log N + K log N)", "spaceComplexity": "O(N)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O((N + K) log N)"}, {"caseLabel": "Auxiliary space", "complexity": "O(N)"}],
                "complexityExplanation": "Heap stores N-1 intervals and performs K pop+push operations.",
                "advantages": ["Exact rational splits without precision tuning."], "limitations": ["Uses O(N) extra space and TLEs if K is very large (e.g., 10^9)."],
                "dryRuns": [make_trace("p91-a1-d1", "arr=[1,2,3,4,5], k=4", ["Step", "low", "high", "mid", "Stations Needed", "Action"], sim_gas_bs([1, 2, 3, 4, 5], 4))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-91-1", "name": "Default", "input": "", "expectedOutput": "0.500000\n1.000000", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Binary Search on Real Answer Space", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search continuous distance D in [0, maxGap] until high - low <= 1e-6.",
                "correctnessExplanation": "For a given D, stations needed per gap is floor(gap / D) (minus 1 if exactly divisible).",
                "algorithmSteps": ["low = 0, high = max adjacent gap.", "While high - low > 1e-6: mid = (low + high) / 2; if required(mid) > k then low = mid else high = mid.", "Return high."],
                "cppCode": extract_fn(code91_opt), "executableCppCode": code91_opt,
                "expectedOutput": "0.500000\n1.000000",
                "codeExplanation": ["Uses `low = mid` and `high = mid` (never `mid +/- 1` on continuous reals!) and guards `n <= 1`."],
                "stlUsed": [],
                "timeComplexity": "O(N log(maxGap / 1e-6))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log(maxGap / eps))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "~40-60 iterations of O(N) counting regardless of how huge K is.",
                "advantages": ["O(1) space and independent of K."], "limitations": ["Requires careful floating-point termination condition (`high - low > 1e-6`)."],
                "dryRuns": [make_trace("p91-a2-d1", "arr=[1,2,3,4,5], k=4", ["Iter", "low", "high", "mid", "Stations", "Decision"], sim_gas_bs([1, 2, 3, 4, 5], 4))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-91-2", "name": "Default", "input": "", "expectedOutput": "0.500000\n1.000000", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Better (Supp.)", "technique": "Max-Heap Greedy", "time": "O((N + K) log N)", "space": "O(N)", "advantage": "No floating-point loop termination issues", "limitation": "O(N) space; slow for large K"},
            {"approach": "Optimal", "technique": "Real-Valued Binary Search", "time": "O(N log(range/eps))", "space": "O(1)", "advantage": "O(1) space and K-independent", "limitation": "Floating-point precision boundary"},
        ],
        "keyTakeaway": "Binary search continuous distance D with `low = mid` / `high = mid` until `high - low <= 1e-6`.",
        "patternClues": "Minimize maximum gap after inserting K points on a real line.",
        "edgeCases": ["n <= 1 (no gaps -> 0.0)", "k == 0", "Exact integer divisibility of gap by mid"],
        "commonMistakes": ["Doing `low = mid + 1` on floating-point binary search", "Unsigned underflow `arr.size() - 1` when `arr` is empty"],
        "interviewTips": ["Explain both the max-heap intuition and why binary search eliminates dependence on K and O(N) heap space."],
        "stlFunctions": ["priority_queue"],
        "quickRevision": {
            "pattern": "Continuous Binary Search on Answer",
            "oneLineStatement": "Add k gas stations on real line to minimize max adjacent gap.",
            "keyObservation": "Never use mid +/- 1 on continuous reals; shrink until high - low <= 1e-6.",
            "bestApproach": "Binary Search on [0, maxGap]",
            "shortAlgorithm": "while (high - low > 1e-6) { mid = (low+high)/2; if req(mid)>k lo=mid; else hi=mid; }",
            "importantCode": extract_fn(code91_opt),
            "timeComplexity": "O(N log(maxGap / eps))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["n <= 1", "k == 0", "Exact division gap == dist * stations"],
            "commonMistake": "Using mid + 1 / mid - 1 on floating-point search.",
            "oneLineTakeaway": "Continuous BS: low = mid, high = mid, stop when high - low <= 1e-6.",
        },
        "relatedProblems": [87, 88],
        "corrections": ["Added `n <= 1` guard to prevent `arr.size() - 1` unsigned underflow, and fixed signed/unsigned loop variable."],
    })

    # ---------------- #92 Median of Two Sorted Arrays ----------------
    code92_brute = INC + """double findMedianBrute(const vector<int>& a, const vector<int>& b) {
    vector<int> merged;
    merged.reserve(a.size() + b.size());
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] <= b[j]) merged.push_back(a[i++]);
        else merged.push_back(b[j++]);
    }
    while (i < a.size()) merged.push_back(a[i++]);
    while (j < b.size()) merged.push_back(b[j++]);
    size_t n = merged.size();
    if (n == 0) return 0.0;
    if (n % 2 == 1) return (double)merged[n / 2];
    return ((double)merged[n / 2 - 1] + merged[n / 2]) / 2.0;
}

int main() {
    cout << findMedianBrute({2, 4, 6}, {1, 3, 5}) << "\\n";
    cout << findMedianBrute({2, 4, 6}, {1, 3}) << "\\n";
    cout << findMedianBrute({}, {1}) << "\\n";
    return 0;
}"""
    code92_opt = INC + """double findMedianSortedArrays(const vector<int>& a, const vector<int>& b) {
    if (a.size() > b.size()) return findMedianSortedArrays(b, a);
    int n1 = (int)a.size(), n2 = (int)b.size();
    if (n1 + n2 == 0) return 0.0;
    int low = 0, high = n1;
    while (low <= high) {
        int cut1 = low + (high - low) / 2;
        int cut2 = (n1 + n2 + 1) / 2 - cut1;
        int l1 = (cut1 == 0) ? INT_MIN : a[cut1 - 1];
        int l2 = (cut2 == 0) ? INT_MIN : b[cut2 - 1];
        int r1 = (cut1 == n1) ? INT_MAX : a[cut1];
        int r2 = (cut2 == n2) ? INT_MAX : b[cut2];
        if (l1 <= r2 && l2 <= r1) {
            if ((n1 + n2) % 2 == 0)
                return ((double)max(l1, l2) + min(r1, r2)) / 2.0;
            return (double)max(l1, l2);
        }
        if (l1 > r2) high = cut1 - 1;
        else low = cut1 + 1;
    }
    return 0.0;
}

int main() {
    cout << findMedianSortedArrays({2, 4, 6}, {1, 3, 5}) << "\\n";
    cout << findMedianSortedArrays({2, 4, 6}, {1, 3}) << "\\n";
    cout << findMedianSortedArrays({}, {1}) << "\\n";
    return 0;
}"""
    update_problem(92, {
        "subtopic": "Binary Search on Partitions",
        "patterns": ["Binary Search", "Two Pointers"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given two sorted arrays `a` and `b` of sizes `n1` and `n2`, find the median of their combined sorted sequence in `O(log(min(n1, n2)))` time.",
        "whatToCalculate": "Middle element (odd total) or average of the two middle elements (even total).",
        "inputFormat": "Two sorted integer vectors `a` and `b`.",
        "outputFormat": "Double median value.",
        "constraints": ["`n1 + n2 >= 1`", "Searching on the smaller array guarantees `cut2` stays within `[0, n2]`"],
        "observations": ["Left half of combined sorted array has `(n1 + n2 + 1) / 2` elements.", "Partition `(cut1, cut2)` is valid iff `l1 <= r2` and `l2 <= r1`."],
        "examples": [{"input": "a = [2, 4, 6], b = [1, 3, 5]", "output": "3.5", "explanation": "Merged = [1, 2, 3, 4, 5, 6]; median = (3 + 4) / 2 = 3.5."}],
        "intuition": [
            "Merging takes O(n1 + n2). To achieve O(log(min(n1, n2))), binary search how many elements `cut1` to take from the smaller array into the left half.",
            "Once `cut1` is fixed, `cut2 = (n1 + n2 + 1) / 2 - cut1` is forced. Check boundary cross-inequalities `l1 <= r2 && l2 <= r1`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Merge Two Sorted Arrays (Supplementary)", "classification": "brute", "sourceType": "supplementary",
                "intuition": "Merge both sorted arrays with two pointers and pick the middle element(s).",
                "correctnessExplanation": "Direct simulation of sorted merge.",
                "algorithmSteps": ["Merge a and b into a vector.", "Return middle (odd) or average of two middles (even)."],
                "cppCode": extract_fn(code92_brute), "executableCppCode": code92_brute,
                "expectedOutput": "3.5\n3\n1",
                "codeExplanation": ["Casts to `double` before adding two middle elements to avoid integer overflow."],
                "stlUsed": [],
                "timeComplexity": "O(n1 + n2)", "spaceComplexity": "O(n1 + n2)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(n1 + n2)"}, {"caseLabel": "Auxiliary space", "complexity": "O(n1 + n2)"}],
                "complexityExplanation": "Linear merge pass storing all elements.",
                "advantages": ["Trivial to write and verify."], "limitations": ["Linear time and space instead of logarithmic."],
                "dryRuns": [make_trace("p92-a1-d1", "a=[2,4,6], b=[1,3]", ["low", "high", "cut1", "cut2", "Boundaries", "Decision"], sim_median_partition([2, 4, 6], [1, 3]))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-92-1", "name": "Default", "input": "", "expectedOutput": "3.5\n3\n1", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Binary Search on Partition", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search `cut1` in `[0, n1]` on the smaller array until `l1 <= r2 && l2 <= r1`.",
                "correctnessExplanation": "Every element in left half is <= every element in right half when `l1 <= r2 && l2 <= r1`.",
                "algorithmSteps": ["Ensure a.size() <= b.size().", "Binary search cut1 in [0, n1], set cut2 = (n1 + n2 + 1)/2 - cut1.", "If l1 <= r2 && l2 <= r1 return median; else adjust low/high."],
                "cppCode": extract_fn(code92_opt), "executableCppCode": code92_opt,
                "expectedOutput": "3.5\n3\n1",
                "codeExplanation": ["`((double)max(l1, l2) + min(r1, r2)) / 2.0` prevents signed overflow if `max + min > INT_MAX`."],
                "stlUsed": [],
                "timeComplexity": "O(log(min(n1, n2)))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(log(min(n1, n2)))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Binary search only over `[0, min(n1, n2)]`.",
                "advantages": ["Asymptotically optimal O(log(min(n1, n2))) time and O(1) space."], "limitations": ["Boundary sentinels `INT_MIN`/`INT_MAX` assume values are within `int` range."],
                "dryRuns": [make_trace("p92-a2-d1", "a=[2,4,6], b=[1,3,5]", ["low", "high", "cut1", "cut2", "Boundaries", "Decision"], sim_median_partition([2, 4, 6], [1, 3, 5]))],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-92-2", "name": "Default", "input": "", "expectedOutput": "3.5\n3\n1", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Brute (Supp.)", "technique": "Two-pointer merge", "time": "O(n1 + n2)", "space": "O(n1 + n2)", "advantage": "Simple", "limitation": "Fails O(log(n+m)) requirement"},
            {"approach": "Optimal", "technique": "Partition Binary Search", "time": "O(log(min(n1, n2)))", "space": "O(1)", "advantage": "Optimal time and space", "limitation": "Careful sentinel indexing"},
        ],
        "keyTakeaway": "Binary search the cut on the smaller array so `(n1+n2+1)/2` elements sit on the left and `l1 <= r2 && l2 <= r1`.",
        "patternClues": "Median / K-th element of two sorted arrays in logarithmic time.",
        "edgeCases": ["One empty array", "Even vs odd total length", "All elements of one array smaller than the other", "Large values overflowing `(max + min)` in int"],
        "commonMistakes": ["Not swapping so `a` is smaller (causes `cut2` out-of-bounds)", "Integer overflow in `max(l1, l2) + min(r1, r2)` before dividing by 2.0"],
        "interviewTips": ["Draw the 4 boundary elements `l1, r1, l2, r2` explicitly before writing code."],
        "stlFunctions": [],
        "quickRevision": {
            "pattern": "Binary Search on Partition",
            "oneLineStatement": "Find median of two sorted arrays in O(log(min(n1, n2))).",
            "keyObservation": "Binary search cut1 on smaller array; valid cut satisfies l1 <= r2 && l2 <= r1.",
            "bestApproach": "Partition Binary Search",
            "shortAlgorithm": "Swap smaller to a -> BS cut1 in [0,n1] -> check l1<=r2 && l2<=r1",
            "importantCode": extract_fn(code92_opt),
            "timeComplexity": "O(log(min(n1, n2)))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["Empty array", "cut1 == 0 or n1", "Even/odd total length"],
            "commonMistake": "Binary searching on the larger array (can make cut2 negative or > n2).",
            "oneLineTakeaway": "BS cut1 on smaller array until l1 <= r2 and l2 <= r1.",
        },
        "relatedProblems": [93],
        "corrections": ["Cast `(double)max(l1, l2) + min(r1, r2)` to avoid integer overflow before `/ 2.0`, and added empty-input guard."],
    })

    # ---------------- #93 K-th Element of Two Sorted Arrays ----------------
    code93_opt = INC + """int kthElement(const vector<int>& a, const vector<int>& b, int k) {
    int m = (int)a.size(), n = (int)b.size();
    if (k <= 0 || k > m + n) return -1;
    if (m > n) return kthElement(b, a, k);
    int low = max(0, k - n);
    int high = min(k, m);
    while (low <= high) {
        int mid1 = low + (high - low) / 2;
        int mid2 = k - mid1;
        int l1 = (mid1 == 0) ? INT_MIN : a[mid1 - 1];
        int l2 = (mid2 == 0) ? INT_MIN : b[mid2 - 1];
        int r1 = (mid1 == m) ? INT_MAX : a[mid1];
        int r2 = (mid2 == n) ? INT_MAX : b[mid2];
        if (l1 <= r2 && l2 <= r1) return max(l1, l2);
        if (l1 > r2) high = mid1 - 1;
        else low = mid1 + 1;
    }
    return -1;
}

int main() {
    cout << kthElement({2, 3, 6, 7, 9}, {1, 4, 8, 10}, 5) << "\\n";
    cout << kthElement({100, 112, 256, 349, 770}, {72, 86, 113, 119, 265, 445, 892}, 7) << "\\n";
    return 0;
}"""
    update_problem(93, {
        "subtopic": "Binary Search on Partitions",
        "patterns": ["Binary Search", "Partitioning"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given two sorted arrays `a` (size `m`) and `b` (size `n`), find the `k`-th smallest element (1-indexed) of the merged sorted array in `O(log(min(m, n)))` time.",
        "whatToCalculate": "The k-th (1-based) element in sorted order across `a` and `b`.",
        "inputFormat": "Sorted arrays `a`, `b`, and integer `k`.",
        "outputFormat": "Integer k-th element (-1 if k is out of bounds).",
        "constraints": ["`1 <= k <= m + n`", "Bound `low = max(0, k - n)` and `high = min(k, m)` so `0 <= mid2 <= n` always holds"],
        "observations": ["Generalizes Median of Two Sorted Arrays (#92) by setting left-half size to `k` instead of `(m+n+1)/2`."],
        "examples": [{"input": "a=[2,3,6,7,9], b=[1,4,8,10], k=5", "output": "6", "explanation": "Merged=[1,2,3,4,6,7,8,9,10]; 5th element is 6."}],
        "intuition": [
            "Partition both arrays so the left side holds `k` elements total and every element on the left <= every element on the right.",
            "Since `mid1 + mid2 = k` and `0 <= mid2 <= n`, `mid1` must lie in `[max(0, k - n), min(k, m)]`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Binary Search on Partition", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search mid1 in [max(0, k-n), min(k, m)] on the smaller array.",
                "correctnessExplanation": "Valid partition satisfies l1 <= r2 && l2 <= r1, making max(l1, l2) the k-th element.",
                "algorithmSteps": ["Guard 1 <= k <= m+n; swap so m <= n.", "low = max(0, k - n), high = min(k, m).", "BS mid1 until l1 <= r2 && l2 <= r1 and return max(l1, l2)."],
                "cppCode": extract_fn(code93_opt), "executableCppCode": code93_opt,
                "expectedOutput": "6\n256",
                "codeExplanation": ["Strict bounds `max(0, k - n)` and `min(k, m)` keep `mid2 = k - mid1` inside `[0, n]`."],
                "stlUsed": [],
                "timeComplexity": "O(log(min(m, n)))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(log(min(m, n)))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Search space is at most min(m, n).",
                "advantages": ["Logarithmic time and O(1) space."], "limitations": ["Requires careful bounds when k > n or k < m."],
                "dryRuns": [make_trace("p93-a1-d1", "a=[2,3,6,7,9], b=[1,4,8,10], k=5", ["low", "high", "mid1", "mid2", "Check", "Decision"], [
                    [1, 4, 2, 3, "l1=3<=r2=10, l2=8>r1=6", "l2 > r1 -> low = 3"],
                    [3, 4, 3, 2, "l1=6<=r2=8, l2=4<=r1=7", "valid -> return max(6, 4) = 6"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-93-1", "name": "Default", "input": "", "expectedOutput": "6\n256", "category": "normal"}], "verificationStatus": "tested",
            }
        ],
        "comparison": [
            {"approach": "Optimal", "technique": "Partition Binary Search", "time": "O(log(min(m, n)))", "space": "O(1)", "advantage": "Direct generalization of Median (#92)", "limitation": "Needs valid k in [1, m+n]"},
        ],
        "keyTakeaway": "Use `low = max(0, k - n)` and `high = min(k, m)` and return `max(l1, l2)` once `l1 <= r2 && l2 <= r1`.",
        "patternClues": "K-th smallest across two sorted lists without merging.",
        "edgeCases": ["k == 1", "k == m + n", "k > n", "One array empty"],
        "commonMistakes": ["Setting low = 0, high = m when k > n (causes mid2 > n out-of-bounds!)"],
        "interviewTips": ["Highlight the exact difference from Median: `low = max(0, k - n)` and `high = min(k, m)`."],
        "stlFunctions": [],
        "quickRevision": {
            "pattern": "Binary Search on Partition",
            "oneLineStatement": "Find k-th element of two sorted arrays in O(log(min(m, n))).",
            "keyObservation": "Clamp mid1 to [max(0, k-n), min(k, m)] so mid2 = k - mid1 stays valid.",
            "bestApproach": "Partition Binary Search",
            "shortAlgorithm": "lo=max(0,k-n), hi=min(k,m) -> BS mid1 until l1<=r2 && l2<=r1 -> max(l1,l2)",
            "importantCode": extract_fn(code93_opt),
            "timeComplexity": "O(log(min(m, n)))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["k == 1", "k == m + n", "k > n"],
            "commonMistake": "Starting low=0 when k > n (mid2 exceeds n).",
            "oneLineTakeaway": "Same as Median (#92), but left size = k and low=max(0,k-n), high=min(k,m).",
        },
        "relatedProblems": [92],
        "corrections": ["Added `k <= 0 || k > m + n` bounds guard and overflow-safe midpoint."],
    })

    # ---------------- #94 Row with Maximum 1s ----------------
    code94_brute = INC + """int rowWithMax1sBrute(const vector<vector<int>>& mat) {
    int maxCount = 0, rowIndex = -1;
    for (int i = 0; i < (int)mat.size(); i++) {
        int ones = 0;
        for (int x : mat[i]) ones += x;
        if (ones > maxCount) { maxCount = ones; rowIndex = i; }
    }
    return rowIndex;
}

int main() {
    cout << rowWithMax1sBrute({{1, 1, 1}, {0, 0, 1}, {0, 0, 0}}) << "\\n";
    cout << rowWithMax1sBrute({{0, 0}, {0, 0}}) << "\\n";
    return 0;
}"""
    code94_opt = INC + """int firstOne(const vector<int>& row) {
    int lo = 0, hi = (int)row.size() - 1, ans = (int)row.size();
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (row[mid] >= 1) { ans = mid; hi = mid - 1; }
        else lo = mid + 1;
    }
    return ans;
}

int rowWithMax1s(const vector<vector<int>>& mat) {
    int maxCount = 0, rowIndex = -1;
    for (int i = 0; i < (int)mat.size(); i++) {
        int m = (int)mat[i].size();
        int ones = m - firstOne(mat[i]);
        if (ones > maxCount) { maxCount = ones; rowIndex = i; }
    }
    return rowIndex;
}

int main() {
    cout << rowWithMax1s({{1, 1, 1}, {0, 0, 1}, {0, 0, 0}}) << "\\n";
    cout << rowWithMax1s({{0, 0}, {0, 0}}) << "\\n";
    return 0;
}"""
    update_problem(94, {
        "subtopic": "Binary Search on 2D Matrices",
        "patterns": ["Binary Search", "Lower Bound"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given an `N x M` binary matrix where every row is sorted (`0`s followed by `1`s), return the smallest 0-based row index with the maximum number of `1`s, or `-1` if no `1` exists.",
        "whatToCalculate": "Smallest 0-based row index maximizing the count of 1s.",
        "inputFormat": "2D binary matrix `mat` with sorted rows.",
        "outputFormat": "0-based row index or -1.",
        "constraints": ["Rows are sorted ascending (0s before 1s)", "Tie-break: smallest row index (use strict `ones > maxCount`)"],
        "observations": ["Count of 1s in a sorted row of length `m` is `m - lowerBound(row, 1)`."],
        "examples": [{"input": "mat = [[1,1,1],[0,0,1],[0,0,0]]", "output": "0", "explanation": "Row 0 has 3 ones, the maximum."}],
        "intuition": [
            "Scanning every cell takes O(N * M). Since each row is sorted, finding the first `1` with lower_bound takes O(log M) per row.",
            "Number of `1`s equals `m - firstOneIndex`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Linear Count per Row", "classification": "brute", "sourceType": "source",
                "intuition": "Sum each row and track the earliest row achieving the maximum sum.",
                "correctnessExplanation": "Strict `ones > maxCount` preserves the smallest index on ties.",
                "algorithmSteps": ["Initialize maxCount = 0, rowIndex = -1.", "Sum every row; update if ones > maxCount."],
                "cppCode": extract_fn(code94_brute), "executableCppCode": code94_brute,
                "expectedOutput": "0\n-1",
                "codeExplanation": [], "stlUsed": [],
                "timeComplexity": "O(N * M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N * M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Visits all N*M entries.",
                "advantages": ["Simple."], "limitations": ["Ignores sorted rows."],
                "dryRuns": [make_trace("p94-a1-d1", "mat=[[1,1,1],[0,0,1],[0,0,0]]", ["Row", "Ones", "maxCount", "rowIndex"], [
                    [0, 3, 3, "0 (new max)"], [1, 1, 3, "0 (unchanged)"], [2, 0, 3, "0 -> return 0"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-94-1", "name": "Default", "input": "", "expectedOutput": "0\n-1", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Lower Bound Binary Search per Row", "classification": "optimal", "sourceType": "source",
                "intuition": "Use binary search on each row to find the first 1 in O(log M).",
                "correctnessExplanation": "All elements from firstOne to m-1 are 1s because rows are sorted.",
                "algorithmSteps": ["For each row i: find firstOne index via binary search.", "ones = m - firstOne.", "Update maxCount & rowIndex if ones > maxCount."],
                "cppCode": extract_fn(code94_opt), "executableCppCode": code94_opt,
                "expectedOutput": "0\n-1",
                "codeExplanation": ["Uses `mat.size()` directly instead of separate `n, m` parameters."],
                "stlUsed": [],
                "timeComplexity": "O(N log M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "N rows times O(log M) binary search.",
                "advantages": ["Fast O(N log M) with O(1) space."], "limitations": ["Note: top-right staircase walk can even achieve O(N + M)."],
                "dryRuns": [make_trace("p94-a2-d1", "mat=[[0,0,1],[0,1,1],[0,0,0]]", ["Row", "firstOne", "ones = 3 - firstOne", "Best Row"], [
                    [0, 2, 1, "0 (maxCount=1)"], [1, 1, 2, "1 (maxCount=2)"], [2, 3, 0, "1 -> return 1"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-94-2", "name": "Default", "input": "", "expectedOutput": "0\n-1", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Brute Force", "technique": "Row-wise linear sum", "time": "O(N * M)", "space": "O(1)", "advantage": "Simple", "limitation": "Scans all columns"},
            {"approach": "Optimal", "technique": "Lower bound per row", "time": "O(N log M)", "space": "O(1)", "advantage": "Logarithmic in columns", "limitation": "O(N + M) staircase also exists"},
        ],
        "keyTakeaway": "Count of 1s in a sorted binary row is `M - lowerBound(row, 1)`.",
        "patternClues": "Sorted 0/1 rows -> first occurrence of 1.",
        "edgeCases": ["All zeros (return -1)", "Tie between two rows (return smallest index)", "Empty matrix"],
        "commonMistakes": ["Using `>=` instead of `>` when updating maxCount (breaks smallest-index tie rule)"],
        "interviewTips": ["Also mention the O(N + M) top-right staircase walk as an alternative when M >> log M."],
        "stlFunctions": [],
        "quickRevision": {
            "pattern": "Binary Search (Lower Bound on Sorted Rows)",
            "oneLineStatement": "Find row with max 1s in row-sorted binary matrix.",
            "keyObservation": "ones = m - firstIndexOf(1); keep strict > for smallest index tie-break.",
            "bestApproach": "Binary Search first 1 in each row",
            "shortAlgorithm": "For each row: first = lower_bound(1), ones = m - first, update if ones > maxCount",
            "importantCode": extract_fn(code94_opt),
            "timeComplexity": "O(N log M)",
            "spaceComplexity": "O(1)",
            "edgeCases": ["All 0s -> -1", "Ties -> smallest index"],
            "commonMistake": "Using ones >= maxCount instead of strict > on ties.",
            "oneLineTakeaway": "Lower bound for 1 per row -> m - firstOne, strict > for tie-break.",
        },
        "relatedProblems": [68, 95, 96],
        "corrections": ["Replaced separate `n, m` parameters with `.size()` and used overflow-safe midpoint."],
    })

    # ---------------- #95 Search in a Sorted 2D Matrix ----------------
    code95_brute = INC + """bool searchMatrixBrute(const vector<vector<int>>& mat, int target) {
    for (const auto& row : mat)
        for (int x : row)
            if (x == target) return true;
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    cout << searchMatrixBrute(m, 8) << " " << searchMatrixBrute(m, 13) << "\\n";
    return 0;
}"""
    code95_better = INC + """bool searchMatrixBetter(const vector<vector<int>>& mat, int target) {
    for (const auto& row : mat) {
        if (!row.empty() && row.front() <= target && target <= row.back()) {
            return binary_search(row.begin(), row.end(), target);
        }
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    cout << searchMatrixBetter(m, 8) << " " << searchMatrixBetter(m, 13) << "\\n";
    return 0;
}"""
    code95_opt = INC + """bool searchMatrix(const vector<vector<int>>& mat, int target) {
    if (mat.empty() || mat[0].empty()) return false;
    int n = (int)mat.size(), m = (int)mat[0].size();
    long long low = 0, high = 1LL * n * m - 1;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        int val = mat[mid / m][mid % m];
        if (val == target) return true;
        if (val < target) low = mid + 1;
        else high = mid - 1;
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    cout << searchMatrix(m, 8) << " " << searchMatrix(m, 13) << "\\n";
    return 0;
}"""
    update_problem(95, {
        "subtopic": "Binary Search on 2D Matrices",
        "patterns": ["Binary Search", "Virtual 1D Indexing"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given an `N x M` matrix where each row is sorted and `mat[i][0] > mat[i-1][M-1]`, return `true` if `target` exists in the matrix.",
        "whatToCalculate": "Boolean indicating whether `target` is present.",
        "inputFormat": "2D sorted integer matrix `mat` and integer `target`.",
        "outputFormat": "true or false.",
        "constraints": ["Rows are globally sorted in row-major order", "Guard empty matrix before indexing `mat[0]`"],
        "observations": ["Virtual 1D index `mid` maps directly to `row = mid / m` and `col = mid % m`."],
        "examples": [{"input": "mat=[[1,2,3,4],[5,6,7,8],[9,10,11,12]], target=8", "output": "true", "explanation": "Index 7 -> (7/4, 7%4) = (1, 3) holds 8."}],
        "intuition": [
            "Because each row starts strictly larger than the previous row's end, flattening the matrix yields one sorted 1D array of length `N * M`.",
            "Instead of allocating `O(N * M)` space, convert a virtual 1D index `mid` using `mid / m` and `mid % m`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Full Matrix Scan", "classification": "brute", "sourceType": "source",
                "intuition": "Check every element.", "correctnessExplanation": "Exhaustive search.",
                "algorithmSteps": ["Nested loop over rows and columns.", "Return true on match."],
                "cppCode": extract_fn(code95_brute), "executableCppCode": code95_brute,
                "expectedOutput": "1 0", "codeExplanation": [], "stlUsed": [],
                "timeComplexity": "O(N * M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N * M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Scans every cell.", "advantages": ["Works on unsorted matrices."], "limitations": ["Ignores sorted order."],
                "dryRuns": [make_trace("p95-a1-d1", "target=8", ["Cell", "Value", "Decision"], [["(0,0)..(1,2)", "1..7", "!= 8"], ["(1,3)", "8", "match -> true"]])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-95-1", "name": "Default", "input": "", "expectedOutput": "1 0", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Row Range Check + Binary Search", "classification": "better", "sourceType": "source",
                "intuition": "Identify the single candidate row where row[0] <= target <= row[m-1], then binary search it.",
                "correctnessExplanation": "Rows have disjoint value intervals.",
                "algorithmSteps": ["Scan rows for row.front() <= target <= row.back().", "Binary search that row."],
                "cppCode": extract_fn(code95_better), "executableCppCode": code95_better,
                "expectedOutput": "1 0", "codeExplanation": [], "stlUsed": ["binary_search"],
                "timeComplexity": "O(N + log M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N + log M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Linear scan of rows + one binary search.",
                "advantages": ["Simpler index math."], "limitations": ["Still O(N) when N is huge."],
                "dryRuns": [make_trace("p95-a2-d1", "target=8", ["Row", "Range", "Decision"], [[0, "[1, 4]", "8 not in range"], [1, "[5, 8]", "in range -> BS finds 8 -> true"]])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-95-2", "name": "Default", "input": "", "expectedOutput": "1 0", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a3", "name": "Virtual 1D Binary Search", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search [0, N*M - 1] mapping mid -> (mid / M, mid % M).",
                "correctnessExplanation": "Row-major order is strictly monotonic.",
                "algorithmSteps": ["Guard empty matrix.", "low = 0, high = n*m - 1.", "BS mapping row = mid / m, col = mid % m."],
                "cppCode": extract_fn(code95_opt), "executableCppCode": code95_opt,
                "expectedOutput": "1 0",
                "codeExplanation": ["Uses `long long` for `n * m - 1` and guards empty `mat`."], "stlUsed": [],
                "timeComplexity": "O(log(N * M))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(log(N * M))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "Single binary search across N*M virtual elements.",
                "advantages": ["True logarithmic time in both N and M."], "limitations": ["Requires `mat[i][0] > mat[i-1][m-1]`."],
                "dryRuns": [make_trace("p95-a3-d1", "3x4 matrix, target=8", ["low", "high", "mid", "(row,col)", "val", "Decision"], [
                    [0, 11, 5, "(1,1)", 6, "6 < 8 -> low=6"],
                    [6, 11, 8, "(2,0)", 9, "9 > 8 -> high=7"],
                    [6, 7, 6, "(1,2)", 7, "7 < 8 -> low=7"],
                    [7, 7, 7, "(1,3)", 8, "8 == 8 -> return true"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-95-3", "name": "Default", "input": "", "expectedOutput": "1 0", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Brute Force", "technique": "Full scan", "time": "O(N * M)", "space": "O(1)", "advantage": "General", "limitation": "Slow"},
            {"approach": "Better", "technique": "Row range + BS", "time": "O(N + log M)", "space": "O(1)", "advantage": "No division/modulo", "limitation": "Linear in N"},
            {"approach": "Optimal", "technique": "Virtual 1D BS", "time": "O(log(N * M))", "space": "O(1)", "advantage": "Best time & space", "limitation": "Needs global row-major order"},
        ],
        "keyTakeaway": "Map virtual 1D index `mid` to `(mid / cols, mid % cols)` for O(log(N*M)) search.",
        "patternClues": "Row-major globally sorted 2D matrix.",
        "edgeCases": ["Empty matrix or empty row", "1x1 matrix", "Target smaller than min or larger than max"],
        "commonMistakes": ["Dividing/modding by `n` (rows) instead of `m` (columns)!", "Not guarding `mat.empty()` before `mat[0].size()`"],
        "interviewTips": ["Always double-check: divide and mod by `cols` (`m`), NEVER `rows` (`n`)."],
        "stlFunctions": ["binary_search"],
        "quickRevision": {
            "pattern": "Virtual 1D Binary Search on 2D Matrix",
            "oneLineStatement": "Search target in a globally sorted 2D matrix in O(log(N*M)).",
            "keyObservation": "row = mid / cols, col = mid % cols.",
            "bestApproach": "Virtual 1D Binary Search",
            "shortAlgorithm": "lo=0, hi=n*m-1 -> val = mat[mid/m][mid%m] -> standard BS",
            "importantCode": extract_fn(code95_opt),
            "timeComplexity": "O(log(N * M))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["Empty matrix", "Divide/mod by m (cols), not n"],
            "commonMistake": "Using mid / n instead of mid / m.",
            "oneLineTakeaway": "Globally sorted matrix = 1D binary search with (mid / cols, mid % cols).",
        },
        "relatedProblems": [94, 96],
        "corrections": ["Added empty-matrix guard before reading `mat[0].size()` and used `long long` for `n * m - 1`."],
    })

    # ---------------- #96 Search in Row & Column-wise Sorted Matrix ----------------
    code96_opt = INC + """bool searchMatrixStaircase(const vector<vector<int>>& mat, int target) {
    if (mat.empty() || mat[0].empty()) return false;
    int n = (int)mat.size(), m = (int)mat[0].size();
    int row = 0, col = m - 1;
    while (row < n && col >= 0) {
        if (mat[row][col] == target) return true;
        if (mat[row][col] > target) col--;
        else row++;
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 4, 7, 11}, {2, 5, 8, 12}, {3, 6, 9, 16}, {10, 13, 14, 17}};
    cout << searchMatrixStaircase(m, 9) << " " << searchMatrixStaircase(m, 15) << "\\n";
    return 0;
}"""
    code96_better = INC + """bool searchMatrixRowBS(const vector<vector<int>>& mat, int target) {
    for (const auto& row : mat) {
        if (binary_search(row.begin(), row.end(), target)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 4, 7, 11}, {2, 5, 8, 12}, {3, 6, 9, 16}, {10, 13, 14, 17}};
    cout << searchMatrixRowBS(m, 9) << " " << searchMatrixRowBS(m, 15) << "\\n";
    return 0;
}"""
    update_problem(96, {
        "subtopic": "Binary Search on 2D Matrices",
        "patterns": ["Staircase Search", "Binary Search"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given an `N x M` matrix where every row is sorted left-to-right and every column is sorted top-to-bottom (not globally sorted), determine whether `target` exists.",
        "whatToCalculate": "Boolean indicating whether `target` exists in `mat`.",
        "inputFormat": "Row- and column-sorted matrix `mat` and integer `target`.",
        "outputFormat": "true or false.",
        "constraints": ["Rows and columns are sorted independently", "Guard empty matrix before accessing `mat[0]`"],
        "observations": ["From top-right `(0, M-1)`: left is strictly smaller, down is strictly larger — eliminating a full row or column every step."],
        "examples": [{"input": "target = 9 in [[1,4,7,11],[2,5,8,12],[3,6,9,16],[10,13,14,17]]", "output": "true", "explanation": "(0,3)=11>9 -> left to 7<9 -> down to 8<9 -> down to 9==9."}],
        "intuition": [
            "Virtual 1D binary search fails here because `mat[i][0]` can be smaller than `mat[i-1][M-1]`.",
            "Starting at the top-right (or bottom-left) corner gives one decreasing direction (left) and one increasing direction (down), turning every comparison into a strict row/col elimination."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Binary Search on Each Row", "classification": "better", "sourceType": "source",
                "intuition": "Run binary search on every row.", "correctnessExplanation": "Each row is individually sorted.",
                "algorithmSteps": ["For each row: run std::binary_search.", "Return true if any row matches."],
                "cppCode": extract_fn(code96_better), "executableCppCode": code96_better,
                "expectedOutput": "1 0", "codeExplanation": [], "stlUsed": ["binary_search"],
                "timeComplexity": "O(N log M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "N binary searches of length M.", "advantages": ["Simple."], "limitations": ["Ignores column sortedness."],
                "dryRuns": [make_trace("p96-a1-d1", "target=9", ["Row", "Binary Search", "Decision"], [[0, "not in [1,4,7,11]", "next"], [1, "not in [2,5,8,12]", "next"], [2, "found 9 at col 2", "return true"]])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-96-1", "name": "Default", "input": "", "expectedOutput": "1 0", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Staircase Search from Top-Right", "classification": "optimal", "sourceType": "source",
                "intuition": "Start at (0, M-1): move left if cell > target, down if cell < target.",
                "correctnessExplanation": "Eliminates 1 row or 1 column per step.",
                "algorithmSteps": ["row = 0, col = m - 1.", "While row < n && col >= 0: compare mat[row][col] with target; col-- or row++."],
                "cppCode": extract_fn(code96_opt), "executableCppCode": code96_opt,
                "expectedOutput": "1 0",
                "codeExplanation": ["Empty matrix guard avoids accessing `mat[0]` out of bounds."], "stlUsed": [],
                "timeComplexity": "O(N + M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N + M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "At most N downward steps + M leftward steps.",
                "advantages": ["Optimal linear in dimensions O(N + M)."], "limitations": ["Only works starting from top-right or bottom-left (not top-left/bottom-right)."],
                "dryRuns": [make_trace("p96-a2-d1", "target=9", ["(row, col)", "mat[row][col]", "Decision"], [
                    ["(0, 3)", 11, "11 > 9 -> col--"],
                    ["(0, 2)", 7, "7 < 9 -> row++"],
                    ["(1, 2)", 8, "8 < 9 -> row++"],
                    ["(2, 2)", 9, "9 == 9 -> return true"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-96-2", "name": "Default", "input": "", "expectedOutput": "1 0", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Better", "technique": "Row-wise BS", "time": "O(N log M)", "space": "O(1)", "advantage": "Better if N << M", "limitation": "Ignores column order"},
            {"approach": "Optimal", "technique": "Staircase Search", "time": "O(N + M)", "space": "O(1)", "advantage": "Uses both row & col order", "limitation": "Must start at top-right or bottom-left"},
        ],
        "keyTakeaway": "Start at top-right (or bottom-left) where one direction decreases and the other increases: O(N + M).",
        "patternClues": "Each row sorted AND each column sorted independently.",
        "edgeCases": ["Empty matrix", "1xM or Nx1 matrix", "Target absent"],
        "commonMistakes": ["Starting at top-left (both right and down increase — ambiguous!)", "Applying #95 virtual 1D BS when rows overlap"],
        "interviewTips": ["Contrast #95 vs #96 clearly: #95 is O(log(NM)), #96 is O(N + M) because rows overlap."],
        "stlFunctions": ["binary_search"],
        "quickRevision": {
            "pattern": "Staircase Search (Row & Column Sorted Matrix)",
            "oneLineStatement": "Search target in a matrix with sorted rows and sorted columns.",
            "keyObservation": "From top-right (0, m-1): > target goes left, < target goes down.",
            "bestApproach": "Top-Right Staircase Search",
            "shortAlgorithm": "r=0, c=m-1; while(r<n && c>=0) match ? true : >target ? c-- : r++",
            "importantCode": extract_fn(code96_opt),
            "timeComplexity": "O(N + M)",
            "spaceComplexity": "O(1)",
            "edgeCases": ["Empty matrix", "Starting corner must be top-right or bottom-left"],
            "commonMistake": "Trying virtual 1D binary search when rows overlap.",
            "oneLineTakeaway": "Top-right staircase search eliminates one row or column per step: O(N+M).",
        },
        "relatedProblems": [95],
        "corrections": ["Added empty-matrix guard before `mat[0].size()`."],
    })

    # ---------------- #97 Find Peak Element (2D Matrix) ----------------
    code97_opt = INC + """int maxRowInCol(const vector<vector<int>>& mat, int col) {
    int best = 0;
    for (int i = 1; i < (int)mat.size(); i++) {
        if (mat[i][col] > mat[best][col]) best = i;
    }
    return best;
}

vector<int> findPeakGrid(const vector<vector<int>>& mat) {
    if (mat.empty() || mat[0].empty()) return {-1, -1};
    int m = (int)mat[0].size();
    int low = 0, high = m - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        int row = maxRowInCol(mat, mid);
        int left = (mid - 1 >= 0) ? mat[row][mid - 1] : INT_MIN;
        int right = (mid + 1 < m) ? mat[row][mid + 1] : INT_MIN;
        if (mat[row][mid] > left && mat[row][mid] > right) return {row, mid};
        if (left > mat[row][mid]) high = mid - 1;
        else low = mid + 1;
    }
    return {-1, -1};
}

int main() {
    auto r1 = findPeakGrid({{5, 10, 8}, {4, 25, 7}, {3, 9, 6}});
    auto r2 = findPeakGrid({{1, 2, 3}, {6, 5, 4}, {7, 8, 9}});
    cout << r1[0] << " " << r1[1] << "\\n" << r2[0] << " " << r2[1] << "\\n";
    return 0;
}"""
    update_problem(97, {
        "subtopic": "Binary Search on 2D Matrices",
        "patterns": ["Binary Search", "Peak Finding"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given an `N x M` matrix where no two adjacent cells are equal (surrounded by -1 boundary), find any peak cell `[i, j]` strictly greater than its 4 orthogonal neighbors.",
        "whatToCalculate": "Coordinates `[row, col]` of any valid 2D peak.",
        "inputFormat": "2D vector `mat` with distinct adjacent elements.",
        "outputFormat": "Pair `[row, col]`.",
        "constraints": ["No two adjacent cells are equal", "Boundary outside matrix acts as -1"],
        "observations": ["The maximum element of column `mid` is already strictly greater than its top and bottom neighbors.", "Comparing it with left and right determines which half-grid must contain a peak."],
        "examples": [{"input": "[[5,10,8],[4,25,7],[3,9,6]]", "output": "[1, 1]", "explanation": "25 > 10, 9, 4, 7."}],
        "intuition": [
            "Checking every cell takes O(N * M). Binary search columns `[0..M-1]` instead.",
            "In column `mid`, pick the row `r` with the column maximum `mat[r][mid]`. Since it already beats top and bottom, if it also beats left and right it's a 2D peak! Otherwise step toward the larger horizontal neighbor."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Binary Search on Columns", "classification": "optimal", "sourceType": "source",
                "intuition": "Find the global max of middle column `mid`, compare with left/right neighbors, and halve columns.",
                "correctnessExplanation": "Moving to the larger neighbor guarantees reaching a local maximum that cannot drop below `mat[r][mid]`, so a peak exists in that half.",
                "algorithmSteps": ["low = 0, high = m - 1.", "Find row of max element in column mid.", "Compare with left/right; return if peak, else move toward larger side."],
                "cppCode": extract_fn(code97_opt), "executableCppCode": code97_opt,
                "expectedOutput": "1 1\n2 2",
                "codeExplanation": ["Uses `INT_MIN` for out-of-bounds horizontal neighbors (safe even if matrix contains -1)."],
                "stlUsed": [],
                "timeComplexity": "O(N log M)", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(N log M)"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "O(log M) column probes, each scanning N rows.",
                "advantages": ["Faster than O(N * M) scan, O(1) space."], "limitations": ["Requires adjacent cells to be distinct."],
                "dryRuns": [make_trace("p97-a1-d1", "mat=[[1,2,3],[6,5,4],[7,8,9]]", ["low", "high", "mid", "maxRow", "val", "Decision"], [
                    [0, 2, 1, 2, 8, "left=7, right=9 -> right > 8 -> low=2"],
                    [2, 2, 2, 2, 9, "left=8, right=-inf -> peak [2, 2]"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-97-1", "name": "Default", "input": "", "expectedOutput": "1 1\n2 2", "category": "normal"}], "verificationStatus": "tested",
            }
        ],
        "comparison": [
            {"approach": "Optimal", "technique": "BS on Columns", "time": "O(N log M)", "space": "O(1)", "advantage": "O(N log M) vs O(N*M)", "limitation": "Assumes distinct adjacent values"},
        ],
        "keyTakeaway": "Take the max of column `mid` so vertical checks pass automatically, then binary search horizontally.",
        "patternClues": "Find any 2D local peak in O(N log M).",
        "edgeCases": ["Single row / single column", "Peak on matrix border", "Empty matrix"],
        "commonMistakes": ["Picking an arbitrary cell in column mid instead of the column maximum (breaks the vertical invariant!)"],
        "interviewTips": ["Always pick the column MAXIMUM — explain that this automatically satisfies top/bottom checks and prevents cycling."],
        "stlFunctions": [],
        "quickRevision": {
            "pattern": "2D Binary Search on Columns",
            "oneLineStatement": "Find a 2D peak strictly greater than 4 neighbors in O(N log M).",
            "keyObservation": "Column max already beats top & bottom; only check left & right.",
            "bestApproach": "Binary Search on Columns",
            "shortAlgorithm": "mid=(lo+hi)/2 -> r=argmax(col mid) -> compare left/right -> move toward larger",
            "importantCode": extract_fn(code97_opt),
            "timeComplexity": "O(N log M)",
            "spaceComplexity": "O(1)",
            "edgeCases": ["Border cells", "1x1 matrix", "Empty matrix"],
            "commonMistake": "Not taking the maximum element of the middle column.",
            "oneLineTakeaway": "Column max eliminates vertical neighbors; binary search toward larger horizontal neighbor.",
        },
        "relatedProblems": [79, 98],
        "corrections": ["Added empty-matrix guard and overflow-safe midpoint."],
    })

    # ---------------- #98 Median of Row-Wise Sorted Matrix ----------------
    code98_brute = INC + """int medianBrute(const vector<vector<int>>& mat) {
    vector<int> all;
    for (const auto& r : mat)
        for (int x : r) all.push_back(x);
    if (all.empty()) return 0;
    sort(all.begin(), all.end());
    return all[all.size() / 2];
}

int main() {
    cout << medianBrute({{1, 4, 9}, {2, 5, 6}, {3, 8, 7}}) << "\\n";
    cout << medianBrute({{1, 3, 5}, {2, 6, 9}, {3, 6, 9}}) << "\\n";
    return 0;
}"""
    code98_opt = INC + """int findMedian(const vector<vector<int>>& mat) {
    if (mat.empty() || mat[0].empty()) return 0;
    int rows = (int)mat.size(), cols = (int)mat[0].size();
    int low = mat[0][0], high = mat[0][cols - 1];
    for (int i = 1; i < rows; i++) {
        low = min(low, mat[i][0]);
        high = max(high, mat[i][cols - 1]);
    }
    int required = (rows * cols + 1) / 2;
    while (low < high) {
        int mid = low + (high - low) / 2;
        int count = 0;
        for (int i = 0; i < rows; i++) {
            count += (int)(upper_bound(mat[i].begin(), mat[i].end(), mid) - mat[i].begin());
        }
        if (count < required) low = mid + 1;
        else high = mid;
    }
    return low;
}

int main() {
    cout << findMedian({{1, 3, 5}, {2, 6, 9}, {3, 6, 9}}) << "\\n";
    cout << findMedian({{1, 3, 8}, {2, 3, 4}, {1, 2, 5}}) << "\\n";
    return 0;
}"""
    update_problem(98, {
        "subtopic": "Binary Search on Value Space",
        "patterns": ["Binary Search on Answer", "Upper Bound"],
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": "Given an `M x N` matrix with odd `M * N` where every row is sorted ascending, find the **median** of all elements in the matrix without extra `O(M * N)` space.",
        "whatToCalculate": "The `(M * N) / 2`-th (0-indexed) smallest element in the matrix.",
        "inputFormat": "Row-sorted matrix `mat` with odd total cell count.",
        "outputFormat": "Integer median value.",
        "constraints": ["Each row is sorted ascending", "Total elements `M * N` is odd"],
        "observations": ["Median `x` is the **smallest value** for which at least `(M * N + 1) / 2` elements in the matrix are `<= x`.", "Because rows are sorted, `upper_bound(row, mid) - row.begin()` counts elements `<= mid` in `O(log N)` per row."],
        "examples": [{"input": "[[1,3,5],[2,6,9],[3,6,9]]", "output": "5", "explanation": "Sorted: [1,2,3,3,5,6,6,9,9] -> median is 5."}],
        "intuition": [
            "Flattening and sorting takes `O(MN log(MN))` time and `O(MN)` extra space.",
            "Instead, binary search the **value range** `[minFirstCol, maxLastCol]`. For any guess `mid`, count how many elements are `<= mid` using `upper_bound` on each row; find the smallest value with count `>= (MN + 1) / 2`."
        ],
        "approaches": [
            {
                "id": "a1", "name": "Flatten and Sort", "classification": "brute", "sourceType": "source",
                "intuition": "Collect all elements into a 1D vector, sort, and take middle element.",
                "correctnessExplanation": "Direct definition of median.",
                "algorithmSteps": ["Push all elements into 1D array.", "Sort array.", "Return arr[arr.size()/2]."],
                "cppCode": extract_fn(code98_brute), "executableCppCode": code98_brute,
                "expectedOutput": "5\n5", "codeExplanation": [], "stlUsed": ["sort"],
                "timeComplexity": "O(M * N log(M * N))", "spaceComplexity": "O(M * N)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(MN log(MN))"}, {"caseLabel": "Auxiliary space", "complexity": "O(MN)"}],
                "complexityExplanation": "Copies and sorts all M*N elements.", "advantages": ["Simple."], "limitations": ["Uses O(M*N) extra memory."],
                "dryRuns": [make_trace("p98-a1-d1", "mat=[[1,3,5],[2,6,9],[3,6,9]]", ["Step", "Array", "Result"], [[1, "Flatten", "9 elements"], [2, "Sort", "[1,2,3,3,5,6,6,9,9]"], [3, "Index 4", "return 5"]])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-98-1", "name": "Default", "input": "", "expectedOutput": "5\n5", "category": "normal"}], "verificationStatus": "tested",
            },
            {
                "id": "a2", "name": "Binary Search on Value Space + upper_bound", "classification": "optimal", "sourceType": "source",
                "intuition": "Binary search value range [min, max] for the smallest value with count(<= mid) >= (M*N+1)/2.",
                "correctnessExplanation": "count(<= x) is monotonic; the first x reaching >= required is guaranteed to exist in the matrix.",
                "algorithmSteps": ["low = min(row[0]), high = max(row[cols-1]).", "required = (rows * cols + 1) / 2.", "While low < high: count <= mid via upper_bound; if count < required low = mid + 1 else high = mid."],
                "cppCode": extract_fn(code98_opt), "executableCppCode": code98_opt,
                "expectedOutput": "5\n3",
                "codeExplanation": ["`low + (high - low) / 2` avoids overflow on negative or large matrix values."],
                "stlUsed": ["upper_bound"],
                "timeComplexity": "O(M log N log(max - min))", "spaceComplexity": "O(1)",
                "complexityCases": [{"caseLabel": "Time", "complexity": "O(M log N log(range))"}, {"caseLabel": "Auxiliary space", "complexity": "O(1)"}],
                "complexityExplanation": "O(log(valueRange)) iterations of M row upper_bounds.",
                "advantages": ["O(1) auxiliary space."], "limitations": ["Depends logarithmically on value range."],
                "dryRuns": [make_trace("p98-a2-d1", "mat=[[1,3,5],[2,6,9],[3,6,9]], req=5", ["low", "high", "mid", "Count <= mid", "Decision"], [
                    [1, 9, 5, 5, "5 >= 5 -> high = 5"],
                    [1, 5, 3, 4, "4 < 5 -> low = 4"],
                    [4, 5, 4, 4, "4 < 5 -> low = 5"],
                    [5, 5, "-", "-", "low == high -> return 5"],
                ])],
                "visualizationType": "binary-search", "testCases": [{"id": "tc-98-2", "name": "Default", "input": "", "expectedOutput": "5\n3", "category": "normal"}], "verificationStatus": "tested",
            },
        ],
        "comparison": [
            {"approach": "Brute Force", "technique": "Flatten & Sort", "time": "O(MN log(MN))", "space": "O(MN)", "advantage": "Trivial", "limitation": "O(MN) extra space"},
            {"approach": "Optimal", "technique": "BS on Value Space", "time": "O(M log N log(range))", "space": "O(1)", "advantage": "O(1) space", "limitation": "Depends on value range"},
        ],
        "keyTakeaway": "Median is the smallest value `x` with at least `(M*N + 1)/2` elements `<= x`, counted per row via `upper_bound`.",
        "patternClues": "Median of row-sorted matrix in O(1) space.",
        "edgeCases": ["Duplicate values equal to median", "1x1 matrix", "Negative matrix entries (use `low + (high - low) / 2`)"],
        "commonMistakes": ["Using `lower_bound` instead of `upper_bound` (misses elements equal to `mid`)", "Using `(low + high) / 2` with negative numbers"],
        "interviewTips": ["Explain why `low` is guaranteed to be an element actually present in the matrix at termination."],
        "stlFunctions": ["upper_bound", "sort"],
        "quickRevision": {
            "pattern": "Binary Search on Value Space",
            "oneLineStatement": "Find median of row-sorted odd-size matrix in O(1) space.",
            "keyObservation": "Count <= mid per row via upper_bound; find smallest value with count >= (MN+1)/2.",
            "bestApproach": "BS on [min, max] + row upper_bound",
            "shortAlgorithm": "while (low < high) { count = sum upper_bound(mid); if (count < req) low=mid+1; else high=mid; }",
            "importantCode": extract_fn(code98_opt),
            "timeComplexity": "O(M log N log(range))",
            "spaceComplexity": "O(1)",
            "edgeCases": ["Duplicate medians", "Negative numbers", "Empty matrix guard"],
            "commonMistake": "Using lower_bound instead of upper_bound.",
            "oneLineTakeaway": "Value-space BS + row upper_bound finds matrix median in O(1) space.",
        },
        "relatedProblems": [92, 95],
        "corrections": ["Note: source Example 1 prints `[3, 8, 7]` in row 3 (unsorted typo in source diagram; brute force still sorts it). Added empty-matrix guard and overflow-safe midpoint."],
    })


if __name__ == "__main__":
    build_bs_problems()
    # Sync inventory.json and CONTENT_PROGRESS.json
    inv = json.loads((CONTENT_DIR / "inventory.json").read_text(encoding="utf-8"))
    for entry in inv:
        if 87 <= entry["id"] <= 98:
            doc = json.loads((PROBLEMS_DIR / f"p{entry['id']:03d}.json").read_text(encoding="utf-8"))
            entry["contentStatus"] = doc["contentStatus"]
            entry["verificationStatus"] = doc["verificationStatus"]
            entry["approachesCount"] = len(doc["approaches"])
            entry["patterns"] = doc["patterns"]
            entry["subtopic"] = doc["subtopic"]
            entry["oneLineTakeaway"] = doc["quickRevision"]["oneLineTakeaway"]
    (CONTENT_DIR / "inventory.json").write_text(json.dumps(inv, indent=2, ensure_ascii=False), encoding="utf-8")

    # Update CONTENT_PROGRESS.json
    topics = json.loads((CONTENT_DIR / "topics.json").read_text(encoding="utf-8"))
    prog = {
        "schemaVersion": 1,
        "lastUpdated": "2026-12-01",
        "totalEntries": len(inv),
        "migratedEntries": sum(1 for e in inv if e["contentStatus"] == "migrated"),
        "newlyCreatedEntries": sum(1 for e in inv if e["contentStatus"] in ("created", "reviewed", "verified")),
        "verifiedEntries": sum(1 for e in inv if e["verificationStatus"] == "tested"),
        "pendingEntries": sum(1 for e in inv if e["contentStatus"] == "pending"),
        "nextPendingId": 99,
        "nextPendingTitle": "1. Remove Outermost Parentheses (Strings)",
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
    print("Generated and synced Binary Search #87-#98! Next pending:", prog["nextPendingId"], prog["nextPendingTitle"])
