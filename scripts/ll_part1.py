from dsa_gen_helpers import INC, ap_obj, make_trace, std_problem

LL_STRUCT = """struct Node {
    int data;
    Node* next;
    Node(int d, Node* n = nullptr) : data(d), next(n) {}
};

Node* buildLL(const vector<int>& arr) {
    Node dummy(0);
    Node* tail = &dummy;
    for (int x : arr) { tail->next = new Node(x); tail = tail->next; }
    return dummy.next;
}

void printLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << cur->data << (cur->next ? " -> " : "");
    }
    cout << "\\n";
}

"""

DLL_STRUCT = """struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d, Node* n = nullptr, Node* p = nullptr) : data(d), next(n), prev(p) {}
};

Node* buildDLL(const vector<int>& arr) {
    Node* head = nullptr;
    Node* prev = nullptr;
    for (int x : arr) {
        Node* node = new Node(x, nullptr, prev);
        if (!head) head = node;
        if (prev) prev->next = node;
        prev = node;
    }
    return head;
}

void printDLL(Node* head) {
    for (Node* cur = head; cur; cur = cur->next) {
        cout << cur->data << (cur->next ? " <-> " : "");
    }
    cout << "\\n";
}

"""


def build_part1():
    # #123 Insert at the Head of a Linked List
    c123 = INC + LL_STRUCT + """Node* insertAtHead(Node* head, int newData) {
    return new Node(newData, head);
}

int main() {
    Node* head = buildLL({2, 3});
    cout << "Before: "; printLL(head);
    head = insertAtHead(head, 1);
    cout << "After:  "; printLL(head);
    return 0;
}"""
    std_problem(
        123, "Singly Linked List Basics", ["Pointer Rewiring"],
        "Insert a node with value `X` at the head (beginning) of a singly linked list and return the updated head.",
        "Singly linked list `head` and integer `X`.", "Updated `head` pointer.",
        ["Works identically whether `head` is `nullptr` (empty list) or non-empty", "Do not lose reference to old `head`"],
        "`2 -> 3`, `X = 1` -> `1 -> 2 -> 3`.",
        ["Unlike dynamic arrays where inserting at index 0 shifts every element right in O(N), prepending to a singly linked list only allocates one node and sets `newNode->next = head` in O(1)."],
        [ap_obj("a1", "Allocate & Link New Head Node", "optimal", True, "Create `new Node(newData, head)` and return it as the new head.",
                "Setting `next = head` before reassigning `head` preserves the entire list in O(1) time.",
                ["Allocate `newNode` with `data = newData` and `next = head`.", "Return `newNode` as the updated `head`."],
                c123, "Before: 2 -> 3\nAfter:  1 -> 2 -> 3",
                make_trace("p123-d1", "head = [2, 3], X = 1", ["Step", "Node Created", "Linked List State"], [
                    [1, "Node(1, next=head)", "1 -> 2 -> 3"],
                ]), "O(1)", "O(1) auxiliary", "Single pointer assignment.", "Caller must assign returned `head` pointer.", vis="linked-list")],
        "Allocate `new Node(X, head)` and return it — handles empty lists naturally in O(1).",
        "Prepend element to linked list in O(1).",
        ["Forgetting to return and capture the new `head` when passing `Node* head` by value."],
        ["Empty list (`head == nullptr`)", "Single node list"],
        "Point out why insertion at head is O(1) in linked lists vs O(N) in `std::vector`.",
        "`return new Node(val, head);` inserts at head in O(1).",
        [], [124, 128]
    )

    # #124 Delete Last Node of Linked List
    c124 = INC + LL_STRUCT + """Node* deleteTail(Node* head) {
    if (!head) return nullptr;
    if (!head->next) {
        delete head;
        return nullptr;
    }
    Node* temp = head;
    while (temp->next->next != nullptr) temp = temp->next;
    delete temp->next;
    temp->next = nullptr;
    return head;
}

int main() {
    Node* head = buildLL({12, 5, 8, 7});
    head = deleteTail(head);
    printLL(head);
    Node* single = buildLL({42});
    single = deleteTail(single);
    cout << (single ? "Non-empty" : "Empty") << "\\n";
    return 0;
}"""
    std_problem(
        124, "Singly Linked List Basics", ["Two-Ahead Traversal"],
        "Delete the last (tail) node of a singly linked list and return the updated head.",
        "Singly linked list `head`.", "Updated `head` after removing the tail node.",
        ["Must guard `head == nullptr` and `head->next == nullptr` (1 node) before reading `temp->next->next`"],
        "`12 -> 5 -> 8 -> 7` -> `12 -> 5 -> 8`; `42` -> `Empty`.",
        ["In a singly linked list, you cannot step backward from the tail, so you stop at the second-to-last node (`temp->next->next == nullptr`), free `temp->next`, and terminate `temp->next = nullptr`."],
        [ap_obj("a1", "Stop at Second-to-Last Node", "optimal", True, "Advance `temp` while `temp->next->next != nullptr`, delete tail, and null-terminate.",
                "Stopping one node before the tail exposes the predecessor link that must become `nullptr`.",
                ["If `head == nullptr` return `nullptr`.", "If `head->next == nullptr`, `delete head` and return `nullptr`.", "Walk while `temp->next->next != nullptr`, then `delete temp->next; temp->next = nullptr;`."],
                c124, "12 -> 5 -> 8\nEmpty",
                make_trace("p124-d1", "12 -> 5 -> 8 -> 7", ["temp->data", "temp->next->next", "Action"], [
                    [12, "8 (non-null)", "advance temp"],
                    [5, "7 (non-null)", "advance temp"],
                    [8, "nullptr", "delete 7; 8->next = nullptr"],
                ]), "O(N)", "O(1)", "Single linear scan to second-to-last node.", "Tail deletion is O(N) unless a doubly linked list or predecessor pointer is kept.", vis="linked-list")],
        "Guard 0- and 1-node lists, then walk while `temp->next->next != nullptr`.",
        "Remove last element of singly linked list.",
        ["Dereferencing `temp->next->next` when the list has 0 or 1 nodes."],
        ["Empty list", "Single-node list (`head->next == nullptr`)", "Two-node list"],
        "Always explicitly `delete` removed heap nodes in C++ interviews to avoid leaks.",
        "Stop at `temp->next->next == nullptr`, delete `temp->next`, set to `nullptr`.",
        ["Added explicit `head == nullptr` guard (source accessed `head->next` directly)."], [123, 129]
    )

    # #125 Find the Length of a Linked List
    c125 = INC + LL_STRUCT + """int lengthOfLinkedList(Node* head) {
    int cnt = 0;
    for (Node* temp = head; temp != nullptr; temp = temp->next) cnt++;
    return cnt;
}

int main() {
    Node* head = buildLL({2, 5, 8, 7});
    cout << lengthOfLinkedList(head) << "\\n";
    cout << lengthOfLinkedList(nullptr) << "\\n";
    return 0;
}"""
    std_problem(
        125, "Singly Linked List Basics", ["Linear Traversal"],
        "Count and return the number of nodes in a singly linked list.",
        "Head pointer `head`.", "Integer length of the list.",
        ["Empty list (`nullptr`) has length `0`"],
        "`2 -> 5 -> 8 -> 7` -> `4`.",
        ["Traverse sequentially from `head` using a temporary pointer until `nullptr`, incrementing a counter at each node."],
        [ap_obj("a1", "Sequential Pointer Traversal", "optimal", True, "Walk `temp = temp->next` from `head` until `nullptr` while counting nodes.",
                "Visits each reachable node exactly once.",
                ["Initialize `cnt = 0` and `temp = head`.", "While `temp != nullptr`, increment `cnt` and move `temp = temp->next`."],
                c125, "4\n0",
                make_trace("p125-d1", "2 -> 5 -> 8 -> 7", ["temp->data", "cnt", "Action"], [
                    [2, 1, "advance"], [5, 2, "advance"], [8, 3, "advance"], [7, 4, "next is nullptr -> return 4"],
                ]), "O(N)", "O(1)", "One pass across all N nodes.", "Assumes acyclic linked list (cyclic lists require Floyd's algorithm #135).", vis="linked-list")],
        "Always use a temporary cursor `temp` (never mutate caller's `head` unnecessarily) and stop at `nullptr`.",
        "Count nodes in a linked list.",
        ["Mutating a shared global `head` pointer or failing on cyclic lists."],
        ["Empty list -> 0", "Single node -> 1"],
        "Mention why linked lists do not support O(1) random access and how length can be cached if queried often.",
        "Iterate `temp` to `nullptr`, counting steps in O(N) time, O(1) space.",
        [], [126, 131]
    )

    # #126 Search an element in a Linked List
    c126 = INC + LL_STRUCT + """bool searchValue(Node* head, int target) {
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data == target) return true;
    }
    return false;
}

int main() {
    Node* head = buildLL({1, 2, 3, 4});
    cout << searchValue(head, 3) << "\\n";
    cout << searchValue(head, 9) << "\\n";
    return 0;
}"""
    std_problem(
        126, "Singly Linked List Basics", ["Linear Search"],
        "Given a singly linked list and a `target` integer, return `true` if `target` exists in the list and `false` otherwise.",
        "Head pointer `head` and integer `target`.", "`1` (`true`) if present, `0` (`false`) otherwise.",
        ["Even if sorted, a linked list lacks O(1) random access so standard binary search stays O(N)"],
        "`1 -> 2 -> 3 -> 4`, target `3` -> `1`; target `9` -> `0`.",
        ["Scan nodes sequentially from `head`, returning `true` immediately when `cur->data == target`."],
        [ap_obj("a1", "Linear Pointer Scan", "optimal", True, "Compare `cur->data == target` while walking `cur = cur->next`.",
                "Sequential search is information-theoretically optimal for unsorted linked lists.",
                ["Set `cur = head`.", "If `cur->data == target` return `true`.", "Advance `cur = cur->next`; return `false` at `nullptr`."],
                c126, "1\n0",
                make_trace("p126-d1", "1 -> 2 -> 3 -> 4, target = 3", ["cur->data", "Matches 3?", "Action"], [
                    [1, "No", "advance"], [2, "No", "advance"], [3, "Yes", "return true"],
                ]), "O(N) worst, O(1) best", "O(1)", "Scans until target or end of list.", "No O(1) indexing like arrays (need Skip List for O(log N) search).", vis="linked-list")],
        "Sequential walk from `head` with early exit on match.",
        "Check element membership in linked list.",
        ["Assuming `cur != nullptr` before checking `cur->data`."],
        ["Empty list -> false", "Target at head -> O(1)", "Target absent -> false"],
        "Contrast linked list search O(N) vs sorted array binary search O(log N) vs Skip List.",
        "Walk `cur` from `head`, return true on match, false at `nullptr`.",
        [], [125]
    )

    # #127 Introduction to Doubly Linked List (Theory + C++17 Demo)
    c127 = INC + DLL_STRUCT + """int main() {
    vector<int> arr = {10, 20, 30, 40};
    Node* head = buildDLL(arr);
    cout << "Forward:  "; printDLL(head);
    Node* tail = head;
    while (tail && tail->next) tail = tail->next;
    cout << "Backward: ";
    for (Node* cur = tail; cur; cur = cur->prev) {
        cout << cur->data << (cur->prev ? " <-> " : "");
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        127, "Doubly Linked List Basics", ["Bidirectional Pointers"],
        "Understand the Doubly Linked List (DLL) node layout (`data`, `next`, `prev`), bidirectional traversal, and array-to-DLL construction.",
        "Array of elements to construct a Doubly Linked List.", "Forward and backward traversal output.",
        ["Head node has `prev == nullptr`; tail node has `next == nullptr`", "Extra `prev` pointer per node enables O(1) deletion when node pointer is given"],
        "`{10, 20, 30, 40}` -> Forward `10 <-> 20 <-> 30 <-> 40`, Backward `40 <-> 30 <-> 20 <-> 10`.",
        ["Each node stores both `next` and `prev` pointers, trading one pointer of memory per node for O(1) backward navigation and O(1) arbitrary node removal (used in LRU Cache and browser history)."],
        [ap_obj("a1", "DLL Array Conversion & Bidirectional Walk", "neutral", True, "Chain nodes setting both `prev->next = cur` and `cur->prev = prev`.",
                "Linking both pointers keeps forward and backward chains symmetric.",
                ["Create `head` with `prev = nullptr`.", "For each next element, create node with `prev = tail`, set `tail->next = node`, advance `tail`."],
                c127, "Forward:  10 <-> 20 <-> 30 <-> 40\nBackward: 40 <-> 30 <-> 20 <-> 10",
                make_trace("p127-d1", "{10, 20, 30}", ["Step", "Node", "Links"], [
                    [1, "10", "prev=null, next->20"], [2, "20", "prev->10, next->30"], [3, "30", "prev->20, next=null"],
                ]), "O(N)", "O(N) for N nodes (O(1) aux)", "Single pass connects both directions.", "Uses 2 pointers per node instead of 1.", vis="linked-list")],
        "Doubly linked lists trade 1 extra `prev` pointer per node for O(1) reverse links and node unlinking.",
        "Bidirectional linked structure / LRU cache foundation.",
        ["Forgetting to update BOTH `next` and `prev` pointers symmetrically on edits."],
        ["Empty array -> nullptr", "Single node: both `prev` and `next` are nullptr"],
        "Highlight real-world applications: LRU Cache, Undo/Redo, Browser Back/Forward.",
        "Each DLL node maintains symmetric `next` and `prev` links.",
        ["Source section was conceptual; added verified C++17 array-to-DLL + forward/backward traversal demo."], [128, 129, 130], kind="theory"
    )

    # #128 Insert at end of Doubly Linked List
    c128 = INC + DLL_STRUCT + """Node* insertAtTailDLL(Node* head, int k) {
    Node* newNode = new Node(k);
    if (!head) return newNode;
    Node* tail = head;
    while (tail->next != nullptr) tail = tail->next;
    tail->next = newNode;
    newNode->prev = tail;
    return head;
}

int main() {
    Node* head = buildDLL({1, 2, 3, 4});
    head = insertAtTailDLL(head, 5);
    printDLL(head);
    Node* empty = insertAtTailDLL(nullptr, 99);
    printDLL(empty);
    return 0;
}"""
    std_problem(
        128, "Doubly Linked List Basics", ["Bidirectional Pointers"],
        "Insert a new node with value `k` at the end (tail) of a Doubly Linked List.",
        "Head pointer `head` of DLL and integer `k`.", "Updated `head` pointer.",
        ["Empty list case (`head == nullptr`) returns `new Node(k)`", "Set both `tail->next = newNode` and `newNode->prev = tail`"],
        "`1 <-> 2 <-> 3 <-> 4`, `k = 5` -> `1 <-> 2 <-> 3 <-> 4 <-> 5`.",
        ["Walk to the tail (`tail->next == nullptr`) and wire both `tail->next` forward and `newNode->prev` backward."],
        [ap_obj("a1", "Traverse to Tail & Link Both Pointers", "optimal", True, "Find last node and connect `tail->next` and `newNode->prev`.",
                "Both forward and backward invariants stay valid.",
                ["Create `newNode(k)`.", "If `!head` return `newNode`.", "Advance `tail` to end, attach `tail->next = newNode` and `newNode->prev = tail`."],
                c128, "1 <-> 2 <-> 3 <-> 4 <-> 5\n99",
                make_trace("p128-d1", "1 <-> 2 <-> 3 <-> 4, k = 5", ["Step", "tail", "Action"], [
                    [1, "4 (tail->next == null)", "tail->next = Node(5); Node(5)->prev = 4"],
                ]), "O(N) without tail pointer, O(1) with tail pointer", "O(1) auxiliary", "Linear scan to locate tail.", "Maintaining a tail pointer makes this O(1).", vis="linked-list")],
        "Check `head == nullptr` first, then attach `tail->next = newNode` AND `newNode->prev = tail`.",
        "Append node to tail of Doubly Linked List.",
        ["Forgetting `newNode->prev = tail`, breaking backward traversal."],
        ["Empty DLL", "Single-node DLL"],
        "Note that with a sentinel tail or maintained `tail` pointer, tail insertion becomes O(1).",
        "Walk to tail, wire `tail->next = node` and `node->prev = tail`.",
        [], [127, 129]
    )

    # #129 Delete Last Node of a Doubly Linked List
    c129 = INC + DLL_STRUCT + """Node* deleteTailDLL(Node* head) {
    if (!head) return nullptr;
    if (!head->next) {
        delete head;
        return nullptr;
    }
    Node* tail = head;
    while (tail->next != nullptr) tail = tail->next;
    Node* newTail = tail->prev;
    newTail->next = nullptr;
    tail->prev = nullptr;
    delete tail;
    return head;
}

int main() {
    Node* head = buildDLL({1, 3, 4, 1});
    head = deleteTailDLL(head);
    printDLL(head);
    return 0;
}"""
    std_problem(
        129, "Doubly Linked List Basics", ["Bidirectional Pointers"],
        "Delete the last node of a Doubly Linked List and return the updated head.",
        "Head pointer `head` of DLL.", "Updated `head` pointer.",
        ["Handle empty list and single-node list before accessing `tail->prev`", "Disconnect `newTail->next = nullptr` before deleting `tail`"],
        "`1 <-> 3 <-> 4 <-> 1` -> `1 <-> 3 <-> 4`.",
        ["Unlike singly linked lists where we must stop at `tail->prev`, in a DLL we can walk directly to `tail` and access its predecessor via `tail->prev`."],
        [ap_obj("a1", "Walk to Tail & Unlink via `tail->prev`", "optimal", True, "Locate `tail`, set `tail->prev->next = nullptr`, and `delete tail`.",
                "`tail->prev` directly identifies the new tail node.",
                ["Guard `head == nullptr` and `head->next == nullptr`.", "Walk to `tail` (`tail->next == nullptr`).", "Set `tail->prev->next = nullptr` and `delete tail`."],
                c129, "1 <-> 3 <-> 4",
                make_trace("p129-d1", "1 <-> 3 <-> 4 <-> 1", ["tail", "newTail", "Action"], [
                    [1, "4", "4->next = nullptr; delete tail(1)"],
                ]), "O(N) without tail pointer, O(1) with tail pointer", "O(1) auxiliary", "Single scan to tail node.", "Requires scanning if tail pointer isn't cached.", vis="linked-list")],
        "Use `tail->prev` to sever `newTail->next = nullptr` cleanly after checking 0/1-node cases.",
        "Remove last node of Doubly Linked List.",
        ["Deleting `tail` without nulling `newTail->next` (leaves dangling pointer)."],
        ["Empty DLL -> nullptr", "Single-node DLL -> nullptr"],
        "In a DLL with a maintained `tail` pointer, tail deletion takes O(1) time without traversal.",
        "Walk to `tail`, set `tail->prev->next = nullptr`, delete `tail`.",
        [], [124, 128]
    )

    # #130 Reverse a Doubly Linked List
    c130_b = INC + DLL_STRUCT + """Node* reverseDLLStack(Node* head) {
    if (!head) return nullptr;
    stack<int> st;
    for (Node* cur = head; cur; cur = cur->next) st.push(cur->data);
    for (Node* cur = head; cur; cur = cur->next) {
        cur->data = st.top();
        st.pop();
    }
    return head;
}

int main() {
    Node* head = buildDLL({10, 20, 30, 40});
    head = reverseDLLStack(head);
    printDLL(head);
    return 0;
}"""
    c130_o = INC + DLL_STRUCT + """Node* reverseDLL(Node* head) {
    if (!head || !head->next) return head;
    Node* cur = head;
    Node* last = nullptr;
    while (cur != nullptr) {
        last = cur->prev;
        cur->prev = cur->next;
        cur->next = last;
        cur = cur->prev;
    }
    return last->prev;
}

int main() {
    Node* head = buildDLL({10, 20, 30, 40});
    head = reverseDLL(head);
    printDLL(head);
    return 0;
}"""
    std_problem(
        130, "Doubly Linked List Basics", ["In-Place Link Swap"],
        "Reverse a Doubly Linked List in-place so all `next` and `prev` directions flip.",
        "Head pointer `head` of DLL.", "New head pointer (former tail).",
        ["Empty or single-node list returns `head` immediately", "After swapping `cur->prev` and `cur->next`, the next node in the original list is at `cur->prev`"],
        "`10 <-> 20 <-> 30 <-> 40` -> `40 <-> 30 <-> 20 <-> 10`.",
        ["Using a stack reverses node values in two passes (`O(N)` extra space).", "True structural reversal swaps `cur->prev` and `cur->next` at every node in a single pass (`O(1)` space), then returns `last->prev` (the old tail)."],
        [
            ap_obj("a1", "Stack Value Replacement", "brute", True, "Push all node values onto a stack, then overwrite node values in a second pass.",
                   "LIFO reverses value order without changing pointers.",
                   ["Pass 1: push `cur->data` onto stack.", "Pass 2: pop stack into `cur->data`."],
                   c130_b, "40 <-> 30 <-> 20 <-> 10",
                   make_trace("p130-a1-d1", "10 <-> 20 <-> 30", ["Pass", "Stack", "Values"], [
                       [1, "[10, 20, 30]", "push all"], [2, "[]", "30 <-> 20 <-> 10"],
                   ]), "O(2N) = O(N)", "O(N)", "Two passes and O(N) stack.", "Modifies data rather than pointers; O(N) space.", stl=["stack"], vis="linked-list"),
            ap_obj("a2", "Swap `next` & `prev` Links In-Place", "optimal", True, "At every node, swap `cur->prev` and `cur->next`, then advance `cur = cur->prev`.",
                   "When `cur` hits `nullptr`, `last` holds the second-to-last node's original `next` neighbor — i.e., `last->prev` is the new head.",
                   ["Guard `!head || !head->next`.", "Loop: `last = cur->prev; swap(cur->prev, cur->next); cur = cur->prev;`.", "Return `last->prev`."],
                   c130_o, "40 <-> 30 <-> 20 <-> 10",
                   make_trace("p130-a2-d1", "10 <-> 20 <-> 30", ["cur", "Swapped Links", "last (old prev)", "Next cur"], [
                       [10, "prev=20, next=null", "null", 20],
                       [20, "prev=30, next=10", 10, 30],
                       [30, "prev=null, next=20", 20, "null -> head = 20->prev = 30"],
                   ]), "O(N)", "O(1)", "Single pass with three pointer swaps per node.", "Watch `cur = cur->prev` (because `next` and `prev` were swapped!).", vis="linked-list"),
        ],
        "Swap `cur->prev` and `cur->next` at every node, advance via `cur = cur->prev`, return `last->prev`.",
        "Reverse doubly linked list in O(1) space.",
        ["Advancing `cur = cur->next` after swapping links (loops backward instead of forward!)."],
        ["Empty DLL", "Single-node DLL", "2-node DLL"],
        "Always point out `last->prev` carefully on a whiteboard with a 2-node example (`10 <-> 20`).",
        "Swap `prev`/`next` per node in one pass, step with `cur = cur->prev`, return `last->prev`.",
        [], [132]
    )

    # #131 Middle of a LinkedList [TortoiseHare Method]
    c131_b = INC + LL_STRUCT + """Node* findMiddleBrute(Node* head) {
    if (!head) return nullptr;
    int count = 0;
    for (Node* temp = head; temp; temp = temp->next) count++;
    int mid = count / 2;
    Node* temp = head;
    while (mid--) temp = temp->next;
    return temp;
}

int main() {
    Node* odd = buildLL({1, 2, 3, 4, 5});
    Node* even = buildLL({1, 2, 3, 4, 5, 6});
    cout << findMiddleBrute(odd)->data << "\\n";
    cout << findMiddleBrute(even)->data << "\\n";
    return 0;
}"""
    c131_o = INC + LL_STRUCT + """Node* findMiddle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}

int main() {
    Node* odd = buildLL({1, 2, 3, 4, 5});
    Node* even = buildLL({1, 2, 3, 4, 5, 6});
    cout << findMiddle(odd)->data << "\\n";
    cout << findMiddle(even)->data << "\\n";
    return 0;
}"""
    std_problem(
        131, "Fast & Slow Pointers", ["Tortoise and Hare"],
        "Find and return the middle node of a singly linked list (if even length, return the second middle node).",
        "Head pointer `head`.", "Pointer to middle node.",
        ["Check `fast != nullptr && fast->next != nullptr` in that exact order so `fast->next->next` never dereferences null", "Note: to get the *first* middle on even lengths (useful in Merge Sort #140), start `fast = head->next`"],
        "`1 -> 2 -> 3 -> 4 -> 5` -> `3`; `1 -> 2 -> 3 -> 4 -> 5 -> 6` -> `4`.",
        ["Counting `N` nodes first then walking `N / 2` steps takes two passes.", "Moving `fast` 2 steps for every 1 step of `slow` guarantees `slow` stands at `floor(N/2)` when `fast` reaches the end in one pass."],
        [
            ap_obj("a1", "Two-Pass Length Count", "brute", True, "Count total length `N`, then advance `N / 2` steps from `head`.",
                   "Middle index in 0-based indexing is always `N / 2`.",
                   ["Count `N` nodes.", "Move `temp` forward `N / 2` times."],
                   c131_b, "3\n4",
                   make_trace("p131-a1-d1", "1 -> 2 -> 3 -> 4 -> 5", ["Pass", "Count / Steps", "Node"], [
                       [1, "count = 5", "end"], [2, "mid = 2 steps", "3"],
                   ]), "O(N + N/2) = O(N)", "O(1)", "Requires two passes.", "Not single-pass.", vis="linked-list"),
            ap_obj("a2", "Tortoise & Hare (Slow/Fast Pointers)", "optimal", True, "Move `slow` by 1 and `fast` by 2 while `fast && fast->next`.",
                   "Speed ratio 1:2 places `slow` at the second middle (`floor(N/2)`) when `fast` finishes.",
                   ["Init `slow = head, fast = head`.", "While `fast && fast->next`: `slow = slow->next; fast = fast->next->next;`.", "Return `slow`."],
                   c131_o, "3\n4",
                   make_trace("p131-a2-d1", "1 -> 2 -> 3 -> 4 -> 5 -> 6", ["Step", "slow", "fast"], [
                       [0, 1, 1], [1, 2, 3], [2, 3, 5], [3, 4, "nullptr -> return 4"],
                   ]), "O(N/2) = O(N)", "O(1)", "Single pass touching at most N nodes.", "Check `fast` before `fast->next` to avoid segfault.", vis="linked-list"),
        ],
        "Slow advances 1, fast advances 2 while `fast && fast->next`; `slow` lands at middle in 1 pass.",
        "Find middle of linked list / split list in half.",
        ["Writing `fast->next != nullptr && fast != nullptr` in the wrong order.", "Forgetting `fast = head->next` variant when you need the *first* middle (e.g. Merge Sort / Palindrome)."],
        ["Empty list -> nullptr", "1 node -> head", "Even vs odd lengths"],
        "Explicitly distinguish first-middle (`fast = head->next`) vs second-middle (`fast = head`).",
        "Slow +1, Fast +2 -> `slow` lands on middle in one pass.",
        ["Cleaned brute force middle calculation to standard `count / 2` steps after guarding `head == nullptr`."], [136, 139, 140]
    )

    # #132 Reverse a LinkedList [Iterative + Recursive]
    c132_b = INC + LL_STRUCT + """Node* reverseListStack(Node* head) {
    stack<int> st;
    for (Node* t = head; t; t = t->next) st.push(t->data);
    for (Node* t = head; t; t = t->next) { t->data = st.top(); st.pop(); }
    return head;
}

int main() {
    Node* head = buildLL({1, 2, 3, 4, 5});
    printLL(reverseListStack(head));
    return 0;
}"""
    c132_iter = INC + LL_STRUCT + """Node* reverseListIterative(Node* head) {
    Node* prev = nullptr;
    Node* cur = head;
    while (cur != nullptr) {
        Node* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}

int main() {
    Node* head = buildLL({1, 2, 3, 4, 5});
    printLL(reverseListIterative(head));
    return 0;
}"""
    c132_rec = INC + LL_STRUCT + """Node* reverseListRecursive(Node* head) {
    if (!head || !head->next) return head;
    Node* newHead = reverseListRecursive(head->next);
    head->next->next = head;
    head->next = nullptr;
    return newHead;
}

int main() {
    Node* head = buildLL({1, 2, 3, 4, 5});
    printLL(reverseListRecursive(head));
    return 0;
}"""
    std_problem(
        132, "Reversal Patterns", ["Three-Pointer Reversal", "Recursion"],
        "Reverse a singly linked list and return its new head.",
        "Head pointer `head` of singly linked list.", "New head pointer of reversed list.",
        ["Iterative uses O(1) space; recursive uses O(N) call stack", "Save `nxt = cur->next` before flipping `cur->next = prev`"],
        "`1 -> 2 -> 3 -> 4 -> 5` -> `5 -> 4 -> 3 -> 2 -> 1`.",
        ["Flipping pointers in-place requires three pointers: `prev` (already reversed), `cur` (current node), and `nxt` (remaining list).", "Recursively, reverse `head->next` first to get `newHead`, then bend the tail of that sub-list back with `head->next->next = head; head->next = nullptr`."],
        [
            ap_obj("a1", "Stack Value Replacement", "brute", True, "Push all node data onto a stack and rewrite in reverse.",
                   "Reverses data sequence without changing links.",
                   ["Push data on stack.", "Overwrite data by popping."],
                   c132_b, "5 -> 4 -> 3 -> 2 -> 1",
                   make_trace("p132-a1-d1", "1 -> 2 -> 3", ["Pass", "Stack", "List"], [[1, "[1,2,3]", "1->2->3"], [2, "[]", "3->2->1"]]),
                   "O(2N) = O(N)", "O(N)", "Two passes + stack.", "Does not rewire node pointers.", stl=["stack"], vis="linked-list"),
            ap_obj("a2", "Recursive Link Reversal", "better", True, "Recursively reverse `head->next`, then set `head->next->next = head` and `head->next = nullptr`.",
                   "Subproblem `head->next` becomes the new tail after reversal, so pointing it back to `head` extends the reversed list.",
                   ["Base: `if (!head || !head->next) return head;`.", "`newHead = reverse(head->next)`.", "`head->next->next = head; head->next = nullptr; return newHead;`."],
                   c132_rec, "5 -> 4 -> 3 -> 2 -> 1",
                   make_trace("p132-a2-d1", "1 -> 2 -> 3", ["Call", "newHead", "Rewire"], [
                       ["reverse(3)", 3, "base case returns 3"],
                       ["reverse(2)", 3, "3->next = 2; 2->next = null"],
                       ["reverse(1)", 3, "2->next = 1; 1->next = null"],
                   ]), "O(N)", "O(N) recursion stack", "Visits each node once.", "Risk of stack overflow for N >= 10^5.", vis="linked-list"),
            ap_obj("a3", "Iterative 3-Pointer Reversal", "optimal", True, "Track `prev`, `cur`, `nxt` to flip `cur->next = prev` step by step.",
                   "Every node's `next` link is reversed in one forward pass; `prev` becomes the new head when `cur == nullptr`.",
                   ["`prev = nullptr, cur = head`.", "While `cur`: save `nxt = cur->next`, set `cur->next = prev`, advance `prev = cur, cur = nxt`.", "Return `prev`."],
                   c132_iter, "5 -> 4 -> 3 -> 2 -> 1",
                   make_trace("p132-a3-d1", "1 -> 2 -> 3", ["cur", "nxt", "prev after step", "Reversed prefix"], [
                       [1, 2, 1, "1 -> null"],
                       [2, 3, 2, "2 -> 1 -> null"],
                       [3, "null", 3, "3 -> 2 -> 1 -> null"],
                   ]), "O(N)", "O(1)", "Single pass with three pointer variables.", "Canonical interview solution — learn cold.", vis="linked-list"),
        ],
        "Iterative 3-pointer (`prev, cur, nxt`) reverses links in O(N) time and O(1) space.",
        "Reverse singly linked list (also core helper for Palindrome, Add 1, K-Group).",
        ["Forgetting `nxt = cur->next` before `cur->next = prev`.", "Leaving cycle on old head in recursion (`head->next = nullptr`)."],
        ["Empty list", "Single node", "2 nodes"],
        "Both iterative and recursive are heavily tested; always present iterative as O(1)-space optimal.",
        "Three-pointer iterative reversal (`prev, cur, nxt`) flips all links in O(1) space.",
        [], [130, 136, 143, 148]
    )

    # #133 Detect a Loop in LL
    CYCLE_HELP = """    Node* head = buildLL({1, 2, 3, 4, 5});
    Node* tail = head;
    while (tail->next) tail = tail->next;
    tail->next = head->next->next; // 5 -> 3 creates cycle
"""
    c133_b = INC + LL_STRUCT + """bool detectCycleMap(Node* head) {
    unordered_set<Node*> seen;
    for (Node* temp = head; temp != nullptr; temp = temp->next) {
        if (seen.count(temp)) return true;
        seen.insert(temp);
    }
    return false;
}

int main() {
""" + CYCLE_HELP + """    cout << detectCycleMap(head) << "\\n";
    cout << detectCycleMap(buildLL({1, 2, 3})) << "\\n";
    return 0;
}"""
    c133_o = INC + LL_STRUCT + """bool detectCycle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}

int main() {
""" + CYCLE_HELP + """    cout << detectCycle(head) << "\\n";
    cout << detectCycle(buildLL({1, 2, 3})) << "\\n";
    return 0;
}"""
    std_problem(
        133, "Cycle Detection", ["Floyd's Tortoise and Hare", "Hashing"],
        "Determine whether a singly linked list contains a cycle.",
        "Head pointer `head`.", "`1` (`true`) if cycle exists, `0` (`false`) otherwise.",
        ["Compare node *addresses* (`Node*`), not `node->data`, because distinct nodes can share identical values"],
        "`1 -> 2 -> 3 -> 4 -> 5 -> (3)` -> `1`; `1 -> 2 -> 3` -> `0`.",
        ["If a cycle exists, `fast` moves 2 steps per turn while `slow` moves 1 step, shrinking their cycle distance by 1 every iteration so they must collide inside the loop."],
        [
            ap_obj("a1", "Hash Set of Visited Node Addresses", "brute", True, "Store visited `Node*` pointers in `unordered_set<Node*>` and check for repeats.",
                   "A revisited node address proves a cycle.",
                   ["Walk list inserting `temp` into `unordered_set<Node*>`.", "Return `true` on duplicate pointer, `false` at `nullptr`."],
                   c133_b, "1\n0",
                   make_trace("p133-a1-d1", "1->2->3->4->5->3", ["temp", "In Set?", "Action"], [
                       ["1,2,3,4,5", "No", "insert addresses"], ["3 (again)", "Yes", "return true"],
                   ]), "O(N) average", "O(N)", "Hash set stores up to N addresses.", "Uses O(N) auxiliary memory.", stl=["unordered_set"], vis="linked-list"),
            ap_obj("a2", "Floyd's Cycle Detection (Slow/Fast)", "optimal", True, "Advance `slow` by 1 and `fast` by 2; if `slow == fast`, a loop exists.",
                   "Relative speed inside the loop is 2 - 1 = 1 step/turn, so `fast` cannot jump over `slow` without meeting it.",
                   ["Init `slow = fast = head`.", "While `fast && fast->next`: advance both; if `slow == fast` return `true`.", "Return `false`."],
                   c133_o, "1\n0",
                   make_trace("p133-a2-d1", "1->2->3->4->5->(3)", ["Step", "slow", "fast", "Meet?"], [
                       [0, 1, 1, "start"], [1, 2, 3, "no"], [2, 3, 5, "no"], [3, 4, 4, "slow == fast -> true"],
                   ]), "O(N)", "O(1)", "Slow enters cycle in <= N steps, then collision takes < C steps.", "Two pointers only — zero extra memory.", vis="linked-list"),
        ],
        "Floyd's algorithm checks relative speed 1: `slow += 1, fast += 2` guarantees collision inside any loop.",
        "Detect loop/cycle in a linked list.",
        ["Checking `if (slow == fast)` *before* moving `slow` and `fast` on step 0 (they start equal!).", "Checking `slow->data == fast->data` instead of pointer equality `slow == fast`."],
        ["Empty list -> false", "1-node self-loop", "No cycle"],
        "Be ready to prove why `fast` (speed 2) cannot skip over `slow` (speed 1): distance shrinks by 1 mod C each step.",
        "Floyd slow/fast pointers collide inside any cycle in O(N) time, O(1) space.",
        [], [134, 135]
    )

    # #134 Starting point of loop in a Linked List
    c134_b = INC + LL_STRUCT + """Node* detectLoopStartMap(Node* head) {
    unordered_set<Node*> seen;
    for (Node* cur = head; cur; cur = cur->next) {
        if (seen.count(cur)) return cur;
        seen.insert(cur);
    }
    return nullptr;
}

int main() {
""" + CYCLE_HELP + """    Node* st = detectLoopStartMap(head);
    cout << (st ? st->data : -1) << "\\n";
    return 0;
}"""
    c134_o = INC + LL_STRUCT + """Node* firstNodeInLoop(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) {
            slow = head;
            while (slow != fast) {
                slow = slow->next;
                fast = fast->next;
            }
            return slow;
        }
    }
    return nullptr;
}

int main() {
""" + CYCLE_HELP + """    Node* st = firstNodeInLoop(head);
    cout << (st ? st->data : -1) << "\\n";
    cout << (firstNodeInLoop(buildLL({1, 2, 3})) ? 1 : -1) << "\\n";
    return 0;
}"""
    std_problem(
        134, "Cycle Detection", ["Floyd's Cycle Entry Math"],
        "Return the node where the cycle begins in a linked list, or `nullptr` if there is no cycle.",
        "Head pointer `head`.", "Entry `Node*` of the loop (or `nullptr`).",
        ["Distance from `head` to loop start `L1` satisfies `L1 + d = k * C` -> walking from `head` and collision point at speed 1 meets at loop start"],
        "`1 -> 2 -> 3 -> 4 -> 5 -> (3)` -> node `3`.",
        ["When `slow` and `fast` first meet at offset `d` inside a cycle of length `C`, `2(L1 + d) = L1 + d + k*C`, so `L1 = k*C - d`.", "Resetting `slow = head` and stepping both `slow` and `fast` by 1 means `slow` travels `L1` to loop entry in the exact same steps `fast` takes to complete `k*C - d` around the loop back to loop entry!"],
        [
            ap_obj("a1", "Hash Set First Repeated Node", "brute", True, "Return the first `Node*` already present in an `unordered_set<Node*>`.",
                   "The first revisited address during forward traversal is necessarily the cycle entry.",
                   ["Walk list tracking seen pointers.", "Return first repeat or `nullptr`."],
                   c134_b, "3",
                   make_trace("p134-a1-d1", "1->2->3->4->5->3", ["cur", "Seen?", "Action"], [["1,2,3,4,5", "no", "add"], [3, "yes", "return node 3"]]),
                   "O(N) average", "O(N)", "Hash set stores visited nodes.", "Uses O(N) space.", stl=["unordered_set"], vis="linked-list"),
            ap_obj("a2", "Floyd Phase 1 + Phase 2 Reset", "optimal", True, "After `slow == fast`, reset `slow = head` and step both by 1 until `slow == fast`.",
                   "Because `L1 = k*C - d`, stepping `head -> entry` and `meeting -> entry` by 1 collides at the exact cycle start.",
                   ["Run Floyd loop detection.", "On `slow == fast`, set `slow = head`.", "While `slow != fast`, move both +1 and return `slow`."],
                   c134_o, "3\n-1",
                   make_trace("p134-a2-d1", "1->2->3->4->5->(3)", ["Phase", "slow", "fast", "Note"], [
                       ["Phase 1", 4, 4, "collide at 4 (L1=2, C=3, d=1)"],
                       ["Phase 2 start", 1, 4, "reset slow = head"],
                       ["Step 1", 2, 5, "both +1"],
                       ["Step 2", 3, 3, "meet at entry 3!"],
                   ]), "O(N)", "O(1)", "Phase 1 and Phase 2 each perform O(N) pointer steps.", "Must not run Phase 2 if no loop exists.", vis="linked-list"),
        ],
        "After collision, reset `slow = head` and move both +1; they meet at the cycle start (`L1 = kC - d`).",
        "Find starting node of linked list cycle.",
        ["Stepping `fast` by 2 instead of 1 during Phase 2!", "Infinite loop if no cycle guard wraps Phase 2."],
        ["Cycle starting at head (1-node loop or full cycle)", "No cycle -> nullptr", "2-node loop"],
        "Always write down `2(L1 + d) = L1 + d + kC => L1 = kC - d` clearly in interviews.",
        "Floyd Phase 1 collide -> reset `slow = head` -> both +1 meet at cycle entry.",
        [], [133, 135]
    )

    # #135 Length of Loop in LL
    c135_b = INC + LL_STRUCT + """int lengthOfLoopMap(Node* head) {
    unordered_map<Node*, int> stepMap;
    int timer = 1;
    for (Node* cur = head; cur; cur = cur->next, timer++) {
        if (stepMap.count(cur)) return timer - stepMap[cur];
        stepMap[cur] = timer;
    }
    return 0;
}

int main() {
""" + CYCLE_HELP + """    cout << lengthOfLoopMap(head) << "\\n";
    return 0;
}"""
    c135_o = INC + LL_STRUCT + """int lengthOfLoop(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) {
            int len = 1;
            fast = fast->next;
            while (fast != slow) {
                fast = fast->next;
                len++;
            }
            return len;
        }
    }
    return 0;
}

int main() {
""" + CYCLE_HELP + """    cout << lengthOfLoop(head) << "\\n";
    cout << lengthOfLoop(buildLL({1, 2, 3})) << "\\n";
    return 0;
}"""
    std_problem(
        135, "Cycle Detection", ["Floyd's Cycle Length"],
        "Find the number of nodes in the loop of a linked list (return `0` if there is no loop).",
        "Head pointer `head`.", "Integer length of the loop (`0` if acyclic).",
        ["When `slow == fast`, both stand inside the loop; one full lap back to `slow` measures the exact cycle length"],
        "`1 -> 2 -> 3 -> 4 -> 5 -> (3)` -> `3` (`3 -> 4 -> 5 -> 3`).",
        ["Once Floyd's slow and fast collide inside the cycle, keep `slow` fixed and walk `fast` step-by-step around the cycle counting nodes until `fast == slow` again."],
        [
            ap_obj("a1", "Hash Map Step-Index Difference", "brute", True, "Map each `Node*` to its visit timestamp; repeat timestamp diff is cycle length.",
                   "`currentTimer - firstVisitTimer` equals the cycle period.",
                   ["Assign increasing `timer` to visited nodes.", "On repeat, return `timer - stepMap[cur]`."],
                   c135_b, "3",
                   make_trace("p135-a1-d1", "1->2->3->4->5->(3)", ["Node", "timer", "Result"], [["3 first", 3, "save"], ["3 again", 6, "6 - 3 = 3"]]),
                   "O(N) average", "O(N)", "Stores visit timestamps.", "Uses O(N) map space.", stl=["unordered_map"], vis="linked-list"),
            ap_obj("a2", "Floyd Collision + One Cycle Lap", "optimal", True, "Collide via Floyd's algorithm, then circle once with `fast = fast->next` counting `len` until `fast == slow`.",
                   "Starting `len = 1` at `fast = slow->next` prevents the loop from terminating prematurely at step 0.",
                   ["Find collision `slow == fast`.", "Set `len = 1, fast = fast->next`.", "While `fast != slow`: `fast = fast->next; len++;`."],
                   c135_o, "3\n0",
                   make_trace("p135-a2-d1", "Loop 3->4->5->3", ["Step", "slow", "fast", "len"], [
                       ["meet", 4, 4, 1], ["lap 1", 4, 5, 1], ["lap 2", 4, 3, 2], ["lap 3", 4, 4, "3 -> return 3"],
                   ]), "O(N)", "O(1)", "Detection O(N) + single lap O(C) <= O(N).", "Clean O(1) space solution.", vis="linked-list"),
        ],
        "Collide inside loop with Floyd, then hold `slow` and walk one lap with `fast` starting `len = 1`.",
        "Measure cycle length in linked list.",
        ["Initializing `while (fast != slow)` without moving `fast` 1 step first (terminates immediately returning 0 or 1!)."],
        ["No loop -> 0", "Self loop -> 1"],
        "Compare all three Floyd cycle problems (#133 exists, #134 entry, #135 length) together as one unified family.",
        "Floyd collide, then keep `slow` fixed and lap `fast` once counting `len`.",
        [], [133, 134]
    )

    # #136 Check if LL is palindrome or not
    c136_b = INC + LL_STRUCT + """bool isPalindromeStack(Node* head) {
    stack<int> st;
    for (Node* t = head; t; t = t->next) st.push(t->data);
    for (Node* t = head; t; t = t->next) {
        if (t->data != st.top()) return false;
        st.pop();
    }
    return true;
}

int main() {
    cout << isPalindromeStack(buildLL({1, 2, 3, 2, 1})) << "\\n";
    cout << isPalindromeStack(buildLL({1, 2, 3})) << "\\n";
    return 0;
}"""
    c136_o = INC + LL_STRUCT + """Node* revList(Node* head) {
    Node *prev = nullptr, *cur = head;
    while (cur) {
        Node* nxt = cur->next;
        cur->next = prev;
        prev = cur;
        cur = nxt;
    }
    return prev;
}

bool isPalindrome(Node* head) {
    if (!head || !head->next) return true;
    Node *slow = head, *fast = head;
    while (fast->next && fast->next->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    Node* secondHalf = revList(slow->next);
    Node *first = head, *second = secondHalf;
    bool ok = true;
    while (second != nullptr) {
        if (first->data != second->data) { ok = false; break; }
        first = first->next;
        second = second->next;
    }
    slow->next = revList(secondHalf); // Restore original list
    return ok;
}

int main() {
    cout << isPalindrome(buildLL({1, 2, 3, 2, 1})) << "\\n";
    cout << isPalindrome(buildLL({1, 2, 2, 1})) << "\\n";
    cout << isPalindrome(buildLL({1, 2, 3})) << "\\n";
    return 0;
}"""
    std_problem(
        136, "Fast & Slow + Reversal", ["Middle + Reverse Second Half"],
        "Check whether a singly linked list is a palindrome in O(N) time and O(1) auxiliary space.",
        "Head pointer `head`.", "`1` (`true`) if palindrome, `0` (`false`) otherwise.",
        ["Stop `slow` at the *first* middle (`while (fast->next && fast->next->next)`) so `slow->next` starts the second half for both odd and even lengths", "Always restore the reversed second half before returning!"],
        "`1 -> 2 -> 3 -> 2 -> 1` -> `1`; `1 -> 2 -> 3` -> `0`.",
        ["Find the end of the first half using `fast->next && fast->next->next`.", "Reverse the second half (`slow->next`), compare halves element-by-element, then reverse `secondHalf` back to leave caller's list intact."],
        [
            ap_obj("a1", "Stack Half/Full Comparison", "brute", True, "Push all node values onto a stack and compare against a forward pass.",
                   "LIFO pops reverse the list order.",
                   ["Push values onto stack.", "Pop and compare against forward traversal."],
                   c136_b, "1\n0",
                   make_trace("p136-a1-d1", "1 -> 2 -> 1", ["t->data", "st.top()", "Match?"], [[1, 1, "yes"], [2, 2, "yes"], [1, 1, "yes -> true"]]),
                   "O(N)", "O(N)", "Stores N integers on stack.", "Requires O(N) auxiliary space.", stl=["stack"], vis="linked-list"),
            ap_obj("a2", "Find First Middle + Reverse Second Half + Restore", "optimal", True, "Locate first middle, reverse `slow->next`, compare both halves, and re-reverse to restore.",
                   "For odd length `N = 5`, `slow` stops at index 2 so `slow->next` covers nodes 3..4 (skipping the unique center); for even length `N = 4`, `slow` stops at index 1 so `slow->next` covers nodes 2..3.",
                   ["Find first middle `slow` using `fast->next && fast->next->next`.", "Reverse `secondHalf = revList(slow->next)`.", "Compare `head` vs `secondHalf`.", "Restore `slow->next = revList(secondHalf)`."],
                   c136_o, "1\n1\n0",
                   make_trace("p136-a2-d1", "1 -> 2 -> 2 -> 1", ["Stage", "First Half", "Second Half", "Result"], [
                       ["Find Mid", "1 -> 2", "2 -> 1", "slow = first 2"],
                       ["Reverse 2nd", "1 -> 2", "1 -> 2", "compare equal"],
                       ["Restore", "1 -> 2", "2 -> 1", "return true"],
                   ]), "O(N)", "O(1)", "Two half-reversals + two half-scans = O(2N) = O(N).", "Temporarily mutates list links (must lock/avoid if concurrent).", vis="linked-list"),
        ],
        "Stop `slow` at first middle (`fast->next && fast->next->next`), reverse `slow->next`, compare, and restore.",
        "Palindrome check on singly linked list in O(1) space.",
        ["Using `fast && fast->next` (for even length 4, `slow` lands at node 2 instead of 1, breaking half split!).", "Forgetting to restore the list before returning `false`."],
        ["Empty / 1 node -> true", "Odd vs even length", "Mutated list restoration"],
        "Interviewers specifically check whether you restore the list with `slow->next = revList(secondHalf)` before returning.",
        "First middle -> reverse second half -> compare -> reverse back to restore.",
        [], [131, 132]
    )

    # #137 Segregate even and odd nodes in LinkedList (Parity-based / Index-based explained cleanly)
    c137_b = INC + LL_STRUCT + """Node* segregateEvenOddArray(Node* head) {
    if (!head || !head->next) return head;
    vector<int> vals;
    for (Node* t = head; t; t = t->next) if (t->data % 2 == 0) vals.push_back(t->data);
    for (Node* t = head; t; t = t->next) if (t->data % 2 != 0) vals.push_back(t->data);
    int idx = 0;
    for (Node* t = head; t; t = t->next) t->data = vals[idx++];
    return head;
}

int main() {
    printLL(segregateEvenOddArray(buildLL({1, 2, 3, 4, 5, 6})));
    return 0;
}"""
    c137_o = INC + LL_STRUCT + """Node* segregateEvenOdd(Node* head) {
    if (!head || !head->next) return head;
    Node evenDummy(0), oddDummy(0);
    Node *evenTail = &evenDummy, *oddTail = &oddDummy;
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data % 2 == 0) {
            evenTail->next = cur;
            evenTail = evenTail->next;
        } else {
            oddTail->next = cur;
            oddTail = oddTail->next;
        }
    }
    evenTail->next = oddDummy.next;
    oddTail->next = nullptr;
    return evenDummy.next;
}

int main() {
    printLL(segregateEvenOdd(buildLL({1, 2, 3, 4, 5, 6})));
    printLL(segregateEvenOdd(buildLL({1, 3, 5})));
    return 0;
}"""
    std_problem(
        137, "Dummy Nodes & Partitioning", ["Dummy Head Partitioning"],
        "Segregate even-valued and odd-valued nodes in a singly linked list so all even nodes appear before all odd nodes while preserving relative order.",
        "Head pointer `head`.", "Updated `head` with even values before odd values.",
        ["Clarify in interviews: GFG segregates by *node value* (even/odd numbers, matching this source), whereas LeetCode 328 segregates by *1-based node position*", "Always set `oddTail->next = nullptr` to prevent a cycle if the original tail was even!"],
        "`1 -> 2 -> 3 -> 4 -> 5 -> 6` -> `2 -> 4 -> 6 -> 1 -> 3 -> 5`.",
        ["Attach nodes onto two separate sub-lists anchored by stack-allocated dummy heads `evenDummy` and `oddDummy`, then stitch `evenTail->next = oddDummy.next` and terminate `oddTail->next = nullptr`."],
        [
            ap_obj("a1", "Vector Value Rewriting", "brute", True, "Collect even values then odd values in a vector, then overwrite list data.",
                   "Preserves order via two filtered scans.",
                   ["Store even values then odd values.", "Overwrite list node values sequentially."],
                   c137_b, "2 -> 4 -> 6 -> 1 -> 3 -> 5",
                   make_trace("p137-a1-d1", "1..6", ["Scan", "vals", "Output"], [["Evens + Odds", "[2,4,6,1,3,5]", "2->4->6->1->3->5"]]),
                   "O(2N) = O(N)", "O(N)", "Uses extra array.", "Overwrites values instead of relinking nodes.", vis="linked-list"),
            ap_obj("a2", "Two Dummy Heads (`evenDummy` + `oddDummy`)", "optimal", True, "Partition nodes into even and odd chains using stack dummy nodes, stitch even tail to odd head, null-terminate odd tail.",
                   "Stack dummy heads avoid null-head special cases and eliminate heap dummy leaks.",
                   ["Create stack `evenDummy(0)` and `oddDummy(0)`.", "Route each `cur` by `cur->data % 2 == 0`.", "Stitch `evenTail->next = oddDummy.next` and `oddTail->next = nullptr`; return `evenDummy.next`."],
                   c137_o, "2 -> 4 -> 6 -> 1 -> 3 -> 5\n1 -> 3 -> 5",
                   make_trace("p137-a2-d1", "1 -> 2 -> 3 -> 4", ["cur", "even chain", "odd chain"], [
                       [1, "-", "1"], [2, "2", "1"], [3, "2", "1 -> 3"], [4, "2 -> 4", "1 -> 3 -> null (stitched: 2->4->1->3)"],
                   ]), "O(N)", "O(1)", "Single pass relinking pointers in place.", "Remember `oddTail->next = nullptr` or cycles happen.", vis="linked-list"),
        ],
        "Partition into `evenDummy` and `oddDummy` chains, stitch `evenTail->next = oddDummy.next`, and set `oddTail->next = nullptr`.",
        "Partition linked list stably by predicate in O(1) space.",
        ["Forgetting `oddTail->next = nullptr` (creates a cycle when the original last node was even!).", "Leaking `new Node(-1)` dummy nodes instead of stack-allocating dummies."],
        ["All even / All odd", "Empty / 1 node", "Negative odd numbers (`abs(x) % 2 == 1` vs `x % 2 != 0`)"],
        "Always confirm whether partitioning is by node *value* (even/odd value) or node *position* (LC 328 odd/even indices).",
        "Route nodes into stack dummy lists, stitch, and null-terminate the second tail.",
        ["Used stack-allocated dummy nodes to eliminate heap memory leaks and checked `cur->data % 2 != 0` cleanly (also handles negative odd values unlike `== 1`)."], [141]
    )
