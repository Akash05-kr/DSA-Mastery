from dsa_gen_helpers import INC, ap_obj, make_trace, std_problem


def build_sq_part1():
    # #195 Implement Stack using Array
    c195 = INC + """class ArrayStack {
    vector<int> arr;
    int cap, topIdx;
public:
    ArrayStack(int size = 1000) : arr(size), cap(size), topIdx(-1) {}
    void push(int x) {
        if (topIdx >= cap - 1) { cout << "Stack overflow\\n"; return; }
        arr[++topIdx] = x;
    }
    int pop() {
        if (isEmpty()) return -1;
        return arr[topIdx--];
    }
    int top() const {
        if (isEmpty()) return -1;
        return arr[topIdx];
    }
    bool isEmpty() const { return topIdx == -1; }
    int size() const { return topIdx + 1; }
};

int main() {
    ArrayStack st(4);
    st.push(5);
    st.push(10);
    cout << st.top() << " " << st.pop() << " " << (st.isEmpty() ? "true" : "false") << "\\n";
    return 0;
}"""
    std_problem(
        195, "Stack & Queue Foundations", ["Fixed-Capacity Array Stack"],
        "Implement a LIFO Stack supporting `push(x)`, `pop()`, `top()`, and `isEmpty()` backed by an array in `O(1)` time per operation.",
        "Stack operations (`push`, `pop`, `top`, `isEmpty`).", "Outputs for sample operations.",
        ["Initialize `topIdx = -1`", "Guard overflow (`topIdx >= cap - 1`) on `push` and underflow (`topIdx == -1`) on `pop`/`top`"],
        "`push(5), push(10)` -> `top()=10`, `pop()=10`, `isEmpty()=false`.",
        ["Keep a single cursor `topIdx` starting at `-1`. `push` increments `topIdx` and writes; `pop` reads `arr[topIdx]` and decrements `topIdx`."],
        [ap_obj("a1", "Array-Backed Stack (`topIdx` Cursor)", "optimal", True, "Maintain `topIdx = -1` inside a fixed-capacity buffer checking overflow and underflow.",
                "Contiguous indexing gives strict `O(1)` worst-case runtime per operation.",
                ["Allocate buffer of `cap`, set `topIdx = -1`.", "`push`: check `topIdx + 1 < cap`, write `arr[++topIdx]`.", "`pop`: check `!isEmpty()`, return `arr[topIdx--]`."],
                c195, "10 10 false",
                make_trace("p195-d1", "push 5, push 10, pop", ["Op", "topIdx", "Buffer Top", "Out"], [
                    ["push(5)", 0, 5, "-"], ["push(10)", 1, 10, "-"], ["pop()", 0, 5, 10],
                ]), "O(1) per op", "O(capacity)", "Direct array indexing takes constant cycles.", "Fixed capacity unless doubled dynamically (like `std::vector`).", vis="stack-queue")],
        "`topIdx = -1`; increment before write on `push`, read before decrement on `pop`, always check bounds.",
        "Build fixed-size LIFO stack over array.",
        ["Checking `topIdx == capacity` instead of `capacity - 1` (off-by-one overflow!)."],
        ["Pop/top on empty stack -> -1", "Push on full stack"],
        "Compare `vector<int>` vs raw `new int[capacity]` (RAII prevents leaks if exceptions happen).",
        "Array + `topIdx = -1`: `push` does `++topIdx`, `pop` does `topIdx--`.",
        ["Used RAII `vector<int>` instead of raw `new[]` to prevent rule-of-three shallow-copy double-frees."], [199]
    )

    # #196 Implement Queue Using Array
    c196 = INC + """class ArrayQueue {
    vector<int> arr;
    int start, end, curSize, maxSize;
public:
    ArrayQueue(int cap = 10) : arr(cap), start(-1), end(-1), curSize(0), maxSize(cap) {}
    void push(int x) {
        if (curSize == maxSize) { cout << "Queue is full\\n"; return; }
        if (curSize == 0) { start = 0; end = 0; }
        else end = (end + 1) % maxSize;
        arr[end] = x;
        curSize++;
    }
    int pop() {
        if (isEmpty()) return -1;
        int val = arr[start];
        if (curSize == 1) { start = -1; end = -1; }
        else start = (start + 1) % maxSize;
        curSize--;
        return val;
    }
    int peek() const { return isEmpty() ? -1 : arr[start]; }
    bool isEmpty() const { return curSize == 0; }
};

int main() {
    ArrayQueue q(3);
    q.push(5); q.push(10);
    cout << q.peek() << " " << q.pop() << " " << (q.isEmpty() ? "true" : "false") << "\\n";
    q.push(20); q.push(30); q.push(40);
    cout << q.pop() << " " << q.pop() << " " << q.pop() << "\\n";
    return 0;
}"""
    std_problem(
        196, "Stack & Queue Foundations", ["Circular Array Modulo Buffer"],
        "Implement a FIFO Queue backed by a fixed-size circular array supporting `O(1)` `push(x)`, `pop()`, `peek()`, and `isEmpty()`.",
        "Queue operations.", "Outputs for FIFO & wrap-around checks.",
        ["Use modulo arithmetic `(idx + 1) % maxSize` so freed front slots are reused!", "Track `curSize` explicitly to distinguish empty (`curSize == 0`) vs full (`curSize == maxSize`) cleanly"],
        "`push(5), push(10), peek()=5, pop()=5`.",
        ["Maintain `start` (front), `end` (rear), and `curSize` over a ring buffer of size `maxSize`. Advancing pointers modulo `maxSize` eliminates `O(N)` array shifts on `pop`."],
        [ap_obj("a1", "Circular Buffer with `curSize` Counter", "optimal", True, "Advance `end` and `start` modulo `maxSize` while tracking `curSize`.",
                "Tracking `curSize` cleanly separates empty vs full states without sacrificing 1 buffer slot.",
                ["Check `curSize == maxSize` before pushing.", "Wrap `end = (end + 1) % maxSize` (reset to 0 if `curSize == 0`).", "On `pop`: read `arr[start]`, wrap `start`, decrement `curSize` (reset `-1` if `curSize == 1`)."],
                c196, "5 5 false\nQueue is full\n10 20 30",
                make_trace("p196-d1", "cap=3", ["Op", "start", "end", "curSize"], [
                    ["push(5)", 0, 0, 1], ["push(10)", 0, 1, 2], ["pop() -> 5", 1, 1, 1], ["push(20), push(30)", 1, "0 (wrapped!)", 3],
                ]), "O(1) per op", "O(capacity)", "Modulo arithmetic wraps in O(1).", "Fixed capacity ring buffer.", vis="stack-queue")],
        "Wrap `start` and `end` modulo `maxSize` and track `curSize` for `O(1)` ring-buffer FIFO.",
        "Circular array queue implementation.",
        ["Using linear `start++` without `% maxSize` (runs out of array space even after elements pop!)."],
        ["Pop to empty (`curSize == 1` reset)", "Wrap-around fill after pops"],
        "Explain why `curSize` makes empty vs full trivial compared to `start == (end + 1) % N` sentinel tricks.",
        "Modulo `(idx + 1) % maxSize` + `curSize` gives O(1) circular queue.",
        ["Replaced raw `new int[]` (source omitted `~ArrayQueue()` destructor -> leak) with `vector<int>` and added wrap-around test."], [200]
    )

    # #197 Implement Stack using single Queue
    c197 = INC + """class QueueStack {
    queue<int> q;
public:
    void push(int x) {
        int s = (int)q.size();
        q.push(x);
        for (int i = 0; i < s; i++) {
            q.push(q.front());
            q.pop();
        }
    }
    int pop() {
        if (q.empty()) return -1;
        int val = q.front();
        q.pop();
        return val;
    }
    int top() const { return q.empty() ? -1 : q.front(); }
    bool isEmpty() const { return q.empty(); }
};

int main() {
    QueueStack st;
    st.push(4);
    st.push(8);
    cout << st.pop() << " " << st.top() << " " << (st.isEmpty() ? "true" : "false") << "\\n";
    return 0;
}"""
    std_problem(
        197, "Stack & Queue Foundations", ["Queue Self-Rotation"],
        "Implement a LIFO Stack using only **one** standard FIFO `queue<int>`.",
        "Stack operations.", "`pop`, `top`, `isEmpty` results.",
        ["Push `x` to back, then pop & re-push the `s` elements that were ahead of it so `x` sits at the queue's front!"],
        "`push(4), push(8)` -> `pop() = 8`, `top() = 4`.",
        ["After pushing `x` onto a queue of size `s`, rotating the previous `s` front elements to the back puts the newest element at `q.front()`, turning FIFO pops into LIFO pops."],
        [ap_obj("a1", "Rotate-on-Push Single Queue", "optimal", True, "On `push(x)`, enqueue `x` and cycle the prior `s` elements behind it.",
                "Every push preserves reverse-insertion order at `q.front()`, so `pop`/`top` are O(1).",
                ["Record `s = q.size()`.", "Push `x`.", "Loop `s` times: `q.push(q.front()); q.pop();`."],
                c197, "8 4 false",
                make_trace("p197-d1", "push(4), push(8)", ["Op", "Before Rotate", "After Rotate (front->back)"], [
                    ["push(4)", "[4]", "[4]"], ["push(8)", "[4, 8]", "rotate 1 item -> [8, 4]"], ["pop()", "[8, 4]", "[4] (returns 8)"],
                ]), "push: O(N); pop/top: O(1)", "O(N)", "Rotates N existing items on each push.", "Write-heavy workloads pay O(N) per push.", stl=["queue"], vis="stack-queue")],
        "Capture `s = q.size()` BEFORE `q.push(x)`, then rotate `s` items behind `x`.",
        "Simulate LIFO stack with a single FIFO queue.",
        ["Capturing `q.size()` *after* pushing `x` (rotates `s + 1` items and puts `x` back at the rear!)."],
        ["Empty pop/top -> -1", "Single element"],
        "Point out the exact 2-line order trap (`s = q.size()` BEFORE `q.push(x)`!).",
        "Push `x`, then cycle old `s` elements to rear so newest lands at front.",
        ["Added empty guards to `pop()` and `top()`."], [198]
    )

    # #198 Implement Queue using Stack
    c198_1 = INC + """class QueueCostlyPush {
    stack<int> s1, s2;
public:
    void push(int x) {
        while (!s1.empty()) { s2.push(s1.top()); s1.pop(); }
        s1.push(x);
        while (!s2.empty()) { s1.push(s2.top()); s2.pop(); }
    }
    int pop() {
        if (s1.empty()) return -1;
        int v = s1.top(); s1.pop();
        return v;
    }
    int peek() const { return s1.empty() ? -1 : s1.top(); }
    bool isEmpty() const { return s1.empty(); }
};

int main() {
    QueueCostlyPush q;
    q.push(4); q.push(8);
    cout << q.pop() << " " << q.peek() << " " << (q.isEmpty() ? "true" : "false") << "\\n";
    return 0;
}"""
    c198_2 = INC + """class AmortizedStackQueue {
    stack<int> input, output;
    void shift() {
        if (output.empty()) {
            while (!input.empty()) { output.push(input.top()); input.pop(); }
        }
    }
public:
    void push(int x) { input.push(x); }
    int pop() {
        shift();
        if (output.empty()) return -1;
        int v = output.top(); output.pop();
        return v;
    }
    int peek() {
        shift();
        return output.empty() ? -1 : output.top();
    }
    bool isEmpty() const { return input.empty() && output.empty(); }
};

int main() {
    AmortizedStackQueue q;
    q.push(4); q.push(8); q.push(12);
    cout << q.pop() << " " << q.peek() << " " << (q.isEmpty() ? "true" : "false") << "\\n";
    return 0;
}"""
    std_problem(
        198, "Stack & Queue Foundations", ["Amortized Two-Stack Transfer"],
        "Implement a FIFO Queue using two LIFO stacks, optimizing to `O(1)` amortized time per operation.",
        "Queue operations.", "`pop`, `peek`, `isEmpty` results.",
        ["Lazy transfer (`input -> output` ONLY when `output.empty()`) ensures every element moves `input -> output` at most ONCE in its lifetime -> strict `O(1)` amortized!"],
        "`push(4), push(8), pop()=4, peek()=8`.",
        ["Moving elements back and forth on every `push` makes `push` O(N). Instead, push lazily onto `input`, and reverse `input` into `output` ONLY when `output` becomes empty."],
        [
            ap_obj("a1", "Eager Transfer on Push (`O(N)` push)", "brute", True, "Move `s1 -> s2`, push `x` to `s1`, move `s2 -> s1` so oldest stays on `s1.top()`.",
                   "Maintains FIFO front at `s1.top()` continuously.", ["Transfer `s1 <-> s2` around `push`."],
                   c198_1, "4 8 false", make_trace("p198-a1-d1", "push 4, 8", ["Op", "s1 top->bot"], [["push(4)", "[4]"], ["push(8)", "[4, 8]"]]),
                   "push: O(N); pop/peek: O(1)", "O(N)", "Every push pours stack twice.", "O(N) every push.", stl=["stack"], vis="stack-queue"),
            ap_obj("a2", "Lazy `input` / `output` Stacks (`O(1)` Amortized)", "optimal", True, "Push to `input`; on `pop`/`peek`, transfer `input -> output` ONLY if `output` is empty.",
                   "Each item is pushed to `input`, transferred once to `output`, and popped once = 3 stack ops max -> `O(1)` amortized.",
                   ["`push`: `input.push(x)`.", "`shift()`: if `output.empty()`, pour all `input` into `output`.", "`pop`/`peek`: call `shift()` and access `output.top()`."],
                   c198_2, "4 8 false",
                   make_trace("p198-a2-d1", "push 4, 8, 12 -> pop", ["Op", "input", "output (top->bot)"], [
                       ["push 4,8,12", "[12, 8, 4]", "[]"], ["pop() triggers shift", "[]", "[4, 8, 12] -> pops 4!"], ["peek()", "[]", "[8, 12] -> 8"],
                   ]), "O(1) amortized (O(N) worst single pop)", "O(N)", "Potential argument: every item moves `input -> output` at most once.", "Worst-case latency spike during `shift()`.", stl=["stack"], vis="stack-queue"),
        ],
        "Push to `input` in O(1); pour `input -> output` ONLY when `output.empty()` -> O(1) amortized.",
        "Queue from two stacks in O(1) amortized.",
        ["Pouring `input -> output` even when `output` is NOT empty (destroys FIFO order!)."],
        ["Pop when empty -> -1", "`isEmpty()` must check BOTH `input.empty() && output.empty()`"],
        "Always explain the amortized potential argument: at most 1 `input -> output` transfer per pushed item.",
        "Lazy transfer `input -> output` only when `output` empties gives O(1) amortized.",
        ["Extracted shared `shift()` helper cleanly without duplicating transfer loops in `pop`/`peek`."], [197]
    )

    # #199 Implement Stack using Linked List
    c199 = INC + """struct SNode {
    int val;
    SNode* next;
    SNode(int x, SNode* n = nullptr) : val(x), next(n) {}
};

class LinkedListStack {
    SNode* head = nullptr;
    int sz = 0;
public:
    ~LinkedListStack() { while (head) { SNode* t = head; head = head->next; delete t; } }
    void push(int x) { head = new SNode(x, head); sz++; }
    int pop() {
        if (!head) return -1;
        int val = head->val;
        SNode* tmp = head;
        head = head->next;
        delete tmp;
        sz--;
        return val;
    }
    int top() const { return head ? head->val : -1; }
    bool isEmpty() const { return sz == 0; }
};

int main() {
    LinkedListStack st;
    st.push(3); st.push(7);
    cout << st.pop() << " " << st.top() << " " << (st.isEmpty() ? "true" : "false") << "\\n";
    return 0;
}"""
    std_problem(
        199, "Stack & Queue Foundations", ["Head-Pointer Linked Stack"],
        "Implement a dynamically-sized Stack using a singly linked list where `head` is the stack top.",
        "Stack operations.", "`pop`, `top`, `isEmpty` results.",
        ["Inserting and deleting at `head` both run in `O(1)` time with unlimited dynamic growth", "Include destructor cleanup so remaining nodes don't leak"],
        "`push(3), push(7), pop()=7, top()=3`.",
        ["Use the singly linked list's `head` pointer as the stack top: `push` prepends a node before `head`, and `pop` removes and frees `head`."],
        [ap_obj("a1", "Singly Linked List Head Stack", "optimal", True, "Prepend at `head` on `push`, unlink and `delete` at `head` on `pop`.",
                "Singly linked head operations take strictly O(1) without array resizing copies.",
                ["`push(x)`: `head = new SNode(x, head); sz++;`.", "`pop()`: guard `!head`, unlink `head`, delete old head, return value."],
                c199, "7 3 false",
                make_trace("p199-d1", "push 3, push 7, pop", ["Op", "head chain", "Out"], [
                    ["push(3)", "3->null", "-"], ["push(7)", "7->3->null", "-"], ["pop()", "3->null", 7],
                ]), "O(1) per op", "O(N)", "Dynamic nodes allocated as needed.", "1 pointer overhead per element + non-contiguous cache locality.", vis="stack-queue")],
        "Prepend/unlink at `head` for O(1) unbounded dynamic stack.",
        "Unbounded stack via singly linked list.",
        ["Appending/deleting at the *tail* instead of *head* (makes `pop` O(N)!).", "Forgetting `delete` on `pop`."],
        ["Pop/top when `head == nullptr`"],
        "Mention RAII destructor freeing remaining nodes when stack goes out of scope.",
        "Operate exclusively at `head` for O(1) `push` and `pop`.",
        ["Added RAII destructor `~LinkedListStack()` freeing remaining nodes cleanly."], [195, 200]
    )

    # #200 Implement Queue using Linked List
    c200 = INC + """struct QNode {
    int val;
    QNode* next;
    QNode(int x) : val(x), next(nullptr) {}
};

class LinkedListQueue {
    QNode *start = nullptr, *end = nullptr;
    int sz = 0;
public:
    ~LinkedListQueue() { while (start) { QNode* t = start; start = start->next; delete t; } }
    void push(int x) {
        QNode* node = new QNode(x);
        if (!start) start = end = node;
        else { end->next = node; end = node; }
        sz++;
    }
    int pop() {
        if (!start) return -1;
        int val = start->val;
        QNode* tmp = start;
        start = start->next;
        if (!start) end = nullptr;
        delete tmp;
        sz--;
        return val;
    }
    int peek() const { return start ? start->val : -1; }
    bool isEmpty() const { return sz == 0; }
};

int main() {
    LinkedListQueue q;
    q.push(3); q.push(7);
    cout << q.peek() << " " << q.pop() << " " << (q.isEmpty() ? "true" : "false") << "\\n";
    cout << q.pop() << " " << (q.isEmpty() ? "true" : "false") << "\\n";
    return 0;
}"""
    std_problem(
        200, "Stack & Queue Foundations", ["Front/Rear Linked Queue"],
        "Implement a dynamically-sized FIFO Queue using a singly linked list with `start` (front) and `end` (rear) pointers.",
        "Queue operations.", "`peek`, `pop`, `isEmpty` results.",
        ["Maintain `start` (pop head) and `end` (push tail)", "Reset `end = nullptr` whenever `pop()` empties the queue (`if (!start) end = nullptr`)!"],
        "`push(3), push(7), peek()=3, pop()=3, pop()=7`.",
        ["Enqueue at `end->next` and dequeue from `start` so both ends operate in strictly `O(1)` without size limits."],
        [ap_obj("a1", "Dual-Pointer (`start`, `end`) Linked Queue", "optimal", True, "Enqueue at `end` and dequeue at `start`, syncing both pointers on empty transitions.",
                "`start` serves front FIFO removals in O(1); `end` serves rear insertions in O(1).",
                ["`push`: if `!start`, set `start = end = node`; else `end->next = node; end = node;`.", "`pop`: save `start->val`, move `start = start->next`, reset `end = nullptr` if `!start`, delete old node."],
                c200, "3 3 false\n7 true",
                make_trace("p200-d1", "push 3, push 7, pop, pop", ["Op", "start..end", "Out"], [
                    ["push(3), push(7)", "3 -> 7", "-"], ["pop() -> 3", "7", 3], ["pop() -> 7", "null (both start & end null)", 7],
                ]), "O(1) per op", "O(N)", "Constant pointer updates.", "Pointer overhead per element vs contiguous circular array.", vis="stack-queue")],
        "Enqueue at `end`, dequeue from `start`, and reset `end = nullptr` when `start` becomes null.",
        "Dynamic unbounded FIFO queue via linked list.",
        ["Forgetting `if (!start) end = nullptr;` when popping the last element (leaves `end` as a dangling pointer to freed memory!)."],
        ["Enqueue after popping queue empty"],
        "Explicitly highlight the dangling-`end` invariant on emptying the queue.",
        "Keep `start` + `end` pointers; reset `end = nullptr` when popping last node.",
        ["Fixed dangling `end` pointer when queue empties on `pop()` (`if (!start) end = nullptr;`) and added RAII destructor."], [196, 199]
    )

    # #201 Check for Balanced Parentheses
    c201 = INC + """bool isValidBrackets(const string& s) {
    stack<char> st;
    for (char ch : s) {
        if (ch == '(' || ch == '{' || ch == '[') {
            st.push(ch);
        } else {
            if (st.empty()) return false;
            char top = st.top();
            st.pop();
            if ((ch == ')' && top != '(') ||
                (ch == '}' && top != '{') ||
                (ch == ']' && top != '[')) {
                return false;
            }
        }
    }
    return st.empty();
}

int main() {
    cout << (isValidBrackets("()[{}()]") ? "True" : "False") << "\\n";
    cout << (isValidBrackets("[( )") ? "True" : "False") << "\\n";
    cout << (isValidBrackets("([)]") ? "True" : "False") << "\\n";
    return 0;
}"""
    std_problem(
        201, "Bracket & Expression Stacks", ["LIFO Bracket Matching"],
        "Given a string containing `(`, `)`, `{`, `}`, `[`, `]`, return whether all brackets are closed in valid matching nested order.",
        "Bracket string `s`.", "`True` or `False`.",
        ["Multiple bracket types (`()`, `{}`, `[]`) require a stack (a single depth counter only works for 1 type `()`, not `([)]`!)", "Check `st.empty()` both before popping a closing bracket AND at the very end"],
        "`\"()[{}()]\" -> True`; `\"([)]\" -> False`.",
        ["Every closing bracket must match the *most recent* unmatched opening bracket — exact LIFO semantics. Push openers onto a stack and verify every closer pops its exact matching opener."],
        [ap_obj("a1", "Stack Matching Open & Close Brackets", "optimal", True, "Push `(`, `{`, `[`; on any closer verify non-empty matching top and pop; return `st.empty()`.",
                "Crossed brackets like `([)]` fail immediately because `top` is `'['` when `')'` arrives.",
                ["Iterate chars: push opening brackets.", "On closing bracket: if `st.empty()` or mismatch return `false`, else pop.", "Return `st.empty()`."],
                c201, "True\nFalse\nFalse",
                make_trace("p201-d1", "s = \"()[{}]\"", ["char", "stack after", "Status"], [
                    ["(", "(", "push"], [")", "[]", "matches ("], ["[", "[", "push"], ["{", "[{", "push"], ["}", "[", "matches {"], ["]", "[]", "end -> empty -> True"],
                ]), "O(N)", "O(N)", "Each character pushed/popped at most once.", "Worst case stores N/2+ openers.", stl=["stack"], vis="stack-queue")],
        "Push openers; every closer must see a matching top opener; finish with `st.empty()`.",
        "Validate multi-type balanced parentheses.",
        ["Returning `true` at the end when leftover unclosed `'((('` remain in the stack!", "Using a scalar counter for mixed `()[]` brackets."],
        ["Only closers `\")]}\"`", "Leftover openers `\"((\"`", "Interleaved `\"([)]\"`", "Empty string -> True"],
        "Tip: pushing the *expected closer* (`')'` when seeing `'('`) simplifies mismatch check to `if (st.empty() || st.top() != ch) return false;`!",
        "Stack LIFO matching; verify `!st.empty()` on closers and `st.empty()` at end.",
        [], [99, 107]
    )

    # #202 Implement Min Stack : O(2N) and O(N) Space Complexity
    c202_b = INC + """class MinStackPair {
    stack<pair<int, int>> st;
public:
    void push(int val) {
        int mini = st.empty() ? val : min(val, st.top().second);
        st.push({val, mini});
    }
    void pop() { if (!st.empty()) st.pop(); }
    int top() const { return st.empty() ? -1 : st.top().first; }
    int getMin() const { return st.empty() ? -1 : st.top().second; }
};

int main() {
    MinStackPair s;
    s.push(-2); s.push(0); s.push(-3);
    cout << s.getMin() << " ";
    s.pop();
    cout << s.top() << " " << s.getMin() << "\\n";
    return 0;
}"""
    c202_o = INC + """class MinStackEncoded {
    stack<long long> st;
    long long mini = LLONG_MAX;
public:
    void push(int val) {
        long long v = val;
        if (st.empty()) {
            mini = v;
            st.push(v);
        } else if (v >= mini) {
            st.push(v);
        } else {
            st.push(2 * v - mini); // Encoded value is strictly < v < new mini
            mini = v;
        }
    }
    void pop() {
        if (st.empty()) return;
        long long x = st.top();
        st.pop();
        if (x < mini) {
            mini = 2 * mini - x; // Recover previous minimum cleanly
        }
    }
    int top() const {
        if (st.empty()) return -1;
        long long x = st.top();
        return (int)(x >= mini ? x : mini);
    }
    int getMin() const { return st.empty() ? -1 : (int)mini; }
};

int main() {
    MinStackEncoded s;
    s.push(-2); s.push(0); s.push(-3);
    cout << s.getMin() << " ";
    s.pop();
    cout << s.top() << " " << s.getMin() << "\\n";
    s.push(INT_MIN);
    cout << s.top() << " " << s.getMin() << "\\n";
    return 0;
}"""
    std_problem(
        202, "Design Stacks", ["Prefix Minimum Pair Stack", "2*val - min Encoding"],
        "Design a stack supporting `push`, `pop`, `top`, and `getMin()` all in `O(1)` time.",
        "MinStack operations.", "`getMin` and `top` values.",
        ["MUST use `long long` for `2 * v - mini` in the single-stack encoding — `2 * INT_MIN` overflows signed 32-bit `int`!"],
        "`push(-2), push(0), push(-3)` -> `getMin()=-3`; `pop()` -> `top()=0, getMin()=-2`.",
        ["Approach 1 pushes `(val, minSoFar)` pairs (`O(2N)` space). Approach 2 stores a single encoded sentinel `2*v - oldMin < v` whenever `v < mini`, recovering `oldMin = 2*mini - encoded` on pop (`O(N)` space)!"],
        [
            ap_obj("a1", "Stack of `(val, minSoFar)` Pairs (`O(2N)`)", "better", True, "Store running minimum alongside every element pushed onto the stack.",
                   "Top pair always holds the exact prefix minimum at that stack height.",
                   ["On `push(val)`: push `{val, st.empty() ? val : min(val, st.top().second)}`.", "`top()` returns `.first`, `getMin()` returns `.second`."],
                   c202_b, "-3 0 -2", make_trace("p202-a1-d1", "push -2, 0, -3", ["Op", "Stack (top->bot)"], [
                       ["push(-2)", "[(-2,-2)]"], ["push(0)", "[(0,-2), (-2,-2)]"], ["push(-3)", "[(-3,-3), (0,-2), (-2,-2)]"],
                   ]), "O(1) all ops", "O(2N)", "No arithmetic overflow risk, trivial logic.", "Uses 2 integers per element instead of 1.", stl=["stack"], vis="stack-queue"),
            ap_obj("a2", "Single-Stack Reversible Encoding (`O(N)`)", "optimal", True, "When `v < mini`, push `2*v - mini` (in `long long`) and update `mini = v`; restore `mini = 2*mini - x` when popping `x < mini`.",
                   "Since `v < mini => 2v - mini < v`, any stored stack element strictly below `mini` uniquely signals a sentinel holding the previous min delta.",
                   ["Use `stack<long long>` + `long long mini`.", "If `v < mini`, push `2*v - mini` and set `mini = v`.", "On `pop()`: if `top < mini`, restore `mini = 2*mini - top`.", "On `top()`: return `top < mini ? mini : top`."],
                   c202_o, "-3 0 -2\n-2147483648 -2147483648",
                   make_trace("p202-a2-d1", "push 5, 3, 2 -> pop -> pop", ["Op", "Encoded/Raw", "Stack Top", "mini"], [
                       ["push(5)", "raw 5", 5, 5], ["push(3)", "2*3-5 = 1 < 3", 1, 3], ["push(2)", "2*2-3 = 1 < 2", 1, 2], ["pop()", "1 < 2 -> 2*2-1=3", 1, 3],
                   ]), "O(1) all ops", "O(N)", "One `long long` per stack entry + 1 scalar `mini`.", "Requires 64-bit `long long` to prevent 32-bit `2*v - mini` overflow.", stl=["stack"], vis="stack-queue"),
        ],
        "Encode `2*v - oldMin` in `long long` whenever pushing a new strict minimum; `x < mini` identifies sentinels on `pop`/`top`.",
        "O(1) minimum query stack.",
        ["Using 32-bit `int` in `2 * value - mini` — crashes/wraps on `INT_MIN`!", "Returning encoded `st.top()` directly in `top()` when `st.top() < mini` (must return `mini`!)."],
        ["INT_MIN / INT_MAX extreme pushes", "Repeated identical minimum values (`push(2), push(2)`)"],
        "Use strict `v < mini` (instead of `<=`) or note `v == mini` needs no encoding — keeping `2*v - mini == mini` distinguishable!",
        "Single `long long` stack encoding `2*v - mini` recovers old minimums in O(1).",
        ["Upgraded source `stack<int>` / `int mini` to `stack<long long>` / `long long mini` (fixes `INT_MIN` signed overflow UB) and added `INT_MIN` test case."], [195]
    )

    # #203 Infix to Postfix
    c203 = INC + """int precOp(char c) {
    if (c == '^') return 3;
    if (c == '*' || c == '/') return 2;
    if (c == '+' || c == '-') return 1;
    return -1;
}

string infixToPostfix(const string& s) {
    stack<char> st;
    string result;
    for (char c : s) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            result += c;
        } else if (c == '(') {
            st.push(c);
        } else if (c == ')') {
            while (!st.empty() && st.top() != '(') {
                result += st.top();
                st.pop();
            }
            if (!st.empty()) st.pop();
        } else {
            while (!st.empty() && st.top() != '(' &&
                   (precOp(c) < precOp(st.top()) || (precOp(c) == precOp(st.top()) && c != '^'))) {
                result += st.top();
                st.pop();
            }
            st.push(c);
        }
    }
    while (!st.empty()) {
        result += st.top();
        st.pop();
    }
    return result;
}

int main() {
    cout << infixToPostfix("(p+q)*(m-n)") << "\\n";
    cout << infixToPostfix("(A+B)/(C-D)-(E*F)") << "\\n";
    cout << infixToPostfix("a^b^c") << "\\n"; // Right-associative: abc^^
    return 0;
}"""
    std_problem(
        203, "Bracket & Expression Stacks", ["Shunting-Yard Operator Stack"],
        "Convert a valid infix expression (operands, `+ - * / ^`, parentheses) into postfix (Reverse Polish) notation.",
        "Infix string `s`.", "Equivalent postfix string.",
        ["Operands emit immediately to output", "`^` has highest precedence (3) and is **right-associative** (so equal-precedence `^` does NOT pop an existing `^` from stack!)"],
        "`(p+q)*(m-n)` -> `pq+mn-*`; `a^b^c` -> `abc^^`.",
        ["Maintain an operator stack storing strictly increasing precedence (except right-associative `^`). Whenever an incoming operator `c` has lower precedence (or equal precedence for left-associative `+ - * /`), pop higher/equal stack operators to output first."],
        [ap_obj("a1", "Precedence + Associativity Operator Stack", "optimal", True, "Stream operands directly, handle `(` / `)`, and pop operators with strictly higher priority (or equal left-associative priority).",
                "Stack preserves delayed lower-precedence operators until their right operand completes.",
                ["Operands -> append to output; `'('` -> push.", "`')'` -> pop to output until `'('`, discard `'('`.", "Operator `c`: pop while `!empty && top!='(' && (prec(c) < prec(top) || (prec== && c!='^'))`, then push `c`.", "Flush remaining stack."],
                c203, "pq+mn-*\nAB+CD-/EF*-\nabc^^",
                make_trace("p203-d1", "(p+q)*(m-n)", ["Char", "Stack", "Output"], [
                    ["(", "(", ""], ["p", "(", "p"], ["+", "(+", "p"], ["q", "(+", "pq"], [")", "", "pq+"], ["* (m-n)", "*( -", "pq+mn"], [") end", "", "pq+mn-*"],
                ]), "O(N)", "O(N)", "Each token pushed and popped at most once.", "Single-character operands assumed unless tokenized.", stl=["stack"], vis="stack-queue")],
        "Pop operators while incoming has lower precedence (or equal left-associative); `^` is right-associative (`c != '^'`).",
        "Infix to Postfix (Shunting-Yard).",
        ["Popping `'('` on equal/lower precedence by mistake (solved cleanly with `prec('(') = -1` AND explicit `st.top() != '('`).", "Treating `^` as left-associative (breaks `a^b^c` into `ab^c^` instead of `abc^^`)."],
        ["Right-associative `a^b^c -> abc^^`", "Spaces inside expression"],
        "Always include `a^b^c` in your walkthrough to show right-associativity!",
        "Shunting-yard: output operands, pop stronger/equal-left-assoc operators, handle brackets.",
        ["Added whitespace skip and `!st.empty()` guard before popping `'('`."], [208]
    )

    # #204 Prefix to Infix Conversion
    c204 = INC + """string prefixToInfix(const string& prefix) {
    stack<string> st;
    for (int i = (int)prefix.size() - 1; i >= 0; i--) {
        char c = prefix[i];
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op1 = st.top(); st.pop();
            string op2 = st.top(); st.pop();
            st.push("(" + op1 + c + op2 + ")");
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << prefixToInfix("*+ab-cd") << "\\n";
    return 0;
}"""
    std_problem(
        204, "Bracket & Expression Stacks", ["Reverse-Scan Expression Stack"],
        "Convert a valid prefix expression into a fully parenthesized infix expression.",
        "Valid prefix string (single-char operands, binary operators).", "Parenthesized infix expression.",
        ["Scan **right-to-left** so the first popped item is `op1` (left operand) and second popped is `op2` (right operand)!"],
        "`*+ab-cd` -> `((a+b)*(c-d))`.",
        ["Because prefix places operators *before* operands, scanning right-to-left converts every operator's two sub-expressions first, sitting at `top` (`op1`) and below-top (`op2`). Combine as `\"(\" + op1 + c + op2 + \")\"`."],
        [ap_obj("a1", "Right-to-Left String Stack", "optimal", True, "Traverse `i = n-1` down to `0`; push operands, or pop `op1`, `op2` and push `(op1 + op + op2)`.",
                "Reverse scan encounters right-to-left subtrees bottom-up.",
                ["Loop `i = n - 1` down to `0`.", "Operand -> `st.push(string(1, c))`.", "Operator -> pop `op1`, pop `op2`, push `'(' + op1 + c + op2 + ')'`."],
                c204, "((a+b)*(c-d))",
                make_trace("p204-d1", "*+ab-cd (right->left)", ["Char", "Action", "Stack Top"], [
                    ["d, c", "push d, c", "c, d"], ["-", "pop c, d", "(c-d)"], ["b, a", "push b, a", "a, b, (c-d)"], ["+", "pop a, b", "(a+b), (c-d)"], ["*", "pop (a+b), (c-d)", "((a+b)*(c-d))"],
                ]), "O(N^2) worst (string concat) / O(N) tokens", "O(N^2) worst string size", "Each token processed once; nested string concatenation can total O(N^2) characters cleanly avoidable with an AST.", "Assumes valid prefix input.", stl=["stack"], vis="stack-queue")],
        "Scan Prefix **right-to-left**: first pop is `op1`, second is `op2` -> `\"(\" + op1 + c + op2 + \")\"`.",
        "Convert prefix expression to infix.",
        ["Swapping `op1` and `op2` (wrong for non-commutative `-` and `/`!)."],
        ["Subtraction/division order `(a-b)` vs `(b-a)`"],
        "Memory rule across ALL conversions: Postfix scans L->R (`op2` first, `op1` second); Prefix scans R->L (`op1` first, `op2` second)!",
        "Scan right-to-left: pop `op1`, pop `op2`, push `(op1 + c + op2)`.",
        ["Removed Hinglish explanatory lines cleanly and cast `(unsigned char)c` for `isalnum`."], [205, 207]
    )

    # #205 Prefix to Postfix Conversion
    c205 = INC + """string prefixToPostfix(const string& prefix) {
    stack<string> st;
    for (int i = (int)prefix.size() - 1; i >= 0; i--) {
        char c = prefix[i];
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op1 = st.top(); st.pop();
            string op2 = st.top(); st.pop();
            st.push(op1 + op2 + c);
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << prefixToPostfix("*+ab-cd") << "\\n";
    return 0;
}"""
    std_problem(
        205, "Bracket & Expression Stacks", ["Reverse-Scan Expression Stack"],
        "Convert a valid prefix expression directly into postfix notation without passing through infix.",
        "Valid prefix expression.", "Equivalent postfix expression.",
        ["Scan right-to-left: pop `op1`, pop `op2`, combine directly as `op1 + op2 + c`"],
        "`*+ab-cd` -> `ab+cd-*`.",
        ["Identical to Prefix-to-Infix (#204), except instead of formatting `(op1 c op2)`, push postfix `op1 + op2 + c` directly."],
        [ap_obj("a1", "Right-to-Left Stack (`op1 + op2 + op`)", "optimal", True, "Traverse right-to-left, combining operator children directly as postfix `op1 + op2 + c`.",
                "Builds postfix directly in one scan without intermediate infix parentheses.",
                ["Scan `i = n - 1` down to `0`.", "Operands push; operators pop `op1, op2` and push `op1 + op2 + c`."],
                c205, "ab+cd-*",
                make_trace("p205-d1", "*+ab-cd", ["Char", "Stack"], [["c,d -> -", "cd-"], ["a,b -> +", "ab+, cd-"], ["*", "ab+cd-*"]]),
                "O(N) tokens (O(N^2) string copies)", "O(N^2) worst string bytes", "Single stack pass.", "Assumes valid expression.", stl=["stack"], vis="stack-queue")],
        "Scan Prefix right-to-left, pop `op1` then `op2`, push `op1 + op2 + c`.",
        "Direct Prefix to Postfix conversion.",
        ["Scanning left-to-right (prefix requires right-to-left!) or swapping `op1`/`op2`."],
        ["Non-commutative `/`, `-` order preservation"],
        "Show how #204 and #205 differ by literally one line: `\"(\" + op1 + c + op2 + \")\"` vs `op1 + op2 + c`.",
        "Right-to-left scan: push `op1 + op2 + c`.",
        [], [204, 206]
    )

    # #206 Postfix to Prefix Conversion
    c206 = INC + """string postfixToPrefix(const string& postfix) {
    stack<string> st;
    for (char c : postfix) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op2 = st.top(); st.pop();
            string op1 = st.top(); st.pop();
            st.push(string(1, c) + op1 + op2);
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << postfixToPrefix("abc*+d-") << "\\n";
    return 0;
}"""
    std_problem(
        206, "Bracket & Expression Stacks", ["Left-to-Right Expression Stack"],
        "Convert a valid postfix expression directly into prefix notation.",
        "Valid postfix expression.", "Equivalent prefix expression.",
        ["Scan **left-to-right**: the FIRST popped item is `op2` (right operand) and SECOND popped is `op1` (left operand)!"],
        "`abc*+d-` -> `-+a*bcd`.",
        ["Because postfix reads left-to-right with `op1` pushed before `op2`, `op2` sits on top of the stack. Pop `op2` then `op1` and emit `c + op1 + op2`."],
        [ap_obj("a1", "Left-to-Right Stack (`op + op1 + op2`)", "optimal", True, "Scan left-to-right; push operands, or pop `op2`, `op1` and push `c + op1 + op2`.",
                "Left-to-right traversal evaluates inner postfix subtrees before enclosing operators.",
                ["Loop chars left-to-right.", "Operands push; operators pop `op2` then `op1` and push `c + op1 + op2`."],
                c206, "-+a*bcd",
                make_trace("p206-d1", "abc*+d-", ["Char", "Popped (op1, op2)", "Stack Top"], [
                    ["*", "b, c", "*bc"], ["+", "a, *bc", "+a*bc"], ["d -> -", "+a*bc, d", "-+a*bcd"],
                ]), "O(N) tokens (O(N^2) string concat)", "O(N^2) worst string bytes", "Single forward scan.", "Assumes valid postfix input.", stl=["stack"], vis="stack-queue")],
        "Scan Postfix **left-to-right**: pop `op2` first, `op1` second -> push `c + op1 + op2`.",
        "Direct Postfix to Prefix conversion.",
        ["Combining `c + op2 + op1` (reverses subtraction/division operands!)."],
        ["Subtraction order `ab- -> -ab`"],
        "Contrast cleanly with #205 (`prefixToPostfix`): Prefix scans R->L (`op1` on top); Postfix scans L->R (`op2` on top).",
        "Scan L->R: pop `op2` then `op1`, push `c + op1 + op2`.",
        [], [205, 207]
    )

    # #207 Postfix to Infix
    c207 = INC + """string postfixToInfix(const string& postfix) {
    stack<string> st;
    for (char c : postfix) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op2 = st.top(); st.pop();
            string op1 = st.top(); st.pop();
            st.push("(" + op1 + c + op2 + ")");
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << postfixToInfix("ab+c*") << "\\n";
    return 0;
}"""
    std_problem(
        207, "Bracket & Expression Stacks", ["Left-to-Right Expression Stack"],
        "Convert a valid postfix expression into a fully parenthesized infix expression.",
        "Valid postfix expression.", "Parenthesized infix expression.",
        ["Left-to-right scan pops `op2` then `op1` and wraps `\"(\" + op1 + c + op2 + \")\"`"],
        "`ab+c*` -> `((a+b)*c)`.",
        ["Operands wait on the stack until an operator arrives; the most recent item on top is `op2` (right) and below it is `op1` (left)."],
        [ap_obj("a1", "Left-to-Right String Stack", "optimal", True, "Push operands; on operator pop `op2`, `op1` and push `'(' + op1 + c + op2 + ')'`.",
                "Parentheses lock exact evaluation precedence without ambiguity.",
                ["Scan L->R.", "Push operands; on operator pop `op2, op1` and push `'(' + op1 + c + op2 + ')'`."],
                c207, "((a+b)*c)",
                make_trace("p207-d1", "ab+c*", ["Char", "Stack"], [["a,b -> +", "(a+b)"], ["c -> *", "((a+b)*c)"]]),
                "O(N) tokens (O(N^2) string concat)", "O(N^2) worst string bytes", "Single forward scan.", "Output is fully parenthesized.", stl=["stack"], vis="stack-queue")],
        "Scan L->R: pop `op2` then `op1`, emit `\"(\" + op1 + c + op2 + \")\"`.",
        "Convert Postfix expression back to Infix.",
        ["Popping `op1` first instead of `op2` (`ab-` would become `(b-a)` instead of `(a-b)`!)."],
        ["Non-commutative operators `-`, `/`"],
        "Notice the full 4-quadrant conversion summary (#204-#207) differs ONLY in scan direction (`L->R` vs `R->L`) and string template!",
        "L->R scan: pop `op2`, pop `op1`, push `(op1 + c + op2)`.",
        [], [204, 206]
    )

    # #208 Infix to Prefix
    c208 = INC + """int prioPrefix(char c) {
    if (c == '^') return 3;
    if (c == '*' || c == '/') return 2;
    if (c == '+' || c == '-') return 1;
    return -1;
}

string infixToPrefix(string infix) {
    reverse(infix.begin(), infix.end());
    for (char& c : infix) {
        if (c == '(') c = ')';
        else if (c == ')') c = '(';
    }
    stack<char> st;
    string out;
    for (char c : infix) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            out += c;
        } else if (c == '(') {
            st.push(c);
        } else if (c == ')') {
            while (!st.empty() && st.top() != '(') { out += st.top(); st.pop(); }
            if (!st.empty()) st.pop();
        } else {
            // Reversed infix flips associativity: pop ^ on ==, pop +-*/ strictly on <
            while (!st.empty() && st.top() != '(' &&
                   (prioPrefix(c) < prioPrefix(st.top()) || (prioPrefix(c) == prioPrefix(st.top()) && c == '^'))) {
                out += st.top();
                st.pop();
            }
            st.push(c);
        }
    }
    while (!st.empty()) { out += st.top(); st.pop(); }
    reverse(out.begin(), out.end());
    return out;
}

int main() {
    cout << infixToPrefix("x+y*z/w+u") << "\\n";
    cout << infixToPrefix("(p+q)*(m-n)") << "\\n";
    cout << infixToPrefix("a^b^c") << "\\n"; // Expect ^a^bc
    return 0;
}"""
    std_problem(
        208, "Bracket & Expression Stacks", ["Reverse-Swap-Postfix-Reverse"],
        "Convert an infix expression into prefix notation using the Reverse -> Postfix -> Reverse algorithm.",
        "Infix string.", "Prefix string.",
        ["Step 1: Reverse string AND swap `(` <-> `)`", "Step 2: Run modified Infix-to-Postfix where equal-precedence only pops `^` (because reversing flips associativity!)", "Step 3: Reverse output"],
        "`x+y*z/w+u` -> `++x/*yzwu`; `a^b^c` -> `^a^bc`.",
        ["Reversing the infix expression turns prefix into postfix — EXCEPT associativity flips! Wait: left-associative `+ - * /` become right-associative while reversed (pop strictly `<`), whereas right-associative `^` becomes left-associative (`<=`)."],
        [ap_obj("a1", "Reverse + Swap Brackets + Controlled-Associativity Postfix + Reverse", "optimal", True, "Reverse and swap brackets, run postfix with reversed associativity (`c == '^'` pops equal, others pop `<`), then reverse result.",
                "Reversing associativity rule guarantees right-associative `a^b^c` produces `^a^bc` (`a^(b^c)`) and left-associative `a-b-c` produces `--abc` (`(a-b)-c`).",
                ["Reverse `infix` and swap `'('` <-> `')'`.", "Run operator stack popping when `prec(c) < prec(top)` or `(prec == && c == '^')`.", "Reverse output."],
                c208, "++x/*yzwu\n*+pq-mn\n^a^bc",
                make_trace("p208-d1", "x+y*z/w+u", ["Stage", "String"], [
                    ["1. Reverse & swap", "u+w/z*y+x"], ["2. Controlled postfix", "uwzy*/+x+"], ["3. Reverse", "++x/*yzwu"],
                ]), "O(N)", "O(N)", "Two reversals plus single linear stack scan.", "Must keep reversed associativity check accurate for `^`.", stl=["reverse", "stack"], vis="stack-queue")],
        "Reverse + swap `(`/` )` -> pop `<` (and `==` ONLY for `^`) -> reverse result.",
        "Convert Infix to Prefix.",
        ["Using `<=` for `+ - * /` after reversing (turns `(a+b)-c` into wrong `-+abc` vs `+-abc`? Wait: `a-b+c`: reversed `c+b-a`, strict `<` gives `cb-a+` -> rev `+a-bc` vs `-ab+c`! Strict `<` keeps left-associativity exact!).", "Empty stack access when popping `st.top()` without `!st.empty()`."],
        ["Right-associative `a^b^c -> ^a^bc`", "No parentheses around entire input needed if `!st.empty()` checked"],
        "Impress interviewers by explicitly demonstrating why associativity flips during string reversal (`c == '^'` pops on tie, `+ - * /` do NOT).",
        "Reverse + swap parens -> controlled-associativity postfix -> reverse.",
        ["Added right-associative `c == '^'` tie-pop rule (missing in source), added `!st.empty()` guards, and removed unused `isOperator`."], [203]
    )

    # #209 Next Greater Element Using Stack
    c209 = INC + """vector<int> nextGreaterElement(const vector<int>& nums) {
    int n = (int)nums.size();
    vector<int> res(n, -1);
    stack<int> st; // Monotonic strictly decreasing stack (from bottom to top)
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && st.top() <= nums[i]) st.pop();
        if (!st.empty()) res[i] = st.top();
        st.push(nums[i]);
    }
    return res;
}

int main() {
    for (int x : nextGreaterElement({1, 3, 2, 4})) cout << x << " ";
    cout << "\\n";
    for (int x : nextGreaterElement({6, 8, 0, 1, 3})) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        209, "Monotonic Stack", ["Monotonic Decreasing Stack (Right-to-Left)"],
        "For every element in `nums`, find the Next Greater Element (nearest element to its right that is strictly greater, or `-1` if none exists).",
        "Integer array `nums`.", "Array of next greater elements.",
        ["Scan right-to-left keeping a strictly decreasing stack (top is nearest candidate)", "Use `st.top() <= nums[i]` so equal elements do NOT count as *strictly* greater!"],
        "`[1, 3, 2, 4]` -> `3 4 4 -1`; `[6, 8, 0, 1, 3]` -> `8 -1 1 3 -1`.",
        ["Traverse right-to-left. Any element on the stack `<= nums[i]` is useless for all elements further left (since `nums[i]` is both larger and closer!), so pop it. The surviving stack top is the exact Next Greater Element."],
        [ap_obj("a1", "Monotonic Decreasing Stack", "optimal", True, "Scan `i = n-1` down to `0`, pop `<= nums[i]`, record `st.top()` (or `-1`), push `nums[i]`.",
                "Amortized O(N): each element enters and leaves the stack at most once.",
                ["Init `res(n, -1)`.", "For `i = n - 1` down to `0`: pop while `st.top() <= nums[i]`, read `st.top()`, push `nums[i]`."],
                c209, "3 4 4 -1 \n8 -1 1 3 -1 ",
                make_trace("p209-d1", "[1, 3, 2, 4]", ["i", "nums[i]", "Popped", "Stack After", "res[i]"], [
                    [3, 4, "-", "[4]", -1], [2, 2, "-", "[4, 2]", 4], [1, 3, "2", "[4, 3]", 4], [0, 1, "-", "[4, 3, 1]", 3],
                ]), "O(2N) = O(N)", "O(N)", "Total pushes = N, total pops <= N.", "For circular arrays use #210 (`2n - 1` double index).", stl=["stack"], vis="stack-queue")],
        "Scan R->L, pop `<= cur` (decreasing stack invariant), read `st.top()`, push `cur` -> O(N).",
        "First element strictly greater to the right.",
        ["Using `<` instead of `<=` when popping (counts equal values as greater!)."],
        ["Duplicates (`[2, 2] -> [-1, -1]`)", "Strictly decreasing array -> all `-1`"],
        "Always explain why nested `while` inside `for` still runs in `O(2N) = O(N)` total time (amortized push/pop count).",
        "Right-to-left monotonic decreasing stack pops `<= cur` in O(N).",
        [], [210, 211]
    )

    # #210 Next Greater Element - 2 (Circular)
    c210_b = INC + """vector<int> nextGreaterCircularBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    for (int i = 0; i < n; i++) {
        for (int step = 1; step < n; step++) {
            int j = (i + step) % n;
            if (arr[j] > arr[i]) { ans[i] = arr[j]; break; }
        }
    }
    return ans;
}

int main() {
    for (int x : nextGreaterCircularBrute({5, 7, 1, 7, 6, 0})) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    c210_o = INC + """vector<int> nextGreaterCircular(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    stack<int> st;
    for (int i = 2 * n - 1; i >= 0; i--) {
        int idx = i % n;
        while (!st.empty() && st.top() <= arr[idx]) st.pop();
        if (i < n && !st.empty()) ans[idx] = st.top();
        st.push(arr[idx]);
    }
    return ans;
}

int main() {
    auto res = nextGreaterCircular({5, 7, 1, 7, 6, 0});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        210, "Monotonic Stack", ["Doubled-Array Monotonic Stack (`2n - 1`)"],
        "Given a circular integer array, find the next greater element clockwise for every position (wrapping around past `n - 1`), or `-1` if none exists.",
        "Circular integer array `arr`.", "Array of circular next greater elements.",
        ["Conceptually double the array by iterating `i = 2*n - 1` down to `0` and indexing `arr[i % n]`!", "Only record `ans[idx]` on the actual left pass (`if (i < n)`)"],
        "`[5, 7, 1, 7, 6, 0]` -> `7 -1 7 -1 7 5`.",
        ["Virtually duplicating `arr` (`[arr, arr]`) gives every element its full circular horizon to the right. Run #209 right-to-left from `2n - 1` down to `0`, saving answers once `i < n`."],
        [
            ap_obj("a1", "Modulo Forward Scan", "brute", True, "For each `i`, check `(i + step) % n` up to `n - 1` steps.",
                   "Checks entire circular suffix per element.", ["Break on first `arr[(i+step)%n] > arr[i]`."],
                   c210_b, "7 -1 7 -1 7 5 ", make_trace("p210-a1-d1", "[5,7,1,7,6,0]", ["idx 5 (0)", "step=1 -> idx 0 (5)"], [["wrap", "5 > 0 -> ans=5"]]),
                   "O(N^2)", "O(N)", "Scans up to N-1 positions per element.", "Quadratic worst-case on uniform arrays.", vis="stack-queue"),
            ap_obj("a2", "Virtual Doubled Array Monotonic Stack", "optimal", True, "Iterate `2n - 1` down to `0` using `arr[i % n]`, maintaining decreasing stack and writing `ans` when `i < n`.",
                   "Pass `2n-1 .. n` pre-warms the monotonic stack with wrap-around elements.",
                   ["Init `ans(n, -1)`.", "For `i = 2n - 1` down to `0`: pop `<= arr[i%n]`; if `i < n && !st.empty()` `ans[i%n] = st.top()`; push `arr[i%n]`."],
                   c210_o, "7 -1 7 -1 7 5",
                   make_trace("p210-a2-d1", "[1, 2, 1] (n=3)", ["i", "idx=i%3", "val", "Stack", "ans"], [
                       ["5..3", "2,1,0", "1,2,1", "[2, 1]", "warm-up only"],
                       [2, 2, 1, "[2]", "ans[2]=2"],
                       [1, 1, 2, "[2]", "ans[1]=-1"],
                       [0, 0, 1, "[2, 1]", "ans[0]=2"],
                   ]), "O(4N) = O(N)", "O(N)", "Virtual double pass makes `<= 2N` pushes and pops.", "Stack can hold up to 2N entries (or cap at N by clearing before `n-1`).", stl=["stack"], vis="stack-queue")],
        "Simulate doubled array with `i = 2*n - 1 .. 0` and `i % n`; record answers when `i < n`.",
        "Circular Next Greater Element in O(N).",
        ["Actually copying the array into size `2n` instead of using `i % n` in `O(1)` extra space."],
        ["All equal `[3, 3, 3] -> [-1, -1, -1]`", "Single element `[9] -> [-1]`"],
        "No need to allocate a `2N` vector — `i % n` indexes the circular copy directly!",
        "Iterate `2n-1..0` with `i%n` on monotonic decreasing stack; write `ans` for `i < n`.",
        ["Cleaned trailing space in `a2` output and matched #209 output helper cleanly."], [209]
    )
