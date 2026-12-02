from dsa_gen_helpers import INC, ap_obj, finalize_chapter, make_trace, std_problem


def build_bits():
    # #177 Introduction to Bit Manipulation [Theory]
    c177 = INC + """string toBin8(int x) {
    string s(8, '0');
    for (int i = 7; i >= 0; i--) s[7 - i] = ((x >> i) & 1) ? '1' : '0';
    return s;
}

int main() {
    int n = 13, i = 1;
    cout << "13 in binary: " << toBin8(n) << "\\n";
    cout << "13 & 7  = " << (13 & 7) << "\\n";
    cout << "13 | 7  = " << (13 | 7) << "\\n";
    cout << "13 ^ 7  = " << (13 ^ 7) << "\\n";
    cout << "Set bit 1 of 13:    " << (n | (1 << i)) << " (" << toBin8(n | (1 << i)) << ")\\n";
    cout << "Clear bit 2 of 13:  " << (n & ~(1 << 2)) << " (" << toBin8(n & ~(1 << 2)) << ")\\n";
    cout << "Toggle bit 0 of 13: " << (n ^ (1 << 0)) << " (" << toBin8(n ^ (1 << 0)) << ")\\n";
    return 0;
}"""
    std_problem(
        177, "Bitwise Fundamentals", ["Bitmask Operations", "Two's Complement"],
        "Master binary representations, one's & two's complement (how negative ints are stored), bitwise operators (`&`, `|`, `^`, `~`, `<<`, `>>`), and core single-bit manipulation tricks.",
        "Integer `n` and 0-based bit index `i`.", "Demonstrated bitmask transformations on `n = 13` (`1101`).",
        ["Get bit `i`: `(n >> i) & 1`", "Set bit `i`: `n | (1 << i)`", "Clear bit `i`: `n & ~(1 << i)`", "Toggle bit `i`: `n ^ (1 << i)`", "Two's complement of `x` equals `~x + 1 = -x`"],
        "`13 & 7 = 5`, `13 | 7 = 15`, `13 ^ 7 = 10`; setting bit 1 of `13` (`1101`) yields `15` (`1111`).",
        ["Bitwise operations act directly on 32/64-bit binary words in single CPU clock cycles.", "XOR cancels equal values (`x ^ x = 0`, `x ^ 0 = x`), `&` filters bits, `|` forces bits to `1`, and `n & (n - 1)` strips the lowest set bit."],
        [ap_obj("a1", "Core Bitwise Operators & Tricks Demo", "neutral", True, "Verify binary representation, `&/|/^`, and get/set/clear/toggle primitives in O(1).",
                "Standard two's complement and bitmask identities.",
                ["Use `(n >> i) & 1` to test bits.", "Use `1 << i` masks with `|`, `& ~`, and `^` to set, clear, and toggle."],
                c177, "13 in binary: 00001101\n13 & 7  = 5\n13 | 7  = 15\n13 ^ 7  = 10\nSet bit 1 of 13:    15 (00001111)\nClear bit 2 of 13:  9 (00001001)\nToggle bit 0 of 13: 12 (00001100)",
                make_trace("p177-d1", "n = 13 (00001101)", ["Operation", "Mask", "Binary Result"], [
                    ["n | (1 << 1)", "00000010", "00001111 (15)"],
                    ["n & ~(1 << 2)", "11111011", "00001001 (9)"],
                    ["n ^ (1 << 0)", "00000001", "00001100 (12)"],
                ]), "O(1)", "O(1)", "Single CPU bitwise instruction per operation.", "In C++, avoid left-shifting `1` by `>= 31` on signed `int` (`1U << i` or `1LL << i`).", vis="bit")],
        "Get `(n >> i) & 1`, Set `n | (1 << i)`, Clear `n & ~(1 << i)`, Toggle `n ^ (1 << i)`, Strip LSB `n & (n - 1)`.",
        "Core bitwise operations, masks, and two's complement.",
        ["Shifting signed `1 << 31` (undefined behavior in C++17 — use `1U << i` or `(n >> i) & 1`)."],
        ["Bit index 31 (`1U << 31`)", "Negative two's complement right shifts"],
        "Point out operator precedence trap: `==` binds TIGHTER than `&`! Always parenthesize `(n & mask) == 0`.",
        "Bit masks operate in O(1); parenthesize `&`/`|` before `==`/`!=`.",
        ["Added verified C++17 interactive bit-operation driver for the conceptual theory section."], [178, 180, 181], kind="theory"
    )

    # #178 Check if the i-th bit is set or not
    c178_b = INC + """bool checkIthBitBrute(int n, int i) {
    if (n < 0 || i < 0 || i >= 31) return false;
    string bin;
    while (n > 0) { bin.push_back((n % 2) ? '1' : '0'); n /= 2; }
    if (i >= (int)bin.size()) return false;
    return bin[i] == '1';
}

int main() {
    cout << checkIthBitBrute(5, 0) << "\\n";
    cout << checkIthBitBrute(5, 1) << "\\n";
    cout << checkIthBitBrute(5, 2) << "\\n";
    return 0;
}"""
    c178_o = INC + """bool checkIthBit(int n, int i) {
    if (i < 0 || i >= 32) return false;
    return (((unsigned int)n >> i) & 1U) != 0;
}

int main() {
    cout << checkIthBit(5, 0) << "\\n";
    cout << checkIthBit(5, 1) << "\\n";
    cout << checkIthBit(5, 2) << "\\n";
    return 0;
}"""
    std_problem(
        178, "Bitwise Fundamentals", ["Bit Shifting & Masking"],
        "Given integers `n` and `i` (`0`-based from LSB), return `true` if the `i`-th bit of `n` is `1`, else `false`.",
        "Integers `n` and `i`.", "`1` if `i`-th bit is set, `0` otherwise.",
        ["Using `((unsigned int)n >> i) & 1U` avoids signed left-shift UB if `i == 31`", "Bit indexing is 0-based from the rightmost (least significant) bit"],
        "`n = 5` (`101`): bit 0 -> `1`, bit 1 -> `0`, bit 2 -> `1`.",
        ["Right-shifting `n` by `i` moves the target bit into position `0`, where `& 1` isolates it cleanly in `O(1)` without building a binary string."],
        [
            ap_obj("a1", "Binary String Conversion", "brute", True, "Repeatedly divide `n` by 2 building LSB-first binary string and inspect index `i`.",
                   "Directly inspects binary digits.", ["Collect remainders mod 2.", "Check `i < bin.size() && bin[i] == '1'`."],
                   c178_b, "1\n0\n1",
                   make_trace("p178-a1-d1", "n=5, i=2", ["bin", "bin[2]"], [["101", "'1' -> true"]]),
                   "O(log n)", "O(log n)", "Builds string of length `log2(n)`.", "Unnecessary allocations.", vis="bit"),
            ap_obj("a2", "Right-Shift & Mask (`(n >> i) & 1`)", "optimal", True, "Shift `n` right by `i` as unsigned and mask bit 0 with `& 1U`.",
                   "Isolated LSB equals 1 iff the `i`-th bit of `n` was set.",
                   ["Guard `0 <= i < 32`.", "Return `(((unsigned int)n >> i) & 1U) != 0`."],
                   c178_o, "1\n0\n1",
                   make_trace("p178-a2-d1", "n = 5 (101)", ["i", "(n >> i)", "& 1"], [[0, "101", 1], [1, "10", 0], [2, "1", 1]]),
                   "O(1)", "O(1)", "Two bitwise CPU instructions.", "Avoids signed `1 << 31` UB cleanly.", vis="bit"),
        ],
        "`((unsigned int)n >> i) & 1U` tests bit `i` in O(1) without signed-shift UB.",
        "Test whether k-th bit is set.",
        ["Writing `1 << 31` on signed `int` (UB) or forgetting parentheses around `&`."],
        ["n == 0", "i == 31 (MSB)", "Negative n"],
        "Explain both `(n & (1U << i)) != 0` and `(n >> i) & 1`, noting why `unsigned int` makes `i = 31` safe.",
        "Right-shift `n` by `i` and `& 1` in O(1).",
        ["Cast to `unsigned int` before shifting to eliminate signed `1 << 31` UB and added bounds check."], [177, 182]
    )

    # #179 Check if a number is odd or not
    c179_b = INC + """bool isOddMod(int n) {
    return (n % 2 != 0);
}

int main() {
    cout << isOddMod(7) << "\\n";
    cout << isOddMod(10) << "\\n";
    return 0;
}"""
    c179_o = INC + """bool isOddBitwise(int n) {
    return (n & 1) != 0;
}

int main() {
    cout << isOddBitwise(7) << "\\n";
    cout << isOddBitwise(10) << "\\n";
    cout << isOddBitwise(-3) << "\\n";
    return 0;
}"""
    std_problem(
        179, "Bitwise Fundamentals", ["Parity LSB Check (`n & 1`)"],
        "Determine whether an integer `n` is odd.",
        "Integer `n`.", "`1` if odd, `0` if even.",
        ["Every power of 2 >= 2^1 is even, so parity depends strictly on bit 0 (`2^0 = 1`)", "Use `(n & 1) != 0` (NOT `n % 2 == 1`, which fails on negative odd numbers like `-3 % 2 == -1` in C++!)"],
        "`7 -> 1`, `10 -> 0`, `-3 -> 1`.",
        ["Checking the least significant bit with `n & 1` determines oddness in one bitwise instruction across positive and negative integers."],
        [
            ap_obj("a1", "Modulo Remainder (`n % 2 != 0`)", "brute", True, "Check whether `n % 2` is non-zero.", "Remainder modulo 2 is 0 iff even.", ["Return `n % 2 != 0`."],
                   c179_b, "1\n0", make_trace("p179-a1-d1", "n=7", ["n", "n%2"], [[7, "1 -> true"], [10, "0 -> false"]]),
                   "O(1)", "O(1)", "Single modulo check.", "Slightly slower than `& 1` on non-optimized codegen.", vis="bit"),
            ap_obj("a2", "Bitwise LSB Check (`n & 1`)", "optimal", True, "Check least significant bit via `(n & 1) != 0`.", "In two's complement, bit 0 is `1` iff `n` is odd (even for negative numbers).", ["Return `(n & 1) != 0`."],
                   c179_o, "1\n0\n1",
                   make_trace("p179-a2-d1", "7, 10, -3", ["n", "LSB", "(n & 1)"], [[7, 1, 1], [10, 0, 0], [-3, 1, 1]]),
                   "O(1)", "O(1)", "Single bitwise AND.", "Works cleanly on negative integers too.", vis="bit"),
        ],
        "`(n & 1) != 0` tests odd parity safely for both positive and negative numbers.",
        "Fast parity check (`& 1`).",
        ["Writing `n % 2 == 1` — fails on negative odd `-3` because `-3 % 2 == -1` in C++!"],
        ["0 -> even", "Negative odd `-3` -> odd"],
        "Always point out why `(n & 1)` beats `n % 2 == 1` on negative values.",
        "Isolate bit 0 with `(n & 1) != 0`.",
        ["Added supplementary bitwise `(n & 1)` optimal method alongside source modulo approach."], [177]
    )

    # #180 Check if a number is power of 2 or not
    c180 = INC + """bool isPowerOfTwo(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}

int main() {
    cout << isPowerOfTwo(16) << "\\n";
    cout << isPowerOfTwo(3) << "\\n";
    cout << isPowerOfTwo(0) << "\\n";
    cout << isPowerOfTwo(INT_MIN) << "\\n";
    return 0;
}"""
    std_problem(
        180, "Brian Kernighan Tricks", ["Single Set Bit (`n & (n - 1)`)"],
        "Determine whether a 32-bit signed integer `n` is a power of two (`2^k` for some integer `k >= 0`).",
        "Signed integer `n`.", "`1` if `n` is a power of two, `0` otherwise.",
        ["Powers of 2 are strictly positive (`n > 0` rejects `0` AND negative numbers like `INT_MIN` before `n - 1` overflows!)", "A power of 2 has binary `100...0`, and `n - 1` flips to `011...1`, making `n & (n - 1) == 0`"],
        "`16 -> 1`, `3 -> 0`, `0 -> 0`, `INT_MIN -> 0`.",
        ["Subtracting `1` flips the rightmost set bit to `0` and all trailing zeros to `1`. Only numbers with *exactly one* set bit become `0` under `n & (n - 1)`."],
        [ap_obj("a1", "Positive Guard + `n & (n - 1) == 0`", "optimal", True, "Return `n > 0 && (n & (n - 1)) == 0`.",
                "Because `n > 0` is short-circuited first, `n - 1` can never underflow at `INT_MIN`, and `0` is excluded.",
                ["Verify `n > 0`.", "Verify `(n & (n - 1)) == 0`."],
                c180, "1\n0\n0\n0",
                make_trace("p180-d1", "n=16 vs n=6", ["n (bin)", "n-1 (bin)", "n & (n-1)"], [
                    ["16 (10000)", "15 (01111)", "0 -> true"], ["6 (110)", "5 (101)", "100 (4) -> false"],
                ]), "O(1)", "O(1)", "Two comparisons + one bitwise AND.", "No loops or logarithms required.", vis="bit")],
        "`n > 0 && (n & (n - 1)) == 0` verifies positive powers of 2 in O(1).",
        "Check whether n is a power of two.",
        ["Omitting `n > 0`: `0 & -1 == 0` falsely says `0` is a power of 2, and `INT_MIN - 1` triggers signed overflow!"],
        ["n == 0 -> false", "n == 1 -> true (2^0)", "n < 0 / INT_MIN -> false"],
        "Always check `n > 0` FIRST (left-to-right short-circuit prevents `INT_MIN - 1` UB).",
        "`n > 0 && (n & (n - 1)) == 0` clears the lone set bit in O(1).",
        ["Removed stray PDF annotation text (`N>0 jaruri`) from line 275 cleanly."], [181]
    )

    # #181 Count the number of set bits
    c181_b = INC + """int countSetBitsShift(int n) {
    unsigned int u = (unsigned int)n;
    int count = 0;
    while (u > 0) {
        count += (int)(u & 1U);
        u >>= 1;
    }
    return count;
}

int main() {
    cout << countSetBitsShift(5) << "\\n";
    cout << countSetBitsShift(15) << "\\n";
    return 0;
}"""
    c181_o = INC + """int countSetBitsKernighan(int n) {
    unsigned int u = (unsigned int)n;
    int count = 0;
    while (u > 0) {
        u &= (u - 1); // Clears lowest set bit in O(1)
        count++;
    }
    return count;
}

int main() {
    cout << countSetBitsKernighan(5) << "\\n";
    cout << countSetBitsKernighan(15) << "\\n";
    return 0;
}"""
    std_problem(
        181, "Brian Kernighan Tricks", ["Brian Kernighan's `n & (n - 1)`"],
        "Count the number of `1` bits (Hamming weight / popcount) in the 32-bit binary representation of `n`.",
        "Integer `n`.", "Number of set bits.",
        ["Use `unsigned int` so negative inputs don't infinite-loop on arithmetic right shifts", "Each `n &= (n - 1)` strips ONLY the lowest set bit -> runs `O(k)` times where `k` is the popcount!"],
        "`5 (101)` -> `2`; `15 (1111)` -> `4`.",
        ["Instead of checking all 32 bit positions blindly, Brian Kernighan's `u &= (u - 1)` jumps directly from one set bit to the next until `u == 0`."],
        [
            ap_obj("a1", "Bit-by-Bit Right Shift", "brute", True, "Check LSB `u & 1` and shift right `u >>= 1` until `u == 0`.",
                   "Inspects every bit up to MSB.", ["Convert `n` to unsigned.", "Count `u & 1` while shifting right."],
                   c181_b, "2\n4", make_trace("p181-a1-d1", "5 (101)", ["u", "u&1", "count"], [["101", 1, 1], ["10", 0, 1], ["1", 1, 2]]),
                   "O(log n) (<= 32 steps)", "O(1)", "Iterates proportional to highest set bit position.", "Checks unset 0 bits needlessly.", vis="bit"),
            ap_obj("a2", "Brian Kernighan's `u &= (u - 1)`", "optimal", True, "Repeatedly drop the lowest set bit with `u &= (u - 1)` and increment count.",
                   "`u - 1` flips the rightmost `1` and all trailing `0`s; ANDing with `u` clears strictly that rightmost `1`.",
                   ["Cast `unsigned int u = n`.", "While `u > 0`: `u &= (u - 1); count++;`.", "Return `count`."],
                   c181_o, "2\n4",
                   make_trace("p181-a2-d1", "n = 12 (1100)", ["Iter", "u", "u - 1", "u & (u-1)"], [
                       [1, "1100", "1011", "1000 (count=1)"],
                       [2, "1000", "0111", "0000 (count=2 -> done)"],
                   ]), "O(popcount(n)) <= O(32)", "O(1)", "Loop executes strictly `k = set bits` times.", "Mention `__builtin_popcount` / C++20 `std::popcount` in contests.", vis="bit"),
        ],
        "`while (u) { u &= (u - 1); count++; }` visits ONLY the `k` set bits in `O(k)` steps.",
        "Count 1 bits (Hamming weight).",
        ["Doing signed right-shift on negative `n` (`while (n)` loops or behaves unexpectedly on `n >>= 1`)."],
        ["n == 0 -> 0", "Power of 2 -> 1", "INT_MAX -> 31"],
        "Mention C++ STL `__builtin_popcount(n)` (or `std::popcount` in C++20) alongside writing Kernighan from scratch.",
        "Brian Kernighan `u &= (u - 1)` strips lowest set bit per iteration.",
        ["Cast to `unsigned int` safely in both shift and Kernighan implementations."], [180, 185]
    )

    # #182 Set the rightmost bit
    c182 = INC + """int setRightmostUnsetBit(int n) {
    if (n == -1) return -1;
    return n | (n + 1);
}

int main() {
    cout << setRightmostUnsetBit(10) << "\\n"; // 1010 -> 1011 (11)
    cout << setRightmostUnsetBit(7) << "\\n";  // 0111 -> 1111 (15); wait: all lowest bits set!
    return 0;
}"""
    std_problem(
        182, "Bitwise Fundamentals", ["Bitwise OR Trick (`n | (n + 1)`)"],
        "Set the rightmost `0` (unset) bit in `n` to `1` via `n | (n + 1)` (note: GFG variant checks `if ((n & (n + 1)) == 0)` to leave all-ones `2^k - 1` like `7` unchanged vs flipping the next higher bit!).",
        "Positive integer `n`.", "Integer with rightmost unset bit set to `1`.",
        ["Notice source behavior vs GFG wording: `10 | 11 = 11`; for `7 (0111)`, `7 | 8 = 15 (1111)` sets bit 3 (the rightmost 0 in 32-bit binary), whereas leaving `7` (`2^k-1`) unchanged requires checking `(n & (n + 1)) == 0` first!"],
        "`10 (1010) -> 11 (1011)`; `7 (0111) | 8 (1000) -> 15` (if keeping `2^k - 1` unchanged, check `(n & (n+1)) == 0`).",
        ["Adding `1` turns the rightmost `0` into `1` and clears all trailing `1`s to `0`. ORing `n | (n + 1)` restores all trailing `1`s AND keeps the newly flipped `1` bit!"],
        [ap_obj("a1", "Bitwise `n | (n + 1)`", "optimal", True, "Compute `n | (n + 1)` (guarding `n == -1` overflow) to flip the rightmost 0 bit in 32-bit binary.",
                "`n + 1` flips the rightmost `0` to `1` and zeroes lower bits; ORing with `n` preserves every other bit.",
                ["Check `n == -1` (all bits 1).", "Return `n | (n + 1)`."],
                c182, "11\n15",
                make_trace("p182-d1", "n = 10 (1010)", ["n", "n + 1", "n | (n + 1)"], [
                    ["10 (1010)", "11 (1011)", "1011 (11)"],
                    ["12 (1100)", "13 (1101)", "1101 (13)"],
                ]), "O(1)", "O(1)", "Two CPU instructions.", "See Source Review: clarifies `7` (`111`) -> `15` vs `7`.", vis="bit")],
        "`n | (n + 1)` turns on the rightmost `0` bit in O(1); check `(n & (n + 1)) == 0` if `2^k - 1` should stay unchanged.",
        "Set lowest 0 bit to 1.",
        ["Assuming `7 (0111)` returns `7` with bare `n | (n + 1)` (`7 | 8 == 15` in 32-bit integer arithmetic!)."],
        ["n == 10 -> 11", "n == 2^k - 1 (e.g. 7 = 0111)", "n == -1 (all 1s)"],
        "Point out the classic wording nuance on `2^k - 1` (`7`): clarify with the interviewer whether leading zeros beyond MSB count as unset bits.",
        "`n | (n + 1)` sets rightmost `0` bit in O(1).",
        ["Documented `n == 7` (`0111 | 1000 = 15`) nuance explicitly against source prompt statement ('all bits set -> 7') and guarded `n == -1` signed overflow."], [180]
    )

    # #183 Swap two numbers
    c183 = INC + """void swapXOR(int& a, int& b) {
    if (&a == &b) return; // Crucial: self-swap with XOR zeroes the variable!
    a = a ^ b;
    b = a ^ b;
    a = a ^ b;
}

int main() {
    int a = 5, b = 10;
    swapXOR(a, b);
    cout << "a = " << a << ", b = " << b << "\\n";
    swapXOR(a, a);
    cout << "Self-swap safe: a = " << a << "\\n";
    return 0;
}"""
    std_problem(
        183, "XOR Cancellation", ["In-Place XOR Swap"],
        "Swap two integer variables `a` and `b` in-place without allocating a temporary variable.",
        "Two integer references `a`, `b`.", "Swapped values.",
        ["MUST guard `if (&a == &b) return;` — XORing a memory address with itself sets it to `0`!", "Works across negative numbers safely without overflow (unlike `a = a + b` arithmetic swap)"],
        "`a = 5, b = 10` -> `a = 10, b = 5`.",
        ["Because `(x ^ y) ^ y == x`, three XOR assignments exchange two distinct registers without extra storage."],
        [ap_obj("a1", "Alias-Guarded 3-XOR Swap", "optimal", True, "Guard `&a == &b`, then perform `a ^= b; b ^= a; a ^= b;`.",
                "Cancellation `(a ^ b) ^ b = a` restores `a` in `b`, then `(a ^ b) ^ a = b` restores `b` in `a`.",
                ["If `&a == &b` return.", "`a ^= b; b ^= a; a ^= b;`."],
                c183, "a = 10, b = 5\nSelf-swap safe: a = 10",
                make_trace("p183-d1", "a=5, b=10", ["Step", "a", "b"], [
                    ["init", 5, 10], ["a = a ^ b", "5^10 = 15", 10], ["b = a ^ b", 15, "15^10 = 5"], ["a = a ^ b", "15^5 = 10", 5],
                ]), "O(1)", "O(1)", "Three XOR ops, no temporary variable.", "In production code, `std::swap(a, b)` is faster (pipelining/aliasing-safe).", vis="bit")],
        "Three XORs (`a ^= b; b ^= a; a ^= b;`) swap distinct locations without overflow, PROVIDED `&a != &b`.",
        "Temp-free variable swap via XOR.",
        ["Forgetting `&a == &b` guard (calling `swapXOR(arr[i], arr[j])` when `i == j` wipes `arr[i]` to `0`!)."],
        ["a == b (same value at different addresses works; same address zeroes without guard!)", "Negative numbers"],
        "Mention why modern compilers prefer `temp` / `std::swap` (`temp` avoids data dependency chain and self-alias bug).",
        "`if (&a == &b) return;` + three XOR steps.",
        ["Added `if (&a == &b) return;` alias guard to prevent zeroing self-swaps."], [186]
    )

    # #184 Divide two integers without using multiplication, division and mod operator
    c184_b = INC + """int divideBrute(int dividend, int divisor) {
    if (dividend == INT_MIN && divisor == -1) return INT_MAX;
    bool pos = (dividend >= 0) == (divisor >= 0);
    long long n = llabs((long long)dividend);
    long long d = llabs((long long)divisor);
    long long ans = 0, sum = 0;
    while (sum + d <= n) { sum += d; ans++; }
    if (ans > INT_MAX) return pos ? INT_MAX : INT_MIN;
    return (int)(pos ? ans : -ans);
}

int main() {
    cout << divideBrute(10, 3) << "\\n";
    cout << divideBrute(7, -3) << "\\n";
    return 0;
}"""
    c184_o = INC + """int divideBitShift(int dividend, int divisor) {
    if (dividend == INT_MIN && divisor == -1) return INT_MAX;
    bool pos = (dividend >= 0) == (divisor >= 0);
    long long n = llabs((long long)dividend);
    long long d = llabs((long long)divisor);
    long long ans = 0;
    while (n >= d) {
        int shift = 0;
        while ((d << (shift + 1)) <= n) shift++;
        ans += (1LL << shift);
        n -= (d << shift);
    }
    if (ans > INT_MAX) return pos ? INT_MAX : INT_MIN;
    return (int)(pos ? ans : -ans);
}

int main() {
    cout << divideBitShift(10, 3) << "\\n";
    cout << divideBitShift(7, -3) << "\\n";
    cout << divideBitShift(INT_MIN, -1) << "\\n";
    cout << divideBitShift(INT_MIN, 1) << "\\n";
    return 0;
}"""
    std_problem(
        184, "Bit Shifting Arithmetic", ["Binary Doubling / Bit Shift Division"],
        "Divide two 32-bit signed integers `dividend` and `divisor` truncating toward zero WITHOUT using `*`, `/`, or `%`, clamping to `[INT_MIN, INT_MAX]`.",
        "Integers `dividend`, `divisor` (`divisor != 0`).", "Truncated 32-bit quotient.",
        ["Edge overflow: `INT_MIN / -1 = +2^31` overflows `INT_MAX = 2^31 - 1` -> return `INT_MAX`", "Cast operands to `long long` BEFORE `llabs()` because `abs(INT_MIN)` overflows 32-bit `int`!"],
        "`10 / 3 = 3`, `7 / -3 = -2`, `INT_MIN / -1 = INT_MAX`, `INT_MIN / 1 = INT_MIN`.",
        ["Subtracting `divisor` one at a time takes O(N) steps.", "Like binary long division, repeatedly subtract the largest `divisor * 2^shift <= dividend` found via left-shifts (`<<`), accumulating `2^shift` into the quotient in `O((log N)^2)` time."],
        [
            ap_obj("a1", "Repeated Subtraction", "brute", True, "Subtract `|divisor|` repeatedly until remaining `< |divisor|`.",
                   "Definition of integer division.", ["Promote to `long long`, subtract `d` repeatedly."],
                   c184_b, "3\n-2", make_trace("p184-a1-d1", "10 / 3", ["Step", "sum", "ans"], [[1, 3, 1], [2, 6, 2], [3, 9, 3]]),
                   "O(|dividend / divisor|)", "O(1)", "Linear in quotient value.", "TLE on `INT_MAX / 1` (~2e9 iterations).", vis="bit"),
            ap_obj("a2", "Power-of-Two Shift Subtraction", "optimal", True, "Find largest `shift` with `(d << shift) <= n`, subtract it, and add `1LL << shift` to quotient.",
                   "Any quotient is a sum of distinct powers of 2 (`O(log N)` iterations of doubling up to 31 steps).",
                   ["Handle `INT_MIN / -1 -> INT_MAX`.", "Compute `n = llabs(dividend), d = llabs(divisor)` in `long long`.", "While `n >= d`, double `d` to find max `d << shift <= n`, subtract, add `1LL << shift`."],
                   c184_o, "3\n-2\n2147483647\n-2147483648",
                   make_trace("p184-a2-d1", "22 / 3", ["n", "Max (3 << shift) <= n", "ans added", "n after"], [
                       [22, "3 << 2 = 12 (3<<3=24 > 22)", "4", 10],
                       [10, "3 << 1 = 6", "4 + 2 = 6", 4],
                       [4, "3 << 0 = 3", "6 + 1 = 7", "1 (< 3 -> done!)"],
                   ]), "O((log |N|)^2)", "O(1)", "Outer loop <= 32 bit subtractions, inner loop <= 32 shifts.", "Can also run top-down `for (b = 31; b >= 0; b--)` in strict `O(log N)`.", vis="bit"),
        ],
        "Promote to `long long` (handle `INT_MIN / -1` first) and greedily peel largest `(d << shift) <= n`.",
        "Integer division without `*`, `/`, `%` operators.",
        ["Forgetting `INT_MIN / -1 == INT_MAX` or `abs(INT_MIN)` signed overflow.", "Shifting signed 32-bit `int` into sign bit instead of `long long`."],
        ["INT_MIN / -1 -> INT_MAX", "INT_MIN / 1 -> INT_MIN", "Same vs opposite signs"],
        "Mention that checking `for (int b = 31; b >= 0; b--) if ((n >> b) >= d)` avoids the inner loop for strict `O(32) = O(1)` time!",
        "Guard `INT_MIN/-1`, work in `long long`, subtract largest `d << shift <= n`.",
        ["Explicitly tested `INT_MIN / -1` and `INT_MIN / 1` overflow boundaries cleanly."], [183]
    )

    # #185 Count number of bits to be flipped to convert A to B
    c185 = INC + """int minBitsFlip(int start, int goal) {
    unsigned int diff = (unsigned int)(start ^ goal);
    int count = 0;
    while (diff > 0) {
        diff &= (diff - 1);
        count++;
    }
    return count;
}

int main() {
    cout << minBitsFlip(10, 7) << "\\n";
    cout << minBitsFlip(3, 4) << "\\n";
    return 0;
}"""
    std_problem(
        185, "XOR Cancellation", ["XOR Hamming Distance + Kernighan"],
        "Given integers `start` and `goal`, return the minimum number of bit flips needed to convert `start` into `goal`.",
        "Two integers `start` and `goal`.", "Hamming distance (number of differing bit positions).",
        ["`start ^ goal` sets a bit to `1` *if and only if* `start` and `goal` differ at that position!"],
        "`10 (1010)` -> `7 (0111)` needs `3` flips; `3 (011)` -> `4 (100)` needs `3` flips.",
        ["XOR highlights every mismatching bit with a `1`. Counting set bits in `start ^ goal` via Brian Kernighan directly returns the minimum flips."],
        [ap_obj("a1", "XOR + Brian Kernighan Popcount", "optimal", True, "Compute `diff = start ^ goal` and count set bits via `diff &= (diff - 1)`.",
                "Every `1` in `start ^ goal` corresponds 1-to-1 with a bit position that must be flipped.",
                ["Compute `diff = (unsigned int)(start ^ goal)`.", "Count set bits with `diff &= (diff - 1)`."],
                c185, "3\n3",
                make_trace("p185-d1", "10 (1010) ^ 7 (0111)", ["XOR diff", "Set bits stripped", "count"], [
                    ["1101 (13)", "drop LSB -> 1100", 1], ["1100", "drop LSB -> 1000", 2], ["1000", "drop LSB -> 0000", 3],
                ]), "O(popcount(start ^ goal)) <= O(1)", "O(1)", "Constant <= 32 iterations.", "Works across 32-bit ints using `unsigned int`.", vis="bit")],
        "Differing bits = set bits in `start ^ goal` -> count via Brian Kernighan (or `__builtin_popcount`).",
        "Minimum bit flips / Hamming distance between two integers.",
        ["Right-shifting signed `start ^ goal` if MSB bit 31 differs (negative XOR!)."],
        ["start == goal -> 0", "Negative vs positive sign bit flip (`unsigned int`)"],
        "State the one-liner in C++: `__builtin_popcount(start ^ goal)` alongside manual Kernighan.",
        "Count set bits in `(unsigned int)(start ^ goal)`.",
        ["Used Brian Kernighan over `unsigned int` so negative XOR values don't fail."], [181]
    )

    # #186 Find the number that appears odd number of times
    c186_b = INC + """int singleNumberMap(const vector<int>& nums) {
    unordered_map<int, int> freq;
    for (int x : nums) freq[x]++;
    for (auto [val, cnt] : freq) if (cnt == 1) return val;
    return -1;
}

int main() {
    cout << singleNumberMap({1, 2, 2, 4, 3, 1, 4}) << "\\n";
    return 0;
}"""
    c186_o = INC + """int singleNumberXOR(const vector<int>& nums) {
    int x = 0;
    for (int v : nums) x ^= v;
    return x;
}

int main() {
    cout << singleNumberXOR({1, 2, 2, 4, 3, 1, 4}) << "\\n";
    cout << singleNumberXOR({5}) << "\\n";
    return 0;
}"""
    std_problem(
        186, "XOR Cancellation", ["XOR Pair Cancellation (`a ^ a = 0`)"],
        "In an array where every element appears twice except one element appearing once (or an odd number of times), find that unique element in `O(N)` time and `O(1)` space.",
        "Integer array `nums`.", "The single unmatched element.",
        ["XOR is commutative & associative (`a ^ b ^ a = (a ^ a) ^ b = 0 ^ b = b`)", "Order of duplicates does NOT matter!"],
        "`[1, 2, 2, 4, 3, 1, 4]` -> `3`; `[5]` -> `5`.",
        ["Every pair of identical numbers XORs to `0`, and `0 ^ unique = unique`, leaving only the odd-frequency number in one `O(N)` sweep with zero extra space."],
        [
            ap_obj("a1", "Hash Map Frequency Count", "brute", True, "Tally frequencies in `unordered_map<int, int>` and return element with count 1.",
                   "Works for arbitrary non-pair frequencies.", ["Increment `freq[x]`.", "Scan map for `cnt == 1`."],
                   c186_b, "3", make_trace("p186-a1-d1", "[1,2,2,4,3,1,4]", ["Map counts", "Unique"], [["1:2, 2:2, 4:2, 3:1", 3]]),
                   "O(N) average", "O(N)", "Hash table takes O(N) extra memory.", "Violates O(1) space constraint.", stl=["unordered_map"], vis="bit"),
            ap_obj("a2", "Cumulative XOR Accumulator", "optimal", True, "Initialize `x = 0` and XOR every element of `nums`.",
                   "All even-count pairs cancel to 0 regardless of positions.", ["`x = 0`.", "For each `v`: `x ^= v`.", "Return `x`."],
                   c186_o, "3\n5",
                   make_trace("p186-a2-d1", "[1, 2, 2, 4, 3, 1, 4]", ["Element", "x after XOR"], [
                       [1, 1], [2, "1^2 = 3"], [2, "3^2 = 1"], [4, "1^4 = 5"], [3, "5^3 = 6"], [1, "6^1 = 7"], [4, "7^4 = 3"],
                   ]), "O(N)", "O(1)", "Single linear scan, one integer variable.", "Only handles 1 odd-occurring element (for 2 unique elements see #189; for 3x repeats count bits mod 3).", vis="bit"),
        ],
        "XOR every element (`a ^ a = 0, a ^ 0 = a`) to isolate the lone odd-count integer in O(N), O(1).",
        "Single unique element among duplicates.",
        ["Forgetting this fails if elements appear 3 times (for Single Number II mod 3 bit-counting is needed)."],
        ["Single element `[5]`", "Negative numbers"],
        "Mention the full trilogy: 1 unique (`^`), 2 uniques (`rightmost set bit` #189), 3x duplicates (sum bits `% 3`).",
        "XOR all array elements together in O(N) time, O(1) space.",
        [], [183, 189]
    )

    # #187 Power Set | Bit Manipulation
    c187 = INC + """vector<vector<int>> powerSetBitmask(const vector<int>& nums) {
    int n = (int)nums.size();
    int total = 1 << n;
    vector<vector<int>> ans;
    ans.reserve(total);
    for (int mask = 0; mask < total; mask++) {
        vector<int> subset;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) subset.push_back(nums[i]);
        }
        ans.push_back(move(subset));
    }
    return ans;
}

int main() {
    auto res = powerSetBitmask({5, 7, 8});
    for (const auto& sub : res) {
        cout << "[";
        for (size_t i = 0; i < sub.size(); i++) cout << (i ? "," : "") << sub[i];
        cout << "] ";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        187, "Bitmask Enumeration", ["Bitmask Subset Generation"],
        "Generate the complete Power Set (all `2^N` subsets, including the empty set) of distinct integer array `nums` using bit manipulation.",
        "Integer array `nums` (`N <= 20`).", "All `2^N` subsets.",
        ["Bit `i` of `mask in [0, 2^N - 1]` acts as an on/off toggle for `nums[i]`", "Zero recursion stack overhead (`O(1)` auxiliary space beyond the output container)"],
        "`[5, 7, 8]` -> `[] [5] [7] [5,7] [8] [5,8] [7,8] [5,7,8]`.",
        ["Enumerate integers `mask` from `0` to `(1 << N) - 1`. In each `mask`, include `nums[i]` whenever bit `i` is `1` (`mask & (1 << i)`)."],
        [ap_obj("a1", "Iterative Bitmask `0 .. (1 << N) - 1`", "optimal", True, "Loop `mask = 0 .. (1 << n) - 1` and include `nums[i]` if bit `i` is set.",
                "Bijection between `N`-bit integers and subsets produces all `2^N` subsets iteratively.",
                ["Compute `total = 1 << n`.", "For `mask = 0..total-1`, append `nums[i]` where `(mask >> i) & 1`."],
                c187, "[] [5] [7] [5,7] [8] [5,8] [7,8] [5,7,8]",
                make_trace("p187-d1", "{5, 7, 8}", ["mask", "Binary", "Subset"], [
                    [0, "000", "[]"], [1, "001", "[5]"], [5, "101", "[5, 8]"], [7, "111", "[5, 7, 8]"],
                ]), "O(N * 2^N)", "O(N * 2^N) output (O(1) aux)", "Generates 2^N subsets scanning N bits each.", "Duplicates in `nums` require sorting + backtracking dedup (#166).", vis="bit")],
        "Each `mask in [0, (1<<N)-1]` defines one subset; include `nums[i]` iff `mask & (1 << i)` is set.",
        "Iterative power set without recursion stack.",
        ["Missing `mask = 0` (empty set `[]`) or assuming this deduplicates arrays with duplicate numbers."],
        ["Empty array -> [[]]", "Bitmask shift overflow when `N >= 31`"],
        "Contrast #187 (distinct array -> bitmask is cleanest O(1) aux) vs #166 (array with duplicates -> backtracking is cleaner).",
        "Loop `mask = 0..(1<<N)-1`, pick `nums[i]` where bit `i` is 1.",
        [], [159, 166]
    )

    # #188 Find XOR of numbers from L to R
    c188_b = INC + """int findRangeXORBrute(int l, int r) {
    int ans = 0;
    for (int i = l; i <= r; i++) ans ^= i;
    return ans;
}

int main() {
    cout << findRangeXORBrute(3, 5) << "\\n";
    cout << findRangeXORBrute(1, 3) << "\\n";
    return 0;
}"""
    c188_o = INC + """int xorTillN(int n) {
    if (n <= 0) return 0;
    int r = n % 4;
    if (r == 0) return n;
    if (r == 1) return 1;
    if (r == 2) return n + 1;
    return 0;
}

int findRangeXOR(int l, int r) {
    return xorTillN(l - 1) ^ xorTillN(r);
}

int main() {
    cout << findRangeXOR(3, 5) << "\\n";
    cout << findRangeXOR(1, 3) << "\\n";
    cout << findRangeXOR(0, 4) << "\\n";
    return 0;
}"""
    std_problem(
        188, "XOR Cancellation", ["Prefix XOR Mod-4 Cycle"],
        "Compute the XOR of all integers in the inclusive range `[L, R]` (`0 <= L <= R`) in `O(1)` time.",
        "Non-negative integers `L` and `R`.", "Range XOR `L ^ (L+1) ^ ... ^ R`.",
        ["`XOR(1..n)` repeats with period 4: `n%4==0 -> n`, `1 -> 1`, `2 -> n+1`, `3 -> 0`", "Like prefix sums, `XOR(L..R) = XOR(1..R) ^ XOR(1..L-1)` because `1..(L-1)` cancels with itself!"],
        "`[3, 5] -> 2` (`3^4^5`); `[1, 3] -> 0`; `[0, 4] -> 4`.",
        ["Because every block of 4 aligned integers `[4k, 4k+1, 4k+2, 4k+3]` XORs to `0`, `XOR(1..n)` depends only on `n % 4`, yielding `XOR(L..R)` in O(1) via `xorTillN(L - 1) ^ xorTillN(R)`."],
        [
            ap_obj("a1", "Linear Range Loop", "brute", True, "Iterate `i = L..R` accumulating `ans ^= i`.", "Direct definition.", ["Loop `L..R`, XOR into `ans`."],
                   c188_b, "2\n0", make_trace("p188-a1-d1", "[3, 5]", ["i", "ans"], [[3, 3], [4, 7], [5, 2]]),
                   "O(R - L + 1)", "O(1)", "Linear in range width.", "TLE when `R - L ~ 10^9`.", vis="bit"),
            ap_obj("a2", "Prefix XOR Mod-4 Identity", "optimal", True, "Use closed-form `xorTillN(n)` mod 4 cycle and compute `xorTillN(L - 1) ^ xorTillN(R)`.",
                   "Since `x ^ x = 0`, `XOR(0..R) ^ XOR(0..L-1)` leaves `XOR(L..R)` in constant time.",
                   ["Handle `n <= 0 -> 0`.", "Compute `xorTillN(n)` using `n % 4` (`n, 1, n+1, 0`).", "Return `xorTillN(l - 1) ^ xorTillN(r)`."],
                   c188_o, "2\n0\n4",
                   make_trace("p188-a2-d1", "L = 3, R = 5", ["Call", "n % 4", "Value", "Final"], [
                       ["xorTillN(2)", "2", "2+1 = 3", "-"],
                       ["xorTillN(5)", "1", "1", "3 ^ 1 = 2!"],
                   ]), "O(1)", "O(1)", "Two constant-time modulo switches + one XOR.", "Assumes `0 <= L <= R`.", vis="bit"),
        ],
        "`XOR(0..n)` cycles with `n % 4`: `[n, 1, n+1, 0]`; `XOR(L..R) = xorTillN(L - 1) ^ xorTillN(R)`.",
        "XOR of integer range `[L, R]` in O(1).",
        ["Computing `xorTillN(L)` instead of `xorTillN(L - 1)` (excludes `L` itself!).", "Missing `n <= 0 -> 0` when `L == 0` (`l - 1 == -1`)."],
        ["L == 0 (l - 1 = -1 -> 0)", "L == R -> returns L", "Large 10^9 bounds"],
        "Always prove the mod-4 cycle cleanly on `[4, 5, 6, 7]` (`4k^(4k+1)=1`, `(4k+2)^(4k+3)=1`, `1^1=0`).",
        "`xorTillN(L-1) ^ xorTillN(R)` using mod-4 cycle `(n, 1, n+1, 0)`.",
        ["Added explicit `if (n <= 0) return 0;` guard in `xorTillN` so `L = 0` never passes `-1` into `% 4`."], [186]
    )

    # #189 Find the two numbers appearing odd number of times
    c189_b = INC + """vector<int> twoSingleMap(const vector<int>& nums) {
    unordered_map<int, int> freq;
    for (int x : nums) freq[x]++;
    vector<int> ans;
    for (auto [val, cnt] : freq) if (cnt == 1) ans.push_back(val);
    sort(ans.begin(), ans.end());
    return ans;
}

int main() {
    auto res = twoSingleMap({1, 2, 1, 3, 5, 2});
    cout << res[0] << " " << res[1] << "\\n";
    return 0;
}"""
    c189_o = INC + """vector<int> twoSingleXOR(const vector<int>& nums) {
    unsigned int x = 0;
    for (int v : nums) x ^= (unsigned int)v;
    unsigned int rightmostBit = x & (~x + 1U); // Safe LSB isolation across all 32 bits
    int a = 0, b = 0;
    for (int v : nums) {
        if ((unsigned int)v & rightmostBit) a ^= v;
        else b ^= v;
    }
    return (a < b) ? vector<int>{a, b} : vector<int>{b, a};
}

int main() {
    auto res = twoSingleXOR({1, 2, 1, 3, 5, 2});
    cout << res[0] << " " << res[1] << "\\n";
    auto res2 = twoSingleXOR({INT_MIN, 0, 5, 5});
    cout << res2[0] << " " << res2[1] << "\\n";
    return 0;
}"""
    std_problem(
        189, "XOR Cancellation", ["Rightmost Differing Bit Partition"],
        "Every element in `nums` appears twice except **two** distinct elements appearing once. Return those two unique numbers in ascending order in `O(N)` time and `O(1)` space.",
        "Integer array `nums`.", "Sorted 2-element result `[a, b]`.",
        ["All pairs cancel -> total XOR = `a ^ b` (`!= 0` since `a != b`)", "Any set bit in `a ^ b` means `a` and `b` differ at that bit; isolating the rightmost set bit `x & (~x + 1U)` splits them cleanly into two Single-Number-I buckets!"],
        "`[1, 2, 1, 3, 5, 2]` -> `3 5`; `[INT_MIN, 0, 5, 5]` -> `-2147483648 0`.",
        ["XORing all elements yields `x = a ^ b`. Pick any set bit of `x` (such as its rightmost set bit `x & -x` in unsigned) to partition `nums` into two buckets: identical duplicates land in the same bucket and cancel out, while `a` and `b` go into opposite buckets!"],
        [
            ap_obj("a1", "Hash Map Frequency", "brute", True, "Count element frequencies in `unordered_map` and collect those with count 1.",
                   "Hash lookup isolates singles.", ["Count all items.", "Collect count-1 entries and sort."],
                   c189_b, "3 5", make_trace("p189-a1-d1", "[1,2,1,3,5,2]", ["freq=1 keys", "Sorted"], [["3, 5", "3 5"]]),
                   "O(N) average", "O(N)", "Hash table uses O(N) memory.", "Fails O(1) space requirement.", stl=["unordered_map", "sort"], vis="bit"),
            ap_obj("a2", "XOR + Rightmost Set Bit Bucket Split", "optimal", True, "Find `x = a ^ b`, isolate rightmost set bit via unsigned arithmetic, and XOR each bucket separately.",
                   "Since `a != b`, `a ^ b != 0` has at least one set bit separating `a` and `b` while keeping all paired duplicates together.",
                   ["Compute unsigned `x = XOR of all elements`.", "Isolate LSB: `rm = x & (~x + 1U)`.", "Split elements into `a` (bit set) and `b` (bit unset), then return sorted `{a, b}`."],
                   c189_o, "3 5\n-2147483648 0",
                   make_trace("p189-a2-d1", "[1, 2, 1, 3, 5, 2]", ["Step", "Values", "Result"], [
                       ["1. Total XOR", "3 (011) ^ 5 (101)", "x = 6 (110)"],
                       ["2. Rightmost 1-bit", "x & (~x+1)", "bit 1 (010 = 2)"],
                       ["3. Partition by bit 1", "set: {2,2,3}->3 | unset: {1,1,5}->5", "[3, 5]"],
                   ]), "O(2N) = O(N)", "O(1)", "Two linear sweeps, constant variables.", "Use `unsigned int` so `x = INT_MIN` never causes signed `-x` overflow UB.", vis="bit"),
        ],
        "Total XOR gives `a ^ b`; split array by rightmost set bit `x & (~x + 1U)` so `a` and `b` cancel their own pairs separately.",
        "Find two unique numbers among duplicates in O(N), O(1).",
        ["Computing `x & -x` on signed `int` when `x == INT_MIN` (UB!) — always use `unsigned int`.", "Checking `x & rm == 1` instead of `(x & rm) != 0` (nonzero bitmask may be `2, 4, ...`, not `1`!)."],
        ["Includes negative / INT_MIN values", "Two-element array `[-1, 0]`"],
        "Highlight BOTH pitfalls (`INT_MIN` unsigned mask AND `!= 0` instead of `== 1`) — interviewers love checking those!",
        "XOR all -> LSB `x & (~x + 1U)` -> two buckets -> XOR each bucket.",
        ["Replaced `long x` + signed `int rightmost` with UB-free `unsigned int` LSB extraction and tested `{INT_MIN, 0, 5, 5}`."], [186]
    )

    # #190 Prime factors of a number
    c190_b = INC + """vector<int> primeFactorNaive(int n) {
    vector<int> ans;
    for (int i = 2; i <= n; i++) {
        while (n % i == 0) { ans.push_back(i); n /= i; }
    }
    return ans;
}

int main() {
    for (int x : primeFactorNaive(18)) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    c190_o = INC + """vector<int> primeFactorsSqrt(int n) {
    vector<int> factors;
    if (n <= 1) return factors;
    while (n % 2 == 0) { factors.push_back(2); n /= 2; }
    for (long long i = 3; i * i <= n; i += 2) {
        while (n % i == 0) { factors.push_back((int)i); n /= (int)i; }
    }
    if (n > 1) factors.push_back(n);
    return factors;
}

int main() {
    auto p1 = primeFactorsSqrt(18);
    for (size_t i = 0; i < p1.size(); i++) cout << (i ? " " : "") << p1[i];
    cout << "\\n";
    auto p2 = primeFactorsSqrt(25);
    for (size_t i = 0; i < p2.size(); i++) cout << (i ? " " : "") << p2[i];
    cout << "\\n";
    auto p3 = primeFactorsSqrt(97);
    for (size_t i = 0; i < p3.size(); i++) cout << (i ? " " : "") << p3[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        190, "Bit-Math & Number Theory", ["Trial Division up to sqrt(N)"],
        "Find all prime factors of positive integer `n` in non-decreasing order (with multiplicity).",
        "Integer `n >= 1`.", "Prime factors list.",
        ["Factor out `2` first, then iterate odd divisors `i` with `1LL * i * i <= n`", "After dividing out all prime factors `<= sqrt(n)`, any remaining `n > 1` is itself a prime factor!"],
        "`18 -> 2 3 3`; `25 -> 5 5`; `97 -> 97`.",
        ["Dividing out each found prime factor `i` shrinks `n` immediately, and because every composite `n` has a factor `<= sqrt(n)`, stopping at `i * i <= n` leaves at most one prime > `sqrt(n)`."],
        [
            ap_obj("a1", "Full Trial Division `2..n`", "brute", True, "Test every `i = 2..n` and divide out all powers of `i`.",
                   "Smallest divisor dividing remaining `n` is necessarily prime.",
                   ["For `i = 2..n`, divide while `n % i == 0`."],
                   c190_b, "2 3 3", make_trace("p190-a1-d1", "n=18", ["i", "n after"], [[2, 9], [3, "1 -> [2, 3, 3]"]]),
                   "O(n) worst (when n is prime)", "O(1) aux", "Scans all integers up to prime `n`.", "Slow (`O(N)`) when `n` itself is a large prime.", vis="table"),
            ap_obj("a2", "Odd Trial Division up to `sqrt(n)`", "optimal", True, "Divide out `2`s, loop odd `i` while `i * i <= n`, and append leftover `n > 1`.",
                   "At most one prime factor can exceed `sqrt(n)` cleanly.",
                   ["Divide out factor `2`.", "Loop `i = 3, 5, ...` with `(long long)i * i <= n`: divide out `i`.", "If `n > 1` push `n`."],
                   c190_o, "2 3 3\n5 5\n97",
                   make_trace("p190-a2-d1", "n = 60", ["Step", "Factor", "Remaining n"], [
                       ["Divide 2s", "2, 2", 15], ["i = 3", 3, 5], ["Loop ends (5*5 > 5)", "n=5 > 1 -> push 5", "1 -> [2,2,3,5]"],
                   ]), "O(sqrt(n)) worst", "O(1) aux", "Inner `while` shrinks `n`, outer checks `<= sqrt(n)/2` candidates.", "For many queries up to `MAX_N`, SPF sieve (#193) is faster.", vis="table")],
        "Divide out `2`s, try odd `i` while `1LL * i * i <= n`, and don't forget trailing prime `if (n > 1)`!",
        "Prime factorization of a single integer in O(sqrt(n)).",
        ["Forgetting `if (n > 1) factors.push_back(n);` (drops primes like `97` or `14 -> [2]` missing `7`!).", "Using `i * i <= n` in 32-bit `int` when `n` is near `INT_MAX`."],
        ["n == 1 -> []", "n is prime (97)", "n is power of 2 (16)"],
        "Use `n > 1` (works for `n == 2` too if factor-2 loop wasn't separate) and `long long i` for `i * i <= n`.",
        "Peel `2`s, check odd `i*i <= n`, append leftover `n > 1`.",
        ["Used `long long i` in `i * i <= n` to prevent overflow and `if (n > 1)` consistently."], [191, 193]
    )

    # #191 All Divisors of a Number
    c191_b = INC + """vector<int> divisorsBrute(int n) {
    vector<int> ans;
    for (int i = 1; i <= n; i++) if (n % i == 0) ans.push_back(i);
    return ans;
}

int main() {
    for (int x : divisorsBrute(6)) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    c191_o = INC + """vector<int> divisorsSqrt(int n) {
    vector<int> ans;
    if (n <= 0) return ans;
    for (long long i = 1; i * i <= n; i++) {
        if (n % i == 0) {
            ans.push_back((int)i);
            if (i != n / i) ans.push_back((int)(n / i));
        }
    }
    sort(ans.begin(), ans.end());
    return ans;
}

int main() {
    auto d1 = divisorsSqrt(36);
    for (size_t i = 0; i < d1.size(); i++) cout << (i ? " " : "") << d1[i];
    cout << "\\n";
    auto d2 = divisorsSqrt(8);
    for (size_t i = 0; i < d2.size(); i++) cout << (i ? " " : "") << d2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        191, "Bit-Math & Number Theory", ["Paired Divisors up to sqrt(N)"],
        "Return all positive divisors of integer `n` in ascending order.",
        "Positive integer `n`.", "Sorted list of all divisors.",
        ["Divisors pair up as `(i, n / i)` with `i <= sqrt(n)`", "Guard `if (i != n / i)` so a perfect square (like `6` in `36`) is only added once!"],
        "`36 -> 1 2 3 4 6 9 12 18 36`; `8 -> 1 2 4 8`.",
        ["Every divisor `i <= sqrt(n)` pairs with a larger divisor `n / i >= sqrt(n)`. Collecting both in one `O(sqrt(n))` pass (skipping duplicates at `i == n / i`) then sorting gives all divisors rapidly."],
        [
            ap_obj("a1", "Linear Scan `1..n`", "brute", True, "Test `n % i == 0` for all `i` from `1` to `n`.", "Checks every divisor.", ["Push `i` whenever `n % i == 0`."],
                   c191_b, "1 2 3 6", make_trace("p191-a1-d1", "n=6", ["Divisors"], [["1, 2, 3, 6"]]),
                   "O(N)", "O(d(N))", "Checks N candidates.", "Too slow for `n = 10^9`.", vis="table"),
            ap_obj("a2", "Square-Root Paired Divisors + Sort", "optimal", True, "Loop `i * i <= n`; when `n % i == 0`, add `i` and (if distinct) `n / i`, then sort.",
                   "Every factor pair `(i, n/i)` has `min(i, n/i) <= sqrt(n)`.",
                   ["Guard `n <= 0`.", "For `i = 1` while `i * i <= n`: add `i`, and `n / i` if `i != n / i`.", "Sort and return."],
                   c191_o, "1 2 3 4 6 9 12 18 36\n1 2 4 8",
                   make_trace("p191-a2-d1", "n = 36", ["i", "36 % i == 0?", "Added"], [
                       [1, "yes", "1, 36"], [2, "yes", "2, 18"], [3, "yes", "3, 12"], [4, "yes", "4, 9"], [6, "yes (6==36/6)", "6 (once!)"],
                   ]), "O(sqrt(N) + d(N) log d(N))", "O(d(N))", "At most `sqrt(N)` checks and `d(N) ~ O(N^(1/3))` divisors.", "Requires sorting (or two separate small/large vectors to merge in `O(d(N))`).", stl=["sort"], vis="table"),
        ],
        "Iterate `1LL * i * i <= n`, push `i` and `n / i` (only once if `i == n / i`), then sort.",
        "All divisors of integer N in sorted order.",
        ["Duplicating `sqrt(n)` on perfect squares (forgetting `i != n / i`).", "Calling `sqrt(n)` floating-point on huge integers vs exact `i * i <= n`."],
        ["Perfect square `n = 36`", "Prime `n = 13`", "n == 1 -> [1]"],
        "Mention you can even avoid `std::sort` by pushing `i` to `small` and `n / i` to `large` and reversing `large`!",
        "Loop `i*i <= n`, push `i` and distinct `n/i`, sort.",
        ["Used exact `long long i * i <= n` loop instead of floating-point `sqrt(n)` and added `n <= 0` guard."], [190]
    )

    # #192 Sieve of Eratosthenes
    c192 = INC + """vector<int> primesInRange(const vector<vector<int>>& queries) {
    if (queries.empty()) return {};
    int maxVal = 0;
    for (const auto& q : queries) maxVal = max(maxVal, q[1]);
    vector<bool> isPrime(max(2, maxVal + 1), true);
    isPrime[0] = isPrime[1] = false;
    for (long long i = 2; i * i <= maxVal; i++) {
        if (isPrime[(size_t)i]) {
            for (long long j = i * i; j <= maxVal; j += i) {
                isPrime[(size_t)j] = false;
            }
        }
    }
    vector<int> primeCount(maxVal + 1, 0);
    for (int i = 1; i <= maxVal; i++) {
        primeCount[i] = primeCount[i - 1] + (isPrime[i] ? 1 : 0);
    }
    vector<int> res;
    res.reserve(queries.size());
    for (const auto& q : queries) {
        int L = max(0, q[0]), R = q[1];
        if (R < L) { res.push_back(0); continue; }
        res.push_back(L == 0 ? primeCount[R] : primeCount[R] - primeCount[L - 1]);
    }
    return res;
}

int main() {
    for (int x : primesInRange({{2, 5}, {4, 7}, {0, 10}})) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        192, "Bit-Math & Number Theory", ["Sieve of Eratosthenes + Prefix Sum"],
        "Given `Q` range queries `[L, R]`, efficiently count how many prime numbers lie in each inclusive interval `[L, R]`.",
        "2D list of `[L, R]` integer queries.", "Prime count per query.",
        ["Mark multiples starting at `i * i` (smaller multiples `k * i` for `k < i` were already marked by smaller primes!)", "Build a prefix-sum array `primeCount` so every `[L, R]` query answers in `O(1)`"],
        "`[2, 5] -> 3`, `[4, 7] -> 2`, `[0, 10] -> 4` (`2, 3, 5, 7`).",
        ["Precompute primality up to `maxR` in `O(N log log N)` using the Sieve of Eratosthenes, then turn `isPrime` into a prefix-sum array so arbitrarily many `[L, R]` queries finish in `O(1)` each."],
        [ap_obj("a1", "Sieve of Eratosthenes + Prefix Sums", "optimal", True, "Sieve multiples `i*i..maxR` up to `sqrt(maxR)`, then answer `[L, R]` via prefix difference.",
                "Harmonic prime sum `sum(1/p)` yields `O(N log log N)` preprocessing plus `O(1)` per query.",
                ["Find `maxVal = max(R)`.", "Sieve primes up to `maxVal` starting inner loop at `j = i * i`.", "Compute `primeCount` prefix array and answer `primeCount[R] - primeCount[L - 1]`."],
                c192, "3 2 4",
                make_trace("p192-d1", "maxVal = 10", ["i", "Multiples Marked False", "primeCount[0..10]"], [
                    [2, "4, 6, 8, 10", "-"], [3, "9 (6 already marked)", "[0,0,1,2,2,3,3,4,4,4,4]"],
                ]), "O(M log log M + Q)", "O(M) where M = maxR", "Sieve takes O(M log log M); prefix lookup is O(1) per query.", "Needs Segmented Sieve if `R` reaches `10^9+` while `R - L <= 10^6`.", vis="table")],
        "Start inner sieve marking at `1LL * i * i`, build `primeCount` prefix sums, and answer `[L, R]` in `O(1)`.",
        "Count primes in multiple range queries.",
        ["Overflowing `int j = i * i` when `maxVal > 46340`.", "Forgetting `L == 0` when indexing `primeCount[L - 1]`."],
        ["L == 0 or 1", "R < 2 (all zeros)", "maxVal > 46340 -> `long long`"],
        "Mention WHY starting at `i * i` works (any composite `k * i` with `k < i` already has a prime factor `<= k < i`!).",
        "Sieve `j = i * i` in O(M log log M) + prefix count O(1) per query.",
        ["Removed Hinglish inline text, upgraded `i * i` to `long long`, and guarded `R < L` / `maxVal < 1`."], [190, 193]
    )

    # #193 Find Prime Factorisation of a Number using Sieve
    c193 = INC + """vector<int> buildSPF(int maxN) {
    vector<int> spf(maxN + 1);
    iota(spf.begin(), spf.end(), 0); // spf[i] = i initially
    for (long long i = 2; i * i <= maxN; i++) {
        if (spf[(size_t)i] == (int)i) {
            for (long long j = i * i; j <= maxN; j += i) {
                if (spf[(size_t)j] == (int)j) spf[(size_t)j] = (int)i;
            }
        }
    }
    return spf;
}

vector<vector<int>> factorizeQueries(const vector<int>& queries) {
    int maxN = 1;
    for (int x : queries) maxN = max(maxN, x);
    vector<int> spf = buildSPF(maxN);
    vector<vector<int>> ans;
    for (int x : queries) {
        vector<int> factors;
        while (x > 1) {
            factors.push_back(spf[x]);
            x /= spf[x];
        }
        ans.push_back(move(factors));
    }
    return ans;
}

int main() {
    auto res = factorizeQueries({2, 3, 4, 5, 6, 36});
    for (const auto& v : res) {
        for (size_t i = 0; i < v.size(); i++) cout << (i ? " " : "") << v[i];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        193, "Bit-Math & Number Theory", ["Smallest Prime Factor (SPF) Sieve"],
        "Given `Q` query integers, compute each integer's sorted prime factorization fast using a Smallest Prime Factor (SPF) sieve.",
        "List of query integers.", "Sorted prime factor lists for each query.",
        ["Initialize `spf[i] = i`; when `i` is prime, mark `spf[j] = i` for unmarked multiples `j = i * i, ...`", "Factorizing `x` takes only `O(log x)` divisions (`x /= spf[x]`) instead of `O(sqrt(x))`!"],
        "`{2, 3, 4, 5, 6, 36}` -> `[2]`, `[3]`, `[2, 2]`, `[5]`, `[2, 3]`, `[2, 2, 3, 3]`.",
        ["Precompute `spf[x]` (the smallest prime dividing `x`) in `O(M log log M)` time once, then factorize every query in `O(log x)` divisions by repeatedly dividing by `spf[x]`."],
        [ap_obj("a1", "Smallest Prime Factor (SPF) Precomputation", "optimal", True, "Sieve `spf[j] = i` on first hit (`spf[j] == j`), then divide each query `x` repeatedly by `spf[x]`.",
                "Because `spf[x] >= 2`, `x` halves at least every step -> `<= log2(x)` steps per query.",
                ["Init `spf[i] = i` via `iota`.", "For prime `i` (`spf[i] == i`), assign `spf[j] = i` for `j >= i * i` where `spf[j] == j`.", "Factorize: `while (x > 1) { push spf[x]; x /= spf[x]; }`."],
                c193, "2\n3\n2 2\n5\n2 3\n2 2 3 3",
                make_trace("p193-d1", "x = 36", ["x", "spf[x]", "Remaining x"], [
                    [36, 2, 18], [18, 2, 9], [9, 3, 3], [3, 3, "1 -> [2, 2, 3, 3]"],
                ]), "O(M log log M + Q log M)", "O(M)", "SPF table answers each query in logarithmic time.", "Memory O(M) limits `M` typically to ~10^7.", stl=["iota"], vis="table")],
        "Sieve `spf[x]` once in `O(M log log M)`; divide `x /= spf[x]` (`while (x > 1)`) for `O(log x)` factorization.",
        "Fast repeated prime factorization across many queries.",
        ["Writing `while (n != 1)` instead of `while (n > 1)` — infinite loop if query contains `0` or `1`!", "Starting inner loop at `j = i` with global `#define MAX_N` instead of dynamic `maxN`."],
        ["x == 1 or x <= 0", "Large `x` if queries exceed sieve limit"],
        "Explain how `iota` + `j = i * i` makes SPF cleaner and faster than `MAX_N = 100000` static arrays.",
        "Build `spf[j] = i` sieve, then peel `spf[x]` until `x == 1` in O(log x) per query.",
        ["Replaced `while (n != 1)` with `while (x > 1)` (prevents infinite loop on `0`) and started inner loop at `i * i` cleanly."], [190, 192]
    )

    # #194 Power (n, x)
    c194_rec = INC + """double powerRec(double x, long long n) {
    if (n == 0) return 1.0;
    if (n == 1) return x;
    if (n % 2 == 0) return powerRec(x * x, n / 2);
    return x * powerRec(x, n - 1);
}

double myPowRec(double x, int n) {
    long long exp = n;
    if (exp < 0) return 1.0 / powerRec(x, -exp);
    return powerRec(x, exp);
}

int main() {
    cout << myPowRec(2.0, 10) << "\\n";
    cout << myPowRec(2.0, -2) << "\\n";
    return 0;
}"""
    c194_bit = INC + """double myPowBitwise(double x, int n) {
    long long exp = n;
    if (exp < 0) { x = 1.0 / x; exp = -exp; }
    double ans = 1.0;
    while (exp > 0) {
        if (exp & 1LL) ans *= x;
        x *= x;
        exp >>= 1LL;
    }
    return ans;
}

int main() {
    cout << myPowBitwise(2.0, 10) << "\\n";
    cout << myPowBitwise(2.0, -2) << "\\n";
    cout << myPowBitwise(1.0, INT_MIN) << "\\n";
    return 0;
}"""
    std_problem(
        194, "Bit Shifting Arithmetic", ["Bitwise Binary Exponentiation"],
        "Calculate `x^n` using bitwise binary exponentiation (`O(log |n|)` time, `O(1)` iterative space) handling negative exponents and `INT_MIN`.",
        "Double `x` and 32-bit integer `n`.", "`x^n` as a `double`.",
        ["Inspecting bits of `exp` with `(exp & 1LL)` and `exp >>= 1LL` decomposes `n` into powers of 2 cleanly with `O(1)` stack space!"],
        "`2.0^10 = 1024`, `2.0^-2 = 0.25`, `1.0^INT_MIN = 1`.",
        ["Write `exp` in binary: whenever the current bit of `exp` is `1`, multiply `ans *= x`; in every step square `x *= x` and shift `exp >>= 1`."],
        [
            ap_obj("a1", "Recursive Squaring Exponentiation", "better", True, "Square `x` recursively on even `n/2` and factor `x` out on odd `n`.",
                   "Halves exponent each recursive step.", ["Cast `exp = n` to `long long`.", "Recurse `powerRec(x * x, n / 2)`."],
                   c194_rec, "1024\n0.25", make_trace("p194-a1-d1", "2.0^10", ["n", "Action"], [[10, "4.0^5"], [5, "4 * 4^4"], [4, "16^2 = 256*4 = 1024"]]),
                   "O(log |n|)", "O(log |n|) stack", "Logarithmic recursive depth.", "Uses O(log n) recursion stack.", vis="bit"),
            ap_obj("a2", "Iterative Bit-Shift Binary Exponentiation", "optimal", True, "Loop `while (exp > 0)`: multiply `ans *= x` when `exp & 1`, square `x *= x`, right-shift `exp >>= 1`.",
                   "Scans binary digits of `exp` from LSB to MSB in O(1) extra space.",
                   ["Cast `long long exp = n`; if `exp < 0`, `x = 1/x, exp = -exp`.", "While `exp > 0`: if `exp & 1` `ans *= x`; `x *= x; exp >>= 1;`."],
                   c194_bit, "1024\n0.25\n1",
                   make_trace("p194-a2-d1", "x=2, exp=10 (1010)", ["exp (bin)", "bit0", "ans", "next x"], [
                       ["10 (1010)", 0, 1, 4], ["5 (101)", 1, 4, 16], ["2 (10)", 0, 4, 256], ["1 (1)", 1, "4*256 = 1024", "-"],
                   ]), "O(log |n|)", "O(1)", "Zero recursion stack, <= 32 iterations.", "Strict O(1) space improvement over recursive #153.", vis="bit"),
        ],
        "Iterative bitwise `while (exp) { if (exp & 1) ans *= x; x *= x; exp >>= 1; }` runs in O(log n), O(1) space.",
        "Fast power `x^n` using bitwise exponentiation.",
        ["Forgetting `long long exp = n` before negating `n = INT_MIN`."],
        ["n == 0 -> 1", "n == INT_MIN"],
        "Prefer iterative bitwise binary exponentiation over recursion in production/interviews because it achieves strict O(1) space.",
        "Bitwise loop: if `(exp & 1)` multiply `ans *= x`; square `x`, shift `exp >>= 1`.",
        ["Promoted `long` to `long long` in `powerRec` (Windows 64-bit LLP64 keeps `long` as 32-bit, which overflows on `INT_MIN`!) and added strict O(1)-space bitwise loop."], [153, 154]
    )


if __name__ == "__main__":
    BIT_PATTERNS = [
        {"clue": "Test/set/clear/toggle single bit or parity", "technique": "`(u >> i) & 1`, `n | (1<<i)`, `n & ~(1<<i)`, `n ^ (1<<i)`, `n & 1`.", "seenIn": "#177-#179, #182"},
        {"clue": "Power of 2 or count set bits", "technique": "Brian Kernighan `n & (n - 1)` strips lowest set bit in O(1)/O(k).", "seenIn": "#180, #181, #185"},
        {"clue": "Pairs appear twice except 1 or 2 unique items / XOR range", "technique": "XOR cancels duplicates (`a^a=0`); split 2 uniques by `x & (~x + 1U)`; mod-4 prefix for `[L, R]`.", "seenIn": "#183, #186, #188, #189"},
        {"clue": "Primes, divisors, fast factorization", "technique": "Trial division up to `sqrt(N)`, Sieve `i*i` + prefix sums, and SPF `x /= spf[x]`.", "seenIn": "#190-#193"},
    ]
    build_bits()
    finalize_chapter(177, 194, "bit-manipulation", BIT_PATTERNS, "Bit Manipulation")
