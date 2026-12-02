from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem


def build_part2():
    tree_helper = """struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int val) : data(val) {}
};
"""
    tn_helper = """struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
"""

    # #287 Bottom View of a Binary Tree
    c287 = INC + tree_helper + """vector<int> bottomView(Node* root) {
    vector<int> ans;
    if (!root) return ans;
    map<int, int> mpp; // vertical -> latest (bottom-most) value in BFS
    queue<pair<Node*, int>> q;
    q.push({root, 0});
    while (!q.empty()) {
        auto [node, vertical] = q.front();
        q.pop();
        mpp[vertical] = node->data; // overwrite to keep deepest/rightmost
        if (node->left) q.push({node->left, vertical - 1});
        if (node->right) q.push({node->right, vertical + 1});
    }
    for (const auto& [v, val] : mpp) ans.push_back(val);
    return ans;
}

int main() {
    Node n1(1), n2(2), n4(4), n10(10), n5(5), n6(6), n3(3), n9(9), n11(11);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n10;
    n4.right = &n5; n5.right = &n6;
    n3.left = &n9; n3.right = &n11;
    auto res = bottomView(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        287, "Tree Views & Boundaries", ["BFS Overwrite Horizontal Distance"],
        "Return the **Bottom View** of a Binary Tree (the lowest node at each vertical column from left to right; if two nodes share the same `(x, y)` coordinate, take the rightmost one appearing later in BFS).",
        "Root pointer `Node* root`.", "Bottom-visible node values from left to right.",
        ["Overwrite `mpp[vertical] = node->data` unconditionally during Level Order BFS", "Because BFS processes `left` before `right` at every depth, same-row collisions automatically prefer the rightmost node"],
        "Tree `1 -> (2 -> (4 -> right 5 -> right 6, 10), 3 -> (9, 11))` -> `4 5 6 3 11` (`6` at depth 4 overwrites `1`, `10`, `9` at `hd=0`).",
        ["Top View (#286) locks the **first** node per column `hd`; Bottom View does the exact dual — unconditionally **overwriting** `mpp[hd] = node->data` as BFS descends deeper and moves left-to-right!"],
        [ap_obj("a1", "Level Order BFS + Always-Overwrite Map (`O(N log W)`)", "optimal", True, "BFS carrying `(node, hd)` overwrites `mpp[hd] = node->data` on every pop.",
                "Deeper levels and rightmost same-level nodes arrive strictly later in FIFO BFS.",
                ["If `!root` return `{}`.", "Push `{root, 0}` into queue.", "On pop: set `mpp[hd] = node->data`, enqueue `left` at `hd-1`, `right` at `hd+1`.", "Collect values from `mpp` ordered by `hd`."],
                c287, "4 5 6 3 11",
                make_trace("p287-d1", "1..11", ["Level", "Popped (val, hd)", "mpp[hd] Overwrite"], [
                    [0, "(1, 0)", "0 -> 1"],
                    [1, "(2, -1), (3, +1)", "-1 -> 2, +1 -> 3"],
                    [2, "(4,-2), (10,0), (9,0), (11,+2)", "0 -> 10 -> 9 (later wins!)"],
                    [3, "(5, -1)", "-1 -> 5"],
                    [4, "(6, 0)", "0 -> 6 => final [4, 5, 6, 3, 11]"],
                ]), "O(N log W)", "O(N)", "Each node performs one `map` write (`O(log W)`).", "Using `unordered_map + [minHd..maxHd]` avoids the `log W` factor if asked for strict `O(N)`.", stl=["map", "queue"], vis="tree")],
        "Exact dual of Top View: BFS `(node, hd)` with UNCONDITIONAL `mpp[hd] = node->data` overwrite!",
        "Bottom view of a Binary Tree left-to-right.",
        ["Putting `if (mpp.find(hd) == mpp.end())` (Top View bug!) instead of overwriting.", "Using naive DFS — deeper node can get overwritten by shallower node visited later!"],
        ["Two nodes at same column AND same depth -> rightmost wins naturally via BFS order"],
        "Contrast Top View (`insert once`) vs Bottom View (`overwrite always`) side-by-side in 10 seconds.",
        "BFS `(node, hd)` unconditionally overwriting `mpp[hd] = node->data` so deepest/rightmost node wins.",
        [], [285, 286, 288]
    )

    # #288 Left View / Right View of a Binary Tree
    c288_1 = INC + tree_helper + """void dfsLeft(const Node* root, int level, vector<int>& res) {
    if (!root) return;
    if ((int)res.size() == level) res.push_back(root->data);
    dfsLeft(root->left, level + 1, res);
    dfsLeft(root->right, level + 1, res);
}

void dfsRight(const Node* root, int level, vector<int>& res) {
    if (!root) return;
    if ((int)res.size() == level) res.push_back(root->data);
    dfsRight(root->right, level + 1, res);
    dfsRight(root->left, level + 1, res);
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.right = &n4; n4.left = &n5;
    vector<int> lv, rv;
    dfsLeft(&n1, 0, lv);
    dfsRight(&n1, 0, rv);
    for (size_t i = 0; i < lv.size(); i++) cout << (i ? " " : "") << lv[i];
    cout << "\\n";
    for (size_t i = 0; i < rv.size(); i++) cout << (i ? " " : "") << rv[i];
    cout << "\\n";
    return 0;
}"""
    c288_2 = INC + tree_helper + """vector<int> leftViewBFS(Node* root) {
    vector<int> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        int size = (int)q.size();
        for (int i = 0; i < size; i++) {
            Node* node = q.front();
            q.pop();
            if (i == 0) res.push_back(node->data);
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
    }
    return res;
}

vector<int> rightViewBFS(Node* root) {
    vector<int> res;
    if (!root) return res;
    queue<Node*> q;
    q.push(root);
    while (!q.empty()) {
        int size = (int)q.size();
        for (int i = 0; i < size; i++) {
            Node* node = q.front();
            q.pop();
            if (i == size - 1) res.push_back(node->data);
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
    }
    return res;
}

int main() {
    Node n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n2.right = &n4; n4.left = &n5;
    auto lv = leftViewBFS(&n1), rv = rightViewBFS(&n1);
    for (size_t i = 0; i < lv.size(); i++) cout << (i ? " " : "") << lv[i];
    cout << "\\n";
    for (size_t i = 0; i < rv.size(); i++) cout << (i ? " " : "") << rv[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        288, "Tree Views & Boundaries", ["Depth-First `res.size() == level` Capture", "BFS First/Last Level Element"],
        "Return both the **Left View** (first node visible from left at each depth) and **Right View** (last/rightmost node visible from right at each depth) top-to-bottom.",
        "Root pointer `Node* root`.", "Vectors for Left View and Right View.",
        ["At depth `d`, DFS (`res.size() == level`) beats BFS space `O(H)` vs `O(W)` when trees are balanced/wide"],
        "`1 -> (2 -> right 4 -> left 5, 3)`: Left View `1 2 4 5`; Right View `1 3 4 5`.",
        ["In **DFS**, `res.size() == level` triggers strictly on the *very first* visit to depth `level`: recursing `left` then `right` captures the Left View, while recursing `right` then `left` (`Root-Right-Left`) captures the Right View in `O(H)` space!",
         "Alternatively, **BFS** simply takes `i == 0` (Left) or `i == size - 1` (Right) at each level."],
        [
            ap_obj("a1", "Directional DFS (`res.size() == level`, `O(H)` Space)", "optimal", True, "Pass `level`; push `root->data` iff `res.size() == level`, recursing `left->right` for Left View and `right->left` for Right View.",
                   "Visiting the desired side first guarantees the first arrival at each depth IS the visible node, using only `O(H)` stack.",
                   ["Left View: `if (res.size() == level) push`, then `dfs(left, level+1)`, `dfs(right, level+1)`.", "Right View: identical except `dfs(right, level+1)` BEFORE `dfs(left, level+1)`."],
                   c288_1, "1 2 4 5\n1 3 4 5", make_trace("p288-a1-d1", "Right View DFS", ["Call", "level vs res.size()", "res"], [
                       ["1", "0 == 0", "[1]"], ["3", "1 == 1", "[1, 3]"], ["2", "1 != 2 skip", "[1, 3]"], ["4", "2 == 2", "[1, 3, 4]"], ["5", "3 == 3", "[1, 3, 4, 5]"],
                   ]), "O(N)", "O(H)", "DFS needs only height stack (log N on balanced trees vs N/2 in BFS).", "Skewed trees reach `O(N)` stack depth.", vis="tree"),
            ap_obj("a2", "Level Order BFS (`i == 0` / `i == size - 1`)", "better", True, "Batch each queue level by `size`: capture `i == 0` for Left View and `i == size - 1` for Right View.",
                   "Intuitive iterative level scan without recursion.", ["Freeze `size = q.size()`; pick index `0` or `size - 1`."],
                   c288_2, "1 2 4 5\n1 3 4 5", make_trace("p288-a2-d1", "BFS Views", ["Level", "Nodes", "Left (i=0) / Right (i=sz-1)"], [
                       [0, "[1]", "1 / 1"], [1, "[2, 3]", "2 / 3"], [2, "[4]", "4 / 4"], [3, "[5]", "5 / 5"],
                   ]), "O(N)", "O(W)", "Iterative, avoids stack overflow.", "Uses `O(N/2)` queue space on wide balanced bottom levels.", stl=["queue"], vis="tree"),
        ],
        "DFS trick `if ((int)res.size() == level) res.push_back(val)` beats BFS (`O(H)` space): Left View goes `L->R`, Right View goes `R->L`!",
        "Left view or Right side view of a Binary Tree.",
        ["Thinking Left View stops on `root->left` chain — when `root->left` ends earlier than `root->right`, deeper levels peek out from `root->right` (e.g. `5` in `1->(2->4->5, 3)`!)."],
        ["Asymmetric depth where right subtree goes deeper than left subtree"],
        "Always highlight why DFS (`O(H)`) beats BFS (`O(N)`) on complete trees in interviews!",
        "DFS `res.size() == level`: go `L->R` for Left View and `R->L` for Right View in `O(H)` space.",
        ["Added self-contained `main()` drivers (missing in PDF) and separated Hinglish notes cleanly."], [286, 287]
    )

    # #289 Check for Symmetrical Binary Tree
    c289 = INC + tree_helper + """bool isSymmetricUtil(const Node* leftTree, const Node* rightTree) {
    if (!leftTree || !rightTree) return leftTree == rightTree;
    return leftTree->data == rightTree->data &&
           isSymmetricUtil(leftTree->left, rightTree->right) &&
           isSymmetricUtil(leftTree->right, rightTree->left);
}

bool isSymmetric(const Node* root) {
    if (!root) return true;
    return isSymmetricUtil(root->left, root->right);
}

int main() {
    Node n1(1), n2(2), n3(2), n4(3), n5(4), n6(4), n7(3);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.left = &n6; n3.right = &n7;
    cout << boolalpha << isSymmetric(&n1) << "\\n";
    n3.right = nullptr;
    cout << boolalpha << isSymmetric(&n1) << "\\n";
    return 0;
}"""
    std_problem(
        289, "Height & Structural Properties", ["Mirrored Pair DFS Comparison"],
        "Check whether a Binary Tree is a **mirror of itself** (symmetric around its center vertical axis).",
        "Root pointer `Node* root`.", "`true` if symmetric, `false` otherwise.",
        ["Root is symmetric iff `root->left` is a mirror of `root->right`", "Pair `(A->left, B->right)` and `(A->right, B->left)`"],
        "`[1, 2, 2, 3, 4, 4, 3] -> true`; removing rightmost `3 -> false`.",
        ["Mirror symmetry reduces directly to Identical Trees (#282) with one twist: instead of pairing `left-with-left`, pair OUTER arms (`leftTree->left` with `rightTree->right`) and INNER arms (`leftTree->right` with `rightTree->left`)."],
        [ap_obj("a1", "Mirrored Lockstep DFS (`(L->left, R->right)` & `(L->right, R->left)`)", "optimal", True, "Compare `root->left` and `root->right` recursively by matching `L->left` vs `R->right` and `L->right` vs `R->left`.",
                "Exact structural reflection condition at every depth.",
                ["If `!root` return `true`.", "In `isMirror(p, q)`: if `!p || !q` return `p == q`.", "Check `p->data == q->data && isMirror(p->left, q->right) && isMirror(p->right, q->left)`."],
                c289, "true\nfalse",
                make_trace("p289-d1", "[1, 2, 2, 3, 4, 4, 3]", ["Pair (p, q)", "Cross Checks", "Match?"], [
                    ["(2, 2)", "(3,3) & (4,4)", "Both match -> true"],
                ]), "O(N)", "O(H)", "Each mirrored node pair visited at most once; recursion stack bounded by height H.", "An iterative queue pushing `{p->left, q->right, p->right, q->left}` also works cleanly.", vis="tree")],
        "Compare `(L->left, R->right)` and `(L->right, R->left)` recursively with `if (!p || !q) return p == q;`!",
        "Check if Binary Tree is mirror symmetric around root.",
        ["Comparing `(p->left, q->left)` instead of `(p->left, q->right)` — checks identical subtrees rather than mirror reflection!"],
        ["Empty tree or single node -> `true`", "Equal values but asymmetric shapes (`[1,2,2,null,3,null,3]`) -> `false`"],
        "Mention the 2-line difference between Same Tree (#282) and Symmetric Tree (#289).",
        "Lockstep DFS pairing `(L->left, R->right)` and `(L->right, R->left)` in `O(N)` time.",
        [], [282]
    )

    # #290 Print Root to Node Path in a Binary Tree
    c290 = INC + tn_helper + """bool getPath(const TreeNode* root, vector<int>& path, int target) {
    if (!root) return false;
    path.push_back(root->val);
    if (root->val == target) return true;
    if (getPath(root->left, path, target) || getPath(root->right, path, target)) return true;
    path.pop_back();
    return false;
}

vector<int> rootToNodePath(const TreeNode* root, int target) {
    vector<int> path;
    getPath(root, path, target);
    return path;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n7(7);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n5.right = &n7;
    auto path = rootToNodePath(&n1, 7);
    for (size_t i = 0; i < path.size(); i++) cout << (i ? " " : "") << path[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        290, "Tree DP & Path Problems", ["DFS Path Vector Backtracking"],
        "Given a Binary Tree and a `target` value, return the sequence of node values along the path from **root** to `target` (empty if absent).",
        "Root pointer `TreeNode* root` and integer `target`.", "Root-to-target path vector.",
        ["Push `root->val` on entry; pop (`path.pop_back()`) only if NEITHER left nor right finds `target`", "If `target` is absent, all pushes are popped leaving an empty vector"],
        "Tree `1 -> (2 -> (4, 5 -> right 7), 3)`, `target = 7` -> `1 2 5 7`.",
        ["Maintain the active recursion call's root-to-current path in `vector<int>& path`. On hitting `target`, immediately return `true` UP the call stack WITHOUT popping so the path remains intact! Dead ends `pop_back()` cleanly."],
        [ap_obj("a1", "Boolean DFS with `pop_back()` on Dead Ends (`O(N)`)", "optimal", True, "Append current node, return `true` if target or found in either subtree; otherwise `pop_back()` and return `false`.",
                "Short-circuit `||` freezes `path` at the exact ancestor chain the instant `target` is reached.",
                ["If `!root` return `false`.", "`path.push_back(root->val)`.", "If `root->val == target` or left/right returns `true`, return `true`.", "Else `path.pop_back()` and return `false`."],
                c290, "1 2 5 7",
                make_trace("p290-d1", "target = 7", ["Node", "path after push", "Outcome"], [
                    [1, "[1]", "search left"], [2, "[1, 2]", "search left"], [4, "[1, 2, 4]", "dead end -> pop 4!"],
                    [5, "[1, 2, 5]", "search right"], [7, "[1, 2, 5, 7]", "FOUND -> freeze & return true!"],
                ]), "O(N)", "O(H)", "Visits each node at most once; path + recursion stack bounded by height H.", "Assumes node values uniquely identify target if searching by `int` value rather than `TreeNode*` pointer.", stl=["vector"], vis="tree")],
        "Push on entry; `if (foundHere || foundLeft || foundRight) return true;` else `path.pop_back(); return false;`!",
        "Find path from root to a target node in a Binary Tree.",
        ["Popping after `return true` — destroys the answer!", "Forgetting `pop_back()` on failure — leaks failed sibling branches into `path`!"],
        ["Target absent -> returns empty `{}` cleanly", "Target at root -> `[root->val]`"],
        "Note how two Root-to-Node paths give a brute-force way to find LCA (#291) by comparing the last matching prefix element!",
        "Preorder DFS pushes current node, short-circuits `true` on hit, and `pop_back()`s on dead branches.",
        [], [291]
    )

    # #291 Lowest Common Ancestor (LCA) of a Binary Tree
    c291 = INC + """struct TreeNode {
    int data;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int val) : data(val) {}
};

TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    if (!root || root == p || root == q) return root;
    TreeNode* left = lowestCommonAncestor(root->left, p, q);
    TreeNode* right = lowestCommonAncestor(root->right, p, q);
    if (left && right) return root;
    return left ? left : right;
}

int main() {
    TreeNode n3(3), n5(5), n1(1), n6(6), n2(2), n0(0), n8(8);
    n3.left = &n5; n3.right = &n1; n5.left = &n6; n5.right = &n2; n1.left = &n0; n1.right = &n8;
    cout << lowestCommonAncestor(&n3, &n5, &n1)->data << "\\n";
    cout << lowestCommonAncestor(&n3, &n5, &n6)->data << "\\n";
    return 0;
}"""
    std_problem(
        291, "Tree DP & Path Problems", ["Postorder Dual-Target Bubble-Up"],
        "Given a Binary Tree and two nodes `p` and `q` present in the tree, find their **Lowest Common Ancestor (LCA)** (a node can be a descendant of itself).",
        "Root pointer and two node pointers `p`, `q`.", "Pointer to the deepest common ancestor.",
        ["If one node is an ancestor of the other (`p=5, q=6`), returning `root` at `root == p` naturally yields `p` as the LCA when the other side returns `nullptr`!", "Assumes both `p` and `q` actually exist in the tree"],
        "`3 -> (5 -> (6, 2), 1 -> (0, 8))`: `LCA(5, 1) = 3`; `LCA(5, 6) = 5`.",
        ["Postorder DFS bubbles up whichever target (`p` or `q`, or their already-found LCA) was seen in each subtree. The FIRST (deepest) node where BOTH `left != nullptr` and `right != nullptr` splits `p` and `q` across opposite sides — so that node MUST be their LCA!"],
        [ap_obj("a1", "Single-Pass Postorder LCA Bubble-Up (`O(N)`)", "optimal", True, "Return `root` immediately if `!root || root==p || root==q`; recurse left & right; return `root` if both non-null, else the non-null child.",
                "If both `p` and `q` live inside `p`'s subtree, returning `p` early and bubbling it up whenever `right` is `nullptr` automatically returns `p`!",
                ["Base: `if (!root || root == p || root == q) return root;`.", "Recurse `left` and `right`.", "If `left && right` return `root`; else return `left ? left : right`."],
                c291, "3\n5",
                make_trace("p291-d1", "LCA(5, 1) & LCA(5, 6)", ["Call", "left", "right", "Returned"], [
                    ["root=3 (p=5, q=1)", "5", "1", "left && right -> 3"],
                    ["root=3 (p=5, q=6)", "5 (hit base early)", "null", "left only -> 5"],
                ]), "O(N)", "O(H)", "Visits each node at most once without storing two path vectors.", "If `p` or `q` might NOT exist in the tree, you MUST also track `foundP` and `foundQ` flags so returning `p` alone isn't mistaken for LCA!", vis="tree")],
        "Base `if (!root || root==p || root==q) return root;`; after `left` & `right`: if BOTH non-null return `root`, else non-null one!",
        "Find Lowest Common Ancestor (LCA) of two nodes in a general Binary Tree.",
        ["Using this 6-line version without extra validation when `p` or `q` could be missing from the tree (would wrongly return `p`!).", "Using Binary Tree LCA (`O(N)`) on a BST where BST LCA (#313) runs in `O(H)` time / `O(1)` space!"],
        ["One node is ancestor of the other (`LCA(5, 6) = 5`)", "Both in opposite subtrees (`LCA(5, 1) = 3`)"],
        "Always explain WHY early-return on `root == p` STILL works when `q` is nested inside `p` (the other side returns `nullptr`!).",
        "Base `root==p||q`, postorder `(left && right) ? root : (left ? left : right)` in `O(N), O(H)`.",
        [], [290, 313]
    )

    # #292 Maximum Width of a Binary Tree
    c292 = INC + tn_helper + """int widthOfBinaryTree(TreeNode* root) {
    if (!root) return 0;
    long long maxWidth = 0;
    queue<pair<TreeNode*, long long>> q;
    q.push({root, 0});
    while (!q.empty()) {
        int size = (int)q.size();
        long long minIndex = q.front().second;
        long long first = 0, last = 0;
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front().first;
            long long currIndex = q.front().second - minIndex;
            q.pop();
            if (i == 0) first = currIndex;
            if (i == size - 1) last = currIndex;
            if (node->left) q.push({node->left, 2 * currIndex + 1});
            if (node->right) q.push({node->right, 2 * currIndex + 2});
        }
        maxWidth = max(maxWidth, last - first + 1);
    }
    return (int)maxWidth;
}

int main() {
    TreeNode n1(1), n2(3), n3(2), n4(5), n5(3), n6(9);
    n1.left = &n2; n1.right = &n3;
    n2.left = &n4; n2.right = &n5;
    n3.right = &n6;
    cout << widthOfBinaryTree(&n1) << "\\n";
    return 0;
}"""
    std_problem(
        292, "Height & Structural Properties", ["0-Based Heap Indexing with Per-Level Normalization"],
        "Find the **maximum width** of a Binary Tree — the maximum distance (`lastIndex - firstIndex + 1`) between the leftmost and rightmost non-null nodes on any level, counting intervening `null` slots as in a Complete Binary Tree.",
        "Root pointer `TreeNode* root`.", "Maximum integer width across all levels.",
        ["Normalize every node's index at a level by subtracting `minIndex = q.front().second` to prevent `2^depth` exponential overflow!", "Use `long long` (or `unsigned long long`) for `2 * currIndex + 1`!"],
        "Tree `1 -> (3 -> (5, 3), 2 -> right 9)`: bottom level `[5, 3, null, 9]` has indices `0`..`3` -> width = `4`.",
        ["Heap-indexing (`left = 2*idx + 1`, `right = 2*idx + 2`) assigns exact complete-binary-tree coordinates, including invisible `null` gaps between endpoints.",
         "At each level, subtracting `minIndex` shifts the leftmost active node back to `0` so child indices stay small even in a depth-1000 skewed tree!"],
        [ap_obj("a1", "Normalized Heap-Index BFS (`long long`, `O(N)`)", "optimal", True, "Subtract each level's `minIndex` before computing `2*curr + 1` and `2*curr + 2`, updating `last - first + 1`.",
                "Per-level origin-shifting prevents exponential index explosion while measuring exact complete-tree span.",
                ["Push `{root, 0}`.", "Per level: record `minIndex = q.front().second`.", "For each node: `curr = idx - minIndex`; track `first`, `last`; push children `2*curr+1`, `2*curr+2`.", "Update `maxWidth = max(maxWidth, last - first + 1)`."],
                c292, "4",
                make_trace("p292-d1", "1->(3->(5,3), 2->(,9))", ["Level", "Raw Queue", "Normalized curr", "Width"], [
                    [0, "(1,0)", "0", 1],
                    [1, "(3,1), (2,2)", "0, 1", "1-0+1 = 2"],
                    [2, "(5,1), (3,2), (9,4)", "0, 1, 3", "3-0+1 = 4"],
                ]), "O(N)", "O(N)", "Queue stores at most one full level (`<= N/2` nodes).", "Even with normalization, a single wide level spanning width ~2^31 overflows `2 * currIndex + 2` in 32-bit `int` -> MUST use `long long`!", stl=["queue"], vis="tree")],
        "Normalize each BFS level with `curr = raw - minIndex` AND use `long long` for `2 * curr + 1`!",
        "Maximum width of a Binary Tree counting null gaps.",
        ["Using 32-bit `int` for `currIndex` and `2 * currIndex + 1` (as written in the PDF!) -> signed overflow UB when level span nears 2^30! Always use `long long`."],
        ["Skewed single-node-per-level tree of depth 3000 -> width `1`, never overflows because `minIndex` resets every level to `0`!"],
        "Explain WHY normalization BEFORE doubling prevents 2^1000 overflow, and why `long long` still covers 32-bit near-max spreads.",
        "Normalized BFS `(idx - minIdx)` in `long long`: update `last - first + 1` and push `2*curr+1, 2*curr+2`.",
        ["Promoted `currIndex` and `minIndex` from 32-bit `int` (PDF signed overflow bug on `2 * currIndex + 1` near 2^30) to `long long` cleanly."], [270, 274]
    )

    # #293 Check for Children Sum Property in a Binary Tree
    c293 = INC + tn_helper + """void changeTree(TreeNode* root) {
    if (!root) return;
    int child = 0;
    if (root->left) child += root->left->val;
    if (root->right) child += root->right->val;
    if (child >= root->val) {
        root->val = child;
    } else {
        if (root->left) root->left->val = root->val;
        else if (root->right) root->right->val = root->val;
    }
    changeTree(root->left);
    changeTree(root->right);
    int tot = 0;
    if (root->left) tot += root->left->val;
    if (root->right) tot += root->right->val;
    if (root->left || root->right) root->val = tot;
}

void inorder(const TreeNode* root, vector<int>& out) {
    if (!root) return;
    inorder(root->left, out);
    out.push_back(root->val);
    inorder(root->right, out);
}

int main() {
    TreeNode n50(50), n7(7), n2(2), n3(3), n5(5), n1(1), n30(30);
    n50.left = &n7; n50.right = &n2;
    n7.left = &n3; n7.right = &n5;
    n2.left = &n1; n2.right = &n30;
    changeTree(&n50);
    vector<int> out;
    inorder(&n50, out);
    for (size_t i = 0; i < out.size(); i++) cout << (i ? " " : "") << out[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        293, "Tree DP & Path Problems", ["Top-Down Push + Bottom-Up Pull Transformation"],
        "Convert a Binary Tree in-place (increment-only, never decrementing any node and preserving structure) so every non-leaf node satisfies the **Children Sum Property**: `node->val == left->val + right->val`.",
        "Root pointer `TreeNode* root`.", "In-place modified tree (verified by inorder sequence).",
        ["Only INCREMENTS allowed — NEVER decrease a node's value!", "Must maintain original tree pointers/shape"],
        "`50 -> (7 -> (3, 5), 2 -> (1, 30))`: pushes `50` down to left child `7`, recurses so `3->50, 5->50, 1->30, 30->30`, final tree root = `100 + 60`? Wait: `7` becomes `50 -> 50+50=100`, `2` becomes `31 -> 31+30=61`? Trace: `n7` pushed `50`, `n3` became `50`, `n5` untouched -> `50+5=55`? Actually only left child updated (`50+5=55`) OR `55` pulled up! Wait let's trace carefully: at `50`, `child=9 < 50`, so `n7` becomes `50`. At `n7=50`, `child=8 < 50`, `n3` becomes `50`. On unwind at `n7`: `tot = 50 + 5 = 55 -> n7 = 55`! At `n2=2`: `child=31 >= 2 -> n2=31`. On unwind at `n50`: `55 + 31 = 86`! Inorder: `50 55 5 86 1 31 30`!",
        ["If we only recurse bottom-up, a small child pair summing to `< root->val` would force decreasing `root` — illegal!",
         "Fix by boosting BEFORE descending: if `child < root->val`, raise a child up to `root->val` (preventing shortfall during unwind); otherwise lift `root->val = child`. After left & right children satisfy the property bottom-up, `left + right >= root->val` is GUARANTEED, so setting `root->val = tot` never decreases any node!"],
        [ap_obj("a1", "Preorder Push-Down + Postorder Sum Pull (`O(N)`)", "optimal", True, "Push `root->val` down if `child < root->val`, recurse left & right, then set non-leaf `root->val = left + right`.",
                "Preorder inflation guarantees `tot >= root->val` on postorder return, ensuring monotonic non-decreasing updates everywhere.",
                ["Sum existing children into `child`.", "If `child >= root->val`, `root->val = child`; else copy `root->val` into `left` (if present, else `right`).", "Recurse left and right.", "Recompute `tot` of children; if internal (`left || right`), set `root->val = tot`."],
                c293, "50 55 5 86 1 31 30",
                make_trace("p293-d1", "50->(7->(3,5), 2->(1,30))", ["Node", "Preorder Boost", "Postorder Pull"], [
                    [50, "child=9 < 50 -> left(7):=50", "waits"],
                    ["7->50", "child=8 < 50 -> left(3):=50", "50+5 = 55 (7->55)"],
                    [2, "child=31 >= 2 -> 2:=31", "1+30 = 31"],
                    ["50", "returns up", "55+31 = 86 (root:=86)"],
                ]), "O(N)", "O(H)", "Visits every node once with recursion stack height H.", "Assumes node sums fit inside 32-bit `int` (promote to `long long` if values ~ 10^9).", vis="tree")],
        "Preorder: if `child < val` boost a child to `val`; Postorder: if non-leaf set `val = tot` (`>= val` guaranteed!).",
        "Make tree satisfy Children Sum Property without decreasing any node.",
        ["Updating leaf nodes during postorder `root->val = tot` (`0`) — leaves MUST keep their value (`if (root->left || root->right)`)!"],
        ["Single-child internal node -> sets `root->val = that child->val`", "Leaf node -> `if (left || right)` protects leaf from zeroing"],
        "Always prove WHY the preorder boost guarantees we NEVER decrement during postorder `root->val = tot`!",
        "Preorder push-down on deficit, recurse, postorder `val = left + right` for non-leaves in `O(N)`.",
        [], [278, 281]
    )

    # #294 Print all Nodes at a Distance of K in a Binary Tree
    c294 = INC + tn_helper + """void buildParent(TreeNode* root, unordered_map<TreeNode*, TreeNode*>& parentMap) {
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        if (node->left) {
            parentMap[node->left] = node;
            q.push(node->left);
        }
        if (node->right) {
            parentMap[node->right] = node;
            q.push(node->right);
        }
    }
}

vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
    if (!root || !target || k < 0) return {};
    unordered_map<TreeNode*, TreeNode*> parentMap;
    buildParent(root, parentMap);
    queue<TreeNode*> q;
    unordered_set<TreeNode*> visited;
    q.push(target);
    visited.insert(target);
    int level = 0;
    while (!q.empty()) {
        int size = (int)q.size();
        if (level == k) break;
        level++;
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front();
            q.pop();
            if (node->left && !visited.count(node->left)) {
                visited.insert(node->left);
                q.push(node->left);
            }
            if (node->right && !visited.count(node->right)) {
                visited.insert(node->right);
                q.push(node->right);
            }
            if (parentMap.count(node) && !visited.count(parentMap[node])) {
                visited.insert(parentMap[node]);
                q.push(parentMap[node]);
            }
        }
    }
    vector<int> ans;
    while (!q.empty()) {
        ans.push_back(q.front()->val);
        q.pop();
    }
    return ans;
}

int main() {
    TreeNode n3(3), n5(5), n1(1), n6(6), n2(2), n7(7), n4(4), n0(0), n8(8);
    n3.left = &n5; n3.right = &n1; n5.left = &n6; n5.right = &n2;
    n2.left = &n7; n2.right = &n4; n1.left = &n0; n1.right = &n8;
    auto res = distanceK(&n3, &n5, 2);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        294, "Parent-Pointer Graph BFS", ["Parent Map + Undirected Radial BFS"],
        "Given a Binary Tree, a `target` node, and an integer `k`, return all node values whose shortest edge distance from `target` (upward OR downward) is exactly `k`.",
        "Root pointer, `target` pointer, and non-negative integer `k`.", "Vector of values at distance `k`.",
        ["Binary tree nodes have NO `parent` pointer -> record `parentMap[child] = node` first", "Check `if (level == k) break;` BEFORE expanding so `k == 0` returns `{target->val}` cleanly"],
        "`[3,5,1,6,2,0,8,null,null,7,4]`, `target=5, k=2`: distance-1 `{6,2,3}` -> distance-2 `{7,4,1}`.",
        ["Parent links turn a rooted binary tree into an undirected 3-neighbor graph (`left`, `right`, `parent`). Running radial BFS from `target` with a `visited` set and stopping at `level == k` leaves exact distance-`k` nodes sitting in the queue!"],
        [ap_obj("a1", "Parent-Pointer BFS + K-Hop Expansion (`O(N)`)", "optimal", True, "Populate `parentMap[child] = parent` via BFS, then run 3-way (`left`, `right`, `parent`) BFS from `target` until `level == k`.",
                "Radial BFS explores nodes strictly in non-decreasing hop distance from `target` without revisiting.",
                ["Build `parentMap` with one BFS over `root`.", "Start second BFS queue at `{target}`, `visited.insert(target)`.", "While `level < k`: expand one full frontier (`left`, `right`, `parent`).", "Dump remaining queue contents as answer."],
                c294, "7 4 1",
                make_trace("p294-d1", "target=5, k=2", ["Dist level", "Frontier Queue", "Action"], [
                    [0, "[5]", "0 < 2 -> push 6, 2, 3"],
                    [1, "[6, 2, 3]", "1 < 2 -> push 7, 4 (from 2) & 1 (from 3)"],
                    [2, "[7, 4, 1]", "level == 2 -> STOP & emit!"],
                ]), "O(N)", "O(N)", "Two linear BFS passes; hash map/set + queue hold <= N pointers.", "An `O(H)`-extra-space DFS exists by returning distance-to-target up the recursion stack cleanly.", stl=["unordered_map", "unordered_set", "queue"], vis="tree")],
        "Two BFS passes: (1) map `parentMap[child] = parent`; (2) 3-way BFS (`left`, `right`, `parent`) from `target` stopping at `level == k`.",
        "All nodes at exact distance K from a given target node.",
        ["Checking `level == k` AFTER popping nodes instead of AT the start of each level -> off-by-one distance `k+1` or broken `k == 0`!", "Forgetting `visited` set — bounces endlessly back and forth between child and parent!"],
        ["k == 0 -> immediately returns `[target->val]`", "k > maxDistance -> queue empties early and returns `{}`"],
        "Mention why hashing `TreeNode*` pointers (rather than `node->val`) works even if node values are NOT unique!",
        "Parent-map BFS + 3-neighbor (`left/right/parent`) visited BFS stopping at `level == k` in `O(N)`.",
        [], [295]
    )

    # #295 Minimum Time Taken to Burn the Binary Tree from a Node
    c295 = INC + tn_helper + """void buildParent(TreeNode* root, int target, unordered_map<TreeNode*, TreeNode*>& parent, TreeNode*& start) {
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* cur = q.front();
        q.pop();
        if (cur->val == target) start = cur;
        if (cur->left) { parent[cur->left] = cur; q.push(cur->left); }
        if (cur->right) { parent[cur->right] = cur; q.push(cur->right); }
    }
}

int minTime(TreeNode* root, int target) {
    if (!root) return 0;
    unordered_map<TreeNode*, TreeNode*> parent;
    TreeNode* start = nullptr;
    buildParent(root, target, parent, start);
    if (!start) return 0;
    queue<TreeNode*> q;
    unordered_set<TreeNode*> visited;
    q.push(start);
    visited.insert(start);
    int time = 0;
    while (!q.empty()) {
        int size = (int)q.size();
        bool spread = false;
        for (int i = 0; i < size; i++) {
            TreeNode* node = q.front();
            q.pop();
            for (TreeNode* nbr : {node->left, node->right, parent[node]}) {
                if (nbr && !visited.count(nbr)) {
                    visited.insert(nbr);
                    q.push(nbr);
                    spread = true;
                }
            }
        }
        if (spread) time++;
    }
    return time;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6), n7(7);
    n1.left = &n2; n1.right = &n3; n2.left = &n4;
    n3.left = &n5; n3.right = &n6; n4.right = &n7;
    cout << minTime(&n1, 1) << "\\n";
    cout << minTime(&n1, 7) << "\\n";
    return 0;
}"""
    std_problem(
        295, "Parent-Pointer Graph BFS", ["Multi-Directional Burn BFS Timer"],
        "Given a Binary Tree and a `target` node value set on fire at `t = 0`, fire spreads in `1` second to every adjacent `left`, `right`, and `parent` node. Return the **minimum time** to burn the entire tree.",
        "Root pointer `TreeNode* root` and integer `target`.", "Minimum integer seconds to ignite all nodes.",
        ["Increment `time` ONLY if at least one unburned neighbor catches fire (`if (spread) time++`) — otherwise the final leaf level adds an extra phantom second!"],
        "Tree `1 -> (2 -> left 4 -> right 7, 3 -> (5, 6))`: from `1` takes `3`s; from leaf `7` (`7->4->2->1->3->5,6`) takes `5`s.",
        ["Exact twin of Distance-K (#294): locate `start` while mapping `parent[child] = parent`, then fire a multi-directional BFS from `start`. Each wave where `spread == true` increments the burn clock by 1 second."],
        [ap_obj("a1", "Parent Map + `spread`-Guarded Radial BFS (`O(N)`)", "optimal", True, "Map parent pointers & find `start`, then run 3-way BFS (`left`, `right`, `parent`), incrementing `time` only when new nodes ignite.",
                "Maximum BFS radius from `start` equals the exact shortest burn duration.",
                ["BFS over `root` to build `parent` map and locate `start`.", "Push `start` into queue + `visited`.", "Each level: push unvisited `{left, right, parent}` setting `spread = true`; increment `time` iff `spread`."],
                c295, "3\n5",
                make_trace("p295-d1", "Burn from leaf 7", ["Second", "Newly Burned", "time"], [
                    [0, "7", 0], [1, "4", 1], [2, "2", 2], [3, "1", 3], [4, "3", 4], [5, "5, 6 -> next wave none!", "5"],
                ]), "O(N)", "O(N)", "Two O(N) passes using `TreeNode*` pointer maps.", "Source built an adjacency list keyed by `node->val` (breaks if values repeat and assumes `target` exists); mapping `TreeNode*` handles arbitrary node values safely!", stl=["unordered_map", "unordered_set", "queue"], vis="tree")],
        "Same Parent-Map BFS as #294, incrementing `time` ONLY `if (spread)` so the final already-burned frontier doesn't overcount by 1!",
        "Minimum time to burn Binary Tree from a node.",
        ["Unconditionally doing `time++` after the loop ends -> always off by `+1`!", "Building adjacency graph on `node->val` instead of `TreeNode*` fails whenever tree allows duplicate integers."],
        ["Single node tree -> `spread` is false -> returns `0` seconds", "Burning from leaf `7` takes longer (`5`s) than from root (`3`s)"],
        "Use `for (TreeNode* nbr : {node->left, node->right, parent[node]})` in C++ interviews — clean, zero duplication!",
        "Parent-Map BFS from `start` using `spread` flag to avoid +1 off-by-one on last wave (`O(N)`).",
        ["Switched PDF's value-indexed graph `unordered_map<int, vector<int>>` to `TreeNode*` parent map + pointer `visited` set (supports duplicate values safely & added leaf burn test)."], [294]
    )

    # #296 Count Number of Nodes in a Binary Tree (Complete Binary Tree)
    c296_1 = INC + tn_helper + """void countDfs(const TreeNode* root, int& count) {
    if (!root) return;
    count++;
    countDfs(root->left, count);
    countDfs(root->right, count);
}

int countNodesBrute(const TreeNode* root) {
    int count = 0;
    countDfs(root, count);
    return count;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n3.left = &n6;
    cout << countNodesBrute(&n1) << "\\n";
    return 0;
}"""
    c296_2 = INC + tn_helper + """int leftHeight(const TreeNode* node) {
    int h = 0;
    while (node) { h++; node = node->left; }
    return h;
}

int rightHeight(const TreeNode* node) {
    int h = 0;
    while (node) { h++; node = node->right; }
    return h;
}

int countNodes(const TreeNode* root) {
    if (!root) return 0;
    int lh = leftHeight(root);
    int rh = rightHeight(root);
    if (lh == rh) return (int)((1ULL << lh) - 1);
    return 1 + countNodes(root->left) + countNodes(root->right);
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n3.left = &n6;
    cout << countNodes(&n1) << "\\n";
    return 0;
}"""
    std_problem(
        296, "Height & Structural Properties", ["Complete Tree Perfect-Subtree Shortcut (`(log N)^2`)"],
        "Given the root of a **Complete Binary Tree**, count the total number of nodes in strictly **less than `O(N)`** time.",
        "Root pointer `TreeNode* root` to a Complete Binary Tree.", "Total integer node count.",
        ["At any node in a Complete Binary Tree, AT LEAST ONE of `left` or `right` subtree MUST be a Perfect Binary Tree where `lh == rh`!", "When `lh == rh`, skip recursion and return `(1ULL << lh) - 1` (`2^h - 1`) in `O(1)`!"],
        "Complete tree `[1, 2, 3, 4, 5, 6]`: at `1`, `lh=3, rh=2` (mismatch -> split); at `2`, `lh=2 == rh=2` (`3` nodes via `2^2 - 1`); at `3`, `lh=2, rh=1` -> `1 + 3 + (1 + 1 + 0) = 6`.",
        ["Every Complete Binary Tree subtree splits into at least one Perfect subtree (`lh == rh`) plus one smaller Complete subtree (`T(n) = T(n/2) + O(log n)`).",
         "Computing leftmost spine height `lh` and rightmost spine height `rh` at each node lets us prune entire perfect halves in `O((log N)^2)` total time!"],
        [
            ap_obj("a1", "Full Tree DFS Count (`O(N)`)", "brute", True, "Traverse all nodes incrementing a counter.",
                   "Works on arbitrary binary trees but ignores Complete property.", ["Preorder `count++`."],
                   c296_1, "6", make_trace("p296-a1-d1", "[1..6]", ["Visited", "count"], [["1..6", 6]]),
                   "O(N)", "O(H)", "Visits every node.", "Does not achieve sublinear `O((log N)^2)` time required by LeetCode 222.", vis="tree"),
            ap_obj("a2", "Left/Right Spine Height Shortcut (`O((log N)^2)`)", "optimal", True, "Compare leftmost depth `lh` and rightmost depth `rh`: if equal return `2^lh - 1`; else recurse `1 + count(left) + count(right)`.",
                   "In a Complete tree, if `lh == rh`, all levels are 100% full; if `lh != rh`, one side is STILL perfect so at most `O(log N)` recursive calls occur!",
                   ["Compute `lh` following `node->left`, `rh` following `node->right`.", "If `lh == rh` return `(1ULL << lh) - 1`.", "Else return `1 + countNodes(root->left) + countNodes(root->right)`."],
                   c296_2, "6",
                   make_trace("p296-a2-d1", "[1,2,3,4,5,6]", ["Subtree Root", "lh", "rh", "Result"], [
                       [2, 2, 2, "lh==rh -> (2^2 - 1) = 3 (pruned!)"],
                       [3, 2, 1, "1 + 1 (node 6) + 0 = 2"],
                       [1, 3, 2, "1 + 3 + 2 = 6"],
                   ]), "O((log N)^2)", "O(log N)", "At most `O(log N)` levels deep; each call spends `O(log N)` computing spine heights.", "Assumes input is a valid Complete Binary Tree; uses `(1ULL << lh) - 1` to avoid signed shift UB at `lh == 31`.", vis="tree")],
        "Compare `lh` (all-left) vs `rh` (all-right): `lh == rh` -> `(1ULL << lh) - 1` immediately; at most ONE half recurses -> `O((log N)^2)`!",
        "Count nodes in Complete Binary Tree faster than O(N).",
        ["Running this on a NON-complete tree — `lh == rh` ONLY implies full subtree in a Complete Binary Tree!", "Note PDF problem 295 & 296 both carried label `26.`."],
        ["Null root -> `0`", "Single node -> `lh = rh = 1 -> 1`"],
        "Always prove WHY one side always matches `lh == rh` (the incomplete gap sits strictly in EITHER left OR right half!).",
        "`lh == rh ? (1ULL << lh) - 1 : 1 + count(L) + count(R)` -> `O((log N)^2)`.",
        ["Used `(1ULL << lh) - 1` instead of `(1 << lh) - 1` to avoid signed 32-bit left-shift UB when `lh == 31`."], [270, 278]
    )

    # #297 Requirements needed to construct a Unique Binary Tree (Theory)
    c297 = INC + """// 1 = Preorder, 2 = Inorder, 3 = Postorder
bool isUniqueTreePossible(int a, int b) {
    if (a == b) return false; // Must be two distinct traversals
    bool validPair = (a >= 1 && a <= 3) && (b >= 1 && b <= 3);
    return validPair && (a == 2 || b == 2); // One must be Inorder (2)
}

int main() {
    cout << boolalpha << isUniqueTreePossible(1, 2) << "\\n"; // Pre + In -> true
    cout << boolalpha << isUniqueTreePossible(2, 3) << "\\n"; // In + Post -> true
    cout << boolalpha << isUniqueTreePossible(1, 3) << "\\n"; // Pre + Post -> false
    return 0;
}"""
    std_problem(
        297, "Tree Construction & Serialization", ["Inorder Root-Split Uniqueness Rule"],
        "Given two distinct Binary Tree traversal types encoded as `1` (Preorder), `2` (Inorder), `3` (Postorder), determine whether they uniquely determine a Binary Tree (`O(1)` theory check).",
        "Two integers `a`, `b` in `{1, 2, 3}`.", "`true` if unique tree guaranteed, `false` otherwise.",
        ["Requires **Inorder (`2`)** combined with either **Preorder (`1`)** or **Postorder (`3`)**", "Assuming distinct node values (note even Pre + In requires unique node values!)"],
        "`(1, 2) -> true`; `(2, 3) -> true`; `(1, 3) -> false`.",
        ["**Preorder** identifies the root first, and **Postorder** identifies the root last — ONLY **Inorder** separates which nodes belong to the *left* subtree vs the *right* subtree once the root is known!",
         "Without Inorder (`Pre + Post`), a single child could be EITHER a left child OR a right child (`1->left 2` and `1->right 2` have identical Pre=`[1,2]` and Post=`[2,1]`)."],
        [ap_obj("a1", "Inorder Presence Predicate (`O(1)`)", "optimal", True, "Verify `a != b` and at least one of `{a, b}` equals `2` (Inorder).",
                "Without Inorder, single-child subtrees cannot distinguish left from right.",
                ["Check `a != b` and values in `[1, 3]`.", "Return `a == 2 || b == 2`."],
                c297, "true\ntrue\nfalse",
                make_trace("p297-d1", "Traversal Pair Table", ["Pair", "Unique?", "Why"], [
                    ["Pre (1) + In (2)", "Yes", "Pre picks root; In splits left/right (#298)"],
                    ["In (2) + Post (3)", "Yes", "Post picks root; In splits left/right (#299)"],
                    ["Pre (1) + Post (3)", "No", "Root->L(2) vs Root->R(2) share Pre=[1,2] & Post=[2,1]"],
                ]), "O(1)", "O(1)", "Constant comparison.", "Unique construction from Inorder+Preorder/Postorder ALSO assumes all node values are distinct (duplicate values create ambiguity!).", vis="tree")],
        "A unique Binary Tree requires **Inorder (`2`)** + either Preorder (`1`) or Postorder (`3`) (and distinct node values!).",
        "Check whether two traversals uniquely construct a Binary Tree.",
        ["Accepting `(2, 2)` (Inorder + Inorder!) if you only write `a == 2 || b == 2` without `a != b`!"],
        ["(1, 3) -> false", "(2, 2) -> false"],
        "Always give the 2-node counterexample (`1->left 2` vs `1->right 2`) when explaining why Preorder + Postorder isn't unique!",
        "Check `a != b && (a == 2 || b == 2)` in `O(1)`: Inorder is mandatory to split left vs right.",
        ["Added `a != b` and range `[1..3]` validation on top of PDF's `a == 2 || b == 2` check, and added runnable `main()` verification."], [298, 299], kind="theory"
    )

    # #298 Construct Binary Tree from Inorder and Preorder Traversal
    c298 = INC + tn_helper + """TreeNode* build(const vector<int>& preorder, int preStart, int preEnd,
                const vector<int>& inorder, int inStart, int inEnd,
                unordered_map<int, int>& inMap) {
    if (preStart > preEnd || inStart > inEnd) return nullptr;
    TreeNode* root = new TreeNode(preorder[preStart]);
    int inRoot = inMap[root->val];
    int leftSize = inRoot - inStart;
    root->left = build(preorder, preStart + 1, preStart + leftSize,
                       inorder, inStart, inRoot - 1, inMap);
    root->right = build(preorder, preStart + leftSize + 1, preEnd,
                        inorder, inRoot + 1, inEnd, inMap);
    return root;
}

TreeNode* buildTree(const vector<int>& preorder, const vector<int>& inorder) {
    unordered_map<int, int> inMap;
    for (int i = 0; i < (int)inorder.size(); i++) inMap[inorder[i]] = i;
    return build(preorder, 0, (int)preorder.size() - 1,
                 inorder, 0, (int)inorder.size() - 1, inMap);
}

void printInorder(const TreeNode* r) { if (!r) return; printInorder(r->left); cout << r->val << " "; printInorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = buildTree({3, 9, 20, 15, 7}, {9, 3, 15, 20, 7});
    printInorder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    std_problem(
        298, "Tree Construction & Serialization", ["Index-Range Split + Hashmap Inorder Lookup"],
        "Given unique integer arrays `preorder` and `inorder` of a Binary Tree, reconstruct and return its root.",
        "`preorder` and `inorder` arrays.", "Reconstructed Binary Tree root.",
        ["Hash `inorder[i] -> i` beforehand for `O(1)` root splits (`O(N)` total instead of `O(N^2)`)", "Use `[start..end]` slice bounds rather than copying subarrays"],
        "`preorder = [3, 9, 20, 15, 7]`, `inorder = [9, 3, 15, 20, 7]` -> Inorder verification `9 3 15 20 7 `.",
        ["`preorder[preStart]` is ALWAYS the root of the current subtree. Looking up its index `inRoot` in `inorder` gives `leftSize = inRoot - inStart` — cleanly partitioning both `preorder` and `inorder` ranges in `O(1)` per node!"],
        [ap_obj("a1", "Index-Bounded Divide & Conquer + Inorder Map (`O(N)`)", "optimal", True, "Take `preorder[preStart]` as root, compute `leftSize = inMap[val] - inStart`, recurse left and right bounds.",
                "Passing index bounds avoids `O(N^2)` slice copies while hashmap lookup avoids `O(N^2)` linear search.",
                ["Populate `inMap[inorder[i]] = i`.", "Base: `preStart > preEnd || inStart > inEnd -> nullptr`.", "Create `root = preorder[preStart]`, `leftSize = inMap[root->val] - inStart`.", "Recurse left: `pre[preStart+1 .. preStart+leftSize]`, `in[inStart .. inRoot-1]`.", "Recurse right: remaining ranges."],
                c298, "9 3 15 20 7 ",
                make_trace("p298-d1", "pre=[3,9,20,15,7], in=[9,3,15,20,7]", ["Root (preStart)", "inRoot / leftSize", "Left Bounds / Right Bounds"], [
                    ["3 (pre[0])", "inRoot=1, leftSize=1", "pre[1..1] / pre[2..4]"],
                    ["9 & 20", "0 & 1", "leaves -> 15, 7"],
                ]), "O(N)", "O(N)", "Each node built once in O(1); `unordered_map` + recursion take O(N) total (PDF used `map` which is O(N log N)).", "Requires distinct values so `inMap[val]` is unambiguous.", stl=["unordered_map"], vis="tree")],
        "`root = preorder[preStart]`, `leftSize = inMap[val] - inStart`: left gets `[preStart+1 .. preStart+leftSize]`, right gets `[preStart+leftSize+1 .. preEnd]`.",
        "Build Binary Tree from Preorder + Inorder.",
        ["Off-by-one on right child preorder start (`preStart + leftSize + 1`, NOT `preStart + leftSize`)!", "Using `inRoot` directly instead of `leftSize = inRoot - inStart` as an offset from `preStart` (fails in every right subtree!)."],
        ["Empty arrays -> `nullptr`", "Completely left-skewed or right-skewed tree"],
        "Switching `map` to `unordered_map` gives true `O(N)` expected time instead of `O(N log N)`!",
        "`preorder[preStart]` is root; `leftSize = inMap[val] - inStart` partitions both index ranges cleanly in `O(N)`.",
        ["Used `unordered_map` for true `O(N)` lookup instead of PDF's `O(log N)` `std::map`, plus `deleteTree` cleanup."], [297, 299]
    )

    # #299 Construct Binary Tree from Inorder and Postorder Traversal
    c299 = INC + tn_helper + """TreeNode* build(const vector<int>& inorder, int inStart, int inEnd,
                const vector<int>& postorder, int postStart, int postEnd,
                unordered_map<int, int>& inMap) {
    if (inStart > inEnd || postStart > postEnd) return nullptr;
    TreeNode* root = new TreeNode(postorder[postEnd]);
    int inRoot = inMap[root->val];
    int leftSize = inRoot - inStart;
    root->left = build(inorder, inStart, inRoot - 1,
                       postorder, postStart, postStart + leftSize - 1, inMap);
    root->right = build(inorder, inRoot + 1, inEnd,
                        postorder, postStart + leftSize, postEnd - 1, inMap);
    return root;
}

TreeNode* buildTree(const vector<int>& inorder, const vector<int>& postorder) {
    unordered_map<int, int> inMap;
    for (int i = 0; i < (int)inorder.size(); i++) inMap[inorder[i]] = i;
    return build(inorder, 0, (int)inorder.size() - 1,
                 postorder, 0, (int)postorder.size() - 1, inMap);
}

void printInorder(const TreeNode* r) { if (!r) return; printInorder(r->left); cout << r->val << " "; printInorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = buildTree({40, 20, 50, 10, 60, 30}, {40, 50, 20, 60, 30, 10});
    printInorder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    std_problem(
        299, "Tree Construction & Serialization", ["Postorder Tail-Root + Hashmap Split"],
        "Given unique integer arrays `inorder` and `postorder` of a Binary Tree, reconstruct and return its root.",
        "`inorder` and `postorder` arrays.", "Reconstructed Binary Tree root.",
        ["Last element `postorder[postEnd]` is ALWAYS the root", "Right subtree occupies `[postStart + leftSize .. postEnd - 1]` right before `postEnd`"],
        "`in = [40, 20, 50, 10, 60, 30]`, `post = [40, 50, 20, 60, 30, 10]` -> root `10`, left size `3` (`40, 50, 20`), right (`60, 30`).",
        ["Exact mirror of #298: instead of pulling root from the **front** of `preorder`, pull it from the **back** (`postorder[postEnd]`) of `postorder`!",
         "`leftSize = inRoot - inStart` slices left into `post[postStart .. postStart + leftSize - 1]` and right into `post[postStart + leftSize .. postEnd - 1]` cleanly."],
        [ap_obj("a1", "Index-Bounded Divide & Conquer from Postorder Tail (`O(N)`)", "optimal", True, "Root = `postorder[postEnd]`; split `leftSize` elements at start of `post` range for left child and remainder before `postEnd` for right.",
                "Every node created once in `O(1)` via hashmap lookup and index bounds.",
                ["Hash `inorder[i] -> i`.", "Create `root = postorder[postEnd]`.", "`leftSize = inMap[root->val] - inStart`.", "Recurse left (`postStart .. postStart + leftSize - 1`) & right (`postStart + leftSize .. postEnd - 1`)."],
                c299, "40 20 50 10 60 30 ",
                make_trace("p299-d1", "in=[40,20,50,10,60,30], post=[40,50,20,60,30,10]", ["Root (postEnd)", "leftSize", "Left Post / Right Post"], [
                    ["10 (post[5])", "3 - 0 = 3", "post[0..2] (40,50,20) / post[3..4] (60,30)"],
                ]), "O(N)", "O(N)", "Hashmap gives O(1) root splits per node.", "Unique node values required for `inMap`.", stl=["unordered_map"], vis="tree")],
        "Root = `postorder[postEnd]`, `leftSize = inMap[val] - inStart`: left takes `[postStart .. postStart + leftSize - 1]`, right takes `[postStart + leftSize .. postEnd - 1]`!",
        "Build Binary Tree from Inorder + Postorder.",
        ["Including `postEnd` in the right subtree range (infinite recursion on root!) — always end right subtree at `postEnd - 1`!"],
        ["Empty input -> `nullptr`"],
        "Put #298 and #299 index formulas side-by-side to never flip `leftSize - 1`!",
        "Root = `postorder[postEnd]`, left takes `leftSize` prefix of postorder, right takes remaining `[..postEnd-1]` in `O(N)`.",
        ["Upgraded `map` to `unordered_map` for true `O(N)` time and added `deleteTree` cleanup."], [297, 298]
    )

    # #300 Serialize And Deserialize a Binary Tree
    c300 = INC + tn_helper + """string serialize(TreeNode* root) {
    if (!root) return "";
    string s;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        if (!node) {
            s += "#,";
        } else {
            s += to_string(node->val) + ",";
            q.push(node->left);
            q.push(node->right);
        }
    }
    return s;
}

TreeNode* deserialize(const string& data) {
    if (data.empty()) return nullptr;
    stringstream ss(data);
    string str;
    getline(ss, str, ',');
    TreeNode* root = new TreeNode(stoi(str));
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* node = q.front();
        q.pop();
        if (getline(ss, str, ',') && str != "#") {
            node->left = new TreeNode(stoi(str));
            q.push(node->left);
        }
        if (getline(ss, str, ',') && str != "#") {
            node->right = new TreeNode(stoi(str));
            q.push(node->right);
        }
    }
    return root;
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5);
    n1.left = &n2; n1.right = &n3; n3.left = &n4; n3.right = &n5;
    string s = serialize(&n1);
    cout << s << "\\n";
    TreeNode* rebuilt = deserialize(s);
    inorder(rebuilt);
    cout << "\\n";
    deleteTree(rebuilt);
    return 0;
}"""
    std_problem(
        300, "Tree Construction & Serialization", ["BFS Level-Order `#`-Null Codec"],
        "Implement `serialize(root)` converting a Binary Tree into a `string` and `deserialize(data)` reconstructing the exact same Binary Tree structure (works even with duplicate or negative values).",
        "Root pointer `TreeNode* root` and serialized comma-separated string.", "Encoded string and identical reconstructed Binary Tree.",
        ["Must preserve exact structure even with duplicate or negative numbers (use explicit `#` null markers + `,` delimiter!)"],
        "Tree `1 -> (2, 3 -> (4, 5))` serializes to `1,2,3,#,#,4,5,#,#,#,#,` and deserializes back with Inorder `2 1 4 3 5 `.",
        ["Because `#` marks every `nullptr` left/right child explicitly, Level Order BFS visits every slot in exact alignment during BOTH encoding and decoding — no Inorder array or unique values needed!"],
        [ap_obj("a1", "Level-Order BFS Codec with `#` Null Sentinels (`O(N)`)", "optimal", True, "Enqueue `nullptr` children during BFS serialize (`#,`), then reconstruct level-by-level reading comma tokens in `deserialize`.",
                "Explicit null markers uniquely fix topology regardless of duplicate node values.",
                ["`serialize`: BFS pushing `node->left` and `node->right` even if null; emit `#` for null else `val,`.", "`deserialize`: read root token, push root; for each popped non-null node, read next 2 tokens for `left` and `right` and enqueue created children."],
                c300, "1,2,3,#,#,4,5,#,#,#,#,\n2 1 4 3 5 ",
                make_trace("p300-d1", "1->(2, 3->(4,5))", ["Queue Pop", "Left Token", "Right Token", "Output Stream"], [
                    [1, "2 (push 2)", "3 (push 3)", "1,2,3,"],
                    ["2 / 3", "# / 4", "# / 5", "1,2,3,#,#,4,5,"],
                    ["4 / 5", "# / #", "# / #", "1,2,3,#,#,4,5,#,#,#,#,"],
                ]), "O(N)", "O(N)", "Each node & null slot (`<= 2N+1` total tokens) processed once.", "Ensure `getline(ss, str, ',')` succeeds safely before `stoi` in case of truncated input.", stl=["queue", "string"], vis="tree")],
        "BFS enqueue `left` and `right` unconditionally (`#,` for null) -> `deserialize` reads exact pairs per popped node in `O(N)`.",
        "Serialize and deserialize an arbitrary Binary Tree.",
        ["Skipping `nullptr` children during BFS (loses structure!) or forgetting `,` separator around multi-digit/negative numbers (`-12`)."],
        ["Empty tree `nullptr` <-> empty string `\"\"`", "Negative numbers `-10` handled automatically by `to_string` + `stoi` + comma delimiter"],
        "Mention why Preorder `#` codec works equally well recursively and avoids queue overhead.",
        "BFS level codec emitting `val,` and `#,` preserves arbitrary/duplicate tree shapes in `O(N)`.",
        ["Added `getline(...)` return guards before comparing `str != \"#\"` + `deleteTree` cleanup."], [298, 299]
    )

    # #301 Morris Preorder Traversal of a Binary Tree
    c301 = INC + tn_helper + """vector<int> getPreorder(TreeNode* root) {
    vector<int> preorder;
    TreeNode* cur = root;
    while (cur != nullptr) {
        if (cur->left == nullptr) {
            preorder.push_back(cur->val);
            cur = cur->right;
        } else {
            TreeNode* prev = cur->left;
            while (prev->right && prev->right != cur) {
                prev = prev->right;
            }
            if (prev->right == nullptr) {
                preorder.push_back(cur->val); // Preorder: visit BEFORE descending left
                prev->right = cur;
                cur = cur->left;
            } else {
                prev->right = nullptr;
                cur = cur->right;
            }
        }
    }
    return preorder;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n5.right = &n6;
    auto res = getPreorder(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        301, "Morris O(1) Threaded Traversals", ["Morris Preorder Threaded Links"],
        "Perform **Preorder Traversal** (`Root -> Left -> Right`) in **`O(1)` auxiliary space** (no recursion, no explicit stack) by temporarily threading each inorder predecessor back to `cur` and restoring the tree afterward.",
        "Root pointer `TreeNode* root`.", "Preorder vector with tree structure intact afterward.",
        ["MUST restore every temporary thread (`prev->right = nullptr`) before leaving a subtree", "Emit `cur->val` on thread CREATION (`prev->right == nullptr`), BEFORE descending `cur->left`!"],
        "Tree `1 -> (2 -> (4, 5 -> right 6), 3)` -> Preorder `1 2 4 5 6 3`.",
        ["Without a stack, how do we return to `cur` after finishing `cur->left`? Link the **rightmost node** of `cur->left` (`prev`) back to `cur` (`prev->right = cur`)!",
         "When we finish `cur->left` and follow that thread back to `cur`, we detect `prev->right == cur`, sever the thread (`prev->right = nullptr`), and move to `cur->right`. In **Preorder**, emit `cur->val` on the FIRST visit when creating the thread!"],
        [ap_obj("a1", "Morris Preorder Threaded Traversal (`O(N)` Time, `O(1)` Space)", "optimal", True, "Find `cur->left`'s rightmost node `prev`: if unlinked, emit `cur->val`, set `prev->right = cur`, go left; if already `cur`, unlink `prev->right = nullptr`, go right.",
                "Amortized `<= 3N` steps since each edge on right spines is traversed at most twice (creating & removing threads).",
                ["If `cur->left == nullptr`: emit `cur->val`, set `cur = cur->right`.", "Else find rightmost `prev` in `cur->left` while `prev->right && prev->right != cur`.", "If `prev->right == nullptr`: emit `cur->val`, set `prev->right = cur`, `cur = cur->left`.", "Else set `prev->right = nullptr`, `cur = cur->right`."],
                c301, "1 2 4 5 6 3",
                make_trace("p301-d1", "1->(2->(4,5->6), 3)", ["cur", "prev (rightmost in left)", "Thread Action", "Preorder"], [
                    [1, 6, "prev->right = 1, emit 1, go 2", "[1]"],
                    [2, 4, "prev->right = 2, emit 2, go 4", "[1, 2]"],
                    [4, "left==null", "emit 4, follow thread -> 2", "[1, 2, 4]"],
                    [2, 4, "prev->right == 2 -> unlink, go 5", "[1, 2, 4]"],
                    ["5 -> 6 -> 1 -> 3", "emit 5, 6; unlink 6->1; emit 3", "DONE", "[1, 2, 4, 5, 6, 3]"],
                ]), "O(2N) = O(N)", "O(1)", "Each subtree right-spine is traversed once to thread and once to unthread; zero recursion/stack.", "Temporarily mutates pointers during traversal — not thread-safe for concurrent readers.", vis="tree")],
        "Preorder Morris = emit `cur->val` in the `if (prev->right == nullptr)` branch (thread CREATION), then restore in `else`!",
        "Preorder traversal in O(1) space without stack or recursion.",
        ["Putting `preorder.push_back(cur->val)` in the `else` branch (Inorder position!) — NOTE: the PDF pseudocode prose on p. 1260 had this exact typo while its C++ code on p. 1261 was correct!"],
        ["Single node or right-skewed chain -> never builds threads, runs in single `cur = cur->right` loop"],
        "Always check whether a problem strictly forbids temporary pointer mutation before suggesting Morris.",
        "Morris Preorder (`O(1)` space): emit on thread creation (`prev->right == nullptr`), clear thread on second arrival.",
        ["Documented source PDF prose typo on p. 1260 (wrote push to preorder in the `else` unthread step instead of `if (prev->right == NULL)` thread-creation step; PDF's C++ code was correct)."], [302, 303]
    )

    # #302 Morris Inorder Traversal of a Binary Tree
    c302 = INC + tn_helper + """vector<int> getInorder(TreeNode* root) {
    vector<int> inorder;
    TreeNode* cur = root;
    while (cur != nullptr) {
        if (cur->left == nullptr) {
            inorder.push_back(cur->val);
            cur = cur->right;
        } else {
            TreeNode* prev = cur->left;
            while (prev->right && prev->right != cur) {
                prev = prev->right;
            }
            if (prev->right == nullptr) {
                prev->right = cur;
                cur = cur->left;
            } else {
                prev->right = nullptr;
                inorder.push_back(cur->val); // Inorder: emit AFTER left subtree finishes
                cur = cur->right;
            }
        }
    }
    return inorder;
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n3; n2.left = &n4; n2.right = &n5; n5.right = &n6;
    auto res = getInorder(&n1);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        302, "Morris O(1) Threaded Traversals", ["Morris Inorder Threaded Links"],
        "Perform **Inorder Traversal** (`Left -> Root -> Right`) in **`O(1)` auxiliary space** using temporary inorder predecessor threads.",
        "Root pointer `TreeNode* root`.", "Inorder vector with tree structure fully restored.",
        ["Move ONE line from #301: emit `cur->val` in the `else` branch (thread REMOVAL) instead of thread creation!"],
        "Tree `1 -> (2 -> (4, 5 -> right 6), 3)` -> Inorder `4 2 5 6 1 3`.",
        ["Just one line separates Morris Inorder from Morris Preorder (#301): when `prev->right == nullptr`, create the thread silently and go left; when returning via `prev->right == cur`, sever the thread AND emit `cur->val` because the entire left subtree has now finished!"],
        [ap_obj("a1", "Morris Inorder Threaded Traversal (`O(N)` Time, `O(1)` Space)", "optimal", True, "Link rightmost `prev` of `cur->left` to `cur`; emit `cur->val` either when `left == nullptr` or when unthreading `prev->right == cur`.",
                "Amortized linear time, strictly constant extra space, restoring all original pointers.",
                ["If `!cur->left`: emit `cur->val`, go `cur->right`.", "Else find rightmost `prev` in `cur->left`.", "If `!prev->right`: thread `prev->right = cur`, go `cur->left`.", "Else unlink `prev->right = nullptr`, emit `cur->val`, go `cur->right`."],
                c302, "4 2 5 6 1 3",
                make_trace("p302-d1", "1->(2->(4,5->6), 3)", ["cur", "Thread State", "Inorder So Far"], [
                    ["1 -> 2 -> 4", "thread 6->1, 4->2; left==null at 4", "[4]"],
                    [2, "4->2 unlinked -> emit 2, go 5", "[4, 2]"],
                    ["5 -> 6", "emit 5, emit 6, follow 6->1", "[4, 2, 5, 6]"],
                    ["1 -> 3", "6->1 unlinked -> emit 1, emit 3", "[4, 2, 5, 6, 1, 3]"],
                ]), "O(2N) = O(N)", "O(1)", "Each node visited <= 3 times across link/unlink; zero stack allocation.", "Powers `O(1)`-space BST problems like Recover BST and Kth Smallest.", vis="tree")],
        "Morris Inorder = emit `cur->val` AFTER unlinking (`else` branch) — exact 1-line shift from Morris Preorder (#301)!",
        "Inorder traversal in O(1) space without stack or recursion.",
        ["Returning `return` early before finishing unthreading breaks the original tree pointers! Always let Morris run to completion (or finish cleanup)."],
        ["Read-only concurrency hazard while threads exist"],
        "Show Preorder (#301) vs Inorder (#302) as a 1-line diff in interviews — instant mastery signal.",
        "Morris Inorder (`O(1)` space): emit `cur->val` when unthreading `prev->right == cur` after left subtree completes.",
        [], [301, 303]
    )

    # #303 Flatten Binary Tree to Linked List
    c303_1 = INC + tn_helper + """void flattenHelper(TreeNode* root, TreeNode*& prev) {
    if (!root) return;
    flattenHelper(root->right, prev);
    flattenHelper(root->left, prev);
    root->right = prev;
    root->left = nullptr;
    prev = root;
}

void flattenRec(TreeNode* root) {
    TreeNode* prev = nullptr;
    flattenHelper(root, prev);
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n5; n2.left = &n3; n2.right = &n4; n5.right = &n6;
    flattenRec(&n1);
    for (TreeNode* p = &n1; p; p = p->right) cout << p->val << (p->right ? " " : "");
    cout << "\\n";
    return 0;
}"""
    c303_2 = INC + tn_helper + """void flattenStack(TreeNode* root) {
    if (!root) return;
    stack<TreeNode*> st;
    st.push(root);
    while (!st.empty()) {
        TreeNode* cur = st.top();
        st.pop();
        if (cur->right) st.push(cur->right);
        if (cur->left) st.push(cur->left);
        if (!st.empty()) cur->right = st.top();
        cur->left = nullptr;
    }
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n5; n2.left = &n3; n2.right = &n4; n5.right = &n6;
    flattenStack(&n1);
    for (TreeNode* p = &n1; p; p = p->right) cout << p->val << (p->right ? " " : "");
    cout << "\\n";
    return 0;
}"""
    c303_3 = INC + tn_helper + """void flattenMorris(TreeNode* root) {
    TreeNode* curr = root;
    while (curr) {
        if (curr->left) {
            TreeNode* pre = curr->left;
            while (pre->right) pre = pre->right;
            pre->right = curr->right;
            curr->right = curr->left;
            curr->left = nullptr;
        }
        curr = curr->right;
    }
}

int main() {
    TreeNode n1(1), n2(2), n3(3), n4(4), n5(5), n6(6);
    n1.left = &n2; n1.right = &n5; n2.left = &n3; n2.right = &n4; n5.right = &n6;
    flattenMorris(&n1);
    for (TreeNode* p = &n1; p; p = p->right) cout << p->val << (p->right ? " " : "");
    cout << "\\n";
    return 0;
}"""
    std_problem(
        303, "Morris O(1) Threaded Traversals", ["Reverse Postorder", "Iterative Preorder Rewiring", "Morris O(1) Splice"],
        "Flatten a Binary Tree **in-place** into a right-skewed linked list following **Preorder Traversal** order (`root->left = nullptr`, `root->right` points to next preorder node).",
        "Root pointer `TreeNode* root`.", "Modified tree forming a singly-linked right chain.",
        ["In-place pointer mutation (`O(1)` extra space optimal)", "All `left` pointers MUST be nulled out"],
        "`1 -> (2 -> (3, 4), 5 -> right 6)` flattens along `right` pointers to `1 -> 2 -> 3 -> 4 -> 5 -> 6`.",
        ["In Preorder (`Root -> Left -> Right`), `curr`'s `right` subtree immediately follows the **rightmost node of `curr->left`**!",
         "Therefore three progressive solutions exist: (1) reverse preorder recursion (`Right -> Left -> Root`) wiring `root->right = prev`; (2) iterative preorder stack wiring `cur->right = st.top()`; (3) **`O(1)` Morris splice** hooking the rightmost node of `curr->left` to `curr->right`, moving `curr->left` to `curr->right`, and clearing `curr->left`!"],
        [
            ap_obj("a1", "Recursive Reverse Preorder (`Right -> Left -> Root`, `O(H)`)", "brute", True, "Traverse `right`, `left`, then point `root->right = prev`, `root->left = nullptr`, `prev = root`.",
                   "Processing nodes in reverse preorder builds the tail of the list before each predecessor connects.",
                   ["Base `!root`.", "Recurse `right`, then `left`.", "Set `root->right = prev`, `root->left = nullptr`, `prev = root`."],
                   c303_1, "1 2 3 4 5 6", make_trace("p303-a1-d1", "Reverse Preorder", ["Node", "prev Before", "prev After"], [
                       ["6 -> 5 -> 4 -> 3 -> 2 -> 1", "null -> ... -> 2", "1->2->3->4->5->6"],
                   ]), "O(N)", "O(H)", "Uses recursion call stack.", "Not `O(1)` space; avoid un-reset class-member `prev` across calls.", vis="tree"),
            ap_obj("a2", "Iterative Preorder Stack Rewiring (`O(H)`)", "better", True, "Simulate iterative preorder with stack; point `cur->right = st.top()` and `cur->left = nullptr`.",
                   "Next node to pop on stack IS always the exact next preorder element.",
                   ["Push `root`.", "Pop `cur`, push `right` then `left`, set `cur->right = st.top()` if non-empty and `cur->left = nullptr`."],
                   c303_2, "1 2 3 4 5 6", make_trace("p303-a2-d1", "Stack Flatten", ["Popped cur", "Stack After Push", "cur->right"], [
                       [1, "[5, 2]", "2"], [2, "[5, 4, 3]", "3"], ["3..6", "...", "4->5->6"],
                   ]), "O(N)", "O(H)", "Avoids recursion overhead.", "Still uses `O(H)` explicit stack.", stl=["stack"], vis="tree"),
            ap_obj("a3", "Morris Preorder Splice (`O(1)` Space)", "optimal", True, "Whenever `curr->left` exists, connect its rightmost node `pre->right = curr->right`, move `curr->right = curr->left`, clear `curr->left = nullptr`, and step `curr = curr->right`.",
                   "Every node's left subtree finishes right at its rightmost node `pre`, making `pre->right = curr->right` the exact preorder stitch without storing any history!",
                   ["`curr = root`.", "While `curr`: if `curr->left`: find rightmost `pre` in `curr->left`; `pre->right = curr->right`; `curr->right = curr->left`; `curr->left = nullptr`.", "Step `curr = curr->right`."],
                   c303_3, "1 2 3 4 5 6",
                   make_trace("p303-a3-d1", "1->(2->(3,4), 5->6)", ["curr", "Rightmost pre in left", "Rewiring"], [
                       [1, 4, "4->right = 5; 1->right = 2; 1->left = null"],
                       [2, 3, "3->right = 4; 2->right = 3; 2->left = null"],
                       ["3..6", "left == null", "step curr->right -> 1->2->3->4->5->6"],
                   ]), "O(2N) = O(N)", "O(1)", "Zero recursion, zero stack; every right edge spliced at most once.", "Always check `curr->left != nullptr` before searching `pre`.", vis="tree")],
        "Morris `O(1)` splice: find rightmost `pre` of `curr->left` -> `pre->right = curr->right; curr->right = curr->left; curr->left = nullptr;`!",
        "Flatten Binary Tree to preorder linked list in-place.",
        ["Forgetting `curr->left = nullptr` when rewiring `curr->right = curr->left` — breaks the linked-list invariant!"],
        ["Already right-skewed tree -> zero splices needed", "Empty or single-node tree"],
        "Mention all 3 progressions (Reverse-Preorder -> Stack -> Morris O(1)); Morris is the cleaner splice because no unlinking pass is ever needed!",
        "Morris splice hooks rightmost of `curr->left` to `curr->right`, shifts `left` to `right`, nulls `left` in `O(1)` space.",
        ["Passed `prev` by reference in Approach 1 instead of un-reset class-member state safely."], [301, 302]
    )
    return list(range(287, 304))
