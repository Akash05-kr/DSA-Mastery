from dsa_gen_helpers import INC, ap_obj, make_trace, std_problem
from ll_part1 import DLL_STRUCT, LL_STRUCT


def build_part2():
    # #138 Remove N-th node from the end of a Linked List
    c138_b = INC + LL_STRUCT + """Node* removeNthFromEndBrute(Node* head, int n) {
    if (!head || n <= 0) return head;
    int cnt = 0;
    for (Node* t = head; t; t = t->next) cnt++;
    if (n > cnt) return head;
    if (n == cnt) {
        Node* newHead = head->next;
        delete head;
        return newHead;
    }
    int steps = cnt - n - 1;
    Node* cur = head;
    while (steps--) cur = cur->next;
    Node* del = cur->next;
    cur->next = del->next;
    delete del;
    return head;
}

int main() {
    printLL(removeNthFromEndBrute(buildLL({1, 2, 3, 4, 5}), 2));
    printLL(removeNthFromEndBrute(buildLL({1, 2, 3, 4, 5}), 5));
    return 0;
}"""
    c138_o = INC + LL_STRUCT + """Node* removeNthFromEnd(Node* head, int n) {
    if (!head || n <= 0) return head;
    Node dummy(0, head);
    Node* fast = &dummy;
    Node* slow = &dummy;
    for (int i = 0; i <= n; i++) {
        if (!fast) return head; // N exceeds list length
        fast = fast->next;
    }
    while (fast != nullptr) {
        slow = slow->next;
        fast = fast->next;
    }
    Node* del = slow->next;
    slow->next = del->next;
    delete del;
    return dummy.next;
}

int main() {
    printLL(removeNthFromEnd(buildLL({1, 2, 3, 4, 5}), 2));
    printLL(removeNthFromEnd(buildLL({1, 2, 3, 4, 5}), 5));
    return 0;
}"""
    std_problem(
        138, "Fast & Slow + Dummy Node", ["Fixed-Gap Two Pointers"],
        "Remove the `N`-th node from the end of a singly linked list in a single pass and return the updated head.",
        "Head pointer `head` and integer `N` (`1`-indexed from tail).", "Updated `head` with target node removed and freed.",
        ["Keep a fixed gap of `N + 1` steps between `fast` and `slow` (starting at a dummy node before `head`)", "Handle `N == length` (deleting head) and guard `N > length` cleanly"],
        "`1 -> 2 -> 3 -> 4 -> 5`, `N = 2` -> `1 -> 2 -> 3 -> 5`; `N = 5` -> `2 -> 3 -> 4 -> 5`.",
        ["Maintain two pointers `N + 1` nodes apart anchored at a stack `dummy` node before `head`.", "When `fast` hits `nullptr`, `slow` points directly at the predecessor of the `N`-th node from the end, even when the head itself is deleted."],
        [
            ap_obj("a1", "Two-Pass Length Subtraction", "brute", True, "Count total nodes `cnt`, walk `cnt - N - 1` steps, and unlink `cur->next`.",
                   "The `(cnt - N)`-th 0-indexed node from head is the `N`-th from the end.",
                   ["Count `cnt`.", "If `N == cnt`, delete `head`.", "Else walk `cnt - N - 1` steps and delete `cur->next`."],
                   c138_b, "1 -> 2 -> 3 -> 5\n2 -> 3 -> 4 -> 5",
                   make_trace("p138-a1-d1", "1->2->3->4->5, N=2", ["cnt", "Target step", "Deleted"], [[5, "cnt-N-1 = 2 (node 3)", "node 4"]]),
                   "O(2N) = O(N)", "O(1)", "Two passes over the list.", "Not single-pass.", vis="linked-list"),
            ap_obj("a2", "Dummy Head + `(N+1)`-Gap Slow/Fast Pointers", "optimal", True, "Advance `fast` `N + 1` steps from `dummy`, then advance both until `fast == nullptr`; unlink `slow->next`.",
                   "When `fast` reaches `nullptr` (after `len + 1` total distance), `slow` sits `N + 1` behind `nullptr`, i.e., right before the target node.",
                   ["Create stack `Node dummy(0, head)`.", "Advance `fast` `N + 1` steps (guard null).", "Move `slow` and `fast` together until `!fast`.", "Delete `slow->next` and return `dummy.next`."],
                   c138_o, "1 -> 2 -> 3 -> 5\n2 -> 3 -> 4 -> 5",
                   make_trace("p138-a2-d1", "1->2->3->4->5, N=2", ["Phase", "slow", "fast", "Note"], [
                       ["Gap N+1=3", "dummy", 3, "fast is 3 ahead"],
                       ["Slide end", 3, "null", "slow sits before node 4"],
                       ["Delete", 3, "null", "3->next = 5, delete 4"],
                   ]), "O(N)", "O(1)", "Single pass in O(N) time and O(1) space.", "Must guard `N <= 0` or `N > len`.", vis="linked-list"),
        ],
        "Maintain an `(N+1)` gap from a `dummy` node so `slow` lands right before the node to delete.",
        "Delete K-th / N-th node from end in one pass.",
        ["Starting without a dummy node and crashing when `N == len` (deleting head).", "Advancing `fast` `N + 1` times without checking `!fast` when `N > len`."],
        ["N == length (remove head)", "Single node, N = 1 -> nullptr", "N > length (guard)"],
        "Always explain why stack `dummy(0, head)` cleanly eliminates the special case of deleting `head`.",
        "Dummy head + advance fast N+1 + slide together -> unlink `slow->next`.",
        ["Added `N <= 0` and `N > len` guards and used stack `dummy` instead of leaked `new Node`."], [131]
    )

    # #139 Delete the Middle Node of the Linked List
    c139_b = INC + LL_STRUCT + """Node* deleteMiddleBrute(Node* head) {
    if (!head || !head->next) {
        delete head;
        return nullptr;
    }
    int n = 0;
    for (Node* t = head; t; t = t->next) n++;
    Node* prev = head;
    for (int i = 1; i < n / 2; i++) prev = prev->next;
    Node* mid = prev->next;
    prev->next = mid->next;
    delete mid;
    return head;
}

int main() {
    printLL(deleteMiddleBrute(buildLL({1, 3, 4, 7, 1, 2, 6})));
    return 0;
}"""
    c139_o = INC + LL_STRUCT + """Node* deleteMiddle(Node* head) {
    if (!head || !head->next) {
        delete head;
        return nullptr;
    }
    Node* slow = head;
    Node* fast = head->next->next;
    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;
    }
    Node* mid = slow->next;
    slow->next = mid->next;
    delete mid;
    return head;
}

int main() {
    printLL(deleteMiddle(buildLL({1, 3, 4, 7, 1, 2, 6})));
    printLL(deleteMiddle(buildLL({1, 2, 3, 4})));
    return 0;
}"""
    std_problem(
        139, "Fast & Slow Pointers", ["Pre-Middle Slow/Fast Split"],
        "Delete the middle node (`floor(N / 2)` 0-indexed) of a singly linked list and return the updated head.",
        "Head pointer `head`.", "Updated `head` after removing middle node.",
        ["If `N <= 1`, return `nullptr`", "Starting `fast = head->next->next` gives `slow` a 1-step head delay so `slow` stops at the *predecessor* of the middle node!"],
        "`1 -> 3 -> 4 -> 7 -> 1 -> 2 -> 6` -> `1 -> 3 -> 4 -> 1 -> 2 -> 6`.",
        ["In standard middle finding (#131), `slow` lands ON the middle node, so we'd lack a predecessor pointer to delete it.", "By giving `fast` a 2-node head start (`fast = head->next->next`), `slow` finishes one step *before* the middle node, enabling O(1) unlinking."],
        [
            ap_obj("a1", "Two-Pass Count & Stop Before `n/2`", "brute", True, "Count length `n`, walk `n/2 - 1` steps, delete `prev->next`.",
                   "Direct predecessor lookup by index.",
                   ["Handle `n <= 1`.", "Count `n`, advance to `n/2 - 1`, delete next."],
                   c139_b, "1 -> 3 -> 4 -> 1 -> 2 -> 6",
                   make_trace("p139-a1-d1", "N = 7", ["n/2", "Stop at index", "Deleted"], [[3, 2, "index 3 (val 7)"]]),
                   "O(N + N/2)", "O(1)", "Two passes over the list.", "Extra pass to count length.", vis="linked-list"),
            ap_obj("a2", "Head-Started `fast = head->next->next` Tortoise-Hare", "optimal", True, "Skip one `slow` advance by starting `fast = head->next->next`, so `slow` lands one before middle.",
                   "Skipping `slow`'s first step shifts `slow` left by 1 relative to #131, landing exactly at `middle - 1`.",
                   ["If `!head || !head->next` delete and return `nullptr`.", "Set `slow = head, fast = head->next->next`.", "Loop `fast && fast->next`, then delete `slow->next`."],
                   c139_o, "1 -> 3 -> 4 -> 1 -> 2 -> 6\n1 -> 2 -> 4",
                   make_trace("p139-a2-d1", "1 -> 2 -> 3 -> 4", ["Step", "slow", "fast", "Action"], [
                       [0, 1, 3, "fast starts 2 ahead"],
                       [1, 2, "null", "loop ends; slow=2 sits before mid=3 -> delete 3"],
                   ]), "O(N/2) = O(N)", "O(1)", "Single pass touching half the list.", "Requires guarding 0/1-node lists before `head->next->next`.", vis="linked-list"),
        ],
        "Start `fast = head->next->next` so `slow` lands one step BEFORE the middle node for direct deletion.",
        "Delete middle node of linked list in one pass.",
        ["Accessing `head->next->next` without first checking `!head || !head->next`."],
        ["Empty list -> nullptr", "1 node -> nullptr", "2 nodes -> delete 2nd node"],
        "Contrast starting positions: `fast = head` -> middle (#131); `fast = head->next` -> first middle (#140); `fast = head->next->next` -> node before middle (#139).",
        "Guard `N <= 1`; start `fast = head->next->next` so `slow` stops right before middle.",
        [], [131, 140]
    )

    # #140 Sort Linked List (Merge Sort)
    c140_b = INC + LL_STRUCT + """Node* sortLLBrute(Node* head) {
    vector<int> vals;
    for (Node* t = head; t; t = t->next) vals.push_back(t->data);
    sort(vals.begin(), vals.end());
    int idx = 0;
    for (Node* t = head; t; t = t->next) t->data = vals[idx++];
    return head;
}

int main() {
    printLL(sortLLBrute(buildLL({3, 2, 5, 4, 1})));
    return 0;
}"""
    c140_o = INC + LL_STRUCT + """Node* mergeSortedLists(Node* a, Node* b) {
    Node dummy(0);
    Node* tail = &dummy;
    while (a && b) {
        if (a->data <= b->data) { tail->next = a; a = a->next; }
        else { tail->next = b; b = b->next; }
        tail = tail->next;
    }
    tail->next = a ? a : b;
    return dummy.next;
}

Node* findFirstMiddle(Node* head) {
    Node *slow = head, *fast = head->next;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}

Node* sortLL(Node* head) {
    if (!head || !head->next) return head;
    Node* mid = findFirstMiddle(head);
    Node* right = mid->next;
    mid->next = nullptr;
    Node* leftSorted = sortLL(head);
    Node* rightSorted = sortLL(right);
    return mergeSortedLists(leftSorted, rightSorted);
}

int main() {
    printLL(sortLL(buildLL({3, 2, 5, 4, 1})));
    return 0;
}"""
    std_problem(
        140, "Merge Sort on Linked List", ["Divide and Conquer", "First-Middle Split"],
        "Sort a singly linked list in ascending order in `O(N log N)` time.",
        "Head pointer `head` of unsorted singly linked list.", "Head of sorted singly linked list.",
        ["Use `fast = head->next` (first middle) when splitting; using `fast = head` fails on 2-node lists because `right` becomes `nullptr` and `left` stays size 2 -> infinite recursion!"],
        "`3 -> 2 -> 5 -> 4 -> 1` -> `1 -> 2 -> 3 -> 4 -> 5`.",
        ["Merge Sort is ideal for linked lists because merging two sorted lists requires only pointer rewiring (`O(1)` heap memory, unlike arrays that allocate `O(N)` merge buffers).", "Split using `fast = head->next` so a 2-node list always splits cleanly into 1 + 1."],
        [
            ap_obj("a1", "Copy to Vector + `std::sort`", "brute", True, "Extract node values into a `vector<int>`, sort, and write values back.",
                   "Leverages `std::sort` on contiguous array.",
                   ["Collect data in vector.", "Sort vector and overwrite list nodes."],
                   c140_b, "1 -> 2 -> 3 -> 4 -> 5",
                   make_trace("p140-a1-d1", "3->2->5->4->1", ["Step", "vals", "Output"], [[1, "[1,2,3,4,5]", "1->2->3->4->5"]]),
                   "O(N log N)", "O(N)", "Array sort uses O(N) auxiliary storage.", "Modifies data instead of relinking nodes.", stl=["sort"], vis="linked-list"),
            ap_obj("a2", "Top-Down Merge Sort (First-Middle Split)", "optimal", True, "Split at first middle, recursively sort both halves, and merge sorted lists with a stack dummy head.",
                   "Divide-and-conquer height is `ceil(log2 N)` and each level merges all `N` nodes in O(N).",
                   ["If `!head || !head->next` return `head`.", "Find first middle (`fast = head->next`), cut `right = mid->next; mid->next = nullptr;`.", "Sort left and right recursively and merge."],
                   c140_o, "1 -> 2 -> 3 -> 4 -> 5",
                   make_trace("p140-a2-d1", "3 -> 2 -> 5 -> 4", ["Call", "Split", "Merged"], [
                       ["sort(3->2->5->4)", "[3->2] | [5->4]", "-"],
                       ["sort(3->2)", "[3] | [2]", "2->3"],
                       ["sort(5->4)", "[5] | [4]", "4->5"],
                       ["merge", "2->3 & 4->5", "2->3->4->5"],
                   ]), "O(N log N)", "O(log N) recursion stack", "Logarithmic recursion depth, O(N) merge per level.", "Bottom-up merge sort can drop stack space to strict O(1).", vis="linked-list"),
        ],
        "Use `fast = head->next` (first middle) to guarantee a 2-node list splits into 1 + 1 before merging.",
        "Sort linked list in O(N log N) without O(N) array buffer.",
        ["Starting `fast = head` in `findMiddle` -> infinite recursion on 2-node lists!", "Naming helper `merge` when `using namespace std;` (can collide with `std::merge`)."],
        ["Empty / 1 node", "2 nodes `[2, 1]` (catches wrong middle split immediately!)", "Duplicates"],
        "Always highlight why 2-node test case `[2, 1]` catches `fast = head` infinite recursion.",
        "Merge Sort with `fast = head->next` split and O(1) pointer merge.",
        ["Renamed `merge` -> `mergeSortedLists` to avoid `std::merge` ambiguity and replaced leaked `new Node(-1)` with stack dummy."], [131, 150]
    )

    # #141 Sort a Linked List of 0's, 1's and 2's by changing links
    c141 = INC + LL_STRUCT + """Node* sort012(Node* head) {
    if (!head || !head->next) return head;
    Node zeroDummy(0), oneDummy(0), twoDummy(0);
    Node *zero = &zeroDummy, *one = &oneDummy, *two = &twoDummy;
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data == 0) { zero->next = cur; zero = zero->next; }
        else if (cur->data == 1) { one->next = cur; one = one->next; }
        else { two->next = cur; two = two->next; }
    }
    zero->next = oneDummy.next ? oneDummy.next : twoDummy.next;
    one->next = twoDummy.next;
    two->next = nullptr;
    return zeroDummy.next;
}

int main() {
    printLL(sort012(buildLL({1, 2, 0, 1, 0, 2})));
    printLL(sort012(buildLL({0, 2, 0, 2}))); // Missing 1s edge case!
    return 0;
}"""
    std_problem(
        141, "Dummy Nodes & Partitioning", ["Three-Bucket Dummy Stitching"],
        "Sort a linked list containing only `0`, `1`, and `2` by relinking nodes (without overwriting node data) in a single pass and O(1) space.",
        "Linked list with values in `{0, 1, 2}`.", "Sorted linked list preserving stability via link rewiring.",
        ["Must handle missing `1`s carefully: `zero->next = oneDummy.next ? oneDummy.next : twoDummy.next`", "Always terminate `two->next = nullptr`"],
        "`1 -> 2 -> 0 -> 1 -> 0 -> 2` -> `0 -> 0 -> 1 -> 1 -> 2 -> 2`.",
        ["Attach nodes into three separate sub-lists (`0`s, `1`s, `2`s) anchored by stack dummy nodes, then connect `zero -> one -> two`, skipping the `one` bucket if it is empty."],
        [ap_obj("a1", "Three Dummy Chains (Dutch Flag Links)", "optimal", True, "Partition nodes into 0/1/2 dummy chains in one pass and stitch conditionally.",
                "If the `1`-bucket is empty, setting `zero->next = twoDummy.next` avoids breaking the chain or jumping straight to `nullptr`.",
                ["Create `zeroDummy`, `oneDummy`, `twoDummy` on stack.", "Append each node to its bucket tail.", "Set `zero->next = oneDummy.next ? oneDummy.next : twoDummy.next`, `one->next = twoDummy.next`, `two->next = nullptr`."],
                c141, "0 -> 0 -> 1 -> 1 -> 2 -> 2\n0 -> 0 -> 2 -> 2",
                make_trace("p141-d1", "0 -> 2 -> 0 -> 2 (no 1s)", ["Bucket", "Nodes", "Stitching"], [
                    ["0s", "0 -> 0", "zero->next points to twoDummy.next (skip empty 1s!)"],
                    ["1s", "(empty)", "one->next = twoDummy.next"],
                    ["2s", "2 -> 2", "two->next = nullptr"],
                ]), "O(N)", "O(1)", "Single traversal, three fixed stack dummies.", "Assumes values are strictly in `{0, 1, 2}`.", vis="linked-list")],
        "`zero->next = oneDummy.next ? oneDummy.next : twoDummy.next;` handles absent `1`s; `two->next = nullptr` stops cycles.",
        "Sort 0/1/2 linked list by changing links in O(N), O(1).",
        ["Setting `zero->next = oneDummy.next` unconditionally (drops all `2`s if there are no `1`s!).", "Forgetting `two->next = nullptr`."],
        ["No 0s", "No 1s (`0 -> 2 -> 0 -> 2`)", "No 2s"],
        "Mention why linking nodes beats counting `c0, c1, c2` when nodes carry extra payload fields in real systems.",
        "Partition into 0/1/2 stack dummies, conditionally skip empty 1-bucket, null-terminate 2-tail.",
        ["Replaced leaked `new Node(-1)` dummies with stack-allocated dummy nodes."], [137, 45]
    )

    # #142 Intersection of Two Linked Lists
    c142_h = INC + LL_STRUCT + """Node* intersectionHash(Node* head1, Node* head2) {
    unordered_set<Node*> seen;
    for (Node* t = head1; t; t = t->next) seen.insert(t);
    for (Node* t = head2; t; t = t->next) if (seen.count(t)) return t;
    return nullptr;
}

int main() {
    Node* common = buildLL({2, 4});
    Node* h1 = new Node(1, new Node(3, new Node(1, common)));
    Node* h2 = new Node(3, common);
    Node* ans = intersectionHash(h1, h2);
    cout << (ans ? ans->data : -1) << "\\n";
    return 0;
}"""
    c142_d = INC + LL_STRUCT + """int getLen(Node* h) {
    int c = 0;
    for (Node* t = h; t; t = t->next) c++;
    return c;
}

Node* intersectionLenDiff(Node* head1, Node* head2) {
    int l1 = getLen(head1), l2 = getLen(head2);
    while (l1 > l2) { head1 = head1->next; l1--; }
    while (l2 > l1) { head2 = head2->next; l2--; }
    while (head1 != head2) { head1 = head1->next; head2 = head2->next; }
    return head1;
}

int main() {
    Node* common = buildLL({2, 4});
    Node* h1 = new Node(1, new Node(3, new Node(1, common)));
    Node* h2 = new Node(3, common);
    Node* ans = intersectionLenDiff(h1, h2);
    cout << (ans ? ans->data : -1) << "\\n";
    return 0;
}"""
    c142_o = INC + LL_STRUCT + """Node* getIntersectionNode(Node* head1, Node* head2) {
    Node *d1 = head1, *d2 = head2;
    while (d1 != d2) {
        d1 = (d1 == nullptr) ? head2 : d1->next;
        d2 = (d2 == nullptr) ? head1 : d2->next;
    }
    return d1;
}

int main() {
    Node* common = buildLL({2, 4});
    Node* h1 = new Node(1, new Node(3, new Node(1, common)));
    Node* h2 = new Node(3, common);
    Node* ans = getIntersectionNode(h1, h2);
    cout << (ans ? ans->data : -1) << "\\n";
    cout << (getIntersectionNode(buildLL({1, 2}), buildLL({3, 4})) ? 1 : -1) << "\\n";
    return 0;
}"""
    std_problem(
        142, "Two-List Alignment", ["Two-Pointer Head Swap", "Length Difference"],
        "Given the heads of two singly linked lists that may merge into a common Y-shaped tail, return the first shared intersection node (by address), or `nullptr` if they never intersect.",
        "Two list heads `head1`, `head2`.", "First common `Node*` (or `nullptr`).",
        ["Intersection is by *node pointer identity*, not by equal node values", "When switching `d1 -> head2` and `d2 -> head1`, both pointers travel exact equal total distance `len1 + len2`"],
        "`h1: 1->3->1->[2->4]`, `h2: 3->[2->4]` -> node `2`; disjoint lists -> `-1` (`nullptr`).",
        ["Instead of explicitly measuring `len1 - len2` to align heads, let `d1` traverse `A + B` and `d2` traverse `B + A`.", "After at most `len1 + len2` steps, either both meet at the Y-junction or both hit `nullptr` simultaneously!"],
        [
            ap_obj("a1", "Hash Set of Node Pointers", "better", True, "Insert every `Node*` of list 1 into `unordered_set`, then find the first node of list 2 present in the set.",
                   "Pointer address equality uniquely identifies the shared junction.",
                   ["Populate set with list 1 addresses.", "Scan list 2 returning first address found in set."],
                   c142_h, "2",
                   make_trace("p142-a1-d1", "h1=[1,3,1,*2,*4], h2=[3,*2,*4]", ["Step", "Action", "Result"], [["Scan h2", "3 not in set, *2 in set!", "node 2"]]),
                   "O(N + M)", "O(N)", "Linear scan with hash set.", "Uses O(N) auxiliary memory.", stl=["unordered_set"], vis="linked-list"),
            ap_obj("a2", "Length-Difference Head Alignment", "optimal", True, "Compute lengths `L1, L2`, advance the longer head by `|L1 - L2|`, then walk in lockstep.",
                   "Both pointers start equidistant from the end, so they enter any shared suffix simultaneously.",
                   ["Compute `l1`, `l2`.", "Advance longer list by `|l1 - l2|`.", "Advance both together until `h1 == h2`."],
                   c142_d, "2",
                   make_trace("p142-a2-d1", "l1=5, l2=3", ["Step", "h1", "h2"], [["Align +2", "1 (3rd)", 3], ["Walk +1", "*2", "*2 -> meet!"]]),
                   "O(N + M)", "O(1)", "Two scans + lockstep walk.", "Slightly more code than pointer switching.", vis="linked-list"),
            ap_obj("a3", "Two-Pointer Head Switching (`A+B == B+A`)", "optimal", True, "When `d1` hits `nullptr`, redirect to `head2`; when `d2` hits `nullptr`, redirect to `head1`.",
                   "Both pointers walk `(non-shared A) + (non-shared B)` before entering the shared tail at the exact same step; if disjoint, both hit `nullptr` after `L1 + L2` steps cleanly.",
                   ["Init `d1 = head1, d2 = head2`.", "While `d1 != d2`: `d1 = d1 ? d1->next : head2; d2 = d2 ? d2->next : head1;`.", "Return `d1`."],
                   c142_o, "2\n-1",
                   make_trace("p142-a3-d1", "h1: 1->3->1->2->4, h2: 3->2->4", ["Step", "d1", "d2"], [
                       [0, "1", "3"], [3, "2->4->null->head2(3)", "2->4->null->head1(1)"], [5, "*2", "*2 -> d1 == d2!"],
                   ]), "O(N + M)", "O(1)", "Each pointer takes at most `L1 + L2` steps.", "Elegant 5-line solution; explain why disjoint lists don't infinite-loop!", vis="linked-list"),
        ],
        "Traverse `A + B` and `B + A` simultaneously — both arrive at the intersection or `nullptr` together in O(N+M), O(1).",
        "First common node of two merging linked lists.",
        ["Checking `d1->next == nullptr ? head2` instead of `d1 == nullptr ? head2` (causes infinite loop when lists do NOT intersect because they never share `nullptr`!)."],
        ["Intersecting at head", "Disjoint lists -> nullptr", "One or both empty -> nullptr"],
        "Always check why `d1 == nullptr` (not `d1->next == nullptr`) guarantees termination on disjoint lists.",
        "Redirect null cursor to the opposite head so both paths equalize at `L1 + L2`.",
        ["Used concise `while (d1 != d2)` form that returns `nullptr` cleanly on disjoint lists without needing a loop limit."], [134]
    )

    # #143 Add 1 to a number represented by LL
    c143_it = INC + LL_STRUCT + """Node* revForAdd(Node* head) {
    Node *prev = nullptr, *cur = head;
    while (cur) { Node* nxt = cur->next; cur->next = prev; prev = cur; cur = nxt; }
    return prev;
}

Node* addOneIterative(Node* head) {
    if (!head) return new Node(1);
    head = revForAdd(head);
    int carry = 1;
    Node* cur = head;
    while (cur && carry) {
        int sum = cur->data + carry;
        cur->data = sum % 10;
        carry = sum / 10;
        if (carry && !cur->next) {
            cur->next = new Node(1);
            carry = 0;
        }
        cur = cur->next;
    }
    return revForAdd(head);
}

int main() {
    printLL(addOneIterative(buildLL({1, 5, 9})));
    printLL(addOneIterative(buildLL({9, 9, 9})));
    return 0;
}"""
    c143_rec = INC + LL_STRUCT + """int addOneCarry(Node* node) {
    if (!node) return 1;
    int carry = addOneCarry(node->next);
    int sum = node->data + carry;
    node->data = sum % 10;
    return sum / 10;
}

Node* addOneRecursive(Node* head) {
    int carry = addOneCarry(head);
    if (carry) return new Node(carry, head);
    return head;
}

int main() {
    printLL(addOneRecursive(buildLL({1, 5, 9})));
    printLL(addOneRecursive(buildLL({9, 9, 9})));
    return 0;
}"""
    std_problem(
        143, "Linked List Arithmetic", ["Reverse + Carry Propagation", "Recursion Backtracking"],
        "Add `1` to a non-negative integer whose digits are stored forward (most significant digit at head) in a singly linked list.",
        "Head pointer `head` representing digits of an integer.", "Updated `head` after adding `1`.",
        ["Carry propagates from least significant digit (tail) leftward", "All `9`s (`9 -> 9 -> 9`) grows the list by one leading node (`1 -> 0 -> 0 -> 0`)"],
        "`1 -> 5 -> 9` -> `1 -> 6 -> 0`; `9 -> 9 -> 9` -> `1 -> 0 -> 0 -> 0`.",
        ["Iteratively (`O(1)` space): reverse the list so the least-significant digit is first, propagate carry, and reverse back.", "Recursively (`O(N)` stack, no reversals): recurse to the end (`nullptr` returns initial carry `1`) and propagate carries on unwind."],
        [
            ap_obj("a1", "Recursive Backtracking Carry (No Reversal)", "better", True, "Recurse to tail (`nullptr` returns 1) and apply carry on stack unwind.",
                   "Recursion stack visits digits from tail back to head without reversing links.",
                   ["Base: `!node -> return 1`.", "Compute `sum = node->data + addOneCarry(node->next)`.", "If final carry from head is 1, prepend `new Node(1, head)`."],
                   c143_rec, "1 -> 6 -> 0\n1 -> 0 -> 0 -> 0",
                   make_trace("p143-a1-d1", "9 -> 9 -> 9", ["Unwind Node", "carry in", "new digit", "carry out"], [
                       ["tail null", 1, "-", 1], ["9 (3rd)", 1, 0, 1], ["9 (2nd)", 1, 0, 1], ["9 (head)", 1, 0, "1 -> prepend Node(1)"],
                   ]), "O(N)", "O(N) recursion stack", "Each digit visited once on unwind.", "Stack overflow risk if list length > 10^5.", vis="linked-list"),
            ap_obj("a2", "Reverse + Add Carry + Reverse Back", "optimal", True, "Reverse list, add carry = 1 stopping early once carry becomes 0, handle final carry, and reverse back.",
                   "Two reversals keep auxiliary memory O(1) while touching every node O(1) times.",
                   ["Guard `!head -> return new Node(1)`.", "Reverse list.", "Propagate carry=1; if carry reaches end, append `Node(1)`.", "Reverse list back."],
                   c143_it, "1 -> 6 -> 0\n1 -> 0 -> 0 -> 0",
                   make_trace("p143-a2-d1", "1 -> 5 -> 9", ["Stage", "List State", "carry"], [
                       ["Reverse", "9 -> 5 -> 1", 1], ["Add 9+1", "0 -> 5 -> 1", 1], ["Add 5+1", "0 -> 6 -> 1", 0], ["Reverse", "1 -> 6 -> 0", 0],
                   ]), "O(3N) = O(N)", "O(1)", "Three linear passes maximum, zero recursion stack.", "Modifies link structure temporarily during reversals.", vis="linked-list"),
        ],
        "Either recurse to `nullptr` returning carry `1` (O(N) stack) or reverse, propagate carry, and reverse back (O(1) space).",
        "Add 1 to forward-digit linked list.",
        ["Forgetting the final carry node on `9 -> 9 -> 9 -> 1 -> 0 -> 0 -> 0`.", "Mutating head pointer while finding tail, then failing to restore list."],
        ["All 9s (`9->9->9`)", "Zero (`0 -> 1`)", "Empty list (`nullptr -> 1`)"],
        "Mention trade-off: recursive solution avoids reversal pointers cleanly if `N <= 10^4`, while iterative gives strict `O(1)` space.",
        "Reverse-add-reverse (O(1) space) or tail-unwind recursion (O(N) stack, zero reversals).",
        ["Added `head == nullptr` guard in iterative approach returning `new Node(1)` and stopped carry loop early when `carry == 0`."], [132, 144]
    )

    # #144 Add 2 numbers in LL
    c144 = INC + LL_STRUCT + """Node* addTwoNumbers(Node* l1, Node* l2) {
    Node dummy(0);
    Node* cur = &dummy;
    int carry = 0;
    while (l1 != nullptr || l2 != nullptr || carry != 0) {
        int sum = carry;
        if (l1) { sum += l1->data; l1 = l1->next; }
        if (l2) { sum += l2->data; l2 = l2->next; }
        carry = sum / 10;
        cur->next = new Node(sum % 10);
        cur = cur->next;
    }
    return dummy.next;
}

int main() {
    printLL(addTwoNumbers(buildLL({2, 4, 3}), buildLL({5, 6, 4})));
    printLL(addTwoNumbers(buildLL({9, 9, 9}), buildLL({1})));
    return 0;
}"""
    std_problem(
        144, "Linked List Arithmetic", ["Elementary Digit-by-Digit Addition"],
        "Two non-negative integers are stored in reverse digit order (ones digit at head) in two linked lists. Add them and return the sum as a reverse-digit linked list.",
        "Two reversed-digit list heads `l1` and `l2`.", "Head of reversed-digit sum linked list.",
        ["Loop condition `while (l1 || l2 || carry)` handles unequal lengths and final carry uniformly in one loop!"],
        "`(2 -> 4 -> 3) + (5 -> 6 -> 4)` -> `7 -> 0 -> 8` (`342 + 465 = 807`).",
        ["Because digits are already stored least-significant first, simulate elementary addition directly from head to tail with a `carry` variable and a stack `dummy` head."],
        [ap_obj("a1", "Dummy Head Digit-by-Digit Addition", "optimal", True, "Walk both lists while either pointer is non-null or `carry > 0`, emitting `sum % 10` nodes.",
                "`|| carry` in the single `while` condition automatically appends a trailing `1` carry node if needed.",
                ["Create stack `Node dummy(0)` and `cur = &dummy`, `carry = 0`.", "While `l1 || l2 || carry`: add available digits + carry, set `carry = sum / 10`, append `new Node(sum % 10)`."],
                c144, "7 -> 0 -> 8\n0 -> 0 -> 0 -> 1",
                make_trace("p144-d1", "(2->4->3) + (5->6->4)", ["Step", "sum", "digit", "carry"], [
                    [1, "2+5+0 = 7", 7, 0], [2, "4+6+0 = 10", 0, 1], [3, "3+4+1 = 8", 8, 0],
                ]), "O(max(N, M))", "O(max(N, M)) output (O(1) aux)", "Each node in longer list visited once.", "If input lists are forward-ordered (LC 445), reverse both inputs (or use two stacks) first.", vis="linked-list")],
        "`while (l1 || l2 || carry)` + stack `dummy` handles different lengths and final carries cleanly.",
        "Add two numbers stored in reverse-order linked lists.",
        ["Stopping when `l1 || l2` and forgetting final `carry == 1` (e.g., `999 + 1`).", "Leaking `new Node(-1)` dummy pointer."],
        ["Unequal lengths (`999 + 1`)", "Leading carry (`5 + 5 -> 0 -> 1`)", "Zero + zero"],
        "Always check follow-up: what if digits are stored in *forward* order? Use stacks or reverse lists + LC2!",
        "`while (l1 || l2 || carry)` with stack `dummy` adds aligned reverse-order digits.",
        ["Replaced leaked `new Node()` dummy with stack-allocated `Node dummy(0)`."], [143]
    )

    # #145 Delete all occurrences of a key in DLL
    c145 = INC + DLL_STRUCT + """Node* deleteAllOccurrences(Node* head, int key) {
    Node* cur = head;
    while (cur != nullptr) {
        if (cur->data == key) {
            Node* toDel = cur;
            Node* prevNode = cur->prev;
            Node* nextNode = cur->next;
            if (cur == head) head = nextNode;
            if (prevNode) prevNode->next = nextNode;
            if (nextNode) nextNode->prev = prevNode;
            cur = nextNode;
            delete toDel;
        } else {
            cur = cur->next;
        }
    }
    return head;
}

int main() {
    printDLL(deleteAllOccurrences(buildDLL({10, 4, 10, 10, 6, 10}), 10));
    printDLL(deleteAllOccurrences(buildDLL({5, 5, 5}), 5));
    return 0;
}"""
    std_problem(
        145, "Doubly Linked List Operations", ["Bidirectional Unlinking"],
        "Delete every node whose `data == key` from a Doubly Linked List and return the updated head.",
        "DLL `head` and integer `key`.", "Updated DLL `head` with all occurrences of `key` deleted.",
        ["Update `head = nextNode` whenever deleting the current `head` node", "Save `nextNode = cur->next` BEFORE deleting `cur`!"],
        "`10 <-> 4 <-> 10 <-> 10 <-> 6 <-> 10`, `key = 10` -> `4 <-> 6`.",
        ["When `cur->data == key`, link `prevNode->next = nextNode` (if non-null) and `nextNode->prev = prevNode` (if non-null), advance `head` if `cur == head`, advance `cur = nextNode`, and `delete` the removed node."],
        [ap_obj("a1", "Single-Pass Bidirectional Relink & Free", "optimal", True, "Check `cur->data == key`, stitch `prevNode` and `nextNode`, update `head` if needed, and free `cur`.",
                "Because each node holds both neighbors, deletion happens in O(1) per matched node.",
                ["Walk `cur` from `head`.", "On match: capture `prevNode, nextNode`; update `head` if `cur == head`; splice neighbors; `cur = nextNode`; `delete` old node."],
                c145, "4 <-> 6\n",
                make_trace("p145-d1", "10 <-> 4 <-> 10, key = 10", ["cur", "Match?", "List State"], [
                    [10, "Yes (head)", "head -> 4; delete 10"], [4, "No", "4 <-> 10"], [10, "Yes (tail)", "4->next = null; delete 10"],
                ]), "O(N)", "O(1)", "Each node visited once and unlinked in O(1).", "Must handle multiple consecutive deletions including at head and tail.", vis="linked-list")],
        "Capture `prevNode` & `nextNode`, advance `head` if deleting head, splice neighbors, then `delete` node.",
        "Delete all occurrences of target key in a doubly linked list.",
        ["Reading `cur->next` *after* `delete cur` (use-after-free).", "Forgetting `if (cur == head) head = nextNode` when `head` itself matches `key`."],
        ["All nodes match key (`5 <-> 5 -> empty`)", "Consecutive matches at start/middle/end", "Key absent"],
        "Always check empty output case when every node in the DLL matches `key`.",
        "Relink `prevNode` <-> `nextNode` around every matching DLL node and update `head`.",
        ["Added full `Node` DLL struct and verified driver (`main`) cleanly since source snippet omitted `main()`."], [129, 147]
    )

    # #146 Find pairs with given sum in DLL
    c146_b = INC + DLL_STRUCT + """vector<pair<int, int>> findPairsBrute(Node* head, int target) {
    vector<pair<int, int>> ans;
    for (Node* t1 = head; t1; t1 = t1->next) {
        for (Node* t2 = t1->next; t2 && t1->data + t2->data <= target; t2 = t2->next) {
            if (t1->data + t2->data == target) ans.push_back({t1->data, t2->data});
        }
    }
    return ans;
}

int main() {
    auto res = findPairsBrute(buildDLL({1, 2, 4, 5, 6, 8, 9}), 7);
    for (auto& p : res) cout << "(" << p.first << "," << p.second << ") ";
    cout << "\\n";
    return 0;
}"""
    c146_o = INC + DLL_STRUCT + """vector<pair<int, int>> findPairsWithSum(Node* head, int target) {
    vector<pair<int, int>> ans;
    if (!head || !head->next) return ans;
    Node* left = head;
    Node* right = head;
    while (right->next != nullptr) right = right->next;
    while (left != right && right->next != left) {
        long long sum = (long long)left->data + right->data;
        if (sum == target) {
            ans.push_back({left->data, right->data});
            left = left->next;
            right = right->prev;
        } else if (sum < target) {
            left = left->next;
        } else {
            right = right->prev;
        }
    }
    return ans;
}

int main() {
    auto res = findPairsWithSum(buildDLL({1, 2, 4, 5, 6, 8, 9}), 7);
    for (auto& p : res) cout << "(" << p.first << "," << p.second << ") ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        146, "Doubly Linked List Operations", ["Sorted Two Pointers"],
        "Given a sorted Doubly Linked List of distinct integers and a `target` sum, find all pairs of nodes whose values sum to `target`.",
        "Sorted DLL `head` and integer `target`.", "List of `(a, b)` pairs with `a + b == target`.",
        ["Sorted DLL supports Two Pointers because `right` can move backward via `right->prev`!", "Loop condition `left != right && right->next != left` (alternatively `left->data < right->data` since elements are sorted and distinct)"],
        "`1 <-> 2 <-> 4 <-> 5 <-> 6 <-> 8 <-> 9`, `target = 7` -> `(1,6) (2,5)`.",
        ["Place `left` at `head` and `right` at `tail` (found via one linear walk). Shrink the two-pointer window inward using `left->next` when `sum < target` and `right->prev` when `sum > target`."],
        [
            ap_obj("a1", "Nested Pair Scan (Early Sorted Break)", "brute", True, "Try every pair `(t1, t2)` stopping `t2` early once `t1->data + t2->data > target`.",
                   "Checks all bounded pairs.",
                   ["For each `t1`, scan `t2` while sum <= target.", "Collect pairs summing to `target`."],
                   c146_b, "(1,6) (2,5)",
                   make_trace("p146-a1-d1", "1..9, target=7", ["t1", "t2", "Sum", "Action"], [[1, 6, 7, "push (1,6); next >7 break"]]),
                   "O(N^2)", "O(1) aux", "Nested forward traversal.", "Quadratic worst case.", vis="linked-list"),
            ap_obj("a2", "Two Pointers (`left = head, right = tail`)", "optimal", True, "Walk `right` to tail, then converge `left` (`->next`) and `right` (`->prev`) while `left != right && right->next != left`.",
                   "Sorted monotonicity guarantees no valid pair is skipped when advancing `left` on `< target` or `right` on `> target`.",
                   ["Find `tail` (`right`).", "While `left != right && right->next != left`: compare `(long long)left->data + right->data` vs `target` and move inward."],
                   c146_o, "(1,6) (2,5)",
                   make_trace("p146-a2-d1", "1..9, target=7", ["left", "right", "Sum vs 7", "Move"], [
                       [1, 9, "10 > 7", "right-- -> 8"],
                       [1, 8, "9 > 7", "right-- -> 6"],
                       [1, 6, "7 == 7", "push (1,6), both move -> (2,5)"],
                       [2, 5, "7 == 7", "push (2,5), both move -> cross & stop"],
                   ]), "O(2N) = O(N)", "O(1) auxiliary", "One walk to find tail + one two-pointer sweep.", "Requires sorted DLL (would fail for singly LL without O(N) hash/reversal).", vis="linked-list"),
        ],
        "Walk `right` to tail and run two-pointer convergence using `right->prev`; check `right->next != left` so adjacent crossing stops cleanly.",
        "Pair sum in sorted Doubly Linked List in O(N) time, O(1) space.",
        ["Checking only `left != right` — if both pointers stand adjacent and move simultaneously on `sum == target`, they swap places (`right->next == left`) and skip `==`!"],
        ["Empty / 1-node DLL", "No matching pairs", "Crossing pointers after `sum == target`"],
        "Point out why `right->next != left` (alongside `left != right`) is safer than comparing `left->data < right->data` if duplicates ever exist.",
        "Two pointers on sorted DLL (`left = head`, `right = tail`): move `->next` or `->prev`.",
        ["Used `right->next != left` crossing guard instead of `left->data < right->data` and cast pair sum to `long long`."], [147]
    )

    # #147 Remove duplicates from sorted DLL
    c147 = INC + DLL_STRUCT + """Node* removeDuplicatesSortedDLL(Node* head) {
    if (!head || !head->next) return head;
    Node* cur = head;
    while (cur != nullptr && cur->next != nullptr) {
        Node* nxt = cur->next;
        while (nxt != nullptr && nxt->data == cur->data) {
            Node* dup = nxt;
            nxt = nxt->next;
            delete dup;
        }
        cur->next = nxt;
        if (nxt) nxt->prev = cur;
        cur = cur->next;
    }
    return head;
}

int main() {
    printDLL(removeDuplicatesSortedDLL(buildDLL({1, 1, 1, 2, 3, 3, 4})));
    printDLL(removeDuplicatesSortedDLL(buildDLL({5, 5, 5})));
    return 0;
}"""
    std_problem(
        147, "Doubly Linked List Operations", ["Sorted Adjacent Dedup"],
        "Remove duplicate nodes from a sorted Doubly Linked List so each value appears once, freeing deleted nodes.",
        "Sorted DLL `head`.", "Updated DLL `head` with duplicates removed.",
        ["Skip and `delete` the entire contiguous block of nodes equal to `cur->data`, then fix `cur->next = nxt` and `if (nxt) nxt->prev = cur`"],
        "`1 <-> 1 <-> 1 <-> 2 <-> 3 <-> 3 <-> 4` -> `1 <-> 2 <-> 3 <-> 4`.",
        ["In a sorted list, equal values are consecutive. For each unique `cur`, skip forward through all matching nodes (`nxt->data == cur->data`), deleting each duplicate, then reconnect `cur` and the next distinct node `nxt` bidirectionally."],
        [ap_obj("a1", "Skip Contiguous Duplicate Run & Stitch Both Links", "optimal", True, "Advance `nxt` past all nodes equal to `cur->data` while freeing duplicates, then rewire `cur->next` and `nxt->prev`.",
                "Each node is visited at most once across both loops, giving O(N) total work.",
                ["Start `cur = head`.", "Advance `nxt` across all duplicates equal to `cur->data`, deleting each.", "Set `cur->next = nxt`, `if (nxt) nxt->prev = cur`, `cur = nxt`."],
                c147, "1 <-> 2 <-> 3 <-> 4\n5",
                make_trace("p147-d1", "1 <-> 1 <-> 1 <-> 2", ["cur", "Skipped & Deleted", "Rewired"], [
                    [1, "1 (2nd), 1 (3rd)", "1 <-> 2"], [2, "-", "done"],
                ]), "O(N)", "O(1)", "Outer + inner loops advance monotonically over N nodes.", "Assumes input DLL is already sorted.", vis="linked-list")],
        "For each distinct `cur`, walk `nxt` past duplicates while deleting them, then update BOTH `cur->next` and `nxt->prev`.",
        "Deduplicate sorted Doubly Linked List in-place.",
        ["Forgetting `if (nxt) nxt->prev = cur;` (corrupts backward links, or crashes when `nxt == nullptr`!).", "Counting nested `while` as O(N^2) — `nxt` never rewinds, so total work is O(N)."],
        ["All elements identical (`5 <-> 5 <-> 5 -> 5`)", "Empty / 1 node", "No duplicates"],
        "Explain why nested `while` still runs in `O(N)` amortized/total time: each node is visited once.",
        "Skip contiguous duplicate block with `nxt`, free deleted nodes, rewire `cur <-> nxt`.",
        ["Added complete DLL test harness and `delete dup` cleanup (source snippet lacked `main()` and leaked unlinked duplicates)."], [145, 146]
    )

    # #148 Reverse Linked List in groups of Size K
    c148 = INC + LL_STRUCT + """Node* getKthNode(Node* cur, int k) {
    k -= 1;
    while (cur != nullptr && k > 0) { cur = cur->next; k--; }
    return cur;
}

Node* reverseSegment(Node* head) {
    Node *prev = nullptr, *cur = head;
    while (cur) { Node* nxt = cur->next; cur->next = prev; prev = cur; cur = nxt; }
    return prev;
}

Node* reverseKGroup(Node* head, int k) {
    if (!head || k <= 1) return head;
    Node* temp = head;
    Node* prevLast = nullptr;
    while (temp != nullptr) {
        Node* kth = getKthNode(temp, k);
        if (kth == nullptr) {
            if (prevLast) prevLast->next = temp;
            break;
        }
        Node* nextGroup = kth->next;
        kth->next = nullptr;
        Node* revHead = reverseSegment(temp);
        if (temp == head) head = revHead;
        else prevLast->next = revHead;
        prevLast = temp; // temp became tail of reversed group
        temp = nextGroup;
    }
    return head;
}

int main() {
    printLL(reverseKGroup(buildLL({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}), 3));
    printLL(reverseKGroup(buildLL({1, 2, 3, 4, 5}), 1));
    return 0;
}"""
    std_problem(
        148, "Hard Linked List Pointer Rewiring", ["Group Isolation + Segment Reversal"],
        "Reverse nodes of a singly linked list `k` at a time and return the modified list. If the final group has fewer than `k` nodes, leave it unreversed.",
        "Head pointer `head` and group size `k`.", "Head pointer after `k`-group reversals.",
        ["If `k <= 1`, return `head` immediately", "Cut the group cleanly (`kth->next = nullptr`), reverse it, connect `prevLast` (tail of previous reversed group) to the new group head `kth`, and set `prevLast = temp` (the group's original start, now its tail)"],
        "`1..10`, `k = 3` -> `3 -> 2 -> 1 -> 6 -> 5 -> 4 -> 9 -> 8 -> 7 -> 10`.",
        ["For each block starting at `temp`, locate the `k`-th node first (`getKthNode`).", "If fewer than `k` nodes remain (`kth == nullptr`), link `prevLast->next = temp` and stop; otherwise isolate the segment (`kth->next = nullptr`), reverse it, stitch `prevLast -> revHead`, and advance to `nextGroup`."],
        [ap_obj("a1", "Iterative K-th Cut, Reverse & Stitch", "optimal", True, "Locate `k`-th node per group, detach (`kth->next = nullptr`), reverse segment, and attach to previous group's tail.",
                "Finding `kth` first ensures partial trailing groups (< k nodes) stay untouched, and keeping `prevLast` stitches groups seamlessly in O(1) space.",
                ["Guard `!head || k <= 1`.", "Loop `temp`: find `kth`; if null attach `prevLast->next = temp` and break.", "Detach `nextGroup = kth->next; kth->next = nullptr;`, reverse segment from `temp`.", "Stitch `prevLast -> kth` (or update `head`), set `prevLast = temp; temp = nextGroup;`."],
                c148, "3 -> 2 -> 1 -> 6 -> 5 -> 4 -> 9 -> 8 -> 7 -> 10\n1 -> 2 -> 3 -> 4 -> 5",
                make_trace("p148-d1", "1..5, k = 3", ["Group", "kth", "Reversed Group", "prevLast"], [
                    ["1->2->3", 3, "3->2->1 (head=3)", "1"],
                    ["4->5", "nullptr (<3)", "keep 4->5, 1->next = 4", "break -> 3->2->1->4->5"],
                ]), "O(2N) = O(N)", "O(1)", "Each node touched once finding `kth` and once during segment reversal.", "Verify whether leftover `< k` group stays as-is (LeetCode 25) vs reverses (some GFG variants).", vis="linked-list")],
        "Locate `kth` node first -> save `nextGroup`, cut `kth->next = nullptr`, reverse, stitch `prevLast -> revHead`, update `prevLast = temp`.",
        "Reverse linked list in K-sized blocks without extra space.",
        ["Reversing a partial `< k` tail group before checking if `k` nodes actually exist.", "Forgetting `if (k <= 1) return head`."],
        ["k == 1 -> unchanged", "k > length -> unchanged", "Multiple of k vs remainder < k"],
        "Always point out `temp` (start of group before reversal) becomes the *tail* of that group after reversal -> `prevLast = temp`!",
        "Find `kth`, cut, reverse segment, stitch `prevLast` to `revHead`, advance `prevLast = temp`.",
        ["Added `!head || k <= 1` guard and cleaned redundant `kthNode` vs `reverseLinkedList` naming."], [132]
    )

    # #149 Rotate a LinkedList
    c149_b = INC + LL_STRUCT + """Node* rotateRightBrute(Node* head, int k) {
    if (!head || !head->next || k <= 0) return head;
    int len = 0;
    for (Node* t = head; t; t = t->next) len++;
    k %= len;
    while (k--) {
        Node* temp = head;
        while (temp->next->next != nullptr) temp = temp->next;
        Node* end = temp->next;
        temp->next = nullptr;
        end->next = head;
        head = end;
    }
    return head;
}

int main() {
    printLL(rotateRightBrute(buildLL({1, 2, 3, 4, 5}), 2));
    return 0;
}"""
    c149_o = INC + LL_STRUCT + """Node* rotateRight(Node* head, int k) {
    if (!head || !head->next || k <= 0) return head;
    int len = 1;
    Node* tail = head;
    while (tail->next != nullptr) { tail = tail->next; len++; }
    k %= len;
    if (k == 0) return head;
    tail->next = head; // Make circular
    int stepsToNewTail = len - k;
    Node* newTail = head;
    for (int i = 1; i < stepsToNewTail; i++) newTail = newTail->next;
    Node* newHead = newTail->next;
    newTail->next = nullptr;
    return newHead;
}

int main() {
    printLL(rotateRight(buildLL({1, 2, 3, 4, 5}), 2));
    printLL(rotateRight(buildLL({1, 2, 3}), 6));
    return 0;
}"""
    std_problem(
        149, "Hard Linked List Pointer Rewiring", ["Circularize & Break Ring"],
        "Rotate a singly linked list to the right by `k` places (shifting each element right by `k`, wrapping around from the tail to head).",
        "Head pointer `head` and non-negative integer `k`.", "Rotated list `head`.",
        ["Compute `len` and reduce `k %= len` first — if `k == 0`, return `head` immediately without touching links!", "Rotating right by `k` places moves the `(len - k)`-th 1-based node to become the new tail"],
        "`1 -> 2 -> 3 -> 4 -> 5`, `k = 2` -> `4 -> 5 -> 1 -> 2 -> 3`.",
        ["Find the `tail` and total `len` in one pass. If `k % len == 0`, no rotation is needed; otherwise close the list into a ring (`tail->next = head`), walk `len - k - 1` steps to `newTail`, break `newTail->next = nullptr`, and return `newHead`."],
        [
            ap_obj("a1", "Repeat Single-Step Tail-to-Head Rotation", "brute", True, "Reduce `k %= len`, then repeat moving the last node to the front `k` times.",
                   "Directly simulates single right rotations.",
                   ["Find `len` and reduce `k %= len`.", "Repeat `k` times: stop at second-to-last, attach tail before `head`."],
                   c149_b, "4 -> 5 -> 1 -> 2 -> 3",
                   make_trace("p149-a1-d1", "1..5, k=2", ["Iter", "List State"], [[1, "5->1->2->3->4"], [2, "4->5->1->2->3"]]),
                   "O((k % N) * N) = O(N^2)", "O(1)", "Each of k%N rotations scans to the tail.", "Quadratic when `k % len ~ N/2`.", vis="linked-list"),
            ap_obj("a2", "Make Ring + Cut at `(len - k)`", "optimal", True, "Connect `tail->next = head`, advance to `(len - k)`-th node, cut circle, return `newHead`.",
                   "Closing the ring shifts the break point cleanly in O(1) cut time after measuring `len`.",
                   ["Guard `!head || !head->next || k <= 0`.", "Walk to `tail` counting `len`.", "`k %= len`; if `k == 0` return `head`.", "Connect `tail->next = head`, advance `len - k - 1` steps to `newTail`, break `newTail->next = nullptr`."],
                   c149_o, "4 -> 5 -> 1 -> 2 -> 3\n1 -> 2 -> 3",
                   make_trace("p149-a2-d1", "1->2->3->4->5, k=2", ["Step", "Pointer", "Result"], [
                       ["Find len", "tail=5, len=5", "k%5 = 2"],
                       ["Circularize", "5->1->2->3->4->5", "stepsToNewTail = 3"],
                       ["Break at 3", "newTail=3, newHead=4", "4->5->1->2->3"],
                   ]), "O(2N) = O(N)", "O(1)", "At most two traversals: find tail + locate cut point.", "Remember to skip circularizing when `k % len == 0`.", vis="linked-list"),
        ],
        "`k %= len`; if `k == 0` return `head`; else circularize `tail->next = head` and break after `len - k` nodes.",
        "Rotate linked list right by k places (handle `k >= len`).",
        ["Rotating `k` times without `k %= len` when `k = 2 * 10^9` (TLE!).", "Walking `k` steps instead of `len - k` steps from head (rotates LEFT instead of RIGHT!)."],
        ["k == 0 or k % len == 0", "k >> len", "0 or 1 node"],
        "Always check direction: right rotation puts last `k` nodes in front, so break at `len - k` from start.",
        "Circularize tail->head, walk `len - (k % len)` steps, and sever link.",
        ["Added `k %= len; if (k == 0) return head;` optimization and full test `main()` (source lacked `main()` and traversed needlessly on `k % len == 0`)."], [138]
    )

    # #150 Flattening a LinkedList
    FLAT_STRUCT = """struct FlatNode {
    int data;
    FlatNode* next;
    FlatNode* child;
    FlatNode(int d) : data(d), next(nullptr), child(nullptr) {}
};

void printFlat(FlatNode* head) {
    for (FlatNode* t = head; t; t = t->child) {
        cout << t->data << (t->child ? " -> " : "");
    }
    cout << "\\n";
}

FlatNode* buildSampleFlat() {
    FlatNode* h = new FlatNode(5);
    h->child = new FlatNode(7); h->child->child = new FlatNode(8); h->child->child->child = new FlatNode(30);
    h->next = new FlatNode(10); h->next->child = new FlatNode(20);
    h->next->next = new FlatNode(19); h->next->next->child = new FlatNode(22); h->next->next->child->child = new FlatNode(50);
    h->next->next->next = new FlatNode(28); h->next->next->next->child = new FlatNode(35);
    return h;
}

"""
    c150_b = INC + FLAT_STRUCT + """FlatNode* flattenBrute(FlatNode* head) {
    vector<int> vals;
    for (FlatNode* col = head; col; col = col->next) {
        for (FlatNode* row = col; row; row = row->child) vals.push_back(row->data);
    }
    sort(vals.begin(), vals.end());
    FlatNode dummy(0);
    FlatNode* tail = &dummy;
    for (int x : vals) {
        tail->child = new FlatNode(x);
        tail = tail->child;
    }
    return dummy.child;
}

int main() {
    printFlat(flattenBrute(buildSampleFlat()));
    return 0;
}"""
    c150_o = INC + FLAT_STRUCT + """FlatNode* mergeChildLists(FlatNode* a, FlatNode* b) {
    FlatNode dummy(0);
    FlatNode* res = &dummy;
    while (a && b) {
        if (a->data <= b->data) {
            res->child = a;
            a = a->child;
        } else {
            res->child = b;
            b = b->child;
        }
        res = res->child;
        res->next = nullptr;
    }
    res->child = a ? a : b;
    if (dummy.child) dummy.child->next = nullptr;
    return dummy.child;
}

FlatNode* flattenLinkedList(FlatNode* head) {
    if (!head || !head->next) return head;
    FlatNode* mergedTail = flattenLinkedList(head->next);
    return mergeChildLists(head, mergedTail);
}

int main() {
    printFlat(flattenLinkedList(buildSampleFlat()));
    return 0;
}"""
    std_problem(
        150, "Hard Linked List Pointer Rewiring", ["Bottom-Up K-Way Merge"],
        "Given a linked list where every node has a `next` horizontal pointer and a sorted `child` (bottom) vertical chain, flatten it into a single sorted list along the `child` pointer.",
        "Head `FlatNode*` of 2D sorted sub-lists.", "Head of flattened vertical sorted list (linked via `child`).",
        ["Keep flattened chain cleanly linked via `child` AND null out `next = nullptr` on merged nodes", "Note: Min-heap (`priority_queue`) gives `O(N * M * log N)` whereas sequential right-to-left merge gives `O(N^2 * M)` worst case and `O(N)` stack"],
        "`[5->7->8->30] -> [10->20] -> [19->22->50] -> [28->35]` -> `5 -> 7 -> 8 -> 10 -> 19 -> 20 -> 22 -> 28 -> 30 -> 35 -> 50`.",
        ["Recursively flatten `head->next` so all columns to the right become one sorted `child` list, then merge `head`'s vertical chain with that flattened tail exactly like Merge Two Sorted Lists."],
        [
            ap_obj("a1", "Collect All Values + Sort", "brute", True, "Push all `N * M` node values into a `vector`, sort, and construct a fresh `child`-linked chain.",
                   "Ignores existing sorted column structure.",
                   ["Traverse every column and child chain.", "Sort values and build new vertical list."],
                   c150_b, "5 -> 7 -> 8 -> 10 -> 19 -> 20 -> 22 -> 28 -> 30 -> 35 -> 50",
                   make_trace("p150-a1-d1", "4 sorted columns", ["Stage", "Count", "Output"], [["Collect + sort", "11 vals", "5->7->...->50"]]),
                   "O(K log K) where K = total nodes", "O(K)", "Stores and sorts all elements.", "Allocates K new nodes instead of reusing existing ones.", stl=["sort"], vis="linked-list"),
            ap_obj("a2", "Recursive Merge from Right to Left", "optimal", True, "Flatten `head->next`, then two-pointer merge `head` and the flattened right chain along `child` links.",
                   "Every sub-list is already sorted along `child`, so repeated 2-way merging preserves sorted order in O(1) auxiliary heap space.",
                   ["Base: `if (!head || !head->next) return head;`.", "`merged = flatten(head->next)`.", "Merge `head` and `merged` via `child` pointers using a stack dummy."],
                   c150_o, "5 -> 7 -> 8 -> 10 -> 19 -> 20 -> 22 -> 28 -> 30 -> 35 -> 50",
                   make_trace("p150-a2-d1", "Cols [5..], [10..], [19..], [28..]", ["Step", "Merging", "Result prefix"], [
                       [1, "[19,22,50] + [28,35]", "19->22->28->35->50"],
                       [2, "[10,20] + [19..50]", "10->19->20->22->..."],
                       [3, "[5,7,8,30] + [10..50]", "5->7->8->10->...->50"],
                   ]), "O(N^2 * M) where N=cols, M=avg col len", "O(N) recursion stack", "Merges N sorted chains sequentially without auxiliary heap.", "For huge N, min-heap improves time from O(N^2 M) to O(NM log N).", vis="linked-list"),
        ],
        "Flatten `head->next` recursively, then merge sorted `child` chains using stack dummy and zero out `next` links.",
        "Flatten multi-level sorted `next`+`child` linked list.",
        ["Linking result along `next` instead of `child`!", "Leaving stale `res->next` pointers non-null (can break downstream checks)."],
        ["Empty list", "Single column (just returns `head`)", "Unbalanced column lengths"],
        "Bonus insight: mention that a Min-Heap of size N improves multi-column merge from `O(N^2 M)` to `O(NM log N)`.",
        "Recurse right, then merge sorted `child` chains right-to-left.",
        ["Used stack dummy node instead of leaked `new Node(-1)` and cleared `res->next = nullptr` consistently."], [140]
    )

    # #151 Clone Linked List with Random and Next Pointer
    RAND_STRUCT = """struct Node {
    int data;
    Node* next;
    Node* random;
    Node(int x) : data(x), next(nullptr), random(nullptr) {}
};

void printRandomLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << "[" << cur->data << ", rand=";
        if (cur->random) cout << cur->random->data;
        else cout << "null";
        cout << "]" << (cur->next ? " -> " : "");
    }
    cout << "\\n";
}

Node* buildRandomSample() {
    Node* head = new Node(7);
    head->next = new Node(14);
    head->next->next = new Node(21);
    head->next->next->next = new Node(28);
    head->random = head->next->next;
    head->next->random = head;
    head->next->next->random = head->next->next->next;
    head->next->next->next->random = head->next;
    return head;
}

"""
    c151_b = INC + RAND_STRUCT + """Node* cloneRandomHashMap(Node* head) {
    if (!head) return nullptr;
    unordered_map<Node*, Node*> mp;
    for (Node* cur = head; cur; cur = cur->next) mp[cur] = new Node(cur->data);
    for (Node* cur = head; cur; cur = cur->next) {
        mp[cur]->next = cur->next ? mp[cur->next] : nullptr;
        mp[cur]->random = cur->random ? mp[cur->random] : nullptr;
    }
    return mp[head];
}

int main() {
    Node* orig = buildRandomSample();
    Node* cloned = cloneRandomHashMap(orig);
    printRandomLL(orig);
    printRandomLL(cloned);
    cout << "Distinct heads? " << (orig != cloned) << "\\n";
    return 0;
}"""
    c151_o = INC + RAND_STRUCT + """Node* cloneRandomOptimal(Node* head) {
    if (!head) return nullptr;
    // 1. Interleave copy nodes immediately after each original node
    for (Node* cur = head; cur != nullptr; ) {
        Node* nxt = cur->next;
        Node* copy = new Node(cur->data);
        copy->next = nxt;
        cur->next = copy;
        cur = nxt;
    }
    // 2. Wire random pointers of copied nodes via cur->random->next
    for (Node* cur = head; cur != nullptr; cur = cur->next->next) {
        Node* copy = cur->next;
        copy->random = cur->random ? cur->random->next : nullptr;
    }
    // 3. Separate copied list and restore original next pointers
    Node dummy(0);
    Node* res = &dummy;
    for (Node* cur = head; cur != nullptr; ) {
        Node* copy = cur->next;
        cur->next = copy->next;
        res->next = copy;
        res = res->next;
        cur = cur->next;
    }
    return dummy.next;
}

int main() {
    Node* orig = buildRandomSample();
    Node* cloned = cloneRandomOptimal(orig);
    printRandomLL(orig);
    printRandomLL(cloned);
    cout << "Distinct heads? " << (orig != cloned) << "\\n";
    return 0;
}"""
    std_problem(
        151, "Hard Linked List Pointer Rewiring", ["Interleaving Copy Nodes"],
        "Create a deep copy of a linked list where each node contains both a `next` pointer and a `random` pointer pointing to any node in the list or `nullptr`.",
        "Head pointer `head` of linked list with `next` and `random` links.", "Head pointer of the independent deep-copied list (original list restored intact).",
        ["Original list must NOT remain modified after cloning", "Every copied node sits at `origNode->next` during Pass 2, replacing a hash map lookup in O(1) space!"],
        "`[7,21] -> [14,7] -> [21,28] -> [28,14]` -> identical deep copy with `orig != cloned`.",
        ["Pass 1 interleaves each `copy` right after its original (`orig -> copy -> origNext`).", "Pass 2 wires `copy->random = orig->random->next`.", "Pass 3 untangles the interleaved lists using a stack `dummy`, restoring the original `next` links cleanly."],
        [
            ap_obj("a1", "Hash Map (`orig* -> copy*`)", "better", True, "Allocate all copy nodes in a map `mp[orig] = copy`, then copy `next` and `random` links in Pass 2.",
                   "`mp[node]` maps any original pointer in O(1) average time to its clone.",
                   ["Pass 1: allocate `mp[cur] = new Node(cur->data)`.", "Pass 2: wire `next = mp[cur->next]` and `random = mp[cur->random]`.", "Return `mp[head]`."],
                   c151_b, "[7, rand=21] -> [14, rand=7] -> [21, rand=28] -> [28, rand=14]\n[7, rand=21] -> [14, rand=7] -> [21, rand=28] -> [28, rand=14]\nDistinct heads? 1",
                   make_trace("p151-a1-d1", "7 -> 14 -> 21", ["Pass", "Map State", "Result"], [[1, "7->7', 14->14', 21->21'", "nodes created"], [2, "7'->random = mp[21] = 21'", "deep copy built"]]),
                   "O(N) average", "O(N) map", "Two passes plus hash table.", "Uses O(N) auxiliary hash map.", stl=["unordered_map"], vis="linked-list"),
            ap_obj("a2", "3-Pass Interleave, Connect Random & Separate (O(1) Aux)", "optimal", True, "Insert copy right after each original node so `copy = orig->next`, copy random pointers via `orig->random->next`, then detach both lists.",
                   "Interleaving encodes the `orig -> copy` mapping directly inside `orig->next` without an external hash map.",
                   ["Pass 1: splice `copy` after each `cur`.", "Pass 2: set `cur->next->random = cur->random ? cur->random->next : nullptr`.", "Pass 3: extract `res->next = cur->next` and restore `cur->next = cur->next->next`."],
                   c151_o, "[7, rand=21] -> [14, rand=7] -> [21, rand=28] -> [28, rand=14]\n[7, rand=21] -> [14, rand=7] -> [21, rand=28] -> [28, rand=14]\nDistinct heads? 1",
                   make_trace("p151-a2-d1", "7(r=21)->14(r=7)->21->28", ["Pass", "List Structure", "Action"], [
                       ["1. Interleave", "7->7'->14->14'->21->21'->28->28'", "insert copy after each node"],
                       ["2. Randoms", "7'->random = 7->random->next (21')", "copy randoms in O(1) space"],
                       ["3. Separate", "orig: 7->14->21->28 | copy: 7'->14'->21'->28'", "restore original + return copy"],
                   ]), "O(3N) = O(N)", "O(1) auxiliary (excl. output)", "Three linear passes with zero extra containers.", "Must carefully restore original `next` links without null dereferences.", vis="linked-list"),
        ],
        "Interleave copies after originals (`copy = orig->next`), wire `copy->random = orig->random->next`, then separate and restore.",
        "Deep copy linked list with arbitrary `random` pointers.",
        ["De-interleaving `random` and `next` simultaneously in Pass 2 — you CANNOT separate `next` until ALL `random` pointers are wired!", "Leaking `new Node(-1)` dummy during separation."],
        ["Empty list -> nullptr", "`random == nullptr`", "Self-loop `node->random == node`"],
        "Explain both the Hash Map O(N)-space solution and the 3-pass O(1)-space interleaving trick, explicitly verifying `orig != cloned`.",
        "Interleave copies -> wire `cur->random->next` -> untangle both lists.",
        ["Replaced leaked `new Node(-1)` dummy in `getDeepCopyList` with stack dummy and unified null-safe checks."], [140]
    )
