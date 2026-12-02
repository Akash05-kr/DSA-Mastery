from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem


def build_part1():
    # #270 Introduction to Trees (Theory + Classifier Demo)
    c270 = INC + """struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};

bool isFull(const TreeNode* r) {
    if (!r) return true;
    if (!r->left && !r->right) return true;
    if (r->left && r->right) return isFull(r->left) && isFull(r->right);
    return false;
}

int checkBalanced(const TreeNode* r) {
    if (!r) return 0;
    int lh = checkBalanced(r->left), rh = checkBalanced(r->right);
    if (lh == -1 || rh == -1 || abs(lh - rh) > 1) return -1;
    return 1 + max(lh, rh);
}

int countNodes(const TreeNode* r) {
    return r ? 1 + countNodes(r->left) + countNodes(r->right) : 0;
}

bool isComplete(const TreeNode* r, int idx, int total) {
    if (!r) return true;
    if (idx >= total) return false;
    return isComplete(r->left, 2 * idx + 1, total) &&
           isComplete(r->right, 2 * idx + 2, total);
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.left = &n6;
    int total = countNodes(&n1);
    cout << "nodes=" << total << " full=" << boolalpha << isFull(&n1)
         << " complete=" << isComplete(&n1, 0, total)
         << " balanced=" << (checkBalanced(&n1) != -1) << "\\n";
    return 0;
}"""
    std_problem(
        270, "Binary Tree Fundamentals", ["Hierarchical Node Structure", "Tree Structural Taxonomy"],
        "Understand the core Binary Tree concepts (Root, Children, Leaves, Ancestors) and distinguish the five structural tree classes: **Full**, **Complete**, **Perfect**, **Balanced**, and **Degenerate**.",
        "A root pointer to a Binary Tree.", "Structural properties (height, completeness, balance).",
        ["Every node has at most 2 children (`left`, `right`)", "Maximum height of a balanced binary tree is `O(log N)`; degenerate (skewed) height is `N`"],
        "A 6-node binary tree filled top-to-bottom, left-to-right has `total=6`, `full=false` (`3` has 1 child), `complete=true`, `balanced=true`.",
        ["Unlike linear containers (arrays, linked lists, stacks, queues), Binary Trees organize data hierarchically, allowing `O(log N)` search/height when balanced.",
         "Memorizing exact definitions eliminates off-by-one confusion: **Full** = `0` or `2` children everywhere; **Complete** = all levels full except possibly last, filled left-to-right; **Perfect** = all leaves at same depth and `2^h - 1` nodes; **Balanced** = `|lh - rh| <= 1` at every node."],
        [ap_obj("a1", "Binary Tree Taxonomy Inspector (`O(N)` Verification)", "neutral", True, "Verify Full, Complete (`2*idx+1 < total`), and Height-Balanced (`|lh - rh| <= 1`) properties in linear DFS traversals.",
                "Translates each formal definition directly into a recursive predicate on node pointers.",
                ["Check Full: node has either `0` or `2` children recursively.", "Check Complete: assign heap index `0` at root, `2*idx+1` left, `2*idx+2` right; confirm every `idx < total`.", "Check Balanced: return height bottom-up or `-1` if `|lh - rh| > 1`."],
                c270, "nodes=6 full=false complete=true balanced=true",
                make_trace("p270-d1", "5 Structural Binary Tree Types", ["Type", "Structural Rule", "Max Height (N nodes)"], [
                    ["Full (Strict)", "Every node has 0 or 2 children", "~ N/2 internal + leaves"],
                    ["Complete", "All levels full; last filled left-to-right (Heap shape)", "floor(log2 N) + 1"],
                    ["Perfect", "All internal nodes have 2 children & all leaves same depth", "log2(N + 1), N = 2^h - 1"],
                    ["Balanced", "|height(left) - height(right)| <= 1 for EVERY node", "O(log N)"],
                    ["Degenerate", "Every internal node has 1 child (skewed linked list)", "N"],
                ]), "O(N)", "O(H)", "Each property visits every node at most once with call stack proportional to tree height H.", "Theoretical foundation before traversals.", vis="tree")],
        "Full (0 or 2 children), Complete (left-packed last level), Perfect (2^h - 1 nodes), Balanced (|lh - rh| <= 1 everywhere), Degenerate (height = N).",
        "Binary tree definitions, types, or heap-index completeness check.",
        ["Confusing **Full** (0/2 children at any depth) with **Complete** (left-to-right packed levels, allowing a single left child on the second-to-last level).", "Assuming Balanced means only `|height(root->left) - height(root->right)| <= 1` without checking subtrees recursively."],
        ["Empty tree (`root == nullptr`): height 0, trivially full, complete, and balanced", "Single node: Full, Complete, Perfect, and Balanced simultaneously"],
        "Always check balanced condition at EVERY node, not just at the root!",
        "5 core tree shapes: Full (0/2 kids), Complete (left-packed), Perfect (all leaves equal depth), Balanced (|dh|<=1), Degenerate (list).",
        ["Added a self-contained stack-allocated C++ structural classifier demo matching the PDF's definitions cleanly."], [271, 272, 279, 296], kind="theory"
    )

    # #271 Binary Tree Representation in C++
    c271 = INC + """struct Node {
    int data;
    Node* left = nullptr;
    Node* right = nullptr;
    Node(int val) : data(val) {}
};

void deleteTree(Node* root) {
    if (!root) return;
    deleteTree(root->left);
    deleteTree(root->right);
    delete root;
}

void printPreorder(const Node* root) {
    if (!root) return;
    cout << root->data << " ";
    printPreorder(root->left);
    printPreorder(root->right);
}

Node* createBinaryTree() {
    Node* root = new Node(1);
    root->left = new Node(2);
    root->right = new Node(3);
    root->right->left = new Node(5);
    return root;
}

int main() {
    Node* root = createBinaryTree();
    printPreorder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    std_problem(
        271, "Binary Tree Fundamentals", ["Pointer-Based Node Representation"],
        "Represent a Binary Tree in C++ using a `Node` struct/class storing an integer value and `left`/`right` child pointers, constructing the tree `1 -> (left: 2, right: 3 -> (left: 5))`.",
        "Hardcoded nodes to link into a tree.", "Linked tree root (verified via preorder traversal `1 2 3 5`).",
        ["Initialize `left` and `right` pointers to `nullptr` inside the constructor", "Avoid memory leaks in heap-allocated trees by freeing nodes on teardown"],
        "`1` with left `2`, right `3`, and `3`'s left child `5` -> Preorder: `1 2 3 5`.",
        ["Each `Node` object holds `data`, `Node* left`, and `Node* right`. Leaf nodes simply leave both child pointers as `nullptr`.",
         "Dynamic `new Node(val)` creation lets trees grow arbitrarily without resizing arrays; always pair `new` with postorder cleanup in C++ ownership code."],
        [ap_obj("a1", "Pointer Node Constructor + Tree Wiring", "neutral", True, "Define `Node(int val)` with `left = right = nullptr` and connect children via pointers.",
                "Direct dynamic tree representation mirroring hierarchical parent-to-child links.",
                ["Define `Node` containing `data`, `left`, and `right` initialized to `nullptr`.", "Allocate `root = new Node(1)` and assign `root->left`, `root->right`, `root->right->left`.", "Traverse to verify wiring and postorder-free nodes."],
                c271, "1 2 3 5 ",
                make_trace("p271-d1", "Building Tree 1->(2, 3->5)", ["Step", "Action", "Node Links"], [
                    [1, "root = new Node(1)", "1 -> (null, null)"],
                    [2, "root->left = new Node(2); root->right = new Node(3)", "1 -> (2, 3)"],
                    [3, "root->right->left = new Node(5)", "3 -> (5, null); Preorder: 1 2 3 5"],
                ]), "O(N)", "O(N)", "Allocating and linking N nodes takes linear time and memory.", "Pointer allocation has pointer overhead vs array-based heap representation when tree is dense/complete.", vis="tree")],
        "Define `Node(int val)` initializing `left = right = nullptr`, link children via pointers, and clean up postorder.",
        "Constructing a pointer-based Binary Tree in C++.",
        ["Leaving `left` and `right` uninitialized (garbage pointers) instead of defaulting to `nullptr`!", "Forgetting postorder `delete` when allocating nodes with `new`."],
        ["Null root check before dereferencing `root->left` or `root->data`"],
        "Always point out `nullptr` initialization in the constructor and `unique_ptr` / postorder deletion in modern C++.",
        "`Node` struct with `data`, `left=nullptr`, `right=nullptr`; postorder delete prevents leaks.",
        ["Added `printPreorder` verification output (`1 2 3 5`) and `deleteTree` cleanup so `main()` verifies the constructed tree without leaks."], [270, 272]
    )

    # #272 Binary Tree Traversal: Inorder Preorder Postorder (plus Level Order)
    tree_helper = """struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
"""
    c272_1 = INC + tree_helper + """void inorder(const Node* root, vector<int>& res) {
    if (!root) return;
    inorder(root->left, res);
    res.push_back(root->data);
    inorder(root->right, res);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    vector<int> res;
    inorder(&n1, res);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c272_2 = INC + tree_helper + """void preorder(const Node* root, vector<int>& res) {
    if (!root) return;
    res.push_back(root->data);
    preorder(root->left, res);
    preorder(root->right, res);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    vector<int> res;
    preorder(&n1, res);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c272_3 = INC + tree_helper + """void postorder(const Node* root, vector<int>& res) {
    if (!root) return;
    postorder(root->left, res);
    postorder(root->right, res);
    res.push_back(root->data);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    vector<int> res;
    postorder(&n1, res);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c272_4 = INC + tree_helper + """vector<int> levelOrder(Node* root) {
    vector<int> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        Node* curr = q.front();
        q.pop();
        res.push_back(curr->data);
        if (curr->left) q.push(curr->left);
        if (curr->right) q.push(curr->right);
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    vector<int> res = levelOrder(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        272, "Binary Tree Traversals", ["DFS Recursive Traversals", "BFS Level Order Queue"],
        "Given the `root` of a Binary Tree, traverse and return all node values in **Inorder** (Left-Root-Right), **Preorder** (Root-Left-Right), **Postorder** (Left-Right-Root), and **Level Order** (BFS).",
        "Root pointer `Node* root`.", "Sequence of visited node values for each traversal order.",
        ["Tree may be empty (`root == nullptr`)", "Number of nodes `N <= 10^5`; skewed trees have recursion depth `O(N)`"],
        "Tree `1 -> (2 -> (4, 5), 3)`: Inorder `4 2 5 1 3`, Preorder `1 2 4 5 3`, Postorder `4 5 2 3 1`, Level Order `1 2 3 4 5`.",
        ["DFS recurses down left/right subtrees and decides WHEN to record `root->data`: BEFORE subtrees (Preorder), BETWEEN left & right (Inorder), or AFTER both subtrees (Postorder).",
         "BFS uses a FIFO `queue<Node*>` to visit all nodes at depth `d` before any node at depth `d + 1`."],
        [
            ap_obj("a1", "Recursive Inorder Traversal (Left -> Root -> Right)", "optimal", True, "Recurse left, emit `root->data`, recurse right.",
                   "In BSTs this produces sorted ascending order.", ["Base case `if (!root) return;`.", "`inorder(root->left)` -> record -> `inorder(root->right)`."],
                   c272_1, "4 2 5 1 3", make_trace("p272-a1-d1", "Inorder [1,2,3,4,5]", ["Node", "Visit Phase", "Output"], [
                       [4, "Leaf", "[4]"], [2, "After left", "[4, 2]"], [5, "Leaf", "[4, 2, 5]"], [1, "After left", "[4, 2, 5, 1]"], [3, "Leaf", "[4, 2, 5, 1, 3]"],
                   ]), "O(N)", "O(H)", "Each node visited once; stack space bounded by height H (worst N).", "Deeply skewed trees (N > 10^5) risk stack overflow -> use iterative or Morris.", stl=["vector"], vis="tree"),
            ap_obj("a2", "Recursive Preorder Traversal (Root -> Left -> Right)", "optimal", True, "Emit `root->data` first, then recurse left and right.",
                   "Processes root before subtrees; ideal for copying/serializing tree topology.", ["Base case null check.", "Record -> left -> right."],
                   c272_2, "1 2 4 5 3", make_trace("p272-a2-d1", "Preorder [1,2,3,4,5]", ["Visit", "Output"], [
                       [1, "[1]"], [2, "[1, 2]"], [4, "[1, 2, 4]"], [5, "[1, 2, 4, 5]"], [3, "[1, 2, 4, 5, 3]"],
                   ]), "O(N)", "O(H)", "Visits every node once; call stack depth H.", "Call stack recursion depth on skewed trees.", stl=["vector"], vis="tree"),
            ap_obj("a3", "Recursive Postorder Traversal (Left -> Right -> Root)", "optimal", True, "Recurse left, recurse right, then emit `root->data`.",
                   "Processes children before parent; essential for bottom-up DP, tree height, and `deleteTree`.", ["Base case null check.", "Left -> right -> record."],
                   c272_3, "4 5 2 3 1", make_trace("p272-a3-d1", "Postorder [1,2,3,4,5]", ["Visit", "Output"], [
                       [4, "[4]"], [5, "[4, 5]"], [2, "[4, 5, 2]"], [3, "[4, 5, 2, 3]"], [1, "[4, 5, 2, 3, 1]"],
                   ]), "O(N)", "O(H)", "Visits every node once; recursion depth H.", "Postorder iterative (especially 1-stack) is trickier than preorder/inorder.", stl=["vector"], vis="tree"),
            ap_obj("a4", "Level Order Traversal (Queue BFS)", "optimal", True, "Enqueue root; pop front, record, and enqueue existing left then right children.",
                   "FIFO queue enforces strictly non-decreasing depth order left-to-right.", ["If `!root` return `{}`.", "Push root; loop `!q.empty()` pushing children."],
                   c272_4, "1 2 3 4 5", make_trace("p272-a4-d1", "Level Order [1,2,3,4,5]", ["Queue Front", "Enqueued Kids", "Output"], [
                       [1, "2, 3", "[1]"], [2, "4, 5", "[1, 2]"], [3, "-", "[1, 2, 3]"], [4, "-", "[1, 2, 3, 4]"], [5, "-", "[1, 2, 3, 4, 5]"],
                   ]), "O(N)", "O(W) <= O(N)", "Queue holds at most the widest level W (<= N/2).", "Uses queue memory proportional to tree width rather than height.", stl=["queue", "vector"], vis="tree"),
        ],
        "DFS position determines traversal: Pre = Root first, In = Root middle, Post = Root last; BFS uses a `queue`.",
        "Print/collect Inorder, Preorder, Postorder, or Level Order traversal.",
        ["Forgetting `if (!root) return;` base case before accessing `root->left`.", "Omitting `main()` drivers in snippet (added complete drivers for Approaches 2-4 cleanly)."],
        ["Empty tree `nullptr` -> empty output"],
        "Mention applications in interviews: Preorder copies/clones trees, Inorder sorts a BST, Postorder deletes nodes bottom-up.",
        "DFS (L-Root-R In, Root-L-R Pre, L-R-Root Post) + Queue BFS; all O(N).",
        ["Added self-contained `main()` drivers for Approaches 2-4 (missing in PDF) and stack-allocated test nodes."], [273, 274, 275, 276]
    )

    # #273 Now Iterative (Iterative Inorder & Preorder Traversal)
    c273_1 = INC + tree_helper + """vector<int> inorderIterative(Node* root) {
    vector<int> res;
    stack<Node*> st;
    Node* curr = root;
    while (curr != nullptr || !st.empty()) {
        while (curr != nullptr) {
            st.push(curr);
            curr = curr->left;
        }
        curr = st.top();
        st.pop();
        res.push_back(curr->data);
        curr = curr->right;
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = inorderIterative(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c273_2 = INC + tree_helper + """vector<int> preorderIterative(Node* root) {
    vector<int> res;
    if (!root) return res;
    stack<Node*> st;
    st.push(root);
    while (!st.empty()) {
        Node* curr = st.top();
        st.pop();
        res.push_back(curr->data);
        if (curr->right) st.push(curr->right);
        if (curr->left) st.push(curr->left);
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = preorderIterative(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        273, "Binary Tree Traversals", ["Explicit Stack DFS Simulation"],
        "Implement **Inorder Traversal** and **Preorder Traversal** iteratively using an explicit `stack<Node*>` without recursion.",
        "Root pointer `Node* root`.", "Inorder and Preorder node sequences.",
        ["No recursion allowed", "Push right child BEFORE left child onto stack for Preorder so left pops first"],
        "Tree `[1, 2, 3, 4, 5]`: Iterative Inorder `4 2 5 1 3`; Iterative Preorder `1 2 4 5 3`.",
        ["For **Inorder**, keep plunging left (`st.push(curr); curr = curr->left;`) until `nullptr`; pop the top, record it, and switch to `curr->right`.",
         "For **Preorder**, pop the top, record it, then push `right` FIRST and `left` SECOND because LIFO stack pops the last-pushed item (`left`) next!"],
        [
            ap_obj("a1", "Iterative Inorder Using Stack (`curr` Pointer + Left Plunge)", "optimal", True, "While `curr || !st.empty()`: plunge left pushing nodes, pop & visit top, move `curr = curr->right`.",
                   "Explicitly replicates the exact recursive call-stack pause points during left descent.",
                   ["Initialize `curr = root`, empty `stack<Node*>`.", "Loop `curr != nullptr || !st.empty()`.", "Inner `while (curr)`: push and go left; pop top, visit, set `curr = top->right`."],
                   c273_1, "4 2 5 1 3", make_trace("p273-a1-d1", "Inorder Stack [1,2,3,4,5]", ["curr", "Stack", "Output"], [
                       ["1->2->4->null", "[1,2,4]", "[]"], ["pop 4 -> right null", "[1,2]", "[4]"],
                       ["pop 2 -> right 5", "[1]", "[4,2]"], ["5->null, pop 5", "[1]", "[4,2,5]"],
                       ["pop 1 -> right 3 -> pop 3", "[]", "[4,2,5,1,3]"],
                   ]), "O(N)", "O(H)", "Each node pushed and popped once; stack holds at most height H nodes.", "Uses explicit stack; Morris Inorder (#302) drops space to O(1).", stl=["stack"], vis="tree"),
            ap_obj("a2", "Iterative Preorder Using Stack (Push Right Then Left)", "optimal", True, "Push root; pop top, record it, push `right` if present, then push `left`.",
                   "Because stack is LIFO, pushing `right` before `left` ensures `left` subtree is processed immediately next.",
                   ["Guard `!root`.", "Push `root`.", "While `!st.empty()`: pop & record `curr`, push `curr->right`, push `curr->left`."],
                   c273_2, "1 2 4 5 3", make_trace("p273-a2-d1", "Preorder Stack [1,2,3,4,5]", ["Popped", "Stack After Push", "Output"], [
                       [1, "[3, 2]", "[1]"], [2, "[3, 5, 4]", "[1, 2]"], [4, "[3, 5]", "[1, 2, 4]"], [5, "[3]", "[1, 2, 4, 5]"], [3, "[]", "[1, 2, 4, 5, 3]"],
                   ]), "O(N)", "O(H)", "Visits every node once; stack size <= N.", "None for standard traversal; see #301 for O(1) Morris.", stl=["stack"], vis="tree"),
        ],
        "Inorder: loop (`while(curr) push,left`, pop, visit, go right); Preorder: pop, visit, push `right` BEFORE `left`!",
        "Iterative DFS Inorder or Preorder without recursion.",
        ["Pushing `left` before `right` in Iterative Preorder — processes right subtree first (`Root-Right-Left`) instead of `Root-Left-Right`!", "Loop condition `while (!st.empty())` instead of `while (curr || !st.empty())` in Iterative Inorder — stops right after popping `1` when stack becomes empty before entering `right` subtree!"],
        ["Right-skewed tree: stack becomes empty while `curr` still points right (`while (curr || !st.empty())` handles it!)"],
        "Always pause on WHY `while (curr || !st.empty())` needs BOTH conditions in Iterative Inorder — classic interview follow-up!",
        "Stack DFS: Inorder plunges left and visits on pop; Preorder visits on pop and pushes `right` then `left`.",
        ["Added `main()` driver for Approach 2 and stack-allocated nodes cleanly."], [272, 275, 276]
    )

    # #274 Level Order Traversal / Level Order Traversal in Spiral Form
    c274_1 = INC + tree_helper + """vector<vector<int>> levelOrderLevels(Node* root) {
    vector<vector<int>> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        int sz = (int)q.size();
        vector<int> level;
        level.reserve(sz);
        for (int i = 0; i < sz; i++) {
            Node* curr = q.front();
            q.pop();
            level.push_back(curr->data);
            if (curr->left) q.push(curr->left);
            if (curr->right) q.push(curr->right);
        }
        res.push_back(move(level));
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    for (const auto& lvl : levelOrderLevels(&n1)) {
        for (size_t i = 0; i < lvl.size(); i++) cout << (i ? " " : "") << lvl[i];
        cout << "\\n";
    }
    return 0;
}"""
    c274_2 = INC + tree_helper + """vector<int> spiralLevelOrder(Node* root) {
    vector<int> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    bool leftToRight = true;
    while (!q.empty()) {
        int size = (int)q.size();
        vector<int> level(size);
        for (int i = 0; i < size; i++) {
            Node* curr = q.front();
            q.pop();
            int index = leftToRight ? i : size - 1 - i;
            level[index] = curr->data;
            if (curr->left) q.push(curr->left);
            if (curr->right) q.push(curr->right);
        }
        for (int val : level) res.push_back(val);
        leftToRight = !leftToRight;
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = spiralLevelOrder(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        274, "Binary Tree Traversals", ["BFS Level Size Batching", "Direction-Toggled Indexing"],
        "Given a Binary Tree, perform both: (1) normal **Level Order Traversal** (BFS), and (2) **Spiral (Zig-Zag) Level Order Traversal** alternating left-to-right and right-to-left per level.",
        "Root pointer `Node* root`.", "Level-by-level or spiral flattened traversal sequence.",
        ["Snapshot `int sz = q.size()` at the start of each level before pushing children", "Level 0 starts Left-to-Right (or match problem's spiral start convention)"],
        "Tree `1 -> (2 -> (4, 5), 3)`: Normal levels `[1]`, `[2, 3]`, `[4, 5]`; Spiral: `1 3 2 4 5`.",
        ["Capturing `sz = q.size()` before looping `0..sz-1` freezes the exact current depth boundary while still pushing children strictly left-to-right for the next level.",
         "For Spiral form, keep BFS queue order unchanged and simply place `curr->data` at `index = leftToRight ? i : size - 1 - i` in a pre-sized buffer!"],
        [
            ap_obj("a1", "Level-Batched Queue BFS", "optimal", True, "Snapshot `sz = q.size()` each iteration to group each level independently.",
                   "Prevents mixing nodes from depth `d` and depth `d+1`.", ["If `!root` return `{}`.", "Loop `sz = q.size()`: pop & enqueue left/right children."],
                   c274_1, "1\n2 3\n4 5", make_trace("p274-a1-d1", "BFS Levels", ["Depth", "q.size()", "Collected"], [
                       [0, 1, "[1]"], [1, 2, "[2, 3]"], [2, 2, "[4, 5]"],
                   ]), "O(N)", "O(N)", "Each node enqueued and dequeued once.", "None.", stl=["queue", "vector"], vis="tree"),
            ap_obj("a2", "Spiral / Zig-Zag Level Order (`leftToRight` Flag)", "optimal", True, "Enqueue children always left-to-right, but write `level[leftToRight ? i : size - 1 - i]` and flip the flag per level.",
                   "Preserves clean standard BFS child expansion while reversing output placement in O(1) per element without calling `std::reverse` or deque tricks.",
                   ["Init `leftToRight = true`.", "Per level: allocate `level(size)`, write to `i` or `size - 1 - i`.", "Append `level`, flip `leftToRight = !leftToRight`."],
                   c274_2, "1 3 2 4 5", make_trace("p274-a2-d1", "Spiral [1,2,3,4,5]", ["Level", "leftToRight", "Queue Pop", "Written level[]"], [
                       [0, "true", "1", "[1]"], [1, "false", "2, 3", "[3, 2]"], [2, "true", "4, 5", "[4, 5]"],
                   ]), "O(N)", "O(N)", "Direct index placement costs O(1) per node.", "Watch GFG Spiral vs LeetCode ZigZag initial direction (GFG starts R->L at root or L->R; check prompt!).", stl=["queue", "vector"], vis="tree"),
        ],
        "ALWAYS freeze `int size = q.size()` per level, push children left-to-right, and index `leftToRight ? i : size - 1 - i`!",
        "Level order traversal or alternating spiral / zig-zag BFS.",
        ["Reversing child push order instead of output index — corrupts left-to-right structure after 2 levels!", "Recomputing `q.size()` inside the `for` condition while pushing children."],
        ["Empty tree", "Note GFG vs LeetCode level-0 direction convention"],
        "Writing directly into `level[index]` avoids an extra `reverse()` pass cleanly.",
        "Queue BFS with `size = q.size()`; place into `i` or `size - 1 - i` and flip `leftToRight` per depth.",
        ["Added `main()` driver for Approach 2 and batched normal BFS output cleanly by level."], [272, 283]
    )

    # #275 Iterative Postorder Traversal Using 2 Stacks
    c275 = INC + tree_helper + """vector<int> postOrderTwoStacks(Node* root) {
    vector<int> postorder;
    if (!root) return postorder;
    stack<Node*> st1, st2;
    st1.push(root);
    while (!st1.empty()) {
        Node* curr = st1.top();
        st1.pop();
        st2.push(curr);
        if (curr->left) st1.push(curr->left);
        if (curr->right) st1.push(curr->right);
    }
    while (!st2.empty()) {
        postorder.push_back(st2.top()->data);
        st2.pop();
    }
    return postorder;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = postOrderTwoStacks(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        275, "Binary Tree Traversals", ["Modified Preorder Reversal (2 Stacks)"],
        "Perform **Postorder Traversal** (`Left -> Right -> Root`) iteratively without recursion using **two stacks**.",
        "Root pointer `Node* root`.", "Postorder traversal vector.",
        ["No recursion allowed", "Must use two explicit stacks"],
        "Tree `1 -> (2 -> (4, 5), 3)` -> `4 5 2 3 1`.",
        ["Postorder is `Left -> Right -> Root`, which is the exact **reverse** of `Root -> Right -> Left`!",
         "Run a modified iterative Preorder on `st1` pushing `left` BEFORE `right` (so `right` pops first!), and push popped nodes onto `st2`. Popping everything off `st2` reverses the sequence into true Postorder!"],
        [ap_obj("a1", "Modified Preorder (`Root-Right-Left`) + Reversal Stack", "optimal", True, "Push `left` then `right` in `st1` and redirect popped nodes into `st2`, then pop `st2`.",
                "`reverse(Root -> Right -> Left) == Left -> Right -> Root` identically for any binary tree.",
                ["Push `root` into `st1`.", "Pop `curr` from `st1`, push to `st2`, push `curr->left`, then push `curr->right`.", "Pop all elements from `st2` into result."],
                c275, "4 5 2 3 1",
                make_trace("p275-d1", "[1, 2, 3, 4, 5]", ["st1 Pop", "st1 After Push", "st2 Stack"], [
                    [1, "[2, 3]", "[1]"], [3, "[2]", "[1, 3]"], [2, "[4, 5]", "[1, 3, 2]"], [5, "[4]", "[1, 3, 2, 5]"], [4, "[]", "[1, 3, 2, 5, 4] -> pop: 4 5 2 3 1"],
                ]), "O(N)", "O(2N) = O(N)", "Every node moves once into `st1`, once into `st2`, and once out.", "Uses a second stack `st2` (`O(N)` extra nodes held simultaneously); 1-stack approach (#276) halves stack memory to `O(H)`.", stl=["stack"], vis="tree")],
        "Postorder = `reverse(Root -> Right -> Left)`: push `left` BEFORE `right` into `st1`, collect in `st2`, pop `st2`.",
        "Iterative Postorder traversal with two stacks.",
        ["Pushing `right` before `left` into `st1` — produces `Root -> Left -> Right` reversed = `Right -> Left -> Root` (wrong!)."],
        ["Empty tree returns `{}`"],
        "Show the exact duality: Preorder is `Root-L-R` (push `R, L`), Postorder is `reverse(Root-R-L)` (push `L, R` into `st1` -> `st2`).",
        "Push `left` then `right` on `st1` to get `Root-Right-Left` in `st2`, then pop `st2` for `Left-Right-Root`.",
        [], [272, 273, 276]
    )

    # #276 Post-order Traversal of Binary Tree using 1 Stack
    c276 = INC + tree_helper + """vector<int> postOrderOneStack(Node* root) {
    vector<int> result;
    stack<Node*> st;
    Node* curr = root;
    Node* lastVisited = nullptr;
    while (curr != nullptr || !st.empty()) {
        if (curr != nullptr) {
            st.push(curr);
            curr = curr->left;
        } else {
            Node* topNode = st.top();
            if (topNode->right != nullptr && lastVisited != topNode->right) {
                curr = topNode->right;
            } else {
                result.push_back(topNode->data);
                lastVisited = topNode;
                st.pop();
            }
        }
    }
    return result;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = postOrderOneStack(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        276, "Binary Tree Traversals", ["Single-Stack `lastVisited` Backtracking"],
        "Perform **Postorder Traversal** (`Left -> Right -> Root`) iteratively using **only ONE stack** and no recursion.",
        "Root pointer `Node* root`.", "Postorder traversal vector.",
        ["Only one stack allowed (`O(H)` space)", "Never print a parent until its right child is either null or already visited (`lastVisited == topNode->right`)"],
        "Tree `1 -> (2 -> (4, 5), 3)` -> `4 5 2 3 1`.",
        ["Going down left is identical to iterative Inorder. The catch on returning to `topNode` is distinguishing *returning from left child* (must go right next!) from *returning from right child* (ready to process `topNode`!).",
         "One pointer `lastVisited` resolves the ambiguity: if `topNode->right != nullptr && lastVisited != topNode->right`, descend `curr = topNode->right`; otherwise record `topNode`, update `lastVisited = topNode`, and pop!"],
        [ap_obj("a1", "Single Stack + `lastVisited` Tracker", "optimal", True, "Plunge left while `curr != nullptr`; on `nullptr`, peek `st.top()`: go right if unvisited right child exists, else visit, set `lastVisited`, and pop.",
                "`lastVisited` remembers whether the top node's right subtree just finished returning.",
                ["Init `curr = root`, `lastVisited = nullptr`.", "If `curr`: push & go `curr->left`.", "Else peek `topNode`: if `topNode->right && lastVisited != topNode->right`, set `curr = topNode->right`; else emit, set `lastVisited = topNode`, pop."],
                c276, "4 5 2 3 1",
                make_trace("p276-d1", "[1, 2, 3, 4, 5]", ["curr", "Stack", "lastVisited", "Output"], [
                    ["1->2->4", "[1,2,4]", "null", "[]"], ["null (peek 4)", "[1,2]", "4", "[4]"],
                    ["null (peek 2->go 5)", "[1,2,5]", "4", "[4]"], ["null (peek 5)", "[1,2]", "5", "[4,5]"],
                    ["null (peek 2: last==right!)", "[1]", "2", "[4,5,2]"], ["go 3 -> visit 3 -> visit 1", "[]", "1", "[4,5,2,3,1]"],
                ]), "O(N)", "O(H)", "Each node pushed once, peeked at most twice, popped once; stack holds only current root-to-node path `O(H)`!", "Careful with `lastVisited` vs `right` pointer check.", stl=["stack"], vis="tree")],
        "Plunge left; on peek `topNode`, go right ONLY if `topNode->right && lastVisited != topNode->right` — else visit, update `lastVisited`, and pop!",
        "Iterative Postorder with O(H) single-stack space.",
        ["Setting `curr = topNode->right` without resetting `curr = nullptr` when visiting `topNode` (already null here, keep it untouched!).", "Updating `lastVisited` before descending right instead of on pop."],
        ["Right-skewed tree with no left children"],
        "Always explain `lastVisited` concisely: it answers 'Did I just come back from `topNode->right`?'",
        "1 stack + `lastVisited`: plunge left, go right if unvisited, else visit `topNode`, set `lastVisited`, and pop.",
        [], [272, 275, 277]
    )

    # #277 Preorder Inorder Postorder Traversals in One Traversal
    c277 = INC + tree_helper + """vector<vector<int>> preInPostTraversal(Node* root) {
    vector<int> pre, in, post;
    if (!root) return {pre, in, post};
    stack<pair<Node*, int>> st;
    st.push({root, 1});
    while (!st.empty()) {
        auto [node, state] = st.top();
        st.pop();
        if (state == 1) {
            pre.push_back(node->data);
            st.push({node, 2});
            if (node->left) st.push({node->left, 1});
        } else if (state == 2) {
            in.push_back(node->data);
            st.push({node, 3});
            if (node->right) st.push({node->right, 1});
        } else {
            post.push_back(node->data);
        }
    }
    return {pre, in, post};
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5;
    auto res = preInPostTraversal(&n1);
    for (int k = 0; k < 3; k++) {
        for (size_t i = 0; i < res[k].size(); i++) cout << (i ? " " : "") << res[k][i];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        277, "Binary Tree Traversals", ["Three-State Stack Machine (`1/2/3`)"],
        "Compute **Preorder**, **Inorder**, and **Postorder** traversals of a Binary Tree together in a **single traversal**.",
        "Root pointer `Node* root`.", "Three vectors `{pre, in, post}`.",
        ["Single pass over the tree", "State `1` = pre-entry, `2` = left-finished (inorder), `3` = right-finished (postorder)"],
        "Tree `[1, 2, 3, 4, 5]`: Pre `1 2 4 5 3`, In `4 2 5 1 3`, Post `4 5 2 3 1`.",
        ["Explicitly model the 3 phases of a recursive DFS frame as `(node, state)` on a stack: on `1` emit Pre, upgrade to `2`, push left(`1`); on `2` emit In, upgrade to `3`, push right(`1`); on `3` emit Post and discard."],
        [ap_obj("a1", "State-Machine Stack (`{node, state}` in `1, 2, 3`)", "optimal", True, "Pop `(node, state)`: `1 -> pre + push(2) + left`, `2 -> in + push(3) + right`, `3 -> post`.",
                "Explicitly traces all 3 return points of a single recursive DFS call.",
                ["Return `{ {}, {}, {} }` if `!root`.", "Push `{root, 1}`.", "State 1 -> add to `pre`, push `{node, 2}`, push left `{left, 1}`.", "State 2 -> add to `in`, push `{node, 3}`, push right `{right, 1}`.", "State 3 -> add to `post`."],
                c277, "1 2 4 5 3\n4 2 5 1 3\n4 5 2 3 1",
                make_trace("p277-d1", "[1,2,3,4,5]", ["Popped", "Action", "Pre / In / Post"], [
                    ["(1, 1)", "Pre+=1, push(1,2), push(2,1)", "pre:[1]"],
                    ["(2, 1)->(4, 1)", "Pre+=2, Pre+=4", "pre:[1,2,4]"],
                    ["(4, 2)->(4, 3)", "In+=4, Post+=4", "in:[4], post:[4]"],
                    ["(2, 2)->(5,...)->(2,3)", "In+=2,5; Post+=5,2", "in:[4,2,5], post:[4,5,2]"],
                    ["(1,2)->(3,...)->(1,3)", "Finish 1 & 3", "pre:[1,2,4,5,3], in:[4,2,5,1,3], post:[4,5,2,3,1]"],
                ]), "O(3N) = O(N)", "O(3N) -> O(N) + O(H) stack", "Every node enters states 1, 2, and 3 exactly once.", "Stack holds O(H) items, output holds 3*N ints.", stl=["stack", "vector"], vis="tree")],
        "Pair `(node, state)`: `1` -> pre + push(`2`) + left(`1`); `2` -> in + push(`3`) + right(`1`); `3` -> post!",
        "All three DFS traversals in a single pass.",
        ["Returning `{}` instead of `{ {}, {}, {} }` when `root == nullptr` — calling `res[0]` crashes on empty trees (fixed in our code!)."],
        ["Empty tree returns 3 empty vectors `{ {}, {}, {} }` safely"],
        "Point out how `(node, state)` generalizes to ANY recursive tree algorithm where you need to run code before left, between left/right, and after right.",
        "`(node, 1/2/3)` state stack emits Pre on 1 (push left), In on 2 (push right), Post on 3 in one `O(N)` pass.",
        ["Fixed empty-root return (`{pre, in, post}` instead of `{}`) so indexing `res[0..2]` is safe on empty trees, and removed Hinglish table text."], [272, 276]
    )

    # #278 Maximum Depth of a Binary Tree
    c278 = INC + tree_helper + """int maxDepth(const Node* root) {
    if (!root) return 0;
    return 1 + max(maxDepth(root->left), maxDepth(root->right));
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << maxDepth(&n1) << "\\n";
    return 0;
}"""
    std_problem(
        278, "Height & Structural Properties", ["Postorder Recursive Height (`1 + max(lh, rh)`)"],
        "Given the `root` of a Binary Tree, return its **maximum depth (height)** — the number of nodes along the longest path from the root node down to the farthest leaf node.",
        "Root pointer `Node* root`.", "Integer maximum depth (`0` if empty tree).",
        ["Empty tree has depth `0`; single node has depth `1`", "Every parent returns `1 + max(leftHeight, rightHeight)`"],
        "Tree `1 -> (2 -> (4, 5 -> right 6 -> right 7), 3)`: longest path `1 -> 2 -> 5 -> 6 -> 7` has `5` nodes -> `5`.",
        ["A tree's height obeys optimal substructure: once we know the height of the left subtree (`lh`) and right subtree (`rh`), the height rooted at the current node is `1 + max(lh, rh)`."],
        [ap_obj("a1", "Postorder Recurrence (`1 + max(lh, rh)`)", "optimal", True, "Return `0` on `nullptr`, else `1 + max(maxDepth(left), maxDepth(right))`.",
                "Longest root-to-leaf path passes through whichever child subtree is deeper.",
                ["Base case: `if (!root) return 0;`.", "Compute `lh = maxDepth(root->left)` and `rh = maxDepth(root->right)`.", "Return `1 + max(lh, rh)`."],
                c278, "5",
                make_trace("p278-d1", "1->(2->(4, 5->6->7), 3)", ["Node", "lh", "rh", "Returned Height"], [
                    ["7, 4, 3 (leaves)", 0, 0, 1],
                    [6, 0, 1, 2],
                    [5, 0, 2, 3],
                    [2, 1, 3, 4],
                    [1, 4, 1, "5"],
                ]), "O(N)", "O(H)", "Visits every node once; call stack depth equals tree height H (worst N).", "An iterative BFS level-count avoids call stack overflow on skewed depth-10^5 trees.", vis="tree")],
        "Base `0` on null; postorder returns `1 + max(maxDepth(left), maxDepth(right))`.",
        "Find height or maximum depth of a Binary Tree.",
        ["Measuring height in edges (where leaf = `0`) vs nodes (where leaf = `1` -> LeetCode/Striver uses nodes = `1`). Check definition!"],
        ["Null root -> `0`", "Single node -> `1`"],
        "Mention the BFS alternative when `N = 10^5` skewed trees could overflow recursion stack.",
        "`!root ? 0 : 1 + max(lh, rh)` in `O(N)` time, `O(H)` stack.",
        [], [279, 280, 296]
    )

    # #279 Check if Binary Tree is Balanced
    c279_1 = INC + tree_helper + """int getHeight(const Node* root) {
    if (!root) return 0;
    return 1 + max(getHeight(root->left), getHeight(root->right));
}

bool isBalancedBrute(const Node* root) {
    if (!root) return true;
    int lh = getHeight(root->left);
    int rh = getHeight(root->right);
    return abs(lh - rh) <= 1 && isBalancedBrute(root->left) && isBalancedBrute(root->right);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << boolalpha << isBalancedBrute(&n1) << "\\n";
    return 0;
}"""
    c279_2 = INC + tree_helper + """int dfsHeight(const Node* root) {
    if (!root) return 0;
    int lh = dfsHeight(root->left);
    if (lh == -1) return -1;
    int rh = dfsHeight(root->right);
    if (rh == -1) return -1;
    if (abs(lh - rh) > 1) return -1;
    return max(lh, rh) + 1;
}

bool isBalanced(const Node* root) {
    return dfsHeight(root) != -1;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << boolalpha << isBalanced(&n1) << "\\n";
    Node b1(3), b2(9), b3(20), b4(15), b5(7);
    b1.left = &b2; b1.right = &b3; b3.left = &b4; b3.right = &b5;
    cout << boolalpha << isBalanced(&b1) << "\\n";
    return 0;
}"""
    std_problem(
        279, "Height & Structural Properties", ["Postorder `-1` Early-Abort Sentinel"],
        "Check if a Binary Tree is **height-balanced**: for EVERY node in the tree, `|height(left) - height(right)| <= 1`.",
        "Root pointer `Node* root`.", "`true` if height-balanced, `false` otherwise.",
        ["Condition must hold recursively at EVERY node, not just at root"],
        "Skewed chain at node `5 -> 6 -> 7` makes `lh(2) = 1, rh(2) = 3 -> |1-3| = 2 > 1 -> false`; `[3, 9, 20, null, null, 15, 7] -> true`.",
        ["Top-down brute recomputes subtree heights at every node in `O(N^2)`.",
         "Instead, overload a single bottom-up DFS height function: return normal height `>= 0` when balanced, or immediately propagate sentinel `-1` upward the moment any subtree breaks `|lh - rh| <= 1`!"],
        [
            ap_obj("a1", "Top-Down Repeated Height Check (`O(N^2)`)", "brute", True, "At every node, compute `getHeight(left)` and `getHeight(right)`, check `abs <= 1`, and recurse.",
                   "Directly checks definition everywhere.", ["Compute `lh`, `rh`; verify `abs <= 1` and recurse on both children."],
                   c279_1, "false", make_trace("p279-a1-d1", "Unbalanced [1..7]", ["Node", "lh", "rh", "Result"], [
                       [1, 4, 1, "abs(4-1)=3 > 1 -> false"],
                   ]), "O(N^2)", "O(H)", "Balanced-looking chains re-scan children every level (`O(N)` per node).", "Fails time limits when N = 10^5 on tall trees.", vis="tree"),
            ap_obj("a2", "Bottom-Up `dfsHeight` with `-1` Sentinel (`O(N)`)", "optimal", True, "Return subtree height bottom-up, or return `-1` immediately if either child returned `-1` or `|lh - rh| > 1`.",
                   "Merges height calculation and balance verification into one postorder visit with short-circuit propagation.",
                   ["If `!root` return `0`.", "Compute `lh = dfsHeight(left)`; if `lh == -1` return `-1`.", "Compute `rh = dfsHeight(right)`; if `rh == -1` or `abs(lh - rh) > 1` return `-1`.", "Return `1 + max(lh, rh)`."],
                   c279_2, "false\ntrue",
                   make_trace("p279-a2-d1", "1->(2->(4, 5->6->7), 3)", ["Node", "lh", "rh", "Returned"], [
                       ["7, 6", "0 / 0", "1 / 2", "1 / 2"],
                       [5, 0, 2, "abs(0-2)=2 -> -1 (ABORT!)"],
                       ["2, 1", -1, "-", "-1 -> false"],
                   ]), "O(N)", "O(H)", "Each node visited at most once.", "Cannot measure real height of balanced subtrees once `-1` propagates, which is fine for boolean answer.", vis="tree"),
        ],
        "Don't compute height separately in `O(N^2)`! Overload `dfsHeight`: return `1 + max(lh, rh)` normally or `-1` immediately if `lh==-1 || rh==-1 || |lh-rh|>1`.",
        "Check if Binary Tree is height-balanced.",
        ["Checking `abs(height(left) - height(right)) <= 1` ONLY at the root — misses imbalanced subtrees below!"],
        ["Empty tree -> `true`", "Root balanced (`lh == rh == 2`) while a child subtree is skewed -> must return `false`!"],
        "Using `-1` sentinel avoids passing a reference `bool&` or returning a `pair<bool, int>` cleanly.",
        "Bottom-up `dfsHeight`: propagate `-1` sentinel on any `|lh - rh| > 1` in single `O(N)` pass.",
        [], [278, 280]
    )

    # #280 Calculate the Diameter of a Binary Tree
    c280_1 = INC + tree_helper + """int getHeight(const Node* root) {
    if (!root) return 0;
    return 1 + max(getHeight(root->left), getHeight(root->right));
}

int diameterBrute(const Node* root) {
    if (!root) return 0;
    int throughRoot = getHeight(root->left) + getHeight(root->right);
    return max({throughRoot, diameterBrute(root->left), diameterBrute(root->right)});
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << diameterBrute(&n1) << "\\n";
    return 0;
}"""
    c280_2 = INC + tree_helper + """int height(const Node* root, int& diameter) {
    if (!root) return 0;
    int lh = height(root->left, diameter);
    int rh = height(root->right, diameter);
    diameter = max(diameter, lh + rh);
    return 1 + max(lh, rh);
}

int diameterOfBinaryTree(const Node* root) {
    int diameter = 0;
    height(root, diameter);
    return diameter;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n6; n6.right = &n7;
    cout << diameterOfBinaryTree(&n1) << "\\n";
    return 0;
}"""
    std_problem(
        280, "Height & Structural Properties", ["Postorder Turning-Point Update (`lh + rh`)"],
        "Find the **diameter** of a Binary Tree: the length (number of **edges**) of the longest path between any two nodes in the tree (not necessarily passing through root).",
        "Root pointer `Node* root`.", "Integer edge count of longest path.",
        ["Distance measured in EDGES (`lh + rh`), not node count (`lh + rh + 1`)", "Longest path may stay completely inside left or right subtree without touching root"],
        "Tree `1 -> (2 -> (4, 5 -> 6 -> 7), 3)`: longest path is `3 -> 1 -> 2 -> 5 -> 6 -> 7` = `5` edges (`lh(1)=4, rh(1)=1 -> 4+1=5`).",
        ["Every simple path in a tree has a unique highest turning node (its LCA). At turning node `u`, the longest path turning at `u` spans `height(u->left) + height(u->right)` edges!",
         "Pass `int& diameter` into the normal postorder `height()` recursion to update `max(diameter, lh + rh)` once per node in `O(N)`."],
        [
            ap_obj("a1", "Recompute Subtree Heights Per Node (`O(N^2)`)", "brute", True, "At every node compute `getHeight(left) + getHeight(right)` and take max over left/right calls.",
                   "Directly tests each node as turning point by calling `getHeight` afresh.", ["Compute `getHeight(left) + getHeight(right)` and recurse."],
                   c280_1, "5", make_trace("p280-a1-d1", "1..7", ["Node", "lh+rh", "Max so far"], [[1, "4+1=5", 5]]),
                   "O(N^2)", "O(H)", "Recomputes heights at every node.", "Quadratic on skewed chains.", vis="tree"),
            ap_obj("a2", "Single Postorder DFS Passing `int& diameter` (`O(N)`)", "optimal", True, "Compute `lh` and `rh` bottom-up, update `diameter = max(diameter, lh + rh)`, and return `1 + max(lh, rh)`.",
                   "Finds the optimal turning point for every path while computing height in one traversal.",
                   ["Init `diameter = 0`.", "In `height(root, diameter)`: compute `lh`, `rh`; set `diameter = max(diameter, lh + rh)`; return `1 + max(lh, rh)`."],
                   c280_2, "5",
                   make_trace("p280-a2-d1", "1->(2->(4,5->6->7), 3)", ["Node", "lh", "rh", "diameter = max(lh+rh)"], [
                       ["4, 7, 3", 0, 0, 0], [6, 0, 1, 1], [5, 0, 2, 2], [2, 1, 3, 4], [1, 4, 1, "5 (4+1)"],
                   ]), "O(N)", "O(H)", "Every node visited once; no repeated height scans.", "Do NOT use a global/static class member without resetting between test cases.", vis="tree"),
        ],
        "Treat every node as the path's turning point inside `height()`: update `diameter = max(diameter, lh + rh)` in `O(N)`.",
        "Longest path between any two nodes in a Binary Tree.",
        ["Returning `1 + lh + rh` (node count) instead of `lh + rh` (edge count) — LeetCode 543 asks for edges!", "Note: PDF Approach 1 claimed Brute `O(N^2)` while actually writing the `O(N)` member-variable DFS; true Brute recomputes `getHeight()` at each node."],
        ["Single node -> diameter `0`", "Longest path completely inside left subtree (never passes through root)"],
        "Emphasize why `diameter` tracks `lh + rh` (V-shape turning at node) while return value is `1 + max(lh, rh)` (single arm passed up to parent!).",
        "Inside postorder `height()`: update `diameter = max(diameter, lh + rh)` and return `1 + max(lh, rh)` in `O(N)`.",
        ["In the PDF, Approach 1 ('Brute Force') actually contained the `O(N)` single-pass code with a class-member `diameter` (which also risked stale state across calls); implemented true `O(N^2)` height-recomputing Brute in Approach 1 cleanly."], [278, 281]
    )

    # #281 Maximum Sum Path in Binary Tree
    c281 = INC + """struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};

int dfs(const TreeNode* node, int& maxSum) {
    if (!node) return 0;
    int left = max(0, dfs(node->left, maxSum));
    int right = max(0, dfs(node->right, maxSum));
    maxSum = max(maxSum, left + right + node->val);
    return max(left, right) + node->val;
}

int maxPathSum(const TreeNode* root) {
    int maxSum = INT_MIN;
    dfs(root, maxSum);
    return maxSum;
}

int main() {
    TreeNode r1(-10), r2(9), r3(20), r4(15), r5(7);
    r1.left = &r2; r1.right = &r3; r3.left = &r4; r3.right = &r5;
    cout << maxPathSum(&r1) << "\\n";
    TreeNode neg(-3);
    cout << maxPathSum(&neg) << "\\n";
    return 0;
}"""
    std_problem(
        281, "Tree DP & Path Problems", ["Postorder Clamp-Zero Turning Point DP"],
        "Find the **maximum path sum** of any non-empty simple path in a Binary Tree (values can be negative, and path may start/end at any nodes).",
        "Root pointer `TreeNode* root`.", "Maximum integer sum over any non-empty node path.",
        ["Path must contain at least ONE node (`maxSum` initialized to `INT_MIN`, NOT `0`!)", "Clamp negative child contributions with `max(0, childGain)` so negative branches are dropped"],
        "`[-10, 9, 20, null, null, 15, 7] -> 42` (`15 + 20 + 7`); single node `[-3] -> -3`.",
        ["Just like Diameter (#280), distinguish the **full arch** through `node` (`left + right + node->val`, used to update `maxSum`) from the **single upward arm** (`max(left, right) + node->val`, returned to parent).",
         "Because node values can be negative, wrap each child return in `max(0, dfs(...))` — if a branch hurts the sum, take `0` instead!"],
        [ap_obj("a1", "Postorder Turning-Point Sum with Zero Clamping (`O(N)`)", "optimal", True, "Clamp left/right downward gains at `0`, update `maxSum = max(maxSum, left + right + node->val)`, return `max(left, right) + node->val`.",
                "Clamping negative subtrees to `0` lets paths stop cleanly at `node`, while initializing `maxSum = INT_MIN` guarantees all-negative trees still pick their least negative node.",
                ["Set `maxSum = INT_MIN`.", "In `dfs(node)`: `left = max(0, dfs(node->left))`, `right = max(0, dfs(node->right))`.", "Update `maxSum = max(maxSum, left + right + node->val)`.", "Return `node->val + max(left, right)`."],
                c281, "42\n-3",
                make_trace("p281-d1", "[-10, 9, 20, null, null, 15, 7]", ["Node (val)", "left=max(0,L)", "right=max(0,R)", "maxSum", "Return Up"], [
                    ["15 / 7 / 9", 0, 0, 15, "15 / 7 / 9"],
                    ["20", 15, 7, "15+7+20 = 42", "max(15,7)+20 = 35"],
                    ["-10", 9, 35, "max(42, 9+35-10=34) = 42", 25],
                ]), "O(N)", "O(H)", "Single postorder DFS touching every node once.", "Overflow possible if path sum exceeds 32-bit `int` under larger constraints — promote to `long long` if `|val| * N > 2e9`.", vis="tree")],
        "Clamp children `max(0, dfs(...))`, update global `maxSum` with `left + right + val`, return `val + max(left, right)` upward.",
        "Maximum path sum between any two nodes with negative values allowed.",
        ["Initializing `maxSum = 0` -> fails on `[-3]` (returns `0` instead of `-3`!).", "Forgetting `max(0, ...)` — forces paths to keep descending into harmful negative leaves!"],
        ["All-negative tree `[-3, -2, -1]` -> `-1`", "Zero clamping turns split into a one-sided or single-node path automatically"],
        "Always test your candidate on an all-negative single node `[-3]` to verify `maxSum = INT_MIN`!",
        "Postorder DP: `L=max(0,dfs(l))`, `R=max(0,dfs(r))`, update `L+R+val`, return `val+max(L,R)`.",
        ["Added all-negative test `[-3] -> -3` verifying `INT_MIN` initialization cleanly."], [280, 278]
    )

    # #282 Check if Two Trees are Identical
    c282 = INC + tree_helper + """bool isIdentical(const Node* p, const Node* q) {
    if (!p && !q) return true;
    if (!p || !q) return false;
    return p->data == q->data && isIdentical(p->left, q->left) && isIdentical(p->right, q->right);
}

int main() {
    Node a1(1), a2(2), a3(3), a4(4); a1.left = &a2; a1.right = &a3; a2.left = &a4;
    Node b1(1), b2(2), b3(3), b4(4); b1.left = &b2; b1.right = &b3; b2.left = &b4;
    Node c1(1), c2(2), c3(3); c1.left = &c2; c1.right = &c3;
    cout << boolalpha << isIdentical(&a1, &b1) << "\\n";
    cout << boolalpha << isIdentical(&a1, &c1) << "\\n";
    return 0;
}"""
    std_problem(
        282, "Height & Structural Properties", ["Lockstep Parallel Tree DFS"],
        "Given roots of two Binary Trees, check whether they are **structurally identical** and have identical node values at every corresponding position.",
        "Two root pointers `p` and `q`.", "`true` if identical, `false` otherwise.",
        ["Preorder/any lockstep traversal works as soon as both pointers step left and right identically"],
        "Matching `[1,2,3,4]` trees -> `true`; `[1,2,3,4]` vs `[1,2,3]` -> `false`.",
        ["Step both pointers `p` and `q` in lockstep: if both `nullptr` return `true`; if only one `nullptr` return `false`; otherwise check `p->data == q->data && leftMatch && rightMatch`."],
        [ap_obj("a1", "Lockstep Preorder Comparison (`O(min(N, M))`)", "optimal", True, "Compare nullness, current data, left subtrees, and right subtrees simultaneously.",
                "Short-circuits immediately at the first structural or value mismatch.",
                ["`if (!p || !q) return p == q;`.", "Return `p->data == q->data && isIdentical(p->left, q->left) && isIdentical(p->right, q->right)`."],
                c282, "true\nfalse",
                make_trace("p282-d1", "[1,2,3,4] vs [1,2,3]", ["Node p", "Node q", "Comparison"], [
                    [1, 1, "equal -> descend"], [2, 2, "equal -> descend"], [4, "null", "one null -> false!"],
                ]), "O(min(N, M))", "O(min(H1, H2))", "Stops as soon as either tree hits `nullptr` or mismatches (tighter than PDF's `O(N + M)`).", "Same lockstep pattern powers Symmetric Tree (#289) with mirrored left/right swaps!", vis="tree")],
        "Lockstep DFS: `if (!p || !q) return p == q;` else `p->val == q->val && isIdentical(p->l, q->l) && isIdentical(p->r, q->r)`.",
        "Check if two binary trees are equal.",
        ["Returning `true` when `p` or `q` is null without verifying BOTH are null (`return p == q;`)."],
        ["Both empty (`nullptr, nullptr`) -> `true`", "One empty -> `false`"],
        "Notice this exact 3-line function prepares you directly for Symmetric Tree (#289) and Subtree of Another Tree!",
        "Lockstep DFS checking `p == q` on null, `val == val`, and matching left/right recursion in `O(min(N, M))`.",
        ["Tightened PDF complexity claim from `O(N + M)` to exact `O(min(N, M))` since recursion exits at the shallower mismatch."], [289]
    )

    # #283 Zig Zag Traversal Of Binary Tree
    c283 = INC + """struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};

vector<vector<int>> zigzagLevelOrder(TreeNode* root) {
    vector<vector<int>> ans;
    if (!root) return ans;
    queue<TreeNode*> q;
    q.push(root);
    bool leftToRight = true;
    while (!q.empty()) {
        int size = (int)q.size();
        vector<int> level(size);
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front();
            q.pop();
            int index = leftToRight ? i : size - 1 - i;
            level[index] = node->val;
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
        ans.push_back(move(level));
        leftToRight = !leftToRight;
    }
    return ans;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n3.right = &n6;
    for (const auto& lvl : zigzagLevelOrder(&n1)) {
        cout << "[";
        for (size_t i = 0; i < lvl.size(); i++) cout << (i ? ", " : "") << lvl[i];
        cout << "] ";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        283, "Binary Tree Traversals", ["Direction-Toggled Level Vector"],
        "Return the **Zig-Zag Level Order Traversal** as nested per-level vectors (`vector<vector<int>>`), alternating Left-to-Right (Level 0) and Right-to-Left (Level 1).",
        "Root pointer `TreeNode* root`.", "`vector<vector<int>>` containing nodes alternating direction per level.",
        ["Keep BFS queue expansion left-to-right at every level", "Use `index = leftToRight ? i : size - 1 - i` into pre-allocated `level(size)`"],
        "`1 -> (2 -> (4, 5), 3 -> right 6)` -> `[1] [3, 2] [4, 5, 6] `.",
        ["Maintain standard BFS queue order (`left` then `right`) so every level appears in true left-to-right positional order inside the queue, and reverse insertion index via `leftToRight ? i : size - 1 - i` only when filling the output row!"],
        [ap_obj("a1", "Queue BFS with Pre-Sized Index Placement", "optimal", True, "Process `size = q.size()` nodes per level, storing at `i` or `size - 1 - i` depending on `leftToRight`.",
                "O(1) placement avoids extra vector reversal calls while keeping queue child order intact.",
                ["If `!root` return `{}`.", "Queue push `root`, `leftToRight = true`.", "Each level: pop `size` items into `level[idx]`, push `left`/`right`, flip `leftToRight`."],
                c283, "[1] [3, 2] [4, 5, 6] ",
                make_trace("p283-d1", "1->(2->(4,5), 3->6)", ["Level", "leftToRight", "Queue Pop", "level[]"], [
                    [0, "true", "1", "[1]"],
                    [1, "false", "2, 3", "[3, 2]"],
                    [2, "true", "4, 5, 6", "[4, 5, 6]"],
                ]), "O(N)", "O(N)", "Every node enters queue once and writes directly to its final slot.", "LeetCode 103 exact specification.", stl=["queue", "vector"], vis="tree")],
        "BFS queue stays left-to-right; write into `level[leftToRight ? i : size - 1 - i]` and toggle `leftToRight` each depth.",
        "Return per-level zig-zag / spiral traversal vectors.",
        ["Attempting to use a stack with reversed child order carelessly without swapping child push order per level — `level[idx]` with a single queue is far less bug-prone."],
        ["Empty tree -> `{}`", "Single node -> `[[1]]`"],
        "Mention why pre-allocating `vector<int> level(size)` avoids an `O(N)` total `reverse()` call cleanly.",
        "Queue BFS writing into `level[leftToRight ? i : size - 1 - i]` with `O(N)` time/space.",
        [], [274]
    )

    # #284 Boundary Traversal of a Binary Tree
    c284 = INC + tree_helper + """bool isLeaf(const Node* node) {
    return node && !node->left && !node->right;
}

void addLeftBoundary(const Node* root, vector<int>& res) {
    const Node* curr = root->left;
    while (curr) {
        if (!isLeaf(curr)) res.push_back(curr->data);
        curr = curr->left ? curr->left : curr->right;
    }
}

void addLeaves(const Node* root, vector<int>& res) {
    if (!root) return;
    if (isLeaf(root)) {
        res.push_back(root->data);
        return;
    }
    addLeaves(root->left, res);
    addLeaves(root->right, res);
}

void addRightBoundary(const Node* root, vector<int>& res) {
    const Node* curr = root->right;
    vector<int> temp;
    while (curr) {
        if (!isLeaf(curr)) temp.push_back(curr->data);
        curr = curr->right ? curr->right : curr->left;
    }
    for (int i = (int)temp.size() - 1; i >= 0; i--) res.push_back(temp[i]);
}

vector<int> boundaryTraversal(const Node* root) {
    vector<int> res;
    if (!root) return res;
    if (!isLeaf(root)) res.push_back(root->data);
    addLeftBoundary(root, res);
    addLeaves(root, res);
    addRightBoundary(root, res);
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.left = &n6; n3.right = &n7;
    auto ans = boundaryTraversal(&n1);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        284, "Tree Views & Boundaries", ["3-Part Anti-Clockwise Boundary Decomposition"],
        "Perform **anti-clockwise Boundary Traversal** starting at the root: (1) root (if not a leaf), (2) left boundary top-to-bottom excluding leaves, (3) all leaves left-to-right, and (4) right boundary bottom-to-top excluding leaves.",
        "Root pointer `Node* root`.", "Boundary nodes in anti-clockwise order without duplicates.",
        ["Root MUST NOT be added twice if it is a single-node leaf (`if (!isLeaf(root)) res.push_back(root->data)`)", "Exclude leaves in left & right boundary scans since `addLeaves()` collects all leaves"],
        "`1 -> (2 -> (4, 5), 3 -> (6, 7))` -> `1 2 4 5 6 7 3`.",
        ["Decomposing the boundary into Root -> Non-Leaf Left Chain -> Left-to-Right Leaves DFS -> Non-Leaf Reversed Right Chain keeps every node visited cleanly without duplicates.",
         "Crucially: when walking the left chain (`root->left`), step `left` if present else `right`; when walking the right chain (`root->right`), step `right` if present else `left`, skipping leaves so `addLeaves` prints them exactly once!"],
        [ap_obj("a1", "Modular Left-Boundary + Leaves + Reversed Right-Boundary (`O(N)`)", "optimal", True, "Push non-leaf root, walk left chain skipping leaves, DFS collect all leaves left-to-right, walk right chain skipping leaves in reverse.",
                "Separating leaves cleanly from left/right chains guarantees zero duplicate corner leaves and handles jagged trees whose boundary bends inward.",
                ["If `!root` return `{}`; if `!isLeaf(root)` push `root->data`.", "`addLeftBoundary`: start at `root->left`, push non-leaves, go `left ? left : right`.", "`addLeaves`: preorder DFS pushing only leaves.", "`addRightBoundary`: start at `root->right`, collect non-leaves going `right ? right : left`, append reversed."],
                c284, "1 2 4 5 6 7 3",
                make_trace("p284-d1", "1->(2->(4,5), 3->(6,7))", ["Phase", "Nodes Added", "res"], [
                    ["1. Root (!isLeaf)", "1", "[1]"],
                    ["2. Left boundary (!leaf)", "2 (4 skipped as leaf)", "[1, 2]"],
                    ["3. All leaves L->R", "4, 5, 6, 7", "[1, 2, 4, 5, 6, 7]"],
                    ["4. Right boundary reversed", "3 (7 skipped as leaf)", "[1, 2, 4, 5, 6, 7, 3]"],
                ]), "O(N)", "O(N)", "Left/right chains touch O(H) nodes each; leaves DFS visits O(N) nodes.", "Always cast `temp.size()` to `int` before `temp.size() - 1` when reversing!", vis="tree")],
        "4 guards: `!isLeaf(root)` -> Left (`!leaf`, go left else right) -> Leaves DFS -> Right reversed (`!leaf`, go right else left).",
        "Anti-clockwise boundary traversal of a Binary Tree.",
        ["Adding `root` unconditionally when tree has ONLY 1 node — `addLeaves` adds `root` a SECOND time!", "Using `size_t i = temp.size() - 1; i >= 0; i--` when `temp` is empty (unsigned underflow!)."],
        ["Single node `[1]` -> `[1]`", "Root has no left subtree (`1 -> right 2 -> left 3`): left boundary is empty, leaves adds `3`, right boundary adds `2`!"],
        "Highlight WHY a right-only root doesn't treat `root->right` as part of left boundary (we start at `root->left`!).",
        "Non-leaf root + non-leaf left chain (`l?:r`) + DFS leaves + reversed non-leaf right chain (`r?:l`).",
        [], [285, 286, 287]
    )

    # #285 Vertical Order Traversal of Binary Tree
    c285 = INC + tree_helper + """vector<vector<int>> verticalTraversal(Node* root) {
    vector<vector<int>> ans;
    if (!root) return ans;
    map<int, map<int, multiset<int>>> nodes; // col x -> row y -> sorted multiset
    queue<tuple<Node*, int, int>> q;
    q.push({root, 0, 0});
    while (!q.empty()) {
        auto [node, x, y] = q.front();
        q.pop();
        nodes[x][y].insert(node->data);
        if (node->left) q.push({node->left, x - 1, y + 1});
        if (node->right) q.push({node->right, x + 1, y + 1});
    }
    for (const auto& [x, rows] : nodes) {
        vector<int> col;
        for (const auto& [y, vals] : rows) {
            col.insert(col.end(), vals.begin(), vals.end());
        }
        ans.push_back(move(col));
    }
    return ans;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n10(10), n9(9), n11(11), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n10;
    n3.left = &n9; n3.right = &n11;
    n4.right = &n5; n5.right = &n6;
    for (const auto& v : verticalTraversal(&n1)) {
        cout << "[ ";
        for (int x : v) cout << x << " ";
        cout << "]";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        285, "Tree Views & Boundaries", ["2D `(col, row)` Map + BFS Coordinates"],
        "Compute the **Vertical Order Traversal** of a Binary Tree from leftmost column `x` to rightmost column `x`, ordering nodes top-to-bottom by row `y` (sorting overlapping `(x, y)` nodes ascending).",
        "Root pointer `Node* root`.", "Columns grouped left-to-right with ascending values on ties.",
        ["Assign root `(x=0, y=0)`, left child `(x-1, y+1)`, right child `(x+1, y+1)`", "Use `multiset<int>` at `(x, y)` so duplicate values at the same coordinate are BOTH kept and sorted"],
        "`[1, 2, 3, 4, 10, 9, 11, ...]` -> `[ 4 ][ 2 5 ][ 1 9 10 6 ][ 3 ][ 11 ]` (Wait: note at col `0, row 2` nodes `10` & `9` sort ascending -> `9 10`!).",
        ["Assign every node a 2D grid coordinate `(x, y)` via BFS/DFS and bucket into `map<int, map<int, multiset<int>>>` (`col -> row -> sorted values`). Sorting `(x, y)` ties via `multiset` handles LeetCode 987 duplicate values properly!"],
        [ap_obj("a1", "BFS with `map<x, map<y, multiset<val>>>` (`O(N log N)`)", "optimal", True, "BFS carrying `(node, x, y)` inserts into `nodes[x][y]` multiset; iterate maps in order to build vertical columns.",
                "Nested ordered `map` + `multiset` enforces `(x ascending, y ascending, val ascending)` automatically.",
                ["Guard `!root`.", "BFS from `{root, 0, 0}`, inserting `node->data` into `nodes[x][y]`.", "Flatten each vertical `x` column from top row `y` downward."],
                c285, "[ 4 ][ 2 5 ][ 1 9 10 6 ][ 3 ][ 11 ]",
                make_trace("p285-d1", "Grid Mapping", ["x (Col)", "(y, Values)", "Final Column"], [
                    [-2, "(2, {4})", "[4]"],
                    [-1, "(1,{2}), (3,{5})", "[2, 5]"],
                    [0, "(0,{1}), (2,{9,10}), (4,{6})", "[1, 9, 10, 6]"],
                    [1, "(1,{3})", "[3]"],
                    [2, "(2,{11})", "[11]"],
                ]), "O(N log N)", "O(N)", "Map and multiset insertions take `O(log N)` per node.", "For top/bottom view where ties only depend on BFS arrival order, omit `y` and use `map<int, int>` instead.", stl=["map", "multiset", "queue"], vis="tree")],
        "Store `map<x, map<y, multiset<int>>>` via `(x-1, y+1)` left and `(x+1, y+1)` right; iterate outer map then inner map.",
        "Group nodes by vertical column lines `(x, y)`.",
        ["Using `set<int>` instead of `multiset<int>` — silently drops duplicate node values lying on the same `(x, y)` cell!", "PDF Example 1 listed `[1, 10, 9, 6]` without sorting `(0, 2)` overlap `{10, 9}` even though its own `multiset<int>` code produces `[1, 9, 10, 6]`!"],
        ["Empty tree `nullptr` -> `{}` (added null guard missing in PDF!)"],
        "Note why `multiset` sorts same-cell collisions as required by LeetCode 987 vs simple level-order left-to-right.",
        "`map<x, map<y, multiset<int>>>` + BFS `(x+-1, y+1)` in `O(N log N)`.",
        ["Added `if (!root) return ans;` null guard, removed Hinglish notes, and noted in Example that `multiset<int>` outputs overlapping `(0, 2)` nodes `{9, 10}` sorted ascending (`[1, 9, 10, 6]`), whereas the PDF text listed `[1, 10, 9, 6]`."], [286, 287]
    )

    # #286 Top View of a Binary Tree
    c286 = INC + tree_helper + """vector<int> topView(Node* root) {
    vector<int> ans;
    if (!root) return ans;
    map<int, int> mpp; // vertical -> first value seen in BFS
    queue<pair<Node*, int>> q;
    q.push({root, 0});
    while (!q.empty()) {
        auto [node, vertical] = q.front();
        q.pop();
        if (mpp.find(vertical) == mpp.end()) {
            mpp[vertical] = node->data;
        }
        if (node->left) q.push({node->left, vertical - 1});
        if (node->right) q.push({node->right, vertical + 1});
    }
    for (const auto& [v, val] : mpp) ans.push_back(val);
    return ans;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n10(10), n9(9), n11(11);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n10;
    n3.left = &n9; n3.right = &n11;
    auto res = topView(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        286, "Tree Views & Boundaries", ["BFS First-Seen Horizontal Distance"],
        "Return the **Top View** of a Binary Tree — nodes visible when looking from directly above, ordered leftmost vertical line to rightmost.",
        "Root pointer `Node* root`.", "Top-visible values from left to right.",
        ["MUST use BFS (Level Order) or track `(depth, val)` in DFS — naive preorder DFS could visit a deeper left node before a shallower node at the same column!"],
        "Complete 3-level tree `1, 2, 3, 4, 10, 9, 11` -> `4 2 1 3 11` (`10` & `9` hidden below `1`).",
        ["Level Order BFS guarantees nodes closer to the top are visited strictly BEFORE deeper nodes at the same horizontal column `hd`.",
         "Simply record `mpp[hd] = node->data` ONLY on the **first** encounter (`mpp.find(hd) == mpp.end()`)."],
        [ap_obj("a1", "Level Order BFS + First-Encounter Map (`O(N log N)`)", "optimal", True, "Run BFS with horizontal index `hd`; store `mpp[hd]` only if `hd` hasn't been seen yet.",
                "BFS visits levels top-to-bottom, so the first node reaching column `hd` is guaranteed topmost.",
                ["If `!root` return `{}`.", "Push `{root, 0}` into queue.", "On pop: if `mpp.find(hd) == mpp.end()`, assign `mpp[hd] = node->data`.", "Push `left` at `hd - 1`, `right` at `hd + 1`; iterate `map` keys ascending."],
                c286, "4 2 1 3 11",
                make_trace("p286-d1", "1->(2->(4,10), 3->(9,11))", ["Pop (val, hd)", "First at hd?", "mpp"], [
                    ["(1, 0)", "Yes", "{0: 1}"],
                    ["(2, -1), (3, +1)", "Yes, Yes", "{-1:2, 0:1, 1:3}"],
                    ["(4, -2), (10, 0), (9, 0), (11, +2)", "Yes(-2), Skip(0), Skip(0), Yes(+2)", "{-2:4, -1:2, 0:1, 1:3, 2:11}"],
                ]), "O(N log N)", "O(N)", "`map<int, int>` operations cost `O(log W)` per node (`O(N)` with offset vector/minHd..maxHd!).", "PDF listed Time as `O(N)`, though `std::map` lookups take `O(N log W)`; replacing `map` with `minHd/maxHd + unordered_map` is true `O(N)`.", stl=["map", "queue"], vis="tree")],
        "BFS with `(node, hd)`: record `mpp[hd]` ONLY when `mpp.find(hd) == mpp.end()`!",
        "Top view of a Binary Tree from leftmost to rightmost column.",
        ["Using DFS without depth tracking — a deep right-leaning path in the left subtree visits column `+1` BEFORE `root->right`!"],
        ["Empty tree -> `{}`", "Deep left-subtree node crossing right into `hd > 0`"],
        "Mention why BFS makes depth-comparison redundant cleanly (and `unordered_map + minHd..maxHd` achieves strict `O(N)` time).",
        "BFS `{node, hd}` inserting first node per `hd` into ordered `map` -> `4 2 1 3 11`.",
        ["Clarified `std::map` complexity as `O(N log W)` (PDF wrote `O(N)`)."], [285, 287]
    )
    return list(range(270, 287))
