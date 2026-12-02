from dsa_gen_helpers import INC, ap_obj, make_trace, std_problem


def build_rec_part1():
    # #152 Recursive Implementation of atoi()
    c152 = INC + """int solveAtoi(const string& s, int idx, long long num, int sign) {
    if (idx >= (int)s.size() || !isdigit((unsigned char)s[idx])) {
        return (int)(sign * num);
    }
    num = num * 10 + (s[idx] - '0');
    long long signedVal = sign * num;
    if (signedVal <= INT_MIN) return INT_MIN;
    if (signedVal >= INT_MAX) return INT_MAX;
    return solveAtoi(s, idx + 1, num, sign);
}

int myAtoi(const string& s) {
    int n = (int)s.size(), i = 0;
    while (i < n && s[i] == ' ') i++;
    int sign = 1;
    if (i < n && (s[i] == '+' || s[i] == '-')) {
        if (s[i] == '-') sign = -1;
        i++;
    }
    return solveAtoi(s, i, 0, sign);
}

int main() {
    cout << myAtoi(" -12345") << "\\n";
    cout << myAtoi("4193 with words") << "\\n";
    cout << myAtoi("-91283472332") << "\\n";
    return 0;
}"""
    std_problem(
        152, "Recursive Fundamentals", ["Tail Recursion + State Carry"],
        "Convert a string `s` (leading spaces, optional `+`/`-`, digits, trailing characters) into a 32-bit signed integer clamped to `[INT_MIN, INT_MAX]` using recursion.",
        "String `s`.", "Clamped 32-bit signed integer.",
        ["Clamp early BEFORE `long long num` can overflow on strings with >18 digits", "Cast `s[idx]` to `unsigned char` before calling `std::isdigit`"],
        "`\" -12345\"` -> `-12345`; `\"4193 with words\"` -> `4193`; `\"-91283472332\"` -> `-2147483648`.",
        ["Iteratively strip leading whitespace and optional sign, then recurse index-by-index carrying `(num, sign)` until hitting end-of-string or non-digit, returning early if clamped to `INT_MIN`/`INT_MAX`."],
        [ap_obj("a1", "Recursive Digit Accumulator with Overflow Clamp", "optimal", True, "Skip spaces/sign once, then recurse with `num = num * 10 + digit` checking 32-bit bounds at each step.",
                "Clamping as soon as `sign * num` reaches `INT_MIN` or `INT_MAX` guarantees `num` never overflows `long long`.",
                ["Advance `i` past leading `' '`.", "Parse optional `'+'`/`'-'` sign.", "Recurse `solveAtoi(s, i, 0, sign)` stopping on non-digit or bound breach."],
                c152, "-12345\n4193\n-2147483648",
                make_trace("p152-d1", "s = \" -12345\"", ["idx", "char", "num", "signedVal"], [
                    [2, "'1'", 1, -1], [3, "'2'", 12, -12], [6, "'5'", 12345, -12345],
                ]), "O(N)", "O(N) recursion stack", "Each character processed once.", "Uses O(N) stack depth vs O(1) iterative loop.", vis="recursion")],
        "Parse leading spaces and sign, accumulate `num * 10 + d` recursively, and clamp immediately on 32-bit overflow.",
        "Recursive string-to-integer (`atoi`) conversion.",
        ["Passing `char` directly into `isdigit(char)` (UB on negative `char` values) or multiplying >18 digits without early clamp."],
        ["All spaces / empty string -> 0", "\"+0 123\" -> 0", "Overflow positive & negative"],
        "Mention why early clamping stops at ~10 digits and prevents even `long long` overflow.",
        "Skip spaces/sign -> recursive digit accumulation + early 32-bit clamp.",
        ["Cast `(unsigned char)s[idx]` for `isdigit` and used `<climits>` `INT_MIN`/`INT_MAX` cleanly."], [153]
    )

    # #153 Implement Pow(x, n) | X raised to the power N
    c153_b = INC + """double myPowBrute(double x, int n) {
    if (n == 0) return 1.0;
    long long exp = n;
    if (exp < 0) { x = 1.0 / x; exp = -exp; }
    double ans = 1.0;
    for (long long i = 0; i < exp; i++) ans *= x;
    return ans;
}

int main() {
    cout << myPowBrute(2.0, 10) << "\\n";
    cout << myPowBrute(2.0, -2) << "\\n";
    return 0;
}"""
    c153_o = INC + """double fastPow(double x, long long n) {
    if (n == 0) return 1.0;
    double half = fastPow(x, n / 2);
    if (n % 2 == 0) return half * half;
    return half * half * x;
}

double myPow(double x, int n) {
    long long exp = n;
    if (exp < 0) return 1.0 / fastPow(x, -exp);
    return fastPow(x, exp);
}

int main() {
    cout << myPow(2.0, 10) << "\\n";
    cout << myPow(2.0, -2) << "\\n";
    cout << myPow(1.0, INT_MIN) << "\\n";
    return 0;
}"""
    std_problem(
        153, "Mathematical Recursion", ["Binary Exponentiation"],
        "Compute `x^n` (double `x` raised to 32-bit signed integer `n`) in `O(log |n|)` time.",
        "Double `x` and 32-bit integer `n`.", "Double result `x^n`.",
        ["Negating `n = INT_MIN` (`-2147483648`) overflows 32-bit signed `int` — promote `long long exp = n;` BEFORE `-exp`!", "Note iterative binary exponentiation reduces space from `O(log n)` stack to `O(1)`"],
        "`2.0^10 = 1024`, `2.0^-2 = 0.25`.",
        ["Using `x^n = (x^(n/2))^2` (times `x` when `n` is odd) halves the exponent every step, shrinking 2 billion multiplications down to 31."],
        [
            ap_obj("a1", "Linear Multiplication", "brute", True, "Multiply `x` by itself `|n|` times after inverting `x` for negative exponents.",
                   "Direct definition of integer power.",
                   ["Convert `exp = n` to `long long`.", "If `exp < 0`, `x = 1/x`, `exp = -exp`.", "Loop `exp` times."],
                   c153_b, "1024\n0.25",
                   make_trace("p153-a1-d1", "x=2, n=4", ["step", "ans"], [[1, 2], [2, 4], [3, 8], [4, 16]]),
                   "O(|n|)", "O(1)", "Runs `|n|` iterations.", "TLE when `|n| ~ 2^31 - 1`.", vis="recursion"),
            ap_obj("a2", "Recursive Binary Exponentiation", "optimal", True, "Promote `exp = n` to `long long`, invert result if `exp < 0`, and compute `half * half * (odd ? x : 1)`.",
                   "Halving `n` yields recurrence `T(n) = T(n/2) + O(1) = O(log n)`.",
                   ["Cast `long long exp = n`.", "Base `n == 0 -> 1.0`.", "Compute `half = fastPow(x, n / 2)` and square (multiply `x` if odd)."],
                   c153_o, "1024\n0.25\n1",
                   make_trace("p153-a2-d1", "x=2, n=10", ["Call", "n%2", "Returned"], [
                       ["pow(2,1)=2", "odd", 2], ["pow(2,2)=4", "even", 4], ["pow(2,5)=32", "odd", "4*4*2=32"], ["pow(2,10)", "even", "32*32=1024"],
                   ]), "O(log |n|)", "O(log |n|) stack", "31 recursive halvings maximum for 32-bit `n`.", "O(log n) recursion stack (iterative loop achieves O(1) space).", vis="recursion"),
        ],
        "Promote `n` to `long long` (to handle `INT_MIN`) and square-and-multiply via `n / 2` in O(log n).",
        "Compute `x^n` or modular power for large exponents.",
        ["Writing `n = -n` on `int n = INT_MIN` -> signed integer overflow UB!"],
        ["n == 0 -> 1.0", "n == INT_MIN", "x == 0.0 (n > 0)", "Negative exponent"],
        "Always point out the `INT_MIN` cast (`long long exp = n`) — it is the #1 hidden trap on LeetCode 50!",
        "Promote `n` to `long long`, halve exponent recursively (`half * half * (n&1 ? x : 1)`).",
        [], [154]
    )

    # #154 Count Good Numbers
    c154 = INC + """static const long long MOD = 1000000007LL;

long long modPow(long long base, long long exp) {
    long long res = 1;
    base %= MOD;
    while (exp > 0) {
        if (exp & 1LL) res = (res * base) % MOD;
        base = (base * base) % MOD;
        exp >>= 1LL;
    }
    return res;
}

long long countGoodNumbers(long long n) {
    long long evenCount = (n + 1) / 2;
    long long oddCount = n / 2;
    return (modPow(5, evenCount) * modPow(4, oddCount)) % MOD;
}

int main() {
    cout << countGoodNumbers(1) << "\\n";
    cout << countGoodNumbers(2) << "\\n";
    cout << countGoodNumbers(4) << "\\n";
    cout << countGoodNumbers(50) << "\\n";
    return 0;
}"""
    std_problem(
        154, "Mathematical Recursion", ["Modular Binary Exponentiation", "Combinatorics"],
        "Count the number of digit strings of length `n` (modulo `10^9 + 7`) where 0-based even indices hold even digits (`{0,2,4,6,8}`, 5 choices) and odd indices hold prime digits (`{2,3,5,7}`, 4 choices).",
        "Long integer `n` (`1 <= n <= 10^15`).", "Count modulo `10^9 + 7`.",
        ["Number of even indices = `(n + 1) / 2`, odd indices = `n / 2`", "Take `% MOD` after every multiplication to prevent 64-bit overflow"],
        "`n = 1 -> 5`, `n = 2 -> 20`, `n = 4 -> 400`, `n = 50 -> 564908303`.",
        ["Indices are independent! Multiply `5^((n+1)/2) * 4^(n/2) (mod 10^9+7)` using modular binary exponentiation since `n` can reach `10^15`."],
        [ap_obj("a1", "Modular Binary Exponentiation", "optimal", True, "Compute `(modPow(5, (n+1)/2) * modPow(4, n/2)) % MOD` in O(log n).",
                "Independent digit choices multiply cleanly and modular exponentiation evaluates powers of size 10^15 in <= 50 steps.",
                ["Compute `evenCount = (n + 1) / 2` and `oddCount = n / 2`.", "Compute `modPow(5, evenCount)` and `modPow(4, oddCount)`.", "Multiply modulo `1000000007`."],
                c154, "5\n20\n400\n564908303",
                make_trace("p154-d1", "n = 4", ["Position Type", "Count", "Choices^Count", "Product % MOD"], [
                    ["Even (0, 2)", "(4+1)/2 = 2", "5^2 = 25", 25],
                    ["Odd (1, 3)", "4/2 = 2", "4^2 = 16", "25 * 16 = 400"],
                ]), "O(log n)", "O(1)", "Iterative binary exponentiation takes O(log n) multiplications.", "Iterative `modPow` avoids recursion overhead completely.", vis="recursion")],
        "There are `(n+1)/2` even indices (5 choices) and `n/2` odd indices (4 choices) -> `5^even * 4^odd % MOD`.",
        "Combinatorics product with large exponent modulo `10^9 + 7`.",
        ["Using `pow(5, n)` floating point (loses precision for n > 20!) or overflowing 64-bit `long long` without `% MOD`."],
        ["n == 1 -> 5", "n ~ 10^15 (requires `long long` exponent)"],
        "Explain why `std::pow` fails both precision and modulo requirements for `n <= 10^15`.",
        "`(modPow(5, (n+1)/2) * modPow(4, n/2)) % MOD` in O(log n), O(1).",
        [], [153]
    )

    # #155 Sort a Stack (Using Recursion)
    c155 = INC + """void insertSortedDesc(stack<int>& s, int x) {
    if (s.empty() || s.top() <= x) {
        s.push(x);
        return;
    }
    int temp = s.top();
    s.pop();
    insertSortedDesc(s, x);
    s.push(temp);
}

void sortStack(stack<int>& s) {
    if (s.empty()) return;
    int temp = s.top();
    s.pop();
    sortStack(s);
    insertSortedDesc(s, temp);
}

int main() {
    stack<int> s;
    for (int x : {4, 1, 3, 2}) s.push(x);
    sortStack(s);
    while (!s.empty()) { cout << s.top() << " "; s.pop(); }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        155, "Recursive Stack Manipulation", ["Recursive Insertion Sort"],
        "Sort a stack of integers in descending order from top to bottom (largest element on top) using only recursion and stack operations (no loops or auxiliary containers).",
        "Stack of integers.", "Sorted stack (top -> bottom descending).",
        ["Two recursive functions: `sortStack` unwinds elements off, `insertSortedDesc` inserts each into sorted position"],
        "Bottom->Top `[4, 1, 3, 2]` -> Top->Bottom `4 3 2 1`.",
        ["Pop top element, recursively sort the smaller stack, then recursively insert the held element into the sorted stack by temporarily popping any elements larger than it."],
        [ap_obj("a1", "Recursive Pop + Sorted Re-Insertion", "optimal", True, "Empty the stack via recursion and re-insert each element at its sorted spot.",
                "Inductively, `sortStack` sorts the `(N-1)` sub-stack and `insertSortedDesc` restores the sorted invariant.",
                ["Base: if stack empty return.", "Pop `temp`, call `sortStack(s)`.", "Call `insertSortedDesc(s, temp)` pushing `temp` when `s.empty() || s.top() <= temp`."],
                c155, "4 3 2 1",
                make_trace("p155-d1", "stack [4,1,3,2]", ["Stage", "Stack (top->bot)", "Held"], [
                    ["Sort [4]", "4", "1"], ["Insert 1", "4, 1", "-"], ["Insert 3", "4, 3, 1", "temporarily popped 1"], ["Insert 2", "4, 3, 2, 1", "final top->bot"],
                ]), "O(N^2)", "O(N) call stack", "Each of N insertions may pop/push up to N items.", "Quadratic time and linear call stack depth.", stl=["stack"], vis="recursion")],
        "Inductively sort `N - 1` items first, then use a helper recursion to insert the top element at its sorted depth.",
        "Sort a stack purely with recursion.",
        ["Confusing ascending vs descending stack top (`s.top() <= x` puts largest on top; `>=` puts smallest on top)."],
        ["Empty stack", "1 element", "Already sorted / reverse sorted"],
        "State the exact condition for top ordering (`<=` for descending top-to-bottom, `>=` for ascending).",
        "`sortStack` pops + recurses + calls recursive sorted insert: O(N^2) time, O(N) stack.",
        [], [156]
    )

    # #156 Reverse a Stack Using Recursion
    c156 = INC + """void insertAtBottom(stack<int>& st, int val) {
    if (st.empty()) {
        st.push(val);
        return;
    }
    int topVal = st.top();
    st.pop();
    insertAtBottom(st, val);
    st.push(topVal);
}

void reverseStack(stack<int>& st) {
    if (st.empty()) return;
    int topVal = st.top();
    st.pop();
    reverseStack(st);
    insertAtBottom(st, topVal);
}

int main() {
    stack<int> st;
    for (int x : {4, 1, 3, 2}) st.push(x); // top is 2
    reverseStack(st);
    while (!st.empty()) { cout << st.top() << " "; st.pop(); }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        156, "Recursive Stack Manipulation", ["Insert at Bottom Recursion"],
        "Reverse a stack of integers in-place using only recursion (no loops or auxiliary data structures).",
        "Stack `st`.", "Reversed stack.",
        ["`insertAtBottom` pops all elements recursively, pushes `val` onto empty base, then restores popped items above it"],
        "Bottom->Top `{4, 1, 3, 2}` (top `2`) -> reversed Top->Bottom `4 1 3 2`.",
        ["Pop the top element, recursively reverse the remaining `(N - 1)` elements, then push the held element onto the very bottom via a second recursive helper `insertAtBottom`."],
        [ap_obj("a1", "Recursive `reverseStack` + `insertAtBottom`", "optimal", True, "Reverse remaining stack recursively, then tuck original top element to the bottom.",
                "Putting the former top element below the reversed `(N-1)` elements produces exact full reversal.",
                ["If `st.empty()` return.", "Pop `topVal`, call `reverseStack(st)`.", "Call `insertAtBottom(st, topVal)`."],
                c156, "4 1 3 2",
                make_trace("p156-d1", "bottom->top [4, 1, 3, 2]", ["Step", "Top->Bottom"], [
                    ["Reverse [4]", "4"], ["insertAtBottom(1)", "4, 1"], ["insertAtBottom(3)", "4, 1, 3"], ["insertAtBottom(2)", "4, 1, 3, 2 (4 now on top!)"],
                ]), "O(N^2)", "O(N) call stack", "N calls to `insertAtBottom`, each O(N) depth.", "O(N^2) time without auxiliary stack.", stl=["stack"], vis="recursion")],
        "`reverseStack` holds `top`, reverses rest, and delegates to `insertAtBottom`.",
        "Reverse a stack in-place using pure recursion.",
        ["Trying to do it in one function without an `insertAtBottom` helper (simply pushes items back in same order!)."],
        ["Empty stack", "Single element"],
        "Pair this with #155 (Sort Stack) — both share the identical 'empty -> recurse -> recursive re-insert' template!",
        "Hold top, reverse remaining stack, push held item via `insertAtBottom`.",
        [], [155]
    )

    # #157 Generate All Binary Strings (No Consecutive 1s)
    c157 = INC + """void genNoConsecOnes(int n, string& curr, vector<string>& result) {
    if ((int)curr.size() == n) {
        result.push_back(curr);
        return;
    }
    curr.push_back('0');
    genNoConsecOnes(n, curr, result);
    curr.pop_back();

    if (curr.empty() || curr.back() != '1') {
        curr.push_back('1');
        genNoConsecOnes(n, curr, result);
        curr.pop_back();
    }
}

int main() {
    vector<string> res;
    string curr;
    genNoConsecOnes(3, curr, res);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        157, "Combinatorial Generation", ["Constrained Binary Branching"],
        "Generate all binary strings of length `n` in lexicographical order that contain no consecutive `'1'` characters (`\"11\"`).",
        "Integer `n >= 0`.", "Space-separated valid binary strings in lexicographical order.",
        ["Always append `'0'` first, then `'1'` only if `curr.empty() || curr.back() != '1'`", "Total valid count equals Fibonacci `F(n + 2)`!"],
        "`n = 3` -> `000 001 010 100 101` (`F(5) = 5` strings).",
        ["Exploring `'0'` before `'1'` automatically emits results in sorted lexicographical order. Pruning the `'1'` branch whenever `curr.back() == '1'` trims the recursion tree to Fibonacci size."],
        [ap_obj("a1", "Backtracking with Adjacent-'1' Pruning", "optimal", True, "Branch `'0'` unconditionally and `'1'` only when previous char is not `'1'`.",
                "Pruning prevents invalid strings from ever entering deeper levels, producing Fibonacci `F(n+2) ~ 1.618^n` leaves instead of `2^n`.",
                ["Base: if `(int)curr.size() == n`, record and return.", "Append `'0'`, recurse, pop.", "If `curr.empty() || curr.back() != '1'`, append `'1'`, recurse, pop."],
                c157, "000 001 010 100 101",
                make_trace("p157-d1", "n = 3", ["Prefix", "Allowed Next", "Generated"], [
                    ["\"\"", "'0', '1'", "-"], ["\"0\"", "'0', '1'", "000, 001, 010"], ["\"1\"", "'0' only (last=='1')", "100, 101"],
                ]), "O(F(n+2) * n) <= O(n * 2^n)", "O(n) stack + output", "Only valid Fibonacci leaves are visited; `push_back`/`pop_back` avoids string copies.", "Output size still grows exponentially with `n`.", vis="recursion")],
        "Recurse `'0'` first then `'1'` only if `curr.empty() || curr.back() != '1'` -> sorted Fibonacci count `F(n+2)`.",
        "Binary strings without consecutive 1s.",
        ["Branching `'1'` before `'0'` (breaks lexicographical order!) or copying `curr + \"0\"` at every call."],
        ["n == 0 -> [\"\"]", "n == 1 -> [\"0\", \"1\"]"],
        "Mention the Fibonacci connection: count(n) = count(n-1) [end in 0] + count(n-2) [end in 01] = F(n+2)!",
        "Try `'0'`, then try `'1'` only when previous character isn't `'1'`.",
        ["Replaced pass-by-value `curr + \"0\"` copies with in-place `push_back`/`pop_back` backtracking and `(int)` cast."], [158]
    )

    # #158 Generate Parentheses
    c158_b = INC + """bool isBalanced(const string& s) {
    int bal = 0;
    for (char c : s) {
        bal += (c == '(' ? 1 : -1);
        if (bal < 0) return false;
    }
    return bal == 0;
}

void genAllParens(string& curr, int n, vector<string>& res) {
    if ((int)curr.size() == 2 * n) {
        if (isBalanced(curr)) res.push_back(curr);
        return;
    }
    curr.push_back('('); genAllParens(curr, n, res); curr.pop_back();
    curr.push_back(')'); genAllParens(curr, n, res); curr.pop_back();
}

int main() {
    vector<string> res; string curr;
    genAllParens(curr, 3, res);
    for (const auto& s : res) cout << s << "\\n";
    return 0;
}"""
    c158_o = INC + """void backtrackParens(string& curr, int open, int close, int n, vector<string>& res) {
    if ((int)curr.size() == 2 * n) {
        res.push_back(curr);
        return;
    }
    if (open < n) {
        curr.push_back('(');
        backtrackParens(curr, open + 1, close, n, res);
        curr.pop_back();
    }
    if (close < open) {
        curr.push_back(')');
        backtrackParens(curr, open, close + 1, n, res);
        curr.pop_back();
    }
}

int main() {
    vector<string> res; string curr;
    backtrackParens(curr, 0, 0, 3, res);
    for (const auto& s : res) cout << s << "\\n";
    return 0;
}"""
    std_problem(
        158, "Combinatorial Generation", ["Open/Close Count Backtracking"],
        "Generate all well-formed parentheses combinations consisting of `n` pairs (`2n` characters).",
        "Integer `n >= 0`.", "All valid balanced parentheses strings (Catalan number `C_n`).",
        ["Invariant at every prefix: `close <= open <= n`", "Number of valid sequences equals the `n`-th Catalan number `C(2n, n) / (n + 1)`"],
        "`n = 3` -> 5 strings: `((()))`, `(()())`, `(())()`, `()(())`, `()()()`.",
        ["Instead of generating all `2^(2n)` strings and filtering valid ones, maintain `open` and `close` counts: add `'('` only if `open < n` and add `')'` only if `close < open`."],
        [
            ap_obj("a1", "Generate All `2^(2n)` Strings + Validate", "brute", True, "Form every `'('`/`')'` string of length `2n` and keep those with valid balance.",
                   "Exhaustive enumeration filtered by prefix balance >= 0.",
                   ["Generate `2^(2n)` combinations.", "Push if `isBalanced(curr)`."],
                   c158_b, "((()))\n(()())\n(())()\n()(())\n()()()",
                   make_trace("p158-a1-d1", "n = 2", ["Candidate", "Valid?"], [["(())", "Yes"], [")()(", "No (bal < 0 at step 1)"]]),
                   "O(n * 2^(2n))", "O(n) stack + output", "Explores invalid prefixes wasted.", "Exponentially slower than pruned backtracking.", vis="recursion"),
            ap_obj("a2", "Pruned `(open < n, close < open)` Backtracking", "optimal", True, "Only branch `'('` when `open < n` and `')'` when `close < open`.",
                   "Maintaining `0 <= close <= open <= n` makes every complete string valid by construction without a validator.",
                   ["Base: `(int)curr.size() == 2 * n -> res.push_back(curr)`.", "If `open < n`: push `'('`, recurse `(open+1, close)`, pop.", "If `close < open`: push `')'`, recurse `(open, close+1)`, pop."],
                   c158_o, "((()))\n(()())\n(())()\n()(())\n()()()",
                   make_trace("p158-a2-d1", "n = 2", ["curr", "open", "close", "Allowed"], [
                       ["\"(\"", 1, 0, "'(' or ')'"], ["\"((\"", 2, 0, "')' only"], ["\"(()\"", 2, 1, "')' -> \"(())\""], ["\"()\"", 1, 1, "'(' -> \"()()\""],
                   ]), "O(C_n * n) ~ O(4^n / sqrt(n))", "O(n) stack + output", "Generates strictly valid Catalan leaves.", "Exponential output size inherent to problem.", vis="recursion"),
        ],
        "Add `'('` while `open < n` and `')'` while `close < open` — never needs a separate validator.",
        "Generate all balanced parentheses of n pairs.",
        ["Writing `if (close < n)` instead of `if (close < open)` (produces invalid `\")(\"` strings!)."],
        ["n == 0 -> [\"\"]", "n == 1 -> [\"()\"]"],
        "Mention the Catalan number bound `C_n = (1/(n+1)) * binom(2n, n)` when analyzing complexity.",
        "Branch `'('` if `open < n`, `')'` if `close < open` (Catalan leaves only).",
        ["Converted string-by-value concatenation into mutable `curr.push_back`/`pop_back` backtracking."], [157]
    )

    # #159 Power Set: Print all the possible subsequences of a String
    c159_bit = INC + """vector<string> getSubseqBitmask(const string& s) {
    int n = (int)s.size();
    int total = 1 << n;
    vector<string> ans;
    for (int mask = 1; mask < total; mask++) {
        string curr;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) curr.push_back(s[i]);
        }
        ans.push_back(curr);
    }
    return ans;
}

int main() {
    for (const auto& x : getSubseqBitmask("abc")) cout << x << "\\n";
    return 0;
}"""
    c159_rec = INC + """void helperSubseq(const string& s, int idx, string& curr, vector<string>& ans) {
    if (idx == (int)s.size()) {
        if (!curr.empty()) ans.push_back(curr);
        return;
    }
    helperSubseq(s, idx + 1, curr, ans);
    curr.push_back(s[idx]);
    helperSubseq(s, idx + 1, curr, ans);
    curr.pop_back();
}

int main() {
    vector<string> ans; string curr;
    helperSubseq("abc", 0, curr, ans);
    for (const auto& x : ans) cout << x << "\\n";
    return 0;
}"""
    std_problem(
        159, "Subsequences & Pick/Not-Pick", ["Bitmask Power Set", "Include / Exclude Recursion"],
        "Generate all non-empty subsequences (the power set excluding `\"\"`, or including if required) of a string `s` of length `n`.",
        "String `s` (`n <= 20`).", "All `2^n - 1` non-empty subsequences.",
        ["Subsequences preserve relative order without needing contiguity", "Bitmask checks bits `0..n-1` iteratively; recursion explores Exclude/Include branches"],
        "`\"abc\"` -> `a`, `b`, `ab`, `c`, `ac`, `bc`, `abc` (7 non-empty subsequences).",
        ["Each of the `n` characters has 2 independent choices (include or exclude), mapping bijectively to `n`-bit masks `0..2^n - 1` or a binary recursion tree."],
        [
            ap_obj("a1", "Iterative Bitmask (`1 .. (1<<n)-1`)", "optimal", True, "Loop `mask` from `1` to `(1 << n) - 1` and collect characters whose bit `i` is set.",
                   "Every subset maps uniquely to an integer bit pattern.",
                   ["Compute `total = 1 << n`.", "For `mask = 1..total-1`, append `s[i]` whenever `mask & (1 << i)` is non-zero."],
                   c159_bit, "a\nb\nab\nc\nac\nbc\nabc",
                   make_trace("p159-a1-d1", "s = \"abc\"", ["mask (bin)", "Picked", "Subsequence"], [
                       ["1 (001)", "idx 0", "a"], ["2 (010)", "idx 1", "b"], ["3 (011)", "idx 0,1", "ab"], ["7 (111)", "idx 0,1,2", "abc"],
                   ]), "O(n * 2^n)", "O(n * 2^n) output (O(1) aux)", "Bitmask iterates all 2^n subsets without recursion stack.", "Shift `(1 << n)` overflows `int` once `n >= 31`.", vis="recursion"),
            ap_obj("a2", "Pick / Not-Pick Recursion", "optimal", True, "Recurse with `idx + 1` skipping `s[idx]` and then pushing `s[idx]`, popping on backtrack.",
                   "Binary choice per character visits all `2^n` leaves in DFS order.",
                   ["Base `idx == n`: push `curr` if non-empty.", "Call exclude `(idx + 1)`.", "Push `s[idx]`, call include `(idx + 1)`, pop `s[idx]`."],
                   c159_rec, "c\nb\nbc\na\nac\nab\nabc",
                   make_trace("p159-a2-d1", "s = \"abc\"", ["idx", "Branch", "curr"], [
                       [0, "skip a, skip b, take c", "c"], [0, "take a, skip b, skip c", "a"], [0, "take all", "abc"],
                   ]), "O(n * 2^n)", "O(n) stack + output", "Backtracking visits 2^n subsets cleanly.", "Does not sort output lexicographically unless sorted afterwards.", vis="recursion"),
        ],
        "Each element is binary-chosen (`2^n` total): either iterate masks `0..2^n-1` or recurse Pick/Not-Pick.",
        "Generate power set / all subsequences.",
        ["Overflowing `1 << n` with signed 32-bit `1` when `n >= 31` (`1ULL << n` handles larger if ever iterated, though `n > 25` is intractable anyway)."],
        ["Empty string -> no non-empty subsequences", "Bitmask vs Pick/Not-Pick ordering difference"],
        "Always ask whether empty subsequence `\"\"` should be included (`mask = 0`) or excluded (`mask = 1`).",
        "Iterate bitmasks `1..(1<<n)-1` or recurse Pick/Not-Pick with `pop_back()`.",
        [], [160, 165, 166]
    )

    # #160 What are Subsequences? (Theory + C++17 Demo)
    c160 = INC + """int main() {
    string s = "abc";
    int n = (int)s.size();
    cout << "Substrings (contiguous, n*(n+1)/2 = 6): ";
    for (int i = 0; i < n; i++)
        for (int len = 1; len <= n - i; len++)
            cout << s.substr(i, len) << " ";
    cout << "\\nNon-empty Subsequences (2^n - 1 = 7): ";
    for (int mask = 1; mask < (1 << n); mask++) {
        string sub;
        for (int i = 0; i < n; i++) if (mask & (1 << i)) sub += s[i];
        cout << sub << " ";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        160, "Subsequences & Pick/Not-Pick", ["Pick / Not-Pick Template"],
        "Understand the core difference between Substrings (contiguous, `N(N+1)/2`) and Subsequences (non-contiguous, order-preserving, `2^N`), plus the 3 classic subsequence recursion patterns (Print All, Print One, Count All).",
        "Conceptual comparison + string `\"abc\"` demo.", "All 6 substrings vs 7 non-empty subsequences.",
        ["Substrings: contiguous, `O(N^2)` count", "Subsequences: non-contiguous, order preserved, `O(2^N)` count", "Three recursion patterns: return `void` (collect all), return `bool` (stop at first valid), return `0/1` sum (count valid)"],
        "`\"abc\"` -> 6 substrings (`a ab abc b bc c`) vs 7 subsequences (`a b ab c ac bc abc`).",
        ["Mastering the 3 Pick/Not-Pick templates (Print All / Check One / Count) unlocks all backtracking and subsequence DP problems (`Subset Sum`, `LCS`, `LIS`)."],
        [ap_obj("a1", "Substring vs Subsequence Comparison Demo", "neutral", True, "Compare `O(N^2)` contiguous slices against `O(2^N)` bitmask/recursive subsequences.",
                "Demonstrates exact enumeration counts and order preservation.",
                ["Enumerate all `(i, len)` substrings.", "Enumerate all `(1..2^n-1)` bitmasks for subsequences."],
                c160, "Substrings (contiguous, n*(n+1)/2 = 6): a ab abc b bc c \nNon-empty Subsequences (2^n - 1 = 7): a b ab c ac bc abc ",
                make_trace("p160-d1", "s = \"abc\"", ["Concept", "Count Formula", "\"ac\" valid?"], [
                    ["Substring", "n*(n+1)/2 = 6", "No (not contiguous)"],
                    ["Subsequence", "2^n - 1 = 7 non-empty", "Yes (preserves a before c)"],
                ]), "O(n * 2^n)", "O(1) aux", "Comparison demo for small `n`.", "Subsequences grow exponentially.", vis="recursion")],
        "Substrings = contiguous `N(N+1)/2`; Subsequences = pick/not-pick `2^N`; use `bool` return to exit early on 1st match, `int` return `l + r` to count.",
        "Foundational subsequence vs substring vs subset theory.",
        ["Using `void` global collection when asked for *any one* match (keep going -> slower than `if (solve()) return true`)."],
        ["Empty subsequence (`sum == 0` corner case)", "Non-contiguous vs contiguous"],
        "Memorize Striver's 3-pattern rule: ALL -> void/list; ANY ONE -> bool short-circuit; COUNT -> return `take + notTake`.",
        "Substrings = N(N+1)/2 contiguous; Subsequences = 2^N pick/not-pick.",
        ["Added verified C++17 comparison demo contrasting substrings vs subsequences for conceptual theory entry."], [159, 161, 162], kind="theory"
    )

    # #161 Count all subsequences with sum K
    c161 = INC + """int countSubseqHelper(int idx, int sum, int pickedCount, const vector<int>& nums) {
    if (idx == (int)nums.size()) {
        return (sum == 0 && pickedCount > 0) ? 1 : 0;
    }
    int take = countSubseqHelper(idx + 1, sum - nums[idx], pickedCount + 1, nums);
    int notTake = countSubseqHelper(idx + 1, sum, pickedCount, nums);
    return take + notTake;
}

int countSubsequencesWithSumK(const vector<int>& nums, int k) {
    return countSubseqHelper(0, k, 0, nums);
}

int main() {
    cout << countSubsequencesWithSumK({4, 9, 2, 5, 1}, 10) << "\\n";
    cout << countSubsequencesWithSumK({4, 2, 10, 5, 1, 3}, 5) << "\\n";
    cout << countSubsequencesWithSumK({0, 5}, 5) << "\\n"; // Zero element check!
    return 0;
}"""
    std_problem(
        161, "Subsequences & Pick/Not-Pick", ["Count Pattern (Pick + Not-Pick)"],
        "Count all **non-empty** subsequences of integer array `nums` whose elements sum to `k`.",
        "Integer array `nums` and integer target `k`.", "Number of non-empty subsequences with sum `k`.",
        ["Must traverse all the way to `idx == n` when zeros or negative values can appear (so `[0, 5]` counts both `{5}` and `{0, 5}`!)", "Check `pickedCount > 0` at leaf so `k = 0` doesn't falsely count the empty subsequence `{}`"],
        "`[4,9,2,5,1], k=10` -> `2`; `[4,2,10,5,1,3], k=5` -> `3`; `[0,5], k=5` -> `2`.",
        ["Follow Striver's COUNT template (`return take + notTake`). Evaluating at `idx == n` with `pickedCount > 0` safely handles zeros, negative numbers, and `k = 0` without early-return bugs."],
        [ap_obj("a1", "Full-Depth Pick/Not-Pick Count Recursion", "optimal", True, "Branch include (`sum - nums[idx]`) + exclude (`sum`), counting leaves with `sum == 0 && pickedCount > 0`.",
                "Waiting until `idx == n` ensures suffixes containing `0` or cancelling `+/-` values aren't dropped early.",
                ["Base `idx == n`: return `(sum == 0 && pickedCount > 0) ? 1 : 0`.", "Return `solve(idx + 1, sum - nums[idx], picked+1) + solve(idx + 1, sum, picked)`."],
                c161, "2\n3\n2",
                make_trace("p161-d1", "nums=[0, 5], k=5", ["idx", "Choice", "sum rem", "Leaf Count"], [
                    [0, "skip 0 -> take 5", "5 -> 0", "1 ({5})"],
                    [0, "take 0 -> take 5", "5 -> 0", "1 ({0,5}) -> total 2"],
                ]), "O(2^N)", "O(N) recursion stack", "Explores binary decision tree of height N.", "Exponential without DP memoization (when sums are bounded non-negative).", vis="recursion")],
        "Evaluate `(sum == 0 && pickedCount > 0)` at `idx == n` and return `take + notTake`.",
        "Count subsequences matching a target sum.",
        ["Returning `1` immediately when `sum == 0` mid-recursion: fails on `{0, 5}, k = 5` (misses `{0, 5}`), fails on negatives, and falsely counts empty `{}` when `k == 0`!"],
        ["Contains `0` (`{0, 5}, k = 5 -> 2`)", "`k == 0` -> must ignore empty `{}`", "Negative numbers"],
        "Mention when pruning `if (sum < 0) return 0` is safe (ONLY when all `nums[i] > 0`) vs when DP memoization applies.",
        "Leaf check `(sum == 0 && pickedCount > 0)` + `return take + notTake`.",
        ["Fixed source early-return bug (`if (sum == 0) return 1;` mid-tree missed `0`/negative suffixes and miscounted `k == 0`) by checking at leaf with `pickedCount > 0`."], [160, 162]
    )

    # #162 Check if there exists a subsequence with sum K
    c162 = INC + """bool existsSubseqHelper(int idx, int sum, int pickedCount, const vector<int>& nums) {
    if (idx == (int)nums.size()) {
        return sum == 0 && pickedCount > 0;
    }
    if (existsSubseqHelper(idx + 1, sum - nums[idx], pickedCount + 1, nums)) return true;
    return existsSubseqHelper(idx + 1, sum, pickedCount, nums);
}

bool checkSubsequenceSum(const vector<int>& nums, int k) {
    return existsSubseqHelper(0, k, 0, nums);
}

int main() {
    cout << boolalpha << checkSubsequenceSum({1, 2, 3, 4, 5}, 8) << "\\n";
    cout << boolalpha << checkSubsequenceSum({4, 3, 9, 2}, 10) << "\\n";
    cout << boolalpha << checkSubsequenceSum({1, 2}, 0) << "\\n";
    return 0;
}"""
    std_problem(
        162, "Subsequences & Pick/Not-Pick", ["Boolean Short-Circuit Recursion"],
        "Determine whether there exists at least one **non-empty** subsequence of `nums` whose elements sum to `k`.",
        "Integer array `nums` and integer `k`.", "`true` if a non-empty matching subsequence exists, else `false`.",
        ["Return `true` immediately as soon as the first branch finds a valid non-empty subsequence (`||` short-circuit)", "Check `pickedCount > 0` at leaf so `k = 0` on strictly non-zero arrays properly returns `false`"],
        "`[1,2,3,4,5], k=8` -> `true`; `[4,3,9,2], k=10` -> `false`; `[1,2], k=0` -> `false`.",
        ["Follow Striver's ANY-ONE (`bool`) template: recurse pick first, and only explore not-pick if pick returned `false`."],
        [ap_obj("a1", "Boolean Short-Circuit Pick/Not-Pick", "optimal", True, "Return `true` on the very first leaf where `sum == 0 && pickedCount > 0`.",
                "`||` short-circuits all remaining recursion branches immediately once a solution is found.",
                ["Base `idx == n`: return `sum == 0 && pickedCount > 0`.", "If take branch returns `true`, return `true` immediately; else return notTake branch."],
                c162, "true\nfalse\nfalse",
                make_trace("p162-d1", "[1,2,3], k=5", ["Path", "Leaf sum", "Action"], [
                    ["+1 +2 +3", "-1", "false"], ["+1 +2 (skip 3)", "2 != 0", "false"], ["(skip 1) +2 +3", "0 (picked=2)", "true -> stop entire search!"],
                ]), "O(2^N) worst, early exit on hit", "O(N) stack", "Short-circuits as soon as any match is found.", "Use 1D/2D Subset Sum DP when `N > 25`.", vis="recursion")],
        "Use `if (pick()) return true; return notPick();` short-circuit with `pickedCount > 0` at leaf.",
        "Check existence of a subsequence summing to K.",
        ["Source base `if (sum == 0) return true;` without `pickedCount > 0` wrongly returned `true` for `{1, 2}, k = 0`!"],
        ["k == 0 with non-zero array -> false", "k == 0 with `0` in array -> true", "No match -> false"],
        "Contrast #161 (count all: must visit both branches) vs #162 (check one: return `true` immediately).",
        "Short-circuit `||` recursion checking `sum == 0 && pickedCount > 0` at leaf.",
        ["Fixed `k == 0` empty-subsequence bug by tracking `pickedCount > 0` at leaf."], [160, 161]
    )

    # #163 Combination Sum - I
    c163 = INC + """void findComb1(int idx, int target, const vector<int>& arr, vector<int>& ds, vector<vector<int>>& ans) {
    if (target == 0) {
        ans.push_back(ds);
        return;
    }
    if (idx == (int)arr.size()) return;
    if (arr[idx] <= target) {
        ds.push_back(arr[idx]);
        findComb1(idx, target - arr[idx], arr, ds, ans); // Stay at idx (unlimited reuse)
        ds.pop_back();
    }
    findComb1(idx + 1, target, arr, ds, ans);
}

vector<vector<int>> combinationSum(const vector<int>& candidates, int target) {
    vector<vector<int>> ans;
    vector<int> ds;
    findComb1(0, target, candidates, ds, ans);
    return ans;
}

int main() {
    auto res = combinationSum({2, 3, 6, 7}, 7);
    for (auto& comb : res) {
        cout << "[";
        for (size_t i = 0; i < comb.size(); i++) cout << (i ? "," : "") << comb[i];
        cout << "]\\n";
    }
    return 0;
}"""
    std_problem(
        163, "Combination & Subset Backtracking", ["Unlimited Pick (Stay at Index)"],
        "Given distinct positive integers `candidates` and `target`, find all unique combinations summing to `target` where each candidate can be chosen **unlimited** times.",
        "Distinct positive array `candidates` and `target`.", "All unique combinations summing to `target`.",
        ["When picking `arr[idx]`, stay on `idx` (not `idx + 1`) to allow unlimited reuse!", "Because `candidates` contains positive numbers, stopping early at `target == 0` prevents duplicate outputs when skipping remaining elements"],
        "`[2, 3, 6, 7], target = 7` -> `[2,2,3]` and `[7]`.",
        ["Standard Pick/Not-Pick with one twist: on Pick (`arr[idx] <= target`), call `findComb1(idx, target - arr[idx])` keeping the *same* `idx` instead of advancing to `idx + 1`."],
        [ap_obj("a1", "Pick (Same Index) / Not-Pick (Next Index)", "optimal", True, "Branch stay-at-`idx` when `arr[idx] <= target` and advance `idx + 1` on skip.",
                "Non-decreasing index progression prevents permutations of the same multiset (`[2,3,2]` vs `[2,2,3]`) from ever forming.",
                ["If `target == 0`: save `ds` and return.", "If `idx == n`: return.", "If `arr[idx] <= target`: pick, recurse at `idx`, pop.", "Recurse skip at `idx + 1`."],
                c163, "[2,2,3]\n[7]",
                make_trace("p163-d1", "[2,3,6,7], target=7", ["idx (val)", "Action", "ds", "rem target"], [
                    ["0 (2)", "pick 2,2,3", "[2,2,3]", "0 -> push!"],
                    ["0..2", "skip 2,3,6", "[]", 7],
                    ["3 (7)", "pick 7", "[7]", "0 -> push!"],
                ]), "O(2^T * k) (bounded by combinations)", "O(T / minVal) stack + output", "Recursion depth can reach `target / min(candidates)`.", "Assumes strictly positive distinct candidates.", vis="recursion")],
        "Pick stays on `idx` (unlimited reuse), Not-Pick advances `idx + 1` — naturally deduplicates permutations!",
        "Unbounded coin/candidate combinations summing to target.",
        ["Advancing to `idx + 1` on Pick (misses repeated use) or resetting loop to `0` (generates `[2,3]` AND `[3,2]`)."],
        ["No valid combination -> []", "Candidate > target (all skipped)"],
        "Contrast #163 (distinct candidates, unlimited reuse -> stay on `idx`) vs #164 (duplicates possible, use once -> sort + skip loop).",
        "Pick -> recurse at same `idx`; Not-Pick -> recurse at `idx + 1`.",
        ["Added early `if (target == 0)` leaf cutoff and `(int)` cast cleanly."], [164, 167]
    )

    # #164 Combination Sum II
    c164 = INC + """void findComb2(int index, int target, const vector<int>& arr, vector<int>& ds, vector<vector<int>>& ans) {
    if (target == 0) {
        ans.push_back(ds);
        return;
    }
    for (int i = index; i < (int)arr.size(); i++) {
        if (i > index && arr[i] == arr[i - 1]) continue;
        if (arr[i] > target) break;
        ds.push_back(arr[i]);
        findComb2(i + 1, target - arr[i], arr, ds, ans);
        ds.pop_back();
    }
}

vector<vector<int>> combinationSum2(vector<int> candidates, int target) {
    sort(candidates.begin(), candidates.end());
    vector<vector<int>> ans;
    vector<int> ds;
    findComb2(0, target, candidates, ds, ans);
    return ans;
}

int main() {
    auto res = combinationSum2({10, 1, 2, 7, 6, 1, 5}, 8);
    for (auto& comb : res) {
        cout << "[";
        for (size_t i = 0; i < comb.size(); i++) cout << (i ? "," : "") << comb[i];
        cout << "]\\n";
    }
    return 0;
}"""
    std_problem(
        164, "Combination & Subset Backtracking", ["Sort + Same-Level Duplicate Skip"],
        "Find all unique combinations in `candidates` (which may contain duplicates) where each element is used **at most once** and sums to `target`.",
        "Integer array `candidates` and `target`.", "All unique combinations summing to `target`.",
        ["Sort `candidates` first!", "Skip `if (i > index && arr[i] == arr[i - 1]) continue;` at the same depth (while still allowing duplicate picks across *different* depths!)"],
        "`[10,1,2,7,6,1,5], target=8` -> `[1,1,6]`, `[1,2,5]`, `[1,7]`, `[2,6]`.",
        ["Sorting puts duplicates adjacent and lets us `break` immediately once `arr[i] > target`.", "At depth `index`, picking a repeated value more than once produces the exact same subtree — so `i > index && arr[i] == arr[i - 1]` skips horizontal duplicates while `i + 1` still lets `1` pick a second `1` vertically!"],
        [ap_obj("a1", "Sorted Loop Backtracking with `i > index` Dedup", "optimal", True, "Sort array, loop `i = index..n-1`, skip horizontal duplicates `i > index && arr[i] == arr[i-1]`, break when `arr[i] > target`, recurse `i + 1`.",
                "Pruning duplicates before recursing avoids generating and hashing redundant combinations via a `set`.",
                ["Sort `candidates`.", "At `target == 0`, store `ds`.", "Loop `i = index..n-1`: skip same-level duplicates, break if `arr[i] > target`, push, recurse `i + 1`, pop."],
                c164, "[1,1,6]\n[1,2,5]\n[1,7]\n[2,6]",
                make_trace("p164-d1", "sorted [1,1,2,5,6,7,10], target=8", ["index", "i", "val", "Action"], [
                    [0, 0, 1, "pick first 1 -> sub [1,1,6],[1,2,5],[1,7]"],
                    [0, 1, 1, "i > index && arr[1]==arr[0] -> skip duplicate!"],
                    [0, 2, 2, "pick 2 -> [2,6]"],
                ]), "O(2^N * k)", "O(N) stack + output", "Worst-case 2^N subsets; dedup prunes heavily.", "Assumes positive numbers for `arr[i] > target` early break.", stl=["sort"], vis="recursion")],
        "Sort first, then `if (i > index && arr[i] == arr[i - 1]) continue;` skips horizontal duplicates without blocking vertical reuse of distinct copies.",
        "Unique combinations/subsets from array with duplicates (use each item once).",
        ["Writing `if (i > 0 && arr[i] == arr[i - 1])` — forbids `[1, 1, 6]` across vertical recursion depths!"],
        ["All elements identical", "No combination -> []", "Target 0 -> [[]]"],
        "Explicitly emphasize `i > index` vs `i > 0`: `i > index` allows `[1, 1, ...]` vertically while blocking repeated `1` at the same choice slot.",
        "Sort -> loop `i = index..n-1` -> skip `i > index && arr[i]==arr[i-1]` -> recurse `i+1`.",
        [], [163, 166]
    )
