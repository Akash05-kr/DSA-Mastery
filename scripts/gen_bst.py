from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem, finalize_chapter


BST_PATTERNS = {
    "overview": "A Binary Search Tree enforces `left < root < right` everywhere, making its **inorder traversal strictly sorted**. Every BST problem leverages either **one-branch binary search (`O(H)` time, `O(1)` space)**, **recursive `(min, max)` bounds (`long long` on Windows!)**, **forward/backward BST iterators**, or **bottom-up subtree summaries (`{min, max, maxSize}`)**.",
    "cheatSheet": [
        {"clue": "Search, Insert, Delete, Min/Max, Floor/Ceil, Predecessor/Successor, LCA in BST", "technique": "Binary-search single root-to-leaf path (`O(H)` time, iterative `O(1)` space for queries/LCA).", "seenIn": "#305 - #310, #313, #315"},
        {"clue": "Validate BST or construct BST from Preorder in O(N)", "technique": "Propagate strict `(minVal, maxVal)` bounds in `long long` down recursion (`left: (min, val)`, `right: (val, max)`).", "seenIn": "#312, #314"},
        {"clue": "Kth smallest/largest, Two Sum in BST, Recover swapped nodes", "technique": "Use BST Inorder (sorted) or Reverse Inorder (descending); iterator stacks drop Two-Sum space to `O(H)`.", "seenIn": "#311, #316, #317, #318"},
        {"clue": "Largest BST subtree inside a general Binary Tree", "technique": "Postorder bottom-up tuple `{minNode, maxNode, maxSize}` (`INT_MIN, INT_MAX` sentinel on failure) in `O(N)`.", "seenIn": "#319"},
    ],
    "keyTakeaway": "Always turn Inorder sorting (`O(N)` space) into BST path descent (`O(H)` time) or stack iterators (`O(H)` space), and ALWAYS use `long long` (`LLONG_MIN`/`LLONG_MAX`) instead of `long` for BST range limits on 64-bit Windows.",
}


def build_bst():
    tn_helper = """struct TreeNode {
    int val;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int x) : val(x) {}
};
"""

    # #304 Introduction to Binary Search Trees (Theory)
    c304 = INC + tn_helper + """bool isValidBstRange(const TreeNode* root, long long mn, long long mx) {
    if (!root) return true;
    if (root->val <= mn || root->val >= mx) return false;
    return isValidBstRange(root->left, mn, root->val) &&
           isValidBstRange(root->right, root->val, mx);
}

int main() {
    TreeNode n8(8), n5(5), n12(12), n4(4), n7(7), n10(10), n14(14);
    n8.left = &n5; n8.right = &n12;
    n5.left = &n4; n5.right = &n7;
    n12.left = &n10; n12.right = &n14;
    cout << boolalpha << isValidBstRange(&n8, LLONG_MIN, LLONG_MAX) << "\\n";
    return 0;
}"""
    std_problem(
        304, "BST Foundations", ["Ordering Invariant (`Left < Node < Right`)"],
        "Understand the defining property of a **Binary Search Tree (BST)** — every node in the left subtree is strictly smaller than the root, every node in the right subtree is strictly larger, and both subtrees are recursively BSTs — enabling `O(log N)` balanced search vs `O(N)` in plain Binary Trees.",
        "Root pointer `TreeNode* root`.", "Boolean verification of BST invariant (`Left < Node < Right`).",
        ["Invariant holds across EVERY ancestor-descendant pair (`LeftSubtree < Node < RightSubtree`), not just immediate children!", "Balanced BST height is `O(log2 N)`, while skewed insertion yields degenerate `O(N)` height"],
        "BST `[8, 5, 12, 4, 7, 10, 14]`: Inorder `[4, 5, 7, 8, 10, 12, 14]` is strictly increasing -> `true`.",
        ["Just like Binary Search halves a sorted array at every step, a BST places the pivot at every node so search discards half the remaining nodes at each edge.",
         "Standard BST definitions forbid duplicate keys (or standardize duplicates consistently via count fields or `<=` on one side)."],
        [ap_obj("a1", "Recursive BST Ordering Invariant Demo (`O(N)`)", "neutral", True, "Verify `mn < root->val < mx` recursively narrowing `(mn, root->val)` left and `(root->val, mx)` right.",
                "Encodes the transitive subtree ordering rule across the whole tree in `O(N)` time.",
                ["Check `mn < root->val < mx` using 64-bit `LLONG_MIN`/`LLONG_MAX` bounds.", "Recurse left with upper bound `root->val` and right with lower bound `root->val`."],
                c304, "true",
                make_trace("p304-d1", "BST vs Binary Tree Complexity", ["Operation", "Balanced BST", "Skewed BST (Worst)"], [
                    ["Search / Floor / Ceil", "O(log2 N)", "O(N)"],
                    ["Insert / Delete", "O(log2 N)", "O(N)"],
                    ["Inorder Traversal", "O(N) sorted ascending", "O(N)"],
                ]), "O(N)", "O(H)", "Checks every node against its ancestor range once.", "Unbalanced BSTs degrade to O(N) unless self-balancing (AVL / Red-Black).", vis="tree")],
        "`LeftSubtree < Node < RightSubtree` at EVERY node -> Inorder traversal is strictly sorted; operations run in `O(H)` (`log N` balanced, `N` skewed).",
        "BST properties, height comparison, and ordering rule.",
        ["Only checking `left->val < root->val < right->val` locally without enforcing ancestor bounds!"],
        ["Empty tree -> valid BST", "Skewed sorted insertion -> `H = N` (`O(N)` height)"],
        "Connect BST immediately to Binary Search on sorted arrays — each BST node acts like `mid`!",
        "BST enforces `LeftSubtree < Root < RightSubtree` everywhere, turning Inorder sorted and operations `O(H)`.",
        ["Added runnable C++ BST range-validator demo matching the PDF's example tree cleanly."], [305, 312], kind="theory"
    )

    # #305 Search in a Binary Search Tree
    c305 = INC + tn_helper + """TreeNode* searchBST(TreeNode* root, int target) {
    while (root != nullptr && root->val != target) {
        root = (target < root->val) ? root->left : root->right;
    }
    return root;
}

int main() {
    TreeNode n4(4), n2(2), n7(7), n1(1), n3(3);
    n4.left = &n2; n4.right = &n7; n2.left = &n1; n2.right = &n3;
    TreeNode* found = searchBST(&n4, 2);
    TreeNode* miss = searchBST(&n4, 5);
    cout << (found ? to_string(found->val) : "null") << "\\n";
    cout << (miss ? to_string(miss->val) : "null") << "\\n";
    return 0;
}"""
    std_problem(
        305, "BST Queries & Updates", ["Iterative Binary-Search Descent"],
        "Given the root of a BST and an integer `target`, return the node whose value equals `target` (or `nullptr` if absent).",
        "Root pointer and `target`.", "Matching `TreeNode*` or `nullptr`.",
        ["Iterative loop runs in strict `O(1)` auxiliary space (no recursion stack!)"],
        "BST `[4, 2, 7, 1, 3]`: `search(2) -> 2`; `search(5) -> null`.",
        ["At each node, `target < root->val` eliminates the ENTIRE right subtree immediately, and `target > root->val` eliminates the entire left subtree — tail-recursive descent collapses cleanly into a single `while` loop."],
        [ap_obj("a1", "Iterative Single-Path Descent (`O(H)` Time, `O(1)` Space)", "optimal", True, "Step `root = target < root->val ? root->left : root->right` until `root == nullptr` or `root->val == target`.",
                "Tail-linear path descent uses BST ordering to prune half the search space cleanly without recursion overhead.",
                ["While `root != nullptr && root->val != target`:", "Move `left` if `target < root->val`, else move `right`.", "Return `root`."],
                c305, "2\nnull",
                make_trace("p305-d1", "target = 3 on [4,2,7,1,3]", ["curr->val", "Compare", "Next Pointer"], [
                    [4, "3 < 4", "left -> 2"], [2, "3 > 2", "right -> 3"], [3, "3 == 3", "return node(3)"],
                ]), "O(H) (log N bal / N worst)", "O(1)", "Visits at most one node per depth level.", "Returns `nullptr` gracefully on empty tree.", vis="tree")],
        "Iterative `while (root && root->val != target) root = target < root->val ? root->left : root->right;` -> `O(H)` time, `O(1)` space.",
        "Search a target key in a Binary Search Tree.",
        ["Recursing down BOTH sides like a normal Binary Tree (`O(N)` time, `O(H)` stack)!"],
        ["Empty tree -> `nullptr`", "Target absent -> falls off leaf returning `nullptr`"],
        "Always write the `while` loop instead of recursion for BST Search — saves `O(H)` stack space trivially!",
        "Single iterative loop `target < val ? left : right` in `O(H)` time, `O(1)` space.",
        ["Added both hit and miss test assertions cleanly in `main()`."], [304, 306, 307]
    )

    # #306 Find Minimum / Maximum in a Binary Search Tree
    c306 = INC + tn_helper + """const TreeNode* findMin(const TreeNode* root) {
    if (!root) return nullptr;
    while (root->left != nullptr) root = root->left;
    return root;
}

const TreeNode* findMax(const TreeNode* root) {
    if (!root) return nullptr;
    while (root->right != nullptr) root = root->right;
    return root;
}

int main() {
    TreeNode n8(8), n3(3), n10(10), n1(1), n6(6), n14(14);
    n8.left = &n3; n8.right = &n10;
    n3.left = &n1; n3.right = &n6;
    n10.right = &n14;
    cout << findMin(&n8)->val << " " << findMax(&n8)->val << "\\n";
    return 0;
}"""
    std_problem(
        306, "BST Queries & Updates", ["Leftmost / Rightmost Spine Walk"],
        "Find both the **minimum value node** and **maximum value node** in a Binary Search Tree.",
        "Root pointer `TreeNode* root`.", "Pointers/values of minimum and maximum nodes (`nullptr` if empty).",
        ["Empty tree guard (`if (!root) return nullptr;`)", "Minimum lies along `root->left` spine; Maximum lies along `root->right` spine"],
        "BST `8 -> (3 -> (1, 6), 10 -> right 14)` -> Min `1`, Max `14`.",
        ["Every left child is strictly smaller than its ancestor and every right child strictly larger, so walking strictly `left` until `left == nullptr` reaches the global minimum, and walking strictly `right` until `right == nullptr` reaches the global maximum."],
        [ap_obj("a1", "Iterative Leftmost / Rightmost Walk (`O(H)`, `O(1)`)", "optimal", True, "Follow `root->left` while non-null for Min; follow `root->right` while non-null for Max.",
                "Leftmost node has zero smaller elements; rightmost node has zero larger elements.",
                ["Guard `!root -> nullptr`.", "`findMin`: `while (root->left) root = root->left;`.", "`findMax`: `while (root->right) root = root->right;`."],
                c306, "1 14",
                make_trace("p306-d1", "8->(3->(1,6), 10->14)", ["Query", "Path Walked", "Result"], [
                    ["findMin", "8 -> 3 -> 1 (left==null)", 1],
                    ["findMax", "8 -> 10 -> 14 (right==null)", 14],
                ]), "O(H)", "O(1)", "Follows single root-to-extremum spine without extra memory.", "Critical subroutine for BST Delete (#310) and Predecessor/Successor (#315)!", vis="tree")],
        "`findMin`: follow `root->left` until null; `findMax`: follow `root->right` until null (`O(H)` time, `O(1)` space).",
        "Minimum or maximum element inside a BST.",
        ["Going all the way down ONLY when `root->left == nullptr` matters — don't fall off `root` into `nullptr` (`while (root->left != nullptr)` instead of `while (root != nullptr)`)!"],
        ["Single node -> both Min and Max are `root`", "Empty tree -> returns `nullptr` safely"],
        "Remind interviewers this helper powers Case 3 (`findMin(root->right)`) of BST Deletion (#310).",
        "Walk `left` spine to null for Min and `right` spine to null for Max in `O(H), O(1)`.",
        [], [305, 310]
    )

    # #307 Ceil in a Binary Search Tree
    c307 = INC + tn_helper + """int findCeil(const TreeNode* root, int key) {
    int ceilVal = -1;
    while (root != nullptr) {
        if (root->val == key) return root->val;
        if (key > root->val) {
            root = root->right;
        } else {
            ceilVal = root->val; // Valid candidate (>= key); try finding smaller on left
            root = root->left;
        }
    }
    return ceilVal;
}

int main() {
    TreeNode n10(10), n5(5), n15(15), n2(2), n6(6);
    n10.left = &n5; n10.right = &n15; n5.left = &n2; n5.right = &n6;
    cout << findCeil(&n10, 7) << "\\n";
    cout << findCeil(&n10, 16) << "\\n";
    return 0;
}"""
    std_problem(
        307, "BST Queries & Updates", ["Iterative Candidate-Recording Descent"],
        "Find the **Ceil** of a `key` in a Binary Search Tree: the smallest node value in the BST that is **greater than or equal to** `key` (return `-1` if no such node exists).",
        "Root pointer `TreeNode* root` and integer `key`.", "Smallest value `>= key`, or `-1`.",
        ["Save `ceilVal = root->val` BEFORE going `left` whenever `root->val > key`"],
        "BST `[10, 5, 15, 2, 6]`: `ceil(7) = 10`, `ceil(16) = -1`.",
        ["Whenever `root->val == key`, return immediately. When `root->val < key`, `root` is too small so step `right` without updating `ceilVal`. Whenever `root->val > key`, `root` IS a valid `>= key` candidate — save it as the tightest `ceilVal` so far and step `left` to see if an even closer valid value exists!"],
        [ap_obj("a1", "Iterative Ceil Descent (`O(H)`, `O(1)`)", "optimal", True, "Return `key` if equal; move `right` if `root->val < key`; save `ceil = root->val` and move `left` if `root->val > key`.",
                "Every left step strictly decreases stored candidate values while preserving `> key`, finding the minimum such value.",
                ["Init `ceilVal = -1`.", "While `root`: equal -> return `key`; `key > root->val` -> `root = root->right`; else `ceilVal = root->val; root = root->left;`.", "Return `ceilVal`."],
                c307, "10\n-1",
                make_trace("p307-d1", "BST [10,5,15,2,6], key=7", ["Node", "Comparison", "ceilVal", "Move"], [
                    [10, "7 < 10 (candidate!)", 10, "left -> 5"],
                    [5, "7 > 5 (too small)", 10, "right -> 6"],
                    [6, "7 > 6 (too small)", 10, "right -> null => return 10"],
                ]), "O(H)", "O(1)", "Follows a single downward path of length `<= H`.", "Notice `-1` sentinel assumes valid BST node values are non-negative or returns `TreeNode*` in general.", vis="tree")],
        "Equal -> return; `key > val` -> go right; `key < val` -> **record `ceil = val`** and go left (`O(H), O(1)`).",
        "Smallest value >= target key in a BST.",
        ["Updating `ceilVal` when moving `right` (that picks Floor #308 instead of Ceil!) or forgetting to check `root->val == key`."],
        ["key greater than max element -> returns `-1`", "Exact key match -> returns `key` immediately"],
        "Contrast Ceil (#307: record on left move) vs Floor (#308: record on right move) cleanly!",
        "Record `ceil = root->val` only when moving `left` (`val > key`), returning on exact hit in `O(H), O(1)`.",
        [], [308, 305, 315]
    )

    # #308 Floor in a Binary Search Tree
    c308 = INC + tn_helper + """int floorInBST(const TreeNode* root, int key) {
    int floorVal = -1;
    while (root != nullptr) {
        if (root->val == key) return root->val;
        if (key > root->val) {
            floorVal = root->val; // Valid candidate (<= key); try finding larger on right
            root = root->right;
        } else {
            root = root->left;
        }
    }
    return floorVal;
}

int main() {
    TreeNode n10(10), n5(5), n13(13), n3(3), n6(6), n9(9);
    n10.left = &n5; n10.right = &n13; n5.left = &n3; n5.right = &n6; n6.right = &n9;
    cout << floorInBST(&n10, 8) << "\\n";
    cout << floorInBST(&n10, 2) << "\\n";
    return 0;
}"""
    std_problem(
        308, "BST Queries & Updates", ["Iterative Candidate-Recording Descent"],
        "Find the **Floor** of a `key` in a Binary Search Tree: the largest node value in the BST that is **less than or equal to** `key` (return `-1` if no such node exists).",
        "Root pointer `TreeNode* root` and integer `key`.", "Largest value `<= key`, or `-1`.",
        ["Save `floorVal = root->val` BEFORE stepping `right` whenever `root->val < key`"],
        "BST `[10, 5, 13, 3, 6, 9]`: `floor(8) = 6`, `floor(2) = -1`.",
        ["Exact mirror of Ceil (#307): when `root->val > key`, `root` is too large so step `left` discarding it; when `root->val < key`, `root` IS a valid `<= key` candidate, so save `floorVal = root->val` and step `right` hoping to find a larger value still `<= key`!"],
        [ap_obj("a1", "Iterative Floor Descent (`O(H)`, `O(1)`)", "optimal", True, "Return `key` if equal; move `left` if `root->val > key`; save `floor = root->val` and move `right` if `root->val < key`.",
                "Every right step strictly increases candidate values while staying `<= key`, converging to the maximum valid floor.",
                ["Init `floorVal = -1`.", "While `root`: equal -> return `key`; `key > root->val` -> `floorVal = root->val; root = root->right;`; else `root = root->left;`."],
                c308, "6\n-1",
                make_trace("p308-d1", "BST [10,5,13,3,6,9], key=8", ["Node", "Comparison", "floorVal", "Move"], [
                    [10, "8 < 10 (too big)", -1, "left -> 5"],
                    [5, "8 > 5 (candidate!)", 5, "right -> 6"],
                    [6, "8 > 6 (better!)", 6, "right -> 9"],
                    [9, "8 < 9 (too big)", 6, "left -> null => return 6"],
                ]), "O(H)", "O(1)", "Follows single root-to-leaf path in constant extra space.", "Uses `-1` when no value `<= key` exists.", vis="tree")],
        "Equal -> return; `key < val` -> go left; `key > val` -> **record `floor = val`** and go right (`O(H), O(1)`).",
        "Largest value <= target key in a BST.",
        ["Recording `floorVal` when moving `left` instead of `right`."],
        ["key smaller than min element -> `-1`", "Exact hit -> `key`"],
        "Note Floor & Ceil together cleanly implement lower_bound / upper_bound on a dynamic BST!",
        "Record `floor = root->val` only when moving `right` (`val < key`), returning on exact hit in `O(H), O(1)`.",
        [], [307, 305]
    )

    # #309 Insert a given Node in Binary Search Tree
    c309 = INC + tn_helper + """TreeNode* insertIntoBST(TreeNode* root, int key) {
    if (!root) return new TreeNode(key);
    TreeNode* curr = root;
    while (true) {
        if (key < curr->val) {
            if (curr->left) curr = curr->left;
            else { curr->left = new TreeNode(key); break; }
        } else if (key > curr->val) {
            if (curr->right) curr = curr->right;
            else { curr->right = new TreeNode(key); break; }
        } else {
            break; // Duplicate guard
        }
    }
    return root;
}

void printInOrder(const TreeNode* r) { if (!r) return; printInOrder(r->left); cout << r->val << " "; printInOrder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = nullptr;
    for (int x : {4, 2, 6, 1, 3, 5, 7, 8}) root = insertIntoBST(root, x);
    printInOrder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    std_problem(
        309, "BST Queries & Updates", ["Iterative Leaf-Slot Insertion"],
        "Insert a new integer `key` into a Binary Search Tree at a valid leaf position while preserving BST ordering, returning the tree root.",
        "Root pointer `TreeNode* root` and integer `key`.", "Updated BST root.",
        ["Empty tree creates new root (`if (!root) return new TreeNode(key);`)", "Existing nodes never shift — every new unique key attaches directly to the first reached `nullptr` child slot"],
        "Insert `4, 2, 6, 1, 3, 5, 7, 8` -> Inorder: `1 2 3 4 5 6 7 8 `.",
        ["Walk down just like Search (#305): compare `key` against `curr->val`, go `left` if smaller or `right` if larger. Instead of waiting until `curr == nullptr`, stop one step early when the target child pointer IS `nullptr` and attach `new TreeNode(key)` there!"],
        [ap_obj("a1", "Iterative Leaf-Slot Attachment (`O(H)`, `O(1)` Aux Space)", "optimal", True, "Descend comparing `key` vs `curr->val` until the appropriate child pointer is `nullptr`, attach new node there, and return `root`.",
                "Appending at the leaf slot where binary search fails preserves `Left < Node < Right` along the entire ancestor path.",
                ["If `!root` return `new TreeNode(key)`.", "Loop `curr`: if `key < curr->val`, advance left or attach left & break; if `key > curr->val`, advance right or attach right & break.", "Return `root`."],
                c309, "1 2 3 4 5 6 7 8 ",
                make_trace("p309-d1", "Insert 8 into [4,2,6,1,3,5,7]", ["curr", "Compare", "Action"], [
                    [4, "8 > 4", "curr->right (6)"], [6, "8 > 6", "curr->right (7)"], [7, "8 > 7", "right==null -> attach 8!"],
                ]), "O(H)", "O(1) aux", "Iterative insertion touches one path of length `<= H`.", "Does not rebalance skewed trees (`H` can grow to `N`); added duplicate-key guard.", vis="tree")],
        "Never restructure upper nodes: just descend comparing `key` until the target `left`/`right` child is `nullptr` and attach `new TreeNode(key)` there!",
        "Insert a value into a BST.",
        ["Forgetting the `root == nullptr` empty-tree case (returns `nullptr` instead of the new root!).", "Attaching to `curr = new TreeNode(key)` without wiring parent's `left` or `right` pointer!"],
        ["Empty BST -> returns new single node as root", "Duplicate `key == curr->val` guarded safely"],
        "Iterative insertion avoids `O(H)` recursion stack and cleanly demonstrates parent-child wiring.",
        "Descend iteratively until `curr->left`/`right` is `nullptr`, attach `new TreeNode(key)`, return original `root` in `O(H), O(1)`.",
        ["Added duplicate-key guard (`else break`) and postorder `deleteTree` cleanup cleanly."], [305, 310]
    )

    # #310 Delete a Node in Binary Search Tree
    c310 = INC + tn_helper + """TreeNode* findMin(TreeNode* root) {
    while (root->left != nullptr) root = root->left;
    return root;
}

TreeNode* deleteNode(TreeNode* root, int key) {
    if (!root) return nullptr;
    if (key < root->val) {
        root->left = deleteNode(root->left, key);
    } else if (key > root->val) {
        root->right = deleteNode(root->right, key);
    } else {
        if (!root->left) {
            TreeNode* temp = root->right;
            delete root;
            return temp;
        }
        if (!root->right) {
            TreeNode* temp = root->left;
            delete root;
            return temp;
        }
        TreeNode* succ = findMin(root->right);
        root->val = succ->val;
        root->right = deleteNode(root->right, succ->val);
    }
    return root;
}

void printInOrder(const TreeNode* r) { if (!r) return; printInOrder(r->left); cout << r->val << " "; printInOrder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = new TreeNode(5);
    root->left = new TreeNode(3); root->right = new TreeNode(6);
    root->left->left = new TreeNode(2); root->left->right = new TreeNode(4);
    root->right->right = new TreeNode(7);
    root = deleteNode(root, 3);
    printInOrder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    std_problem(
        310, "BST Queries & Updates", ["3-Case Recursive BST Deletion (Inorder Successor Swap)"],
        "Delete a node with value `key` from a Binary Search Tree while keeping the BST invariant valid across all three structural cases (`0`, `1`, or `2` children).",
        "Root pointer `TreeNode* root` and `key`.", "Modified BST root.",
        ["Case 1 & 2 (0 or 1 child): bypass and `delete` node, returning the remaining child (`nullptr` for leaf)", "Case 3 (2 children): copy **Inorder Successor** (`findMin(root->right)`) value into `root` (or Inorder Predecessor `findMax(root->left)`), then delete that leaf/half-leaf successor recursively"],
        "BST `[5, 3, 6, 2, 4, null, 7]`, delete `3` -> `3` replaced by `4`, `4` deleted -> Inorder `2 4 5 6 7 `.",
        ["Deleting a node with 0 or 1 child is a simple pointer splice (`return root->right` or `return root->left`).",
         "When BOTH children exist, we cannot lose two subtrees! Replacing `root->val` with the **smallest node in `root->right`** (`succ`) preserves `LeftSubtree < succ < RestOfRightSubtree`, and since `succ` has NO left child (`succ->left == nullptr`), deleting `succ` from `root->right` triggers simple Case 1/2 immediately!"],
        [ap_obj("a1", "Recursive 3-Case BST Deletion with Successor Replacement (`O(H)`)", "optimal", True, "Locate `key`; if 0/1 child bypass & `delete`; if 2 children copy `findMin(root->right)->val` and delete it from `root->right`.",
                "Inorder successor is guaranteed > everything in left subtree, < everything else in right subtree, and has zero left children.",
                ["Recurse `left` if `key < root->val`, `right` if `key > root->val`.", "On match: if `!left` return `right` (free `root`); if `!right` return `left` (free `root`).", "If 2 children: `succ = findMin(root->right)`, `root->val = succ->val`, `root->right = deleteNode(root->right, succ->val)`."],
                c310, "2 4 5 6 7 ",
                make_trace("p310-d1", "Delete 3 from [5,3,6,2,4,null,7]", ["Node", "Case", "Action"], [
                    [5, "3 < 5", "recurse left"], [3, "2 children (2, 4)", "succ = findMin(right) = 4; val:=4; delete(4)"],
                    [4, "0 children (leaf)", "delete 4 -> return null; Inorder: 2 4 5 6 7"],
                ]), "O(H)", "O(H)", "Descends one root-to-leaf spine (`O(H)` recursive calls).", "Alternative iterative pointer-reattachment attaches `root->right` directly onto the rightmost leaf of `root->left` (`O(1)` space without copying node values).", vis="tree")],
        "3 cases: 0/1 child -> bypass & `delete root`; 2 children -> overwrite with `findMin(root->right)->val`, then delete that duplicate from `root->right`!",
        "Delete a key from a Binary Search Tree.",
        ["Forgetting to capture `TreeNode* temp = root->right` BEFORE `delete root` (use-after-free UB!).", "Forgetting to `delete` the node or leaking the deleted node in C++."],
        ["Deleting root node of entire tree -> caller assigns `root = deleteNode(root, key)`", "Key not in BST -> reaches `nullptr`, tree unchanged"],
        "Also mention Striver's iterative pointer-splice alternative (`findLastRight(left)->right = right`) when node structs carry heavy extra fields that shouldn't be copied!",
        "Recursive 3-case deletion: 0/1 child splices out; 2 children swaps with `findMin(root->right)` and deletes leaf/half-leaf successor.",
        [], [306, 309]
    )

    # #311 Kth Largest / Smallest Element in BST
    c311_1 = INC + tn_helper + """void inorder(const TreeNode* root, vector<int>& vals) {
    if (!root) return;
    inorder(root->left, vals);
    vals.push_back(root->val);
    inorder(root->right, vals);
}

pair<int, int> kLargesSmallBrute(const TreeNode* root, int k) {
    vector<int> vals;
    inorder(root, vals);
    int n = (int)vals.size();
    if (k < 1 || k > n) return {-1, -1};
    return {vals[k - 1], vals[n - k]};
}

int main() {
    TreeNode n3(3), n1(1), n4(4), n2(2);
    n3.left = &n1; n3.right = &n4; n1.right = &n2;
    auto [sm, lg] = kLargesSmallBrute(&n3, 1);
    cout << "[" << sm << ", " << lg << "]\\n";
    return 0;
}"""
    c311_2 = INC + tn_helper + """void inorderK(const TreeNode* root, int& rem, int& ans, bool& found) {
    if (!root || found) return;
    inorderK(root->left, rem, ans, found);
    if (found) return;
    if (--rem == 0) { ans = root->val; found = true; return; }
    inorderK(root->right, rem, ans, found);
}

void revInorderK(const TreeNode* root, int& rem, int& ans, bool& found) {
    if (!root || found) return;
    revInorderK(root->right, rem, ans, found);
    if (found) return;
    if (--rem == 0) { ans = root->val; found = true; return; }
    revInorderK(root->left, rem, ans, found);
}

pair<int, int> kLargesSmall(const TreeNode* root, int k) {
    int rem = k, kthSmall = -1, kthLarge = -1;
    bool found = false;
    inorderK(root, rem, kthSmall, found);
    rem = k; found = false;
    revInorderK(root, rem, kthLarge, found);
    return {kthSmall, kthLarge};
}

int main() {
    TreeNode n3(3), n1(1), n4(4), n2(2);
    n3.left = &n1; n3.right = &n4; n1.right = &n2;
    auto [sm, lg] = kLargesSmall(&n3, 1);
    cout << "[" << sm << ", " << lg << "]\\n";
    auto [sm2, lg2] = kLargesSmall(&n3, 2);
    cout << "[" << sm2 << ", " << lg2 << "]\\n";
    return 0;
}"""
    std_problem(
        311, "Inorder-Driven BST Problems", ["Early-Exit Inorder / Reverse-Inorder Counter"],
        "Given the root of a BST and 1-based integer `k`, find both the **`k`-th smallest** and **`k`-th largest** elements.",
        "Root pointer `TreeNode* root` and integer `k`.", "Pair `[kthSmallest, kthLargest]`.",
        ["Inorder (`Left -> Root -> Right`) yields ascending sorted order; Reverse Inorder (`Right -> Root -> Left`) yields descending sorted order!"],
        "BST `[3, 1, 4, null, 2]`: `k=1 -> [1, 4]`, `k=2 -> [2, 3]`.",
        ["Collecting the full inorder array makes `vals[k-1]` and `vals[n-k]` trivial in `O(N)` space.",
         "Dropping the array to `O(H)` recursion stack (or `O(1)` with Morris) only requires counting nodes visited during Inorder (`Left-Root-Right`) and Reverse Inorder (`Right-Root-Left`) and halting immediately via `found` once `--rem == 0`!"],
        [
            ap_obj("a1", "Full Inorder Array Collection (`O(N)` Space)", "brute", True, "Collect sorted Inorder vector, return `vals[k - 1]` and `vals[n - k]`.",
                   "Simple indexed lookup using BST sorted inorder invariant.", ["Traverse inorder into `vals`, index `k-1` and `n-k`."],
                   c311_1, "[1, 4]", make_trace("p311-a1-d1", "[3,1,4,null,2], k=1", ["Inorder vals", "vals[0] / vals[3]"], [["[1, 2, 3, 4]", "[1, 4]"]]),
                   "O(N)", "O(N)", "Visits all N nodes and allocates vector of size N.", "Stores unnecessary elements past `k`.", vis="tree"),
            ap_obj("a2", "Counter-Driven Inorder & Reverse-Inorder (`O(H)` Stack)", "optimal", True, "Decrement `rem` on each visit in `Left-Root-Right` (smallest) and `Right-Root-Left` (largest), aborting early once `rem == 0`.",
                   "Visiting sorted order lazily reaches the k-th target without allocating an O(N) array.",
                   ["Run `inorderK`: go left, decrement `rem`; when `0`, set `ans` and `found=true`.", "Reset `rem = k`, `found = false`, run `revInorderK` (`right` before `left`)."],
                   c311_2, "[1, 4]\n[2, 3]",
                   make_trace("p311-a2-d1", "[3,1,4,null,2], k=2", ["Pass", "Visit Order & rem", "Result"], [
                       ["Inorder (L-R)", "1 (rem=1) -> 2 (rem=0 STOP!)", "kthSmallest = 2"],
                       ["Rev-Inorder (R-L)", "4 (rem=1) -> 3 (rem=0 STOP!)", "kthLargest = 3"],
                   ]), "O(H + k) <= O(N)", "O(H)", "Stops immediately after hitting the k-th node; Morris traversal cuts stack to O(1).", "With frequent updates/queries (LeetCode follow-up), augment each node with `leftSubtreeSize` for `O(H)` Order-Statistic search!", vis="tree")],
        "Inorder (`L->Root->R`) counts up `k`-th smallest; Reverse Inorder (`R->Root->L`) counts down `k`-th largest; stop with `bool found` (not `ans != -1`)!",
        "Kth smallest or Kth largest element in a BST.",
        ["PDF Approach 2 checked `ans != -1` to stop recursion — fails whenever the tree actually contains `-1` as a node value! Always use a dedicated `bool found` flag!"],
        ["Negative node value `-1` inside BST handled properly via `bool found`", "`k > N` out-of-range check"],
        "Mention two classic follow-ups: (1) Morris `O(1)` space (must finish unthreading before return!), and (2) `leftCount` augmentation for `O(H)` dynamic queries.",
        "Early-exit Inorder (`L-Root-R`) and Reverse-Inorder (`R-Root-L`) counters in `O(H)` stack space.",
        ["Replaced PDF's `ans != -1` early-stop check (which breaks if a BST node holds `-1`) with explicit `bool found` and local parameters."], [312, 317]
    )

    # #312 Check if a Tree is a BST or just a BT
    c312_1 = INC + tn_helper + """void inorderArr(const TreeNode* root, vector<int>& arr) {
    if (!root) return;
    inorderArr(root->left, arr);
    arr.push_back(root->val);
    inorderArr(root->right, arr);
}

bool isBSTInorder(const TreeNode* root) {
    vector<int> arr;
    inorderArr(root, arr);
    for (int i = 1; i < (int)arr.size(); i++) {
        if (arr[i] <= arr[i - 1]) return false;
    }
    return true;
}

int main() {
    TreeNode n4(4), n2(2), n6(6), n1(1), n3(3);
    n4.left = &n2; n4.right = &n6; n2.left = &n1; n2.right = &n3;
    cout << boolalpha << isBSTInorder(&n4) << "\\n";
    return 0;
}"""
    c312_2 = INC + tn_helper + """bool checkRange(const TreeNode* root, long long minVal, long long maxVal) {
    if (!root) return true;
    if (root->val <= minVal || root->val >= maxVal) return false;
    return checkRange(root->left, minVal, root->val) &&
           checkRange(root->right, root->val, maxVal);
}

bool isValidBST(const TreeNode* root) {
    return checkRange(root, LLONG_MIN, LLONG_MAX);
}

int main() {
    TreeNode b4(4), b2(2), b6(6), b1(1), b3(3);
    b4.left = &b2; b4.right = &b6; b2.left = &b1; b2.right = &b3;
    cout << boolalpha << isValidBST(&b4) << "\\n";
    TreeNode w5(5), w2(2), w4(4);
    w5.left = &w2; w5.right = &w4;
    cout << boolalpha << isValidBST(&w5) << "\\n";
    TreeNode edge(INT_MAX);
    cout << boolalpha << isValidBST(&edge) << "\\n";
    return 0;
}"""
    std_problem(
        312, "Inorder-Driven BST Problems", ["Strict Inorder Sort Check", "64-Bit `(min, max)` Range Bounds"],
        "Given the root of a Binary Tree, determine whether it is a valid **Binary Search Tree (BST)** (`left subtree < node < right subtree` strictly at every node).",
        "Root pointer `TreeNode* root`.", "`true` if valid BST, `false` otherwise.",
        ["MUST use `long long` (`LLONG_MIN`, `LLONG_MAX`), NEVER 32-bit `int` or Windows 32-bit `long` (`LONG_MIN`/`LONG_MAX`), so single nodes holding `INT_MIN` or `INT_MAX` pass cleanly!", "Strict inequality (`<=` / `>=` invalid): duplicates violate standard strict BST"],
        "`[4, 2, 6, 1, 3] -> true`; `[5, 2, 4] -> false`; `[INT_MAX] -> true`.",
        ["Checking only `left < root < right` fails on `[5, 1, 6, null, null, 3, 7]` because `3` lies in `5`'s right subtree yet `3 < 5`!",
         "Passing down strict allowed bounds `(minVal, maxVal)` guarantees every node respects ALL ancestors simultaneously in `O(N)` time and `O(H)` space."],
        [
            ap_obj("a1", "Inorder Strict-Ascending Check (`O(N)` Space)", "brute", True, "Collect full Inorder vector and verify `arr[i] > arr[i - 1]` everywhere.",
                   "Valid BST iff its Inorder traversal is strictly increasing.", ["Traverse inorder, verify `arr[i] > arr[i-1]`."],
                   c312_1, "true", make_trace("p312-a1-d1", "[4,2,6,1,3]", ["Inorder", "Strictly Increasing?"], [["[1, 2, 3, 4, 6]", "Yes -> true"]]),
                   "O(N)", "O(N)", "Stores all node values in `arr`.", "Needs `O(N)` extra vector space (`prev` pointer in `O(H)` works too).", vis="tree"),
            ap_obj("a2", "64-Bit Ancestor `(minVal, maxVal)` Range Bounds (`O(H)` Stack)", "optimal", True, "Recurse passing strict open interval `(minVal, maxVal)` using `long long`; narrow upper bound left (`root->val`) and lower bound right (`root->val`).",
                   "Propagates every ancestor constraint in two `long long` scalars with early failure exit.",
                   ["Start with `(LLONG_MIN, LLONG_MAX)`.", "If `root->val <= minVal || root->val >= maxVal` return `false`.", "Recurse `(minVal, root->val)` left and `(root->val, maxVal)` right."],
                   c312_2, "true\nfalse\ntrue",
                   make_trace("p312-a2-d1", "Verify Range Descent", ["Node", "Allowed (min, max)", "Check & Propagate"], [
                       ["4", "(-inf, +inf)", "valid -> L:(-inf,4), R:(4,+inf)"],
                       ["2", "(-inf, 4)", "valid -> L:(-inf,2), R:(2,4)"],
                       ["INT_MAX", "(LLONG_MIN, LLONG_MAX)", "strictly inside 64-bit bounds -> true!"],
                   ]), "O(N)", "O(H)", "Single DFS checking range in `O(1)` per node; short-circuits immediately on violation.", "Remember on 64-bit Windows MinGW/MSVC `long` is only 32-bit, so `LONG_MAX == INT_MAX` fails `TreeNode(INT_MAX)` -> ALWAYS use `long long`!", vis="tree")],
        "Propagate strict `long long` open bounds `(minVal, maxVal)`: go left with `(minVal, root->val)` and right with `(root->val, maxVal)`!",
        "Validate whether a binary tree is a valid BST.",
        ["Checking only immediate children (`node->left->val < node->val < node->right->val`)!", "Using `long` / `LONG_MIN` / `LONG_MAX` (as written in PDF p. 1314) — on Windows 64-bit LLP64, `long` is 32-bit so `[INT_MAX]` wrongly fails `root->val >= LONG_MAX`!"],
        ["Single node `[INT_MIN]` or `[INT_MAX]` -> `true` (tested cleanly with `LLONG_MIN`/`LLONG_MAX`)", "Equal node values `[2, 2, 2]` -> `false` (strict BST)"],
        "Mention `[INT_MAX]` edge case explicitly when proposing `(minVal, maxVal)` in `long long`!",
        "`long long` range recursion `(min, val)` left & `(val, max)` right in `O(N), O(H)`.",
        ["Upgraded PDF's `long` / `LONG_MIN` / `LONG_MAX` to 64-bit `long long` (`LLONG_MIN` / `LLONG_MAX`) because Windows `long` is 32-bit (`INT_MAX == LONG_MAX`), and added `[INT_MAX]` verification."], [304, 314, 319]
    )

    # #313 Lowest Common Ancestor in a Binary Search Tree
    node_helper = """struct Node {
    int data;
    Node *left = nullptr, *right = nullptr;
    Node(int x) : data(x) {}
};
"""
    c313_1 = INC + node_helper + """Node* lcaGeneralBT(Node* root, const Node* n1, const Node* n2) {
    if (!root || root == n1 || root == n2) return root;
    Node* leftLCA = lcaGeneralBT(root->left, n1, n2);
    Node* rightLCA = lcaGeneralBT(root->right, n1, n2);
    if (leftLCA && rightLCA) return root;
    return leftLCA ? leftLCA : rightLCA;
}

int main() {
    Node n8(8), n4(4), n12(12), n10(10), n14(14);
    n8.left = &n4; n8.right = &n12; n12.left = &n10; n12.right = &n14;
    cout << lcaGeneralBT(&n8, &n10, &n14)->data << "\\n";
    return 0;
}"""
    c313_2 = INC + node_helper + """Node* lcaBstRec(Node* root, const Node* n1, const Node* n2) {
    if (!root) return nullptr;
    if (root->data > n1->data && root->data > n2->data) return lcaBstRec(root->left, n1, n2);
    if (root->data < n1->data && root->data < n2->data) return lcaBstRec(root->right, n1, n2);
    return root;
}

int main() {
    Node n8(8), n4(4), n12(12), n10(10), n14(14);
    n8.left = &n4; n8.right = &n12; n12.left = &n10; n12.right = &n14;
    cout << lcaBstRec(&n8, &n4, &n14)->data << "\\n";
    cout << lcaBstRec(&n8, &n10, &n14)->data << "\\n";
    return 0;
}"""
    c313_3 = INC + node_helper + """Node* lcaBstIter(Node* root, const Node* n1, const Node* n2) {
    while (root != nullptr) {
        if (root->data > n1->data && root->data > n2->data) root = root->left;
        else if (root->data < n1->data && root->data < n2->data) root = root->right;
        else return root;
    }
    return nullptr;
}

int main() {
    Node n8(8), n4(4), n12(12), n10(10), n14(14);
    n8.left = &n4; n8.right = &n12; n12.left = &n10; n12.right = &n14;
    cout << lcaBstIter(&n8, &n4, &n14)->data << "\\n";
    cout << lcaBstIter(&n8, &n10, &n14)->data << "\\n";
    return 0;
}"""
    std_problem(
        313, "BST Queries & Updates", ["Split-Point BST Descent (`O(H), O(1)`)"],
        "Find the **Lowest Common Ancestor (LCA)** of two nodes `n1` and `n2` guaranteed to exist inside a Binary Search Tree.",
        "Root pointer `Node* root`, plus nodes `n1`, `n2`.", "Lowest Common Ancestor node pointer.",
        ["If BOTH keys are `< root->data`, LCA lies strictly LEFT; if BOTH are `> root->data`, LCA lies strictly RIGHT; the FIRST node where paths diverge (or match one target) IS the LCA!"],
        "BST `8 -> (4, 12 -> (10, 14))`: `LCA(4, 14) = 8`, `LCA(10, 14) = 12`.",
        ["Unlike general Binary Trees (`O(N)` exploring both sides), BST ordering tells us immediately which side contains both nodes. The very first node sandwiched between `n1` and `n2` (inclusively!) MUST be their split point — hence their LCA in `O(H)` time and `O(1)` space!"],
        [
            ap_obj("a1", "General Binary Tree Postorder LCA (`O(N)`)", "brute", True, "Ignore BST ordering and traverse both subtrees identically to BT LCA (#291).",
                   "Correct for any tree, ignores BST shortcut.", ["Postorder recurse both children."],
                   c313_1, "12", make_trace("p313-a1-d1", "LCA(10, 14)", ["Calls", "Result"], [["Visits all nodes including left subtree 4", 12]]),
                   "O(N)", "O(N) worst / O(H)", "Explores irrelevant side of BST.", "Wastes `O(N)` time instead of `O(H)`.", vis="tree"),
            ap_obj("a2", "BST Split-Point Recursion (`O(H)`, `O(H)` Stack)", "better", True, "Go `left` if both keys `< root->data`, `right` if both `> root->data`, else return `root`.",
                   "First divergence point along search path is uniquely the deepest common ancestor.",
                   ["If `n1, n2 < root` -> left; if `n1, n2 > root` -> right; else return `root`."],
                   c313_2, "8\n12", make_trace("p313-a2-d1", "LCA(10, 14)", ["Node", "Both < or >?", "Move"], [[8, "both > 8", "right -> 12"], [12, "10 < 12 < 14", "SPLIT -> 12!"]]),
                   "O(H)", "O(H)", "Single path traversal.", "Uses recursion stack when simple `while` loop gives `O(1)` space.", vis="tree"),
            ap_obj("a3", "Iterative BST Split-Point Walk (`O(H)`, `O(1)` Space)", "optimal", True, "While `root`: move left if both `< root->data`, right if both `> root->data`, else immediately return `root`.",
                   "Tail recursion directly converted into a single loop with zero auxiliary space.",
                   ["While `root != nullptr`: compare `root->data` with `n1->data` and `n2->data`; descend single side or return `root`."],
                   c313_3, "8\n12",
                   make_trace("p313-a3-d1", "8->(4, 12->(10, 14))", ["Query", "Path Visited", "LCA"], [
                       ["(4, 14)", "8 (4 < 8 < 14 -> split!)", 8],
                       ["(10, 14)", "8 (both >) -> 12 (10 < 12 < 14)", 12],
                   ]), "O(H)", "O(1)", "Follows one downward path in constant memory.", "Assumes both `n1` and `n2` actually exist in the BST.", vis="tree")],
        "Walk iteratively down ONLY when BOTH targets lie strictly on the same side (`both < root` or `both > root`); the first split IS the LCA (`O(H), O(1)`)!",
        "LCA of two nodes inside a BST.",
        ["Using `O(N)` general BT LCA in a BST interview when `O(H), O(1)` iterative split takes 5 lines!"],
        ["One target is root (`LCA(12, 14) = 12`)", "Skewed BST (`H = N`)"],
        "Point out how Iterative BST LCA takes literally `O(1)` space unlike Binary Tree LCA (`O(H)`).",
        "Iterative single-path descent while both targets share one side (`O(H)` time, `O(1)` space).",
        ["Added self-contained `main()` drivers (missing in PDF for all 3 approaches)."], [291, 305]
    )

    # #314 Construct BST from Preorder Traversal
    c314_1 = INC + tn_helper + """TreeNode* insertBST(TreeNode* root, int key) {
    if (!root) return new TreeNode(key);
    if (key < root->val) root->left = insertBST(root->left, key);
    else if (key > root->val) root->right = insertBST(root->right, key);
    return root;
}

TreeNode* bstFromPreorderInsert(const vector<int>& pre) {
    TreeNode* root = nullptr;
    for (int key : pre) root = insertBST(root, key);
    return root;
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = bstFromPreorderInsert({10, 5, 1, 7, 40, 50});
    inorder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    c314_2 = INC + tn_helper + """TreeNode* constructSplit(const vector<int>& pre, int low, int high) {
    if (low > high) return nullptr;
    TreeNode* root = new TreeNode(pre[low]);
    int i = low + 1;
    while (i <= high && pre[i] < root->val) i++;
    root->left = constructSplit(pre, low + 1, i - 1);
    root->right = constructSplit(pre, i, high);
    return root;
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    vector<int> pre = {10, 5, 1, 7, 40, 50};
    TreeNode* root = constructSplit(pre, 0, (int)pre.size() - 1);
    inorder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    c314_3 = INC + tn_helper + """TreeNode* constructBound(const vector<int>& pre, int& idx, long long minVal, long long maxVal) {
    if (idx >= (int)pre.size()) return nullptr;
    int key = pre[idx];
    if (key <= minVal || key >= maxVal) return nullptr;
    TreeNode* root = new TreeNode(key);
    idx++;
    root->left = constructBound(pre, idx, minVal, key);
    root->right = constructBound(pre, idx, key, maxVal);
    return root;
}

TreeNode* bstFromPreorder(const vector<int>& pre) {
    int idx = 0;
    return constructBound(pre, idx, LLONG_MIN, LLONG_MAX);
}

void inorder(const TreeNode* r) { if (!r) return; inorder(r->left); cout << r->val << " "; inorder(r->right); }
void deleteTree(TreeNode* r) { if (!r) return; deleteTree(r->left); deleteTree(r->right); delete r; }

int main() {
    TreeNode* root = bstFromPreorder({10, 5, 1, 7, 40, 50});
    inorder(root);
    cout << "\\n";
    deleteTree(root);
    return 0;
}"""
    std_problem(
        314, "BST Construction & Merging", ["Upper-Bound Recursive Preorder Builder (`O(N)`)"],
        "Construct the unique Binary Search Tree given its `preorder` traversal array.",
        "Integer vector `preorder` of unique keys.", "Root of reconstructed BST (verified by sorted inorder).",
        ["Remember Preorder visits `Root -> Left (< Root) -> Right (> Root)`", "Because BST Inorder IS `sort(preorder)`, upper/lower range bounds eliminate both sorting (`O(N log N)`) and scanning (`O(N^2)`) -> strict `O(N)`!"],
        "`pre = [10, 5, 1, 7, 40, 50]` -> Inorder `1 5 7 10 40 50 `.",
        ["Inserting elements one by one or linearly scanning for the first `pre[i] > root` costs `O(N^2)` on skewed BSTs.",
         "Instead, walk a single shared cursor `idx` forward using BST range bounds `(minVal, maxVal)` (or just `upperBound`, since Preorder naturally visits left values before right!): if `pre[idx]` violates the subtree range, backtrack in `O(1)`, visiting each array element at most once!"],
        [
            ap_obj("a1", "Repeated Standard BST Insertion (`O(N^2)` Worst)", "brute", True, "Insert each `pre[i]` from root downward one by one.",
                   "Preorder root-first insertion always creates the matching BST.", ["Insert keys iteratively/recursively."],
                   c314_1, "1 5 7 10 40 50 ", make_trace("p314-a1-d1", "pre=[10,5,1,7,40,50]", ["Inserted", "Result"], [["10 -> 5 -> 1 -> 7 -> 40 -> 50", "1 5 7 10 40 50"]]),
                   "O(N^2) worst / O(N log N) avg", "O(N)", "Skewed ascending/descending input inserts in quadratic total time.", "Too slow (`O(N^2)`) when skewed.", vis="tree"),
            ap_obj("a2", "Linear Scan for First Greater Element Split (`O(N^2)`)", "better", True, "Make `pre[low]` root, scan `i` until `pre[i] > pre[low]`, split left `[low+1..i-1]` and right `[i..high]`.",
                   "All elements `< root` precede the first `> root` in preorder.", ["Linear scan for split index `i` and recurse."],
                   c314_2, "1 5 7 10 40 50 ", make_trace("p314-a2-d1", "[10,5,1,7,40,50]", ["Root", "Split i", "Subranges"], [[10, "i=4 (40)", "[5,1,7] / [40,50]"]]),
                   "O(N^2) worst", "O(N)", "Sorted preorder triggers full scan at each node.", "Quadratic on skewed inputs.", vis="tree"),
            ap_obj("a3", "Range-Bounded Shared Cursor `idx` (`O(N)` Time)", "optimal", True, "Carry shared `int& idx` and valid `(minVal, maxVal)` in `long long`; consume `pre[idx++]` iff inside bounds, passing `(min, key)` left and `(key, max)` right.",
                   "Every node creates 1 object and performs at most 2 failed bound checks across child slots -> amortized `O(N)`.",
                   ["Init `idx = 0` with `(LLONG_MIN, LLONG_MAX)`.", "If `idx >= n` or `pre[idx]` outside `(minVal, maxVal)`, return `nullptr`.", "Create `root(pre[idx++])`, recurse left `(minVal, key)` then right `(key, maxVal)`."],
                   c314_3, "1 5 7 10 40 50 ",
                   make_trace("p314-a3-d1", "pre=[10,5,1,7,40,50]", ["idx (pre[idx])", "Range (min, max)", "Built Node / Backtrack"], [
                       ["0 (10)", "(-inf, +inf)", "create 10; go L(-inf,10)"],
                       ["1 (5)", "(-inf, 10)", "create 5; go L(-inf,5)"],
                       ["2 (1)", "(-inf, 5)", "create 1; 7 fails (-inf,1) & (1,5) -> backtrack"],
                       ["3 (7)", "(5, 10)", "create 7; 40 fails (5,10) -> backtrack to R(10,+inf)"],
                       ["4 (40) -> 5 (50)", "(10, +inf)", "create 40 -> 50 -> done!"],
                   ]), "O(N)", "O(H)", "Each element in `pre` is consumed once; failing bound checks at most 2x per node (`<= 3N` steps total).", "Used `long long` bounds so `INT_MIN` and `INT_MAX` keys build cleanly!", vis="tree")],
        "Carry shared `int& idx` + `long long` range `(minVal, maxVal)`: consume `pre[idx++]` when in range, passing `(min, key)` left & `(key, max)` right in `O(N)`!",
        "Construct BST solely from its Preorder array in O(N).",
        ["Passing `idx` by value instead of `int& idx` — rebuilds duplicate/wrong nodes on right subtree!", "Using `INT_MIN`/`INT_MAX` with `int` (`<=`/`>=`) breaks if array itself contains `INT_MIN`/`INT_MAX` (use `long long`!)."],
        ["Strictly increasing `[1,2,3,4]` (right-skewed) -> `O(N)`", "Strictly decreasing `[4,3,2,1]` (left-skewed) -> `O(N)`"],
        "Mention why you don't even need `minVal` in Preorder (just `upperBound`!), though keeping `(minVal, maxVal)` mirrors Validate BST (#312) cleanly.",
        "Shared cursor `int& idx` + `(min, max)` range recursion constructs BST from Preorder in `O(N)`.",
        ["Promoted range bounds in Approach 3 to `long long` (`LLONG_MIN`, `LLONG_MAX`) and added `deleteTree` cleanup cleanly."], [312, 298]
    )

    # #315 Inorder Successor / Predecessor in Binary Search Tree
    c315_1 = INC + tn_helper + """void inorder(const TreeNode* r, vector<int>& arr) {
    if (!r) return;
    inorder(r->left, arr);
    arr.push_back(r->val);
    inorder(r->right, arr);
}

pair<int, int> findPreSucBrute(const TreeNode* root, int key) {
    vector<int> arr;
    inorder(root, arr);
    int pre = -1, suc = -1;
    for (int x : arr) {
        if (x < key) pre = x;
        else if (x > key) { suc = x; break; }
    }
    return {pre, suc};
}

int main() {
    TreeNode n5(5), n3(3), n8(8), n2(2), n4(4), n7(7), n9(9);
    n5.left = &n3; n5.right = &n8;
    n3.left = &n2; n3.right = &n4;
    n8.left = &n7; n8.right = &n9;
    auto [p1, s1] = findPreSucBrute(&n5, 8);
    cout << p1 << " " << s1 << "\\n";
    return 0;
}"""
    c315_2 = INC + tn_helper + """pair<int, int> findPreSucTwoPass(const TreeNode* root, int key) {
    const TreeNode* pre = nullptr;
    const TreeNode* suc = nullptr;
    const TreeNode* cur = root;
    while (cur) {
        if (cur->val < key) { pre = cur; cur = cur->right; }
        else cur = cur->left;
    }
    cur = root;
    while (cur) {
        if (cur->val > key) { suc = cur; cur = cur->left; }
        else cur = cur->right;
    }
    return {pre ? pre->val : -1, suc ? suc->val : -1};
}

int main() {
    TreeNode n5(5), n3(3), n8(8), n2(2), n4(4), n7(7), n9(9);
    n5.left = &n3; n5.right = &n8;
    n3.left = &n2; n3.right = &n4;
    n8.left = &n7; n8.right = &n9;
    auto [p1, s1] = findPreSucTwoPass(&n5, 8);
    auto [p2, s2] = findPreSucTwoPass(&n5, 6);
    cout << p1 << " " << s1 << "\\n";
    cout << p2 << " " << s2 << "\\n";
    return 0;
}"""
    c315_3 = INC + tn_helper + """pair<int, int> findPreSucSinglePass(const TreeNode* root, int key) {
    const TreeNode* pre = nullptr;
    const TreeNode* suc = nullptr;
    const TreeNode* cur = root;
    while (cur) {
        if (cur->val == key) {
            // Fixed PDF omission: descend subtrees to find tighter child pre/suc!
            if (cur->left) {
                const TreeNode* p = cur->left;
                while (p->right) p = p->right;
                pre = p;
            }
            if (cur->right) {
                const TreeNode* s = cur->right;
                while (s->left) s = s->left;
                suc = s;
            }
            break;
        } else if (cur->val > key) {
            suc = cur;
            cur = cur->left;
        } else {
            pre = cur;
            cur = cur->right;
        }
    }
    return {pre ? pre->val : -1, suc ? suc->val : -1};
}

int main() {
    TreeNode n5(5), n3(3), n8(8), n2(2), n4(4), n7(7), n9(9);
    n5.left = &n3; n5.right = &n8;
    n3.left = &n2; n3.right = &n4;
    n8.left = &n7; n8.right = &n9;
    auto [p1, s1] = findPreSucSinglePass(&n5, 8);
    auto [p2, s2] = findPreSucSinglePass(&n5, 5);
    auto [p3, s3] = findPreSucSinglePass(&n5, 6);
    cout << p1 << " " << s1 << "\\n";
    cout << p2 << " " << s2 << "\\n";
    cout << p3 << " " << s3 << "\\n";
    return 0;
}"""
    std_problem(
        315, "BST Queries & Updates", ["Strict Floor/Ceil BST Traversal", "Single-Pass Subtree-Aware Fix"],
        "Find both the **Inorder Predecessor** (largest value strictly `< key`) and **Inorder Successor** (smallest value strictly `> key`) of `key` in a BST (works whether `key` exists in the tree or not).",
        "Root pointer `TreeNode* root` and integer `key`.", "Pair `(pre, suc)` (`-1` if none).",
        ["Strict inequalities `< key` (Predecessor) and `> key` (Successor), NOT `<=`/`>=` like Floor/Ceil!", "If `key` IS found at `cur`, any closer predecessor lies rightmost in `cur->left` and any closer successor lies leftmost in `cur->right`!"],
        "BST `[5, 3, 8, 2, 4, 7, 9]`: for `key = 8 -> (7, 9)`; `key = 5 -> (4, 7)`; absent `key = 6 -> (5, 7)`.",
        ["Just like Strict Ceil (`cur->val > key`: record `suc`, go left) and Strict Floor (`cur->val < key`: record `pre`, go right), two clean `O(H), O(1)` loops find `pre` and `suc` effortlessly.",
         "In a single pass, if `cur->val == key`, you MUST finish scanning `cur->left`'s rightmost child and `cur->right`'s leftmost child — simply breaking (as written in the PDF!) returns stale ancestor bounds (`5, null` instead of `7, 9` for `key = 8`!)."],
        [
            ap_obj("a1", "Full Inorder Array Scan (`O(N)`)", "brute", True, "Store sorted inorder vector and take largest `< key` and smallest `> key`.",
                   "Works even if `key` itself is missing from the BST.", ["Inorder traverse, track last `< key` and first `> key`."],
                   c315_1, "7 9", make_trace("p315-a1-d1", "Inorder [2,3,4,5,7,8,9], key=8", ["last < 8", "first > 8"], [[7, 9]]),
                   "O(N)", "O(N)", "Traverses whole tree instead of one root-to-leaf path.", "O(N) space and time.", vis="tree"),
            ap_obj("a2", "Two-Pass Strict Floor/Ceil Loops (`O(H)`, `O(1)` Space)", "better", True, "Pass 1: on `cur->val < key` save `pre` & go right, else go left; Pass 2: on `cur->val > key` save `suc` & go left, else go right.",
                   "Bypassing `==` down left (`<= key`) for `pre` or right (`>= key`) for `suc` automatically reaches `cur->left`'s rightmost and `cur->right`'s leftmost!",
                   ["Loop 1 (`pre`): `cur->val < key` -> `pre = cur, cur = right` else `left`.", "Loop 2 (`suc`): `cur->val > key` -> `suc = cur, cur = left` else `right`."],
                   c315_2, "7 9\n5 7", make_trace("p315-a2-d1", "key=8 on [5,3,8,2,4,7,9]", ["Pass", "Path Walked", "Result"], [
                       ["Predecessor", "5 (<8:pre=5)->8 (>=8 go L)->7 (<8:pre=7)", 7],
                       ["Successor", "5 (<=8 go R)->8 (<=8 go R)->9 (>8:suc=9)", 9],
                   ]), "O(2H) = O(H)", "O(1)", "Zero recursion, zero edge bugs when `key` hits root or missing values.", "Slightly cleaner than single-pass because no subtree rightmost/leftmost loop is needed!", vis="tree"),
            ap_obj("a3", "Single-Pass Search + Subtree Extremes (`O(H)`, `O(1)` Space)", "optimal", True, "Descend recording `suc` on left step and `pre` on right step; on `cur->val == key`, also take `max(cur->left)` and `min(cur->right)` if present.",
                   "Combines both ancestor tracking and subtree scanning into a single downward traversal.",
                   ["While `cur`: if `== key`, update `pre = rightmost(cur->left)` & `suc = leftmost(cur->right)` and `break`.", "If `cur->val > key`: `suc = cur, cur = cur->left`; else `pre = cur, cur = cur->right`."],
                   c315_3, "7 9\n4 7\n5 7",
                   make_trace("p315-a3-d1", "key=8 on [5,3,8,2,4,7,9]", ["cur", "Updated Ancestor/Subtree", "Final (pre, suc)"], [
                       [5, "5 < 8 -> pre = 5, go right", "(5, null)"],
                       [8, "hit 8! rightmost(left)=7, leftmost(right)=9", "(7, 9)"],
                   ]), "O(H)", "O(1)", "Single top-down pass of total depth `<= H`.", "CRITICAL: PDF Approach 3 broke immediately on `cur->val == key`, returning stale `(5, null)` instead of `(7, 9)` whenever `cur` had children!", vis="tree")],
        "Two-pass strict-Floor/Ceil loops are shortest & bug-free; in Single-Pass, NEVER `break` on `cur->val == key` without descending `rightmost(left)` & `leftmost(right)`!",
        "Find Inorder Predecessor and Inorder Successor in a BST.",
        ["PDF Approach 3 bug (p. 1335): executed `if (root->val == key) break;` and missed closer children in `root->left` / `root->right` (`5` & `null` instead of `7` & `9` for `key=8`)!", "PDF Approach 1 also crashed/skipped if `key` did not exist in the BST."],
        ["Key is root with both children (`key = 5 -> (4, 7)`)", "Key is NOT in the BST (`key = 6 -> (5, 7)`)", "Min node (`pre = -1`) or Max node (`suc = -1`)"],
        "Always highlight Approach 2's strict-Floor/Ceil symmetry (`cur->val < key` vs `cur->val > key`) alongside the fixed single-pass solution!",
        "Strict-Floor/Ceil two passes OR single-pass with `rightmost(left)` / `leftmost(right)` on exact hit -> `O(H), O(1)`.",
        ["CRITICAL SOURCE FIX: Fixed Approach 3 (PDF p. 1335) which broke immediately on `root->val == key` without scanning `cur->left`'s rightmost and `cur->right`'s leftmost children; also generalized Approach 1 when `key` is absent and added `main()` drivers."], [307, 308]
    )

    # #316 Merge 2 BSTs
    c316_1 = INC + node_helper + """void collectAll(const Node* root, vector<int>& arr) {
    if (!root) return;
    collectAll(root->left, arr);
    arr.push_back(root->data);
    collectAll(root->right, arr);
}

vector<int> mergeBSTsBrute(const Node* r1, const Node* r2) {
    vector<int> arr;
    collectAll(r1, arr);
    collectAll(r2, arr);
    sort(arr.begin(), arr.end());
    return arr;
}

int main() {
    Node a2(2), a1(1), a4(4); a2.left = &a1; a2.right = &a4;
    Node b3(3), b0(0), b5(5); b3.left = &b0; b3.right = &b5;
    auto res = mergeBSTsBrute(&a2, &b3);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c316_2 = INC + node_helper + """void inorder(const Node* root, vector<int>& arr) {
    if (!root) return;
    inorder(root->left, arr);
    arr.push_back(root->data);
    inorder(root->right, arr);
}

vector<int> mergeArrays(const vector<int>& a, const vector<int>& b) {
    vector<int> res;
    res.reserve(a.size() + b.size());
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] < b[j]) res.push_back(a[i++]);
        else res.push_back(b[j++]);
    }
    while (i < a.size()) res.push_back(a[i++]);
    while (j < b.size()) res.push_back(b[j++]);
    return res;
}

vector<int> mergeBSTs(const Node* r1, const Node* r2) {
    vector<int> a, b;
    inorder(r1, a);
    inorder(r2, b);
    return mergeArrays(a, b);
}

int main() {
    Node a3(3), a1(1), a5(5); a3.left = &a1; a3.right = &a5;
    Node b4(4), b2(2), b6(6); b4.left = &b2; b4.right = &b6;
    auto res = mergeBSTs(&a3, &b4);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        316, "BST Construction & Merging", ["Dual Inorder Sorted Two-Pointer Merge"],
        "Given two Binary Search Trees `root1` and `root2`, return all elements from both BSTs combined in ascending sorted order (retaining duplicates).",
        "Two BST roots `root1` and `root2`.", "Sorted merged integer vector.",
        ["Inorder traversal yields already-sorted lists `arr1`, `arr2` — merging two sorted arrays runs in linear `O(N + M)` time without sorting!"],
        "BST1 `[1, 3, 5]`, BST2 `[2, 4, 6]` -> `1 2 3 4 5 6`.",
        ["Brute collects both trees and sorts in `O((N+M) log(N+M))`.",
         "Because each BST's Inorder is ALREADY sorted, extracting `arr1` (`O(N)`) and `arr2` (`O(M)`) and merging with two pointers drops total time to strictly linear `O(N + M)`!"],
        [
            ap_obj("a1", "Collect All + `std::sort` (`O((N+M) log(N+M))`)", "brute", True, "Collect both trees into one array and call `std::sort`.",
                   "Correct on arbitrary trees, ignores BST sortedness.", ["Traverse both trees, `sort` combined list."],
                   c316_1, "0 1 2 3 4 5", make_trace("p316-a1-d1", "[2,1,4] + [3,0,5]", ["Combined", "Sorted"], [["[1,2,4,0,3,5]", "0 1 2 3 4 5"]]),
                   "O((N+M) log(N+M))", "O(N + M)", "Sorting wastes `log(N+M)` factor.", "Slower than `O(N + M)` two-pointer merge.", stl=["sort"], vis="tree"),
            ap_obj("a2", "Two Inorder Traversals + Linear Two-Pointer Merge (`O(N + M)`)", "optimal", True, "Extract sorted Inorder vectors `a`, `b` and merge linearly with indices `i`, `j`.",
                   "Merging two pre-sorted lists preserves duplicates and avoids comparison sorting completely.",
                   ["Collect `a = inorder(root1)`, `b = inorder(root2)`.", "Two-pointer `while (i < a.size() && j < b.size())` append smaller element, then drain remainder."],
                   c316_2, "1 2 3 4 5 6",
                   make_trace("p316-a2-d1", "a=[1,3,5], b=[2,4,6]", ["i / j", "Compare", "Appended"], [
                       ["0 / 0", "1 < 2", "1"], ["1 / 0", "3 > 2", "2"], ["1 / 1", "3 < 4", "3 -> 4 -> 5 -> 6"],
                   ]), "O(N + M)", "O(N + M)", "Visits every node once and scans each element once during merge.", "If asked to merge in `O(H1 + H2)` auxiliary space (not counting output) or build a balanced BST: iterate with two explicit BST stacks (#317) or build balanced BST from `res[mid]` recursively!", vis="tree")],
        "Inorder(BST1) + Inorder(BST2) -> linear two-pointer merge in `O(N + M)` (and rebuild balanced BST via `mid` if returning a tree!).",
        "Merge elements of two BSTs in sorted order.",
        ["Using `set` instead of `vector` — accidentally removes duplicate elements across the two BSTs!"],
        ["One or both trees empty", "Duplicate values across both trees kept via `<` / `else`"],
        "Mention the `O(H1 + H2)` explicit-stack iterator extension if interviewer asks to optimize auxiliary space beyond the output list!",
        "Extract both sorted Inorders and two-pointer merge in linear `O(N + M)`.",
        [], [317]
    )

    # #317 Two Sum In BST
    c317_1 = INC + tn_helper + """void inorderTraversal(const TreeNode* root, vector<int>& vals) {
    if (!root) return;
    inorderTraversal(root->left, vals);
    vals.push_back(root->val);
    inorderTraversal(root->right, vals);
}

bool findTargetBrute(const TreeNode* root, int k) {
    vector<int> vals;
    inorderTraversal(root, vals);
    int l = 0, r = (int)vals.size() - 1;
    while (l < r) {
        long long sum = (long long)vals[l] + vals[r];
        if (sum == k) return true;
        if (sum < k) l++;
        else r--;
    }
    return false;
}

int main() {
    TreeNode n5(5), n3(3), n6(6), n2(2), n4(4), n7(7);
    n5.left = &n3; n5.right = &n6; n3.left = &n2; n3.right = &n4; n6.right = &n7;
    cout << boolalpha << findTargetBrute(&n5, 9) << "\\n";
    return 0;
}"""
    c317_2 = INC + tn_helper + """void pushLeft(const TreeNode* node, stack<const TreeNode*>& st) {
    while (node) { st.push(node); node = node->left; }
}

void pushRight(const TreeNode* node, stack<const TreeNode*>& st) {
    while (node) { st.push(node); node = node->right; }
}

bool findTarget(const TreeNode* root, int k) {
    if (!root) return false;
    stack<const TreeNode*> stL, stR;
    pushLeft(root, stL);
    pushRight(root, stR);
    while (!stL.empty() && !stR.empty()) {
        const TreeNode* leftNode = stL.top();
        const TreeNode* rightNode = stR.top();
        if (leftNode == rightNode) break; // Two different nodes required
        long long sum = (long long)leftNode->val + rightNode->val;
        if (sum == k) return true;
        if (sum < k) {
            stL.pop();
            pushLeft(leftNode->right, stL);
        } else {
            stR.pop();
            pushRight(rightNode->left, stR);
        }
    }
    return false;
}

int main() {
    TreeNode n7(7), n3(3), n15(15), n9(9), n20(20);
    n7.left = &n3; n7.right = &n15; n15.left = &n9; n15.right = &n20;
    cout << boolalpha << findTarget(&n7, 22) << "\\n";
    cout << boolalpha << findTarget(&n7, 14) << "\\n";
    return 0;
}"""
    std_problem(
        317, "Inorder-Driven BST Problems", ["Forward & Reverse BST Iterator Stacks (`O(H)` Space)"],
        "Given a BST root and target `k`, return `true` if there exist **two distinct nodes** in the BST whose values sum to `k`.",
        "Root pointer `TreeNode* root` and integer `k`.", "`true` if pair sums to `k`, `false` otherwise.",
        ["Space-optimal interview solution uses TWO controlled BST iterator stacks (`O(H)` space) simulating two pointers without materializing the `O(N)` array!"],
        "`[7, 3, 15, null, null, 9, 20]`, `k = 22 -> true` (`7 + 15`); `k = 14 -> false` (must not pair `7` with itself!).",
        ["Materializing the full Inorder array makes Two-Sum a textbook two-pointer problem in `O(N)` space.",
         "Using **two explicit BST Iterator stacks** — `stL` yielding ascending values (`left` spine -> pop -> `pushLeft(right)`) and `stR` yielding descending values (`right` spine -> pop -> `pushRight(left)`) — runs the identical Two-Pointer sweep in **`O(H)` space**, stopping cleanly if `stL.top() == stR.top()`!"],
        [
            ap_obj("a1", "Inorder Vector + Two Pointers (`O(N)` Space)", "brute", True, "Dump BST inorder into a sorted vector, then converge left/right indices.",
                   "Two pointers work in `O(N)` on sorted array.", ["Inorder into `vals`, converge `l < r`."],
                   c317_1, "true", make_trace("p317-a1-d1", "[2,3,4,5,6,7], k=9", ["l / r", "Sum", "Action"], [["l=0(2), r=5(7)", 9, "Match -> true"]]),
                   "O(N)", "O(N)", "Linear traversal + linear scan.", "Uses `O(N)` memory instead of `O(H)`.", vis="tree"),
            ap_obj("a2", "Forward & Reverse BST Iterator Stacks (`O(H)` Space)", "optimal", True, "Maintain `stL` (min iterator) and `stR` (max iterator); step `stL` forward if sum `< k`, `stR` backward if sum `> k`, halt if `leftNode == rightNode`.",
                   "Simulates `l < r` two pointers lazily on the tree itself; each node enters each stack at most once (`O(N)` total time, `O(H)` space).",
                   ["`pushLeft(root, stL)` & `pushRight(root, stR)`.", "While `stL.top() != stR.top()` check sum: if `< k` pop `stL` and `pushLeft(leftNode->right)`; if `> k` pop `stR` and `pushRight(rightNode->left)`."],
                   c317_2, "true\nfalse",
                   make_trace("p317-a2-d1", "BST [7,3,15,9,20], k=22 & k=14", ["leftNode", "rightNode", "Sum vs Target", "Action"], [
                       [3, 20, "23 > 22", "pop 20, pushRight(null)"],
                       [3, 15, "18 < 22", "pop 3, pushLeft(null)"],
                       [7, 15, "22 == 22", "FOUND -> true!"],
                       ["7 (k=14)", "7 (k=14)", "leftNode == rightNode", "STOP -> false (distinct nodes!)"],
                   ]), "O(N)", "O(H)", "Amortized O(1) per iterator advance; stack depth bounded by tree height H.", "Notice `leftNode == rightNode` stops strictly before pairing a single node with itself (`7+7=14` -> false!).", stl=["stack"], vis="tree")],
        "Pair a forward BST iterator stack (`pushLeft` on `pop->right`) with a reverse stack (`pushRight` on `pop->left`); halt when `leftNode == rightNode`!",
        "Two Sum inside a Binary Search Tree in O(H) space.",
        ["Allowing `leftNode == rightNode` (`7 + 7 = 14`) — always break on `if (leftNode == rightNode) break;`!", "Forgetting reverse push goes `node->right` first, then on pop descends `rightNode->left` via `pushRight`!"],
        ["Even `k == 2 * node->val` with single copy of `node` returns `false` cleanly", "Empty tree -> `false`"],
        "Writing clean `BSTIterator(root, bool isReverse)` class makes this modular and super readable in interviews!",
        "Forward + Reverse BST iterator stacks converge in `O(N)` time, `O(H)` space, halting at `leftNode == rightNode`.",
        ["Removed Hinglish comments and added distinct-node trap test (`k = 14` on `[7,3,15,9,20]`)."], [311, 316]
    )

    # #318 Recover BST – Two Nodes are Swapped, Correct it
    c318_1 = INC + node_helper + """void findInorder(const Node* root, vector<int>& vals) {
    if (!root) return;
    findInorder(root->left, vals);
    vals.push_back(root->data);
    findInorder(root->right, vals);
}

void writeInorder(Node* root, const vector<int>& vals, int& idx) {
    if (!root) return;
    writeInorder(root->left, vals, idx);
    root->data = vals[idx++];
    writeInorder(root->right, vals, idx);
}

void recoverTreeSort(Node* root) {
    vector<int> vals;
    findInorder(root, vals);
    sort(vals.begin(), vals.end());
    int idx = 0;
    writeInorder(root, vals, idx);
}

void printInorder(const Node* r) { if (!r) return; printInorder(r->left); cout << r->data << " "; printInorder(r->right); }

int main() {
    Node n3(3), n1(1), n4(4), n2(2);
    n3.left = &n1; n3.right = &n4; n4.left = &n2; // Inorder [1,3,2,4] -> swap 3 & 2
    recoverTreeSort(&n3);
    printInorder(&n3);
    cout << "\\n";
    return 0;
}"""
    c318_2 = INC + node_helper + """void inorderFix(Node* root, Node*& first, Node*& middle, Node*& last, Node*& prev) {
    if (!root) return;
    inorderFix(root->left, first, middle, last, prev);
    if (prev && root->data < prev->data) {
        if (!first) {
            first = prev;
            middle = root;
        } else {
            last = root;
        }
    }
    prev = root;
    inorderFix(root->right, first, middle, last, prev);
}

void recoverTree(Node* root) {
    Node *first = nullptr, *middle = nullptr, *last = nullptr, *prev = nullptr;
    inorderFix(root, first, middle, last, prev);
    if (first && last) swap(first->data, last->data);
    else if (first && middle) swap(first->data, middle->data);
}

void printInorder(const Node* r) { if (!r) return; printInorder(r->left); cout << r->data << " "; printInorder(r->right); }

int main() {
    // Non-adjacent swap: [1, 6, 3, 2, 7]
    Node a3(3), a6(6), a2(2), a1(1), a7(7);
    a3.left = &a6; a3.right = &a2; a6.left = &a1; a2.right = &a7;
    recoverTree(&a3);
    printInorder(&a3);
    cout << "\\n";
    // Adjacent swap: [1, 3, 2, 4]
    Node b3(3), b1(1), b4(4), b2(2);
    b3.left = &b1; b3.right = &b4; b4.left = &b2;
    recoverTree(&b3);
    printInorder(&b3);
    cout << "\\n";
    return 0;
}"""
    std_problem(
        318, "Inorder-Driven BST Problems", ["1-Violation (`first/middle`) vs 2-Violation (`first/last`) Inorder Repair"],
        "Exactly two nodes in a BST were swapped by mistake. Restore the valid BST without changing tree structure.",
        "Root pointer `Node* root` of corrupted BST.", "Repaired BST (sorted Inorder).",
        ["Track violations `prev->data > cur->data` during Inorder traversal", "Non-adjacent swap creates **2 inversions** (`swap(first, last)`); adjacent swap creates **1 inversion** (`swap(first, middle)`)!"],
        "`[1, 6, 3, 2, 7] -> 1 2 3 6 7 `; adjacent `[1, 3, 2, 4] -> 1 2 3 4 `.",
        ["Swapping two elements in a sorted array either breaks sorted order in **two places** (`[1, 6, 3, 2, 7]` has `6 > 3` -> `first=6, middle=3` and `3 > 2` -> `last=2`, so swap `first` & `last`), or in **one adjacent place** (`[1, 3, 2, 4]` has `3 > 2` -> `first=3, middle=2, last=null`, so swap `first` & `middle`)."],
        [
            ap_obj("a1", "Collect Inorder, Sort, Rewrite Values (`O(N log N)`)", "brute", True, "Extract Inorder array, sort it, and overwrite node values in a second Inorder pass.",
                   "Repairs arbitrarily many value swaps without pointer manipulation.", ["Inorder -> `sort` -> second Inorder overwrite."],
                   c318_1, "1 2 3 4 ", make_trace("p318-a1-d1", "[1,3,2,4]", ["Sorted", "Rewritten"], [["[1,2,3,4]", "1 2 3 4"]]),
                   "O(N log N)", "O(N)", "Extra array + sort step.", "Slower & uses O(N) memory vs single O(N) O(H)-stack pass.", stl=["sort"], vis="tree"),
            ap_obj("a2", "Single Inorder Violation Pointers (`first, middle, last`, `O(N)`)", "optimal", True, "Track `prev`; on first drop `cur < prev` set `first = prev, middle = cur`; on second drop set `last = cur`. Swap `(first, last ? last : middle)`.",
                   "Exactly isolates the left outer outlier (`first`) and right inner/outer outlier (`middle` vs `last`) in one scan.",
                   ["Init `first = middle = last = prev = nullptr`.", "Inorder: whenever `prev && root->data < prev->data`: first time record `first = prev, middle = root`; second time record `last = root`; always update `prev = root`.", "If `first && last` swap `first, last`; else swap `first, middle`."],
                   c318_2, "1 2 3 6 7 \n1 2 3 4 ",
                   make_trace("p318-a2-d1", "[1, 6, 3, 2, 7]", ["prev -> root", "Violation?", "Pointers"], [
                       ["1 -> 6", "No", "prev=6"],
                       ["6 -> 3", "DROP #1!", "first=6, middle=3"],
                       ["3 -> 2", "DROP #2!", "last=2 => swap(first=6, last=2) -> [1,2,3,6,7]"],
                   ]), "O(N)", "O(H)", "Single Inorder pass; replacing recursion with Morris Inorder (#302) drops space to strictly `O(1)`!", "Always test BOTH adjacent (1 violation) and non-adjacent (2 violations) swap cases!", vis="tree")],
        "Track `prev` during Inorder: 1st drop saves `first=prev, middle=cur`; 2nd drop saves `last=cur`. Swap `(first, last)` if 2 drops else `(first, middle)`!",
        "Fix a BST where exactly two nodes were swapped.",
        ["Recording `first` only without saving `middle` — crashes/fails on adjacent swaps where a 2nd inversion never occurs!", "Passing `first, middle, last, prev` by value instead of reference `&` (`Node*&`)."],
        ["Adjacent swapped nodes (`[1, 3, 2, 4]`) -> only 1 violation (`last == nullptr`)", "Non-adjacent swapped nodes (`[1, 6, 3, 2, 7]`) -> 2 violations"],
        "Mention **Morris Inorder** as the true `O(1)` space follow-up for LeetCode 99!",
        "Inorder scan tracking `first, middle, last`: swap `(first, last)` for 2 drops or `(first, middle)` for 1 drop.",
        ["Added complete `main()` drivers (missing in PDF) testing both adjacent and non-adjacent swaps, and removed Hinglish comments."], [302, 312]
    )

    # #319 Largest BST in Binary Tree
    c319_1 = INC + """struct TreeNode {
    int data;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int val) : data(val) {}
};

bool isBst(const TreeNode* r, long long mn, long long mx) {
    if (!r) return true;
    if (r->data <= mn || r->data >= mx) return false;
    return isBst(r->left, mn, r->data) && isBst(r->right, r->data, mx);
}

int countNodes(const TreeNode* r) {
    return r ? 1 + countNodes(r->left) + countNodes(r->right) : 0;
}

int largestBstBrute(const TreeNode* root) {
    if (!root) return 0;
    if (isBst(root, LLONG_MIN, LLONG_MAX)) return countNodes(root);
    return max(largestBstBrute(root->left), largestBstBrute(root->right));
}

int main() {
    TreeNode n20(20), n15(15), n40(40), n14(14), n18(18), n30(30), n60(60), n17(17), n16(16), n19(19), n50(50);
    n20.left = &n15; n20.right = &n40;
    n15.left = &n14; n15.right = &n18; n14.right = &n17;
    n18.left = &n16; n18.right = &n19;
    n40.left = &n30; n40.right = &n60; n60.left = &n50;
    cout << largestBstBrute(&n20) << "\\n";
    return 0;
}"""
    c319_2 = INC + """struct TreeNode {
    int data;
    TreeNode *left = nullptr, *right = nullptr;
    TreeNode(int val) : data(val) {}
};

struct NodeValue {
    long long minNode, maxNode;
    int maxSize;
};

NodeValue helper(const TreeNode* node) {
    if (!node) return {LLONG_MAX, LLONG_MIN, 0};
    NodeValue left = helper(node->left);
    NodeValue right = helper(node->right);
    if (left.maxNode < node->data && node->data < right.minNode) {
        return {
            min((long long)node->data, left.minNode),
            max((long long)node->data, right.maxNode),
            left.maxSize + right.maxSize + 1
        };
    }
    return {LLONG_MIN, LLONG_MAX, max(left.maxSize, right.maxSize)};
}

int largestBST(const TreeNode* root) {
    return helper(root).maxSize;
}

int main() {
    TreeNode n20(20), n15(15), n40(40), n14(14), n18(18), n30(30), n60(60), n17(17), n16(16), n19(19), n50(50);
    n20.left = &n15; n20.right = &n40;
    n15.left = &n14; n15.right = &n18; n14.right = &n17;
    n18.left = &n16; n18.right = &n19;
    n40.left = &n30; n40.right = &n60; n60.left = &n50;
    cout << largestBST(&n20) << "\\n";
    return 0;
}"""
    std_problem(
        319, "Inorder-Driven BST Problems", ["Top-Down Validate Brute", "Postorder Bottom-Up `{min, max, maxSize}` DP"],
        "Given the root of a general Binary Tree, find the node count (**size**) of the largest subtree within it that is a valid **Binary Search Tree**.",
        "Root pointer `TreeNode* root`.", "Integer size of largest BST subtree.",
        ["Bottom-up Postorder merges subtree validity and size in ONE pass via `{minNode, maxNode, maxSize}`", "On INVALID node, return `{LLONG_MIN, LLONG_MAX, max(L.maxSize, R.maxSize)}` — guarantees NO ancestor above it can satisfy `left.maxNode < val < right.minNode`!"],
        "Tree rooted at `20` where `14 -> right 17` breaks `15`'s left subtree while `18 -> (16, 19)` (`3`) and `40 -> (30, 60 -> left 50)` (`4`) are valid BSTs -> largest BST size = `4`.",
        ["Every node `x` forms a valid BST iff BOTH children are valid BSTs AND `left.maxNode < x->data < right.minNode`.",
         "By propagating `{LLONG_MAX, LLONG_MIN, 0}` on `nullptr` (neutral identity for `min`/`max`!) and `{LLONG_MIN, LLONG_MAX, max(...)}` on failure (poison sentinel!), we never even need an explicit `bool isBST` flag and compute the exact answer in single-pass `O(N)`!"],
        [
            ap_obj("a1", "Top-Down Check `isBst` at Each Node (`O(N^2)`)", "brute", True, "If `isBst(root)` return `countNodes(root)`; otherwise recurse `max(left, right)`.",
                   "Validates every subtree top-down.", ["Call `isBst(node)` and `countNodes(node)` at each node."],
                   c319_1, "4", make_trace("p319-a1-d1", "Root 20", ["Subtree", "isBST?", "Size"], [[20, "No (17 > 15)", "check L & R"], [40, "Yes (30 < 40 < 50 < 60)", 4]]),
                   "O(N^2)", "O(H)", "Re-scans child subtrees at every ancestor.", "Quadratic in skewed non-BSTs (Note: PDF Brute code actually already used the `O(N)` bottom-up struct!).", vis="tree"),
            ap_obj("a2", "Bottom-Up Postorder Tuple `{minNode, maxNode, maxSize}` (`O(N)`)", "optimal", True, "Return `{LLONG_MAX, LLONG_MIN, 0}` for null; if `left.max < val < right.min`, return `{min(val, L.min), max(val, R.max), L.size + R.size + 1}`, else poison `{LLONG_MIN, LLONG_MAX, max(L.size, R.size)}`.",
                   "Sentinel bounds `(LLONG_MIN, LLONG_MAX)` cleanly disqualify all strict ancestors while bubbling up `maxSize` intact.",
                   ["Base `!node`: return `{LLONG_MAX, LLONG_MIN, 0}`.", "Compute `left = helper(node->left)` and `right = helper(node->right)`.", "If `left.maxNode < node->data && node->data < right.minNode`: return merged valid tuple.", "Else return `{LLONG_MIN, LLONG_MAX, max(left.maxSize, right.maxSize)}`."],
                   c319_2, "4",
                   make_trace("p319-a2-d1", "20->(15->(14->R17, 18->(16,19)), 40->(30, 60->L50))", ["Node", "left.max < val < right.min?", "Returned {min, max, maxSize}"], [
                       ["17 / 14", "true", "{14, 17, 2}"],
                       ["15", "17 < 15? FALSE!", "{LLONG_MIN, LLONG_MAX, 3} (from node 18)"],
                       ["40", "30 < 40 < 50 TRUE!", "{30, 60, 4}"],
                       ["20", "LLONG_MAX < 20? FALSE!", "{LLONG_MIN, LLONG_MAX, max(3,4)=4}"],
                   ]), "O(N)", "O(H)", "Every node visited once in bottom-up postorder.", "Using `LLONG_MIN`/`LLONG_MAX` avoids edge failure if node values equal `INT_MIN` or `INT_MAX`!", vis="tree")],
        "Postorder `{min, max, maxSize}`: null = `{+inf, -inf, 0}`; valid -> merge & sum+1; invalid -> `{LLONG_MIN, LLONG_MAX, max(L, R)}`!",
        "Find size of the largest BST subtree inside a Binary Tree.",
        ["Initializing `nullptr` to `{INT_MIN, INT_MAX, 0}` instead of `{+inf, -inf, 0}` — flips valid vs poison sentinels completely backwards!", "Using `INT_MIN`/`INT_MAX` with `int` fails if tree node values actually equal `INT_MIN` or `INT_MAX` (`left.maxNode < INT_MAX` works, wait: poison `{INT_MIN, INT_MAX}` would STILL succeed if `node->data == INT_MAX` wasn't caught unless 64-bit `LLONG_MIN`/`LLONG_MAX` is used!)."],
        ["Empty tree -> `0`", "Leaf node / `INT_MIN` or `INT_MAX` value handled safely via `long long`"],
        "Always highlight how `null` uses `{+inf, -inf}` while invalid uses `{-inf, +inf}` — crystal-clear contrast!",
        "Postorder `{min, max, maxSize}` (`+inf,-inf,0` on null; `-inf,+inf,max` on fail) solves Largest BST in `O(N)`.",
        ["Implemented true `O(N^2)` Top-Down Brute in Approach 1 (PDF's Brute code already used bottom-up `O(N)` `Info`), promoted sentinel bounds to `long long`, and added runnable `main()` drivers (missing in PDF)."], [312]
    )

    finalize_chapter(304, 319, "binary-search-trees", BST_PATTERNS, "Binary Search Trees")


if __name__ == "__main__":
    build_bst()
