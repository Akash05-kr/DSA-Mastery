from dsa_gen_helpers import INC, ap_obj, finalize_chapter, make_trace, std_problem


def build_heaps():
    # #238 Introduction to Priority Queues using Binary Heaps (Theory)
    c238 = INC + """class BinaryMinHeap {
    vector<int> arr;
    int parent(int i) const { return (i - 1) / 2; }
    int left(int i) const { return 2 * i + 1; }
    int right(int i) const { return 2 * i + 2; }
    void heapifyDown(int idx) {
        int n = (int)arr.size();
        while (true) {
            int l = left(idx), r = right(idx), smallest = idx;
            if (l < n && arr[l] < arr[smallest]) smallest = l;
            if (r < n && arr[r] < arr[smallest]) smallest = r;
            if (smallest == idx) break;
            swap(arr[idx], arr[smallest]);
            idx = smallest;
        }
    }
public:
    void insert(int x) {
        arr.push_back(x);
        int k = (int)arr.size() - 1;
        while (k > 0 && arr[parent(k)] > arr[k]) {
            swap(arr[parent(k)], arr[k]);
            k = parent(k);
        }
    }
    int getMin() const { return arr.empty() ? INT_MAX : arr[0]; }
    int extractMin() {
        if (arr.empty()) return INT_MAX;
        int mini = arr[0];
        arr[0] = arr.back();
        arr.pop_back();
        if (!arr.empty()) heapifyDown(0);
        return mini;
    }
    void decreaseKey(int i, int val) {
        if (i < 0 || i >= (int)arr.size()) return;
        arr[i] = val;
        while (i > 0 && arr[parent(i)] > arr[i]) {
            swap(arr[parent(i)], arr[i]);
            i = parent(i);
        }
    }
    void removeAt(int i) {
        decreaseKey(i, INT_MIN);
        extractMin();
    }
};

int main() {
    BinaryMinHeap h;
    for (int x : {4, 1, 2, 6, 7, 3, 8, 5}) h.insert(x);
    cout << h.getMin() << " ";
    h.insert(-1); cout << h.getMin() << " ";
    h.decreaseKey(3, -2); cout << h.getMin() << " ";
    h.extractMin(); cout << h.getMin() << " ";
    h.removeAt(0); cout << h.getMin() << "\\n";
    return 0;
}"""
    std_problem(
        238, "Binary Heap Foundations", ["Complete Binary Tree Array Heap"],
        "Understand Priority Queues implemented via array-backed Binary Heaps: Complete Binary Tree parent/child indexing (`2i+1`, `2i+2`, `(i-1)/2`), `insert` (sift-up), `heapify` (sift-down), `extractMin`, `decreaseKey`, and `delete`.",
        "Sequence of Min-Heap operations.", "Minimum key after each step.",
        ["0-based array indexing: `left = 2i + 1`, `right = 2i + 2`, `parent = (i - 1) / 2`", "`Insert` & `DecreaseKey` bubble **UP**; `ExtractMin` & `Heapify` bubble **DOWN**"],
        "`{4,1,2,6,7,3,8,5} -> min 1`; `insert(-1) -> -1`; `decreaseKey(3,-2) -> -2`; `extractMin -> -1`; `delete(0) -> 1`.",
        ["Because a binary heap is always a complete binary tree, storing it flat in an array eliminates child pointers while maintaining `O(log N)` insertion/extraction and `O(1)` top lookup."],
        [ap_obj("a1", "Array-Backed Binary Min-Heap Operations", "neutral", True, "Maintain complete-tree array invariants with iterative sift-up and sift-down.",
                "Height of an `N`-node complete tree is `floor(log2 N)`, bounding all mutations at `O(log N)`.",
                ["`insert`: append to `arr.back()` and sift-up while `arr[parent] > arr[k]`.", "`extractMin`: move `arr.back()` to `arr[0]`, pop back, sift-down `heapifyDown(0)`.", "`delete(i)`: `decreaseKey(i, INT_MIN)` to lift to root, then `extractMin()`."],
                c238, "1 -1 -2 -1 1",
                make_trace("p238-d1", "Heap ops", ["Op", "Direction", "New Min"], [
                    ["insert(-1)", "sift UP", -1], ["decreaseKey(3,-2)", "sift UP", -2], ["extractMin()", "sift DOWN", -1], ["removeAt(0)", "sift UP+DOWN", 1],
                ]), "O(log N) insert/pop/delete; O(1) getMin", "O(N)", "Tree height is O(log N); iterative sift-down uses O(1) stack.", "In C++ STL, `priority_queue<int>` is Max-Heap; `greater<int>` makes Min-Heap.", vis="heap")],
        "Insert/DecreaseKey bubble UP (`(i-1)/2`); ExtractMin/Heapify bubble DOWN (`2i+1, 2i+2`).",
        "Core Binary Heap data structure operations & indexing.",
        ["Leaking raw `new int[]` buffers or writing recursive `Heapify` (`O(log N)` stack) instead of clean `vector<int>` + iterative sift-down (`O(1)` aux)."],
        ["Extract/delete on empty heap", "Single-element `extractMin()`"],
        "Point out C++ STL `std::priority_queue` is Max-Heap by default; pass `priority_queue<T, vector<T>, greater<T>>` for Min-Heap.",
        "Complete tree in array (`(i-1)/2`, `2i+1`, `2i+2`): bubble up on insert, down on extract.",
        ["Cleaned source stray `#include` line 163, extra closing brace line 349, and replaced raw `new[]` buffer with RAII `vector<int>`."], [239], kind="theory"
    )

    # #239 Min Heap and Max Heap Implementation
    c239_min = INC + """class MinHeap {
    vector<int> heap;
    void heapifyUp(int i) {
        while (i > 0) {
            int p = (i - 1) / 2;
            if (heap[p] > heap[i]) { swap(heap[p], heap[i]); i = p; }
            else break;
        }
    }
    void heapifyDown(int i) {
        int n = (int)heap.size();
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, sm = i;
            if (l < n && heap[l] < heap[sm]) sm = l;
            if (r < n && heap[r] < heap[sm]) sm = r;
            if (sm == i) break;
            swap(heap[i], heap[sm]);
            i = sm;
        }
    }
public:
    void insert(int val) { heap.push_back(val); heapifyUp((int)heap.size() - 1); }
    void removeMin() {
        if (heap.empty()) return;
        heap[0] = heap.back();
        heap.pop_back();
        if (!heap.empty()) heapifyDown(0);
    }
    int getMin() const { return heap.empty() ? -1 : heap[0]; }
};

int main() {
    MinHeap mh;
    for (int x : {10, 5, 20, 2}) mh.insert(x);
    cout << mh.getMin() << " ";
    mh.removeMin();
    cout << mh.getMin() << "\\n";
    return 0;
}"""
    c239_max = INC + """class MaxHeap {
    vector<int> heap;
    void heapifyUp(int i) {
        while (i > 0) {
            int p = (i - 1) / 2;
            if (heap[p] < heap[i]) { swap(heap[p], heap[i]); i = p; }
            else break;
        }
    }
    void heapifyDown(int i) {
        int n = (int)heap.size();
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, lg = i;
            if (l < n && heap[l] > heap[lg]) lg = l;
            if (r < n && heap[r] > heap[lg]) lg = r;
            if (lg == i) break;
            swap(heap[i], heap[lg]);
            i = lg;
        }
    }
public:
    void insert(int val) { heap.push_back(val); heapifyUp((int)heap.size() - 1); }
    void removeMax() {
        if (heap.empty()) return;
        heap[0] = heap.back();
        heap.pop_back();
        if (!heap.empty()) heapifyDown(0);
    }
    int getMax() const { return heap.empty() ? -1 : heap[0]; }
};

int main() {
    MaxHeap xh;
    for (int x : {10, 5, 20, 2}) xh.insert(x);
    cout << xh.getMax() << " ";
    xh.removeMax();
    cout << xh.getMax() << "\\n";
    return 0;
}"""
    std_problem(
        239, "Binary Heap Foundations", ["MinHeap / MaxHeap Sift-Up & Sift-Down"],
        "Implement both Min-Heap and Max-Heap classes supporting `O(log N)` insertion and root removal, plus `O(1)` root access.",
        "Stream of integers.", "Root after insertions and removal.",
        ["Min-Heap reverses only comparison operators (`<` / `>`) relative to Max-Heap!"],
        "`{10, 5, 20, 2}` -> MinHeap `2` then `5`; MaxHeap `20` then `10`.",
        ["Push to back and sift up until parent condition holds; remove root by moving back element to root, popping back, and sifting down against best child."],
        [
            ap_obj("a1", "Min-Heap Class (`heapifyUp` / `heapifyDown`)", "optimal", True, "Maintain parent <= children in an array vector.", "Root always holds global minimum.",
                   ["`insert`: push + sift-up `<`.", "`removeMin`: swap root with back, pop, sift-down `<`."],
                   c239_min, "2 5", make_trace("p239-a1-d1", "insert 10,5,20,2", ["Action", "Heap Array", "Root"], [
                       ["insert 10,5,20,2", "[2, 5, 20, 10]", 2], ["removeMin()", "[5, 10, 20]", 5],
                   ]), "O(log N) mut / O(1) peek", "O(N)", "Bounded by complete binary tree height.", "Static array vs `std::vector` dynamic resizing.", vis="heap"),
            ap_obj("a2", "Max-Heap Class (`heapifyUp` / `heapifyDown`)", "optimal", True, "Maintain parent >= children by flipping comparator direction.", "Root always holds global maximum.",
                   ["`insert`: push + sift-up `>`.", "`removeMax`: swap root with back, pop, sift-down `>`."],
                   c239_max, "20 10", make_trace("p239-a2-d1", "insert 10,5,20,2", ["Action", "Heap Array", "Root"], [
                       ["insert 10,5,20,2", "[20, 5, 10, 2]", 20], ["removeMax()", "[10, 5, 2]", 10],
                   ]), "O(log N) mut / O(1) peek", "O(N)", "Bounded by complete binary tree height.", "Mirror of Min-Heap.", vis="heap"),
        ],
        "Min-Heap vs Max-Heap differ only by `<` vs `>` in `heapifyUp` and `heapifyDown`.",
        "Custom Min-Heap and Max-Heap implementation.",
        ["Running `heapifyDown(0)` after `pop_back()` leaves `heap` empty (guard `if (!heap.empty())`)!"],
        ["Remove on single-element or empty heap"],
        "Notice negative insertion (`insert(-x)`) into a Max-Heap simulates a Min-Heap cleanly if needed!",
        "`heapifyUp` on push, swap-back + `heapifyDown(0)` on pop.",
        ["Added `if (!heap.empty())` guard before `heapifyDown(0)` and complete `main()` drivers omitted in source PDF."], [238, 241]
    )

    # #240 Check if an Array Represents a Min Heap
    c240 = INC + """bool isMinHeap(const vector<int>& nums) {
    int n = (int)nums.size();
    for (int i = 0; i <= (n / 2) - 1; i++) {
        int left = 2 * i + 1, right = 2 * i + 2;
        if (left < n && nums[i] > nums[left]) return false;
        if (right < n && nums[i] > nums[right]) return false;
    }
    return true;
}

int main() {
    cout << boolalpha << isMinHeap({10, 20, 30, 21, 23}) << "\\n";
    cout << boolalpha << isMinHeap({10, 20, 30, 25, 15}) << "\\n";
    return 0;
}"""
    std_problem(
        240, "Binary Heap Foundations", ["Internal-Node Parent <= Child Check"],
        "Given an integer array `nums`, verify whether it represents a valid binary Min-Heap.",
        "Integer array `nums`.", "`true` or `false`.",
        ["Nodes at indices `n/2 .. n-1` are leaves (zero children) — only internal nodes `0 .. n/2 - 1` need checking!"],
        "`[10, 20, 30, 21, 23] -> true`; `[10, 20, 30, 25, 15] -> false`.",
        ["Check every non-leaf parent `i in [0, n/2 - 1]`: `nums[i] <= nums[2i+1]` and (if `2i+2 < n`) `nums[i] <= nums[2i+2]`."],
        [ap_obj("a1", "Verify Non-Leaf Parent Inequalities", "optimal", True, "Loop `i = 0 .. (n/2) - 1` ensuring `nums[i]` does not exceed its existing left or right child.",
                "If every parent `<=` its children inductively, the heap property holds globally across the tree.",
                ["For `i = 0 .. (n/2) - 1`: check `left = 2*i+1` and `right = 2*i+2`.", "Return `false` on any violation; else `true`."],
                c240, "true\nfalse",
                make_trace("p240-d1", "[10, 20, 30, 25, 15]", ["Internal node i", "val", "Children", "Valid?"], [
                    [0, 10, "L:20, R:30", "10<=20, 10<=30 (ok)"],
                    [1, 20, "L:25, R:15", "20 > 15 -> FALSE!"],
                ]), "O(N)", "O(1)", "Checks strictly internal nodes `0 .. n/2 - 1`.", "O(1) extra memory.", vis="heap")],
        "Check only non-leaf indices `0 .. n/2 - 1`: `parent <= left` and `parent <= right` (if `< n`).",
        "Validate binary Min-Heap array property in O(N), O(1).",
        ["Forgetting `right < n` check when the last internal node has only a left child (even `n`)."],
        ["Empty or 1-element array -> true", "Even n (node `n/2 - 1` has no right child)"],
        "Explain why `n/2 .. n-1` are leaves in a 0-indexed complete binary tree (`2*(n/2) + 1 >= n`).",
        "Loop internal nodes `0 .. n/2 - 1`, verify `nums[i] <= children`.",
        [], [238, 241]
    )

    # #241 Convert Min Heap to Max Heap
    c241 = INC + """void maxHeapifyDown(vector<int>& arr, int i, int n) {
    while (true) {
        int l = 2 * i + 1, r = 2 * i + 2, largest = i;
        if (l < n && arr[l] > arr[largest]) largest = l;
        if (r < n && arr[r] > arr[largest]) largest = r;
        if (largest == i) break;
        swap(arr[i], arr[largest]);
        i = largest;
    }
}

void convertMinToMaxHeap(vector<int>& arr) {
    int n = (int)arr.size();
    if (n <= 1) return;
    for (int i = (n - 2) / 2; i >= 0; i--) maxHeapifyDown(arr, i, n);
}

int main() {
    vector<int> arr = {3, 5, 9, 6, 8, 20, 10, 12, 18, 9};
    convertMinToMaxHeap(arr);
    for (size_t i = 0; i < arr.size(); i++) cout << (i ? " " : "") << arr[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        241, "Binary Heap Foundations", ["Bottom-Up `O(N)` Floyd Build-Heap"],
        "Convert an array representing a Min-Heap into a valid Max-Heap in-place in `O(N)` time.",
        "Integer array `arr`.", "Valid Max-Heap arrangement.",
        ["Bottom-up `heapifyDown` from `(N - 2) / 2` down to `0` builds ANY heap in **`O(N)` linear time** (NOT `O(N log N)`!) because most nodes sit near the bottom with small height!"],
        "`{3, 5, 9, 6, 8, 20, 10, 12, 18, 9}` -> `20 18 10 12 9 9 3 5 6 8`.",
        ["Ignore that the input is a Min-Heap: build a Max-Heap from scratch in-place by running iterative `maxHeapifyDown` backward from the last internal node `(n - 2) / 2` up to root `0`."],
        [ap_obj("a1", "Bottom-Up Iterative Build-Max-Heap (`O(N)`)", "optimal", True, "Sift-down internal nodes from `(n - 2) / 2` down to `0` iteratively.",
                "Sum over heights `h` of `(N / 2^(h+1)) * h <= O(N)` strictly, and iterative sift-down guarantees `O(1)` auxiliary space!",
                ["Guard `n <= 1`.", "Loop `i = (n - 2) / 2` down to `0`: run `maxHeapifyDown(arr, i, n)`."],
                c241, "20 18 10 12 9 9 3 5 6 8",
                make_trace("p241-d1", "n = 10, start i = 4", ["Node i (val)", "Children", "Action"], [
                    ["4 (8)", "9 (9)", "swap 8 <-> 9"],
                    ["2 (9)", "20, 10", "swap 9 <-> 20"],
                    ["0 (3)", "18, 20", "sift 3 down -> root becomes 20!"],
                ]), "O(N) tight linear bound", "O(1) iterative", "Bottom-up build heap runs in O(N), not O(N log N).", "Top-down repeated insertion takes O(N log N); bottom-up sift-down takes O(N).", vis="heap")],
        "Run bottom-up `maxHeapifyDown` from `(N - 2) / 2` down to `0` -> strict `O(N)` time, `O(1)` iterative space.",
        "Convert Min-Heap to Max-Heap (or array to Heap in O(N)).",
        ["Claiming Build-Heap complexity is `O(N log N)` — bottom-up `heapify` is strictly `O(N)`!"],
        ["n == 0 or 1 -> early return", "Recursive vs iterative `heapifyDown` (`O(log N)` vs `O(1)` stack)"],
        "Be ready to cite the geometric series `sum(h / 2^(h+1)) = 2` proving `O(N)` time!",
        "Bottom-up iterative `maxHeapifyDown` from `(n - 2) / 2` down to `0` in O(N), O(1).",
        ["Converted recursive `MaxHeapify` (`O(log N)` stack) to iterative loop (`O(1)` stack) and added `n <= 1` guard cleanly."], [239, 240]
    )

    # #242 Kth Largest / Smallest Element in an Array
    c242_h = INC + """int kthLargestMinHeap(const vector<int>& nums, int k) {
    priority_queue<int, vector<int>, greater<int>> pq;
    for (int x : nums) {
        pq.push(x);
        if ((int)pq.size() > k) pq.pop();
    }
    return pq.empty() ? -1 : pq.top();
}

int main() {
    cout << kthLargestMinHeap({3, 2, 1, 5, 6, 4}, 2) << "\\n";
    cout << kthLargestMinHeap({-5, 4, 1, 2, -3}, 5) << "\\n";
    return 0;
}"""
    c242_q = INC + """int partitionDesc(vector<int>& nums, int left, int right) {
    int pivotIdx = left + (right - left) / 2;
    int pivot = nums[pivotIdx];
    swap(nums[left], nums[pivotIdx]);
    int ind = left + 1;
    for (int i = left + 1; i <= right; i++) {
        if (nums[i] > pivot) swap(nums[i], nums[ind++]);
    }
    swap(nums[left], nums[ind - 1]);
    return ind - 1;
}

int kthLargestQuickSelect(vector<int> nums, int k) {
    int n = (int)nums.size();
    if (k <= 0 || k > n) return -1;
    int left = 0, right = n - 1;
    while (left <= right) {
        int p = partitionDesc(nums, left, right);
        if (p == k - 1) return nums[p];
        if (p > k - 1) right = p - 1;
        else left = p + 1;
    }
    return -1;
}

int main() {
    cout << kthLargestQuickSelect({3, 2, 1, 5, 6, 4}, 2) << "\\n";
    cout << kthLargestQuickSelect({-5, 4, 1, 2, -3}, 5) << "\\n";
    return 0;
}"""
    std_problem(
        242, "Top-K & Selection", ["Fixed-Size Min-Heap (`O(N log K)`)", "QuickSelect (`O(N)` avg)"],
        "Find the `k`-th largest element in an unsorted integer array `nums` (by sorted order, not strictly distinct).",
        "Array `nums` and integer `k` (`1 <= k <= n`).", "`k`-th largest integer.",
        ["Min-Heap of size `k` retains the `k` largest elements so its top is the `k`-th largest (`O(N log K)` worst-case, works on streams!)", "QuickSelect achieves `O(N)` expected time in-place (`O(N^2)` worst case without median-of-medians or 3-way partition on duplicates)"],
        "`[3, 2, 1, 5, 6, 4], k=2 -> 5`; `[-5, 4, 1, 2, -3], k=5 -> -5`.",
        ["To find the `k`-th largest using a heap, maintain a Min-Heap capped at size `k` (popping the smallest whenever size exceeds `k`) — after scanning `N` items, `pq.top()` is exact.", "Alternatively, Hoare/Lomuto QuickSelect partitions around a pivot and narrows to only the side containing index `k - 1`."],
        [
            ap_obj("a1", "Min-Heap of Size `k` (`O(N log K)` Guaranteed)", "better", True, "Push items into Min-Heap, popping root whenever `size > k`.",
                   "Keeps strictly the top `k` largest elements; its minimum (`pq.top()`) is the `k`-th largest overall.",
                   ["Init Min-Heap `priority_queue<int, vector<int>, greater<int>>`.", "For each `x`: push `x`, `if (pq.size() > k) pq.pop()`.", "Return `pq.top()`."],
                   c242_h, "5\n-5", make_trace("p242-a1-d1", "[3,2,1,5,6,4], k=2", ["x", "Heap (k=2)", "Top"], [[5, "[5,3] -> cap2", 3], [6, "[6,5]", 5], [4, "[6,5]", 5]]),
                   "O(N log K) guaranteed", "O(K)", "Never degrades to O(N^2); works cleanly on streaming inputs (#250).", "Log-K factor vs O(N) average QuickSelect.", stl=["priority_queue"], vis="heap"),
            ap_obj("a2", "QuickSelect Descending Partition (`O(N)` Avg)", "optimal", True, "Partition descending around pivot; recurse iteratively only onto side containing `k - 1`.",
                   "Halving search range gives geometric sum `N + N/2 + N/4 + ... = 2N = O(N)` expected time.",
                   ["Guard `1 <= k <= n`.", "Partition so `> pivot` is left of `p`.", "If `p == k - 1` return `nums[p]`, else narrow `left`/`right`."],
                   c242_q, "5\n-5",
                   make_trace("p242-a2-d1", "[3,2,1,5,6,4], k=2 (target idx 1)", ["[L..R]", "pivot", "Placed idx p", "Next"], [
                       ["[0..5]", 1, 5, "5 > 1 -> left [0..4]"],
                       ["[0..4]", 5, 1, "p == k-1 -> return 5!"],
                   ]), "O(N) average, O(N^2) worst", "O(1) iterative", "In-place average linear time.", "Degrades to `O(N^2)` on all-equal arrays unless 3-way Dutch Flag partition or `std::nth_element` is used.", vis="heap"),
        ],
        "Min-Heap of size `k` gives guaranteed `O(N log K)` (and handles streams); QuickSelect gives `O(N)` expected in-place.",
        "K-th largest / smallest element selection.",
        ["Using a *Max*-Heap for `k`-th *largest* (`O(N log N)` space/time or popping K times after `O(N)` heapify) instead of keeping a size-`k` **Min-Heap**!"],
        ["k == 1 or k == n", "All duplicate elements (QuickSelect 3-way vs 2-way)"],
        "Know BOTH `O(N log K)` Min-Heap (stream-safe, worst-case safe) and `std::nth_element` (`Introselect`, worst-case `O(N log N)`, avg `O(N)`!).",
        "Size-k Min-Heap (`O(N log K)`) or QuickSelect (`O(N)` avg, `nth_element` in STL).",
        ["Added `k <= 0 || k > n` bounds guard and used `(int)` cast cleanly."], [250]
    )

    # #243 Sort K Sorted Array
    c243_b = INC + """vector<int> sortKSortedBrute(vector<int> arr) {
    sort(arr.begin(), arr.end());
    return arr;
}

int main() {
    auto r = sortKSortedBrute({6, 5, 3, 2, 8, 10, 9});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\\n";
    return 0;
}"""
    c243_o = INC + """vector<int> sortNearlySorted(const vector<int>& arr, int k) {
    int n = (int)arr.size();
    priority_queue<int, vector<int>, greater<int>> minHeap;
    vector<int> res;
    res.reserve(n);
    for (int i = 0; i < n; i++) {
        minHeap.push(arr[i]);
        if ((int)minHeap.size() > k) {
            res.push_back(minHeap.top());
            minHeap.pop();
        }
    }
    while (!minHeap.empty()) {
        res.push_back(minHeap.top());
        minHeap.pop();
    }
    return res;
}

int main() {
    auto r1 = sortNearlySorted({6, 5, 3, 2, 8, 10, 9}, 3);
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = sortNearlySorted({1, 4, 5, 2, 3, 6, 7, 8, 9, 10}, 2);
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        243, "Sliding-Window Min-Heap", ["K-Window Min-Heap Sort"],
        "Sort an array `arr` of size `N` where every element is at most `k` positions away from its sorted index, in `O(N log k)` time.",
        "Nearly-sorted array `arr` and integer `k`.", "Completely sorted array.",
        ["Because any element at target index `t` lies in `[0 .. min(n-1, t + k)]`, pushing elements and keeping a Min-Heap of size `k + 1` guarantees the next minimum sits at `minHeap.top()`!"],
        "`[6, 5, 3, 2, 8, 10, 9], k=3 -> 2 3 5 6 8 9 10`.",
        ["Maintain a sliding Min-Heap of capacity `k + 1`. Once the heap exceeds `k` items (i.e., holds `k + 1`), pop the minimum into the result before sliding right, then drain the remaining `<= k` items at the end."],
        [
            ap_obj("a1", "Standard Full Sort (`O(N log N)`)", "brute", True, "Ignore the `k`-sorted guarantee and call `std::sort`.", "Works on arbitrary unsorted arrays.", ["Call `sort(arr.begin(), arr.end())`."],
                   c243_b, "2 3 5 6 8 9 10", make_trace("p243-a1-d1", "k=3", ["std::sort"], [["O(N log N)"]]),
                   "O(N log N)", "O(1) in-place", "Ignores `k`-proximity property.", "Slower than `O(N log k)` when `k << N`.", stl=["sort"], vis="heap"),
            ap_obj("a2", "Min-Heap Window of Size `k + 1` (`O(N log k)`)", "optimal", True, "Stream elements through a Min-Heap popping minimum whenever size exceeds `k`, then drain.",
                   "The element belonging at output index `0` MUST lie among the first `k + 1` inputs (indices `0..k`), and inductively for every subsequent position.",
                   ["Loop `i = 0..n-1`: `minHeap.push(arr[i])`; if `(int)minHeap.size() > k`, emit `top()` and pop.", "Drain remaining heap elements."],
                   c243_o, "2 3 5 6 8 9 10\n1 2 3 4 5 6 7 8 9 10",
                   make_trace("p243-a2-d1", "[6,5,3,2,8,10,9], k=3", ["Pushed i", "Heap (size > 3?)", "Emitted"], [
                       ["0..2 (6,5,3)", "[3,5,6] (sz 3)", "-"],
                       ["3 (2)", "[2,3,5,6] -> pop!", 2],
                       ["4 (8)", "[3,5,6,8] -> pop!", 3],
                       ["drain", "5,6,8,9,10", "2 3 5 6 8 9 10"],
                   ]), "O(N log k)", "O(k + 1) = O(k)", "Every push/pop runs on heap of size <= `k + 1`.", "Beats `O(N log N)` whenever `k << N`.", stl=["priority_queue"], vis="heap"),
        ],
        "Maintain a Min-Heap of size `k + 1` (`if (pq.size() > k) pop to output`), then drain -> `O(N log k)`.",
        "Sort a K-sorted (nearly sorted) array faster than N log N.",
        ["Capping heap size at `k` instead of `k + 1` (`size > k` means we pop at `k + 1`! An element displaced by `k` slots spans `[0..k]` = `k + 1` items!)."],
        ["k == 0 (already sorted)", "k >= n -> handles gracefully without bounds bugs"],
        "Notice checking `if (pq.size() > k)` inside ONE unified loop eliminates separate `[0..k]` and `[k+1..n-1]` loops AND handles `k >= n` automatically!",
        "Unified Min-Heap push + pop when `size > k` + final drain in O(N log k).",
        ["Unified two loops into a single `if (pq.size() > k)` pass and removed trailing spaces cleanly."], [242]
    )

    # #244 Merge M Sorted Lists
    LIST_H = """struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x, ListNode* n = nullptr) : val(x), next(n) {}
};

ListNode* mkList(const vector<int>& a) {
    ListNode d(0);
    ListNode* t = &d;
    for (int x : a) { t->next = new ListNode(x); t = t->next; }
    return d.next;
}

"""
    c244_b = INC + LIST_H + """ListNode* mergeKBrute(const vector<ListNode*>& lists) {
    vector<int> vals;
    for (ListNode* cur : lists) {
        while (cur) { vals.push_back(cur->val); cur = cur->next; }
    }
    sort(vals.begin(), vals.end());
    ListNode dummy(0);
    ListNode* tail = &dummy;
    for (int v : vals) { tail->next = new ListNode(v); tail = tail->next; }
    return dummy.next;
}

int main() {
    vector<ListNode*> lists = {mkList({1, 4, 5}), mkList({1, 3, 4}), mkList({2, 6})};
    for (ListNode* c = mergeKBrute(lists); c; c = c->next) cout << c->val << (c->next ? " " : "\\n");
    return 0;
}"""
    c244_o = INC + LIST_H + """struct NodeGreater {
    bool operator()(const ListNode* a, const ListNode* b) const {
        return a->val > b->val;
    }
};

ListNode* mergeKLists(const vector<ListNode*>& lists) {
    priority_queue<ListNode*, vector<ListNode*>, NodeGreater> pq;
    for (ListNode* head : lists) {
        if (head) pq.push(head);
    }
    ListNode dummy(0);
    ListNode* tail = &dummy;
    while (!pq.empty()) {
        ListNode* node = pq.top();
        pq.pop();
        tail->next = node;
        tail = tail->next;
        if (node->next) pq.push(node->next);
    }
    return dummy.next;
}

int main() {
    vector<ListNode*> lists = {mkList({1, 4, 5}), mkList({1, 3, 4}), mkList({2, 6})};
    for (ListNode* c = mergeKLists(lists); c; c = c->next) cout << c->val << (c->next ? " " : "\\n");
    return 0;
}"""
    std_problem(
        244, "K-Way Heap Merge", ["Min-Heap K-Way Frontier"],
        "Merge `K` sorted singly linked lists (total `N` nodes) into one sorted linked list in `O(N log K)` time.",
        "Vector of `K` sorted `ListNode*` heads.", "Merged sorted linked list.",
        ["Remember `priority_queue` custom comparator `bool operator()(a, b)` returns `a->val > b->val` (true means `a` has LOWER priority than `b`, putting smallest at top!)", "Filter out `nullptr` heads BEFORE pushing to heap!"],
        "`[[1,4,5], [1,3,4], [2,6]]` -> `1 1 2 3 4 4 5 6`.",
        ["Keep only the current active front node of each of the `K` non-empty lists inside a Min-Heap. Repeatedly extract the smallest front node, attach it to the output chain, and push its `->next` successor."],
        [
            ap_obj("a1", "Collect All Values + Sort", "brute", True, "Flatten all `N` values into a vector, sort, and build new nodes.",
                   "Ignores existing per-list sorted order.", ["Extract, sort `O(N log N)`, rebuild."],
                   c244_b, "1 1 2 3 4 4 5 6", make_trace("p244-a1-d1", "3 lists", ["Extracted", "Sorted"], [["[1,4,5,1,3,4,2,6]", "1 1 2 3 4 4 5 6"]]),
                   "O(N log N)", "O(N)", "Does not leverage sorted inputs.", "Extra `O(N)` array & allocations.", stl=["sort"], vis="heap"),
            ap_obj("a2", "Min-Heap of `K` List Heads (`O(N log K)`)", "optimal", True, "Maintain at most `K` list heads in Min-Heap; pop smallest, attach to tail, and push `node->next` if non-null.",
                   "Heap size never exceeds `K`, so each of the `N` node extractions costs `O(log K)`.",
                   ["Push every non-null `lists[i]` into Min-Heap.", "While `!pq.empty()`: pop smallest `node`, link `tail->next = node`, push `node->next` if non-null."],
                   c244_o, "1 1 2 3 4 4 5 6",
                   make_trace("p244-a2-d1", "[1,4,5], [1,3,4], [2,6]", ["Heap Tops", "Popped", "Pushed Next"], [
                       ["1(L1), 1(L2), 2(L3)", "1(L1)", "4(L1)"],
                       ["1(L2), 2(L3), 4(L1)", "1(L2)", "3(L2)"],
                       ["2(L3), 3(L2), 4(L1)", "2(L3)", "6(L3)"],
                   ]), "O(N log K)", "O(K) heap", "Reuses existing `ListNode` objects with `O(K)` heap memory.", "Pairwise divide-and-conquer merge achieves `O(N log K)` with `O(1)` heap memory.", stl=["priority_queue"], vis="heap"),
        ],
        "Hold the active front pointer of each non-empty list in a Min-Heap (`a->val > b->val`); pop min and push `node->next` -> O(N log K).",
        "Merge K sorted linked lists / streams.",
        ["Using `<` instead of `>` in `priority_queue` comparator (turns it into a Max-Heap!).", "Pushing `nullptr` heads from empty lists into the heap -> null dereference in comparator!"],
        ["Empty input `{}` or `{nullptr, nullptr}`", "Single list"],
        "Mention Divide-and-Conquer pairwise merging (#140-style) drops auxiliary heap space from `O(K)` to `O(log K)` / `O(1)` iterative!",
        "Min-Heap of `K` active heads (`a->val > b->val`) merges in O(N log K).",
        ["Used stack `ListNode dummy(0)` instead of leaked `new ListNode(0)` and removed Hinglish inline comment."], [140, 150]
    )

    # #245 Replace Elements by Its Rank in the Array
    c245_b = INC + """vector<int> rankBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n);
    for (int i = 0; i < n; i++) {
        unordered_set<int> smaller;
        for (int j = 0; j < n; j++) if (arr[j] < arr[i]) smaller.insert(arr[j]);
        ans[i] = (int)smaller.size() + 1;
    }
    return ans;
}

int main() {
    auto r = rankBrute({20, 15, 26, 2, 98, 6});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\\n";
    return 0;
}"""
    c245_o = INC + """vector<int> replaceWithRank(const vector<int>& arr) {
    vector<int> sorted = arr;
    sort(sorted.begin(), sorted.end());
    unordered_map<int, int> rankMap;
    int r = 1;
    for (int x : sorted) {
        if (!rankMap.count(x)) rankMap[x] = r++;
    }
    vector<int> res;
    res.reserve(arr.size());
    for (int x : arr) res.push_back(rankMap[x]);
    return res;
}

int main() {
    auto r1 = replaceWithRank({20, 15, 26, 2, 98, 6});
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = replaceWithRank({1, 5, 8, 15, 8, 25, 9});
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    c245_h = INC + """vector<int> rankMinHeap(const vector<int>& arr) {
    int n = (int)arr.size();
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
    for (int i = 0; i < n; i++) pq.push({arr[i], i});
    vector<int> res(n);
    int r = 0, prevVal = 0;
    bool hasPrev = false;
    while (!pq.empty()) {
        auto [val, idx] = pq.top();
        pq.pop();
        if (!hasPrev || val != prevVal) { r++; prevVal = val; hasPrev = true; }
        res[idx] = r;
    }
    return res;
}

int main() {
    auto r2 = rankMinHeap({1, 5, 8, 15, 8, 25, 9});
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        245, "Sorting & Coordinate Compression", ["Sort + Rank Map", "Min-Heap Coordinate Compression"],
        "Replace every element of `arr` with its 1-based rank in sorted order, assigning identical values the exact same rank.",
        "Integer array `arr`.", "Array of 1-based ranks.",
        ["Equal values MUST receive the SAME rank (`[1, 5, 8, 15, 8, 25, 9] -> [1, 2, 3, 5, 3, 6, 4]`!)"],
        "`{20, 15, 26, 2, 98, 6} -> 4 3 5 1 6 2`; `{1, 5, 8, 15, 8, 25, 9} -> 1 2 3 5 3 6 4`.",
        ["Sort a copy of `arr` (or pop from a `(val, origIdx)` Min-Heap), incrementing `rank` ONLY when encountering a strictly new distinct value!"],
        [
            ap_obj("a1", "Count Smaller Distinct Elements per Item", "brute", True, "Insert strictly smaller values into a hash set per index; rank = `set.size() + 1`.",
                   "Counts distinct elements strictly less than `arr[i]`.", ["Nested scan with `unordered_set`."],
                   c245_b, "4 3 5 1 6 2", make_trace("p245-a1-d1", "arr[0]=20", ["Smaller distinct"], [["{2,6,15} size=3 -> rank 4"]]),
                   "O(N^2)", "O(N)", "Nested loop per element.", "Quadratic time.", stl=["unordered_set"], vis="heap"),
            ap_obj("a2", "Sort Copy + Rank Map (Coordinate Compression)", "optimal", True, "Sort a copy, map each distinct value to incrementing rank `1..D`, and substitute original array.",
                   "Preserves duplicates' equal ranks via `!rankMap.count(x)`.", ["Sort copy.", "Assign `rankMap[x] = r++` on first sight.", "Map original items."],
                   c245_o, "4 3 5 1 6 2\n1 2 3 5 3 6 4", make_trace("p245-a2-d1", "[1,5,8,15,8,25,9]", ["sorted", "rankMap"], [["1,5,8,8,9,15,25", "1:1, 5:2, 8:3, 9:4, 15:5, 25:6"]]),
                   "O(N log N)", "O(N)", "Single sort + linear rank assignment.", "Also solvable via `sort` + `unique` + `lower_bound` without hash map.", stl=["sort", "unordered_map"], vis="heap"),
            ap_obj("a3", "Min-Heap `(val, origIdx)` Streaming Rank", "optimal", True, "Pop `(val, origIdx)` in ascending order, incrementing `rank` only when `val != prevVal`.",
                   "Assigns ranks directly to `origIdx` without an auxiliary hash map!",
                   ["Push `{arr[i], i}` into Min-Heap.", "Pop while incrementing `r` ONLY when `val != prevVal` and assign `res[idx] = r`."],
                   c245_h, "1 2 3 5 3 6 4",
                   make_trace("p245-a3-d1", "[1, 5, 8, 15, 8, 25, 9]", ["Popped (val,idx)", "val==prev?", "rank"], [
                       ["(8, 2)", "no", 3], ["(8, 4)", "yes (same rank!)", 3], ["(9, 6)", "no", 4],
                   ]), "O(N log N)", "O(N)", "Replaces hash map with Min-Heap + 1 scalar `prevVal`.", "Source Approach 3 blindly decremented `rank--` (broken on duplicates!); fixed with `val != prevVal`.", stl=["priority_queue"], vis="heap"),
        ],
        "Sort or Min-Heap `(val, idx)`, incrementing rank ONLY on new distinct values (coordinate compression).",
        "Coordinate compression / rank transform preserving duplicate ties.",
        ["Source PDF Approach 3 (`MaxHeap`) unconditionally executed `rank--` per pop, which assigns DIFFERENT ranks to duplicate elements (`[1, 5, 8, 8]` -> `[1, 2, 4, 3]`)!"],
        ["Duplicates MUST tie on identical rank", "Negative values (`hasPrev` boolean avoids `prevVal = -1` collision!)"],
        "Mention STL Coordinate Compression idiom (`b = arr; sort + unique + lower_bound`) alongside Min-Heap.",
        "Assign 1-based rank on sorted values/heap pops, advancing rank only when `val != prevVal`.",
        ["Fixed source Approach 3 duplicate-ranking bug (`rank--` on every pop broke ties) using Min-Heap + `val != prevVal` tracking."], [242]
    )

    # #246 Task Scheduler
    c246_h = INC + """int leastIntervalHeap(const vector<char>& tasks, int n) {
    int freq[26] = {0};
    for (char t : tasks) freq[t - 'A']++;
    priority_queue<int> maxHeap;
    for (int f : freq) if (f > 0) maxHeap.push(f);
    int time = 0;
    while (!maxHeap.empty()) {
        vector<int> temp;
        int cycle = n + 1, used = 0;
        while (used < cycle && !maxHeap.empty()) {
            int cnt = maxHeap.top(); maxHeap.pop();
            if (cnt - 1 > 0) temp.push_back(cnt - 1);
            time++; used++;
        }
        for (int x : temp) maxHeap.push(x);
        if (maxHeap.empty()) break;
        time += (cycle - used); // Idle slots until next frame
    }
    return time;
}

int main() {
    cout << leastIntervalHeap({'A','A','A','B','B','B'}, 2) << "\\n";
    cout << leastIntervalHeap({'A','C','A','B','D','B'}, 1) << "\\n";
    return 0;
}"""
    c246_o = INC + """int leastIntervalMath(const vector<char>& tasks, int n) {
    int freq[26] = {0}, maxFreq = 0, maxCount = 0;
    for (char t : tasks) maxFreq = max(maxFreq, ++freq[t - 'A']);
    for (int f : freq) if (f == maxFreq) maxCount++;
    int frameSlots = (maxFreq - 1) * (n + 1) + maxCount;
    return max((int)tasks.size(), frameSlots);
}

int main() {
    cout << leastIntervalMath({'A','A','A','B','B','B'}, 2) << "\\n";
    cout << leastIntervalMath({'A','C','A','B','D','B'}, 1) << "\\n";
    cout << leastIntervalMath({'A','A','A','B','B','B'}, 0) << "\\n";
    return 0;
}"""
    std_problem(
        246, "Greedy Heap Scheduling", ["Max-Heap Cooldown Cycle", "Max-Frequency Frame Math"],
        "Given tasks `'A'..'Z'` (1 unit each) and cooldown `n` between identical tasks, find the minimum CPU intervals (including idles) to complete all tasks.",
        "Task letters and cooldown `n >= 0`.", "Minimum total CPU intervals.",
        ["Most frequent tasks constrain idle time! Put the `maxFreq` task on a grid of `maxFreq - 1` frames of width `n + 1`, plus `maxCount` trailing slots for tasks tied at `maxFreq`", "If enough other tasks fill all idle gaps, answer is simply `tasks.size()`!"],
        "`['A','A','A','B','B','B'], n=2 -> 8`; `['A','C','A','B','D','B'], n=1 -> 6`.",
        ["Simulation uses a Max-Heap to execute up to `n + 1` distinct highest-frequency tasks per cycle, padding idle slots if remaining tasks stay non-empty.", "Closed-form math counts frames directly: `max(N, (maxFreq - 1) * (n + 1) + maxCount)` in `O(N)`!"],
        [
            ap_obj("a1", "Max-Heap `(n + 1)`-Cycle Simulation", "better", True, "Pop up to `n + 1` highest-frequency tasks per round, decrement, re-push, and add idle remainder if heap non-empty.",
                   "Always scheduling the most frequent available task avoids stranding a high-count task alone with forced idles at the end.",
                   ["Count `freq[26]` and push >0 into Max-Heap.", "In each `(n + 1)` round: pop available tasks, decrement, hold remaining in `temp`, re-push; add idle `cycle - used` unless heap is empty."],
                   c246_h, "8\n6", make_trace("p246-a1-d1", "AAABBB, n=2", ["Cycle (width 3)", "Executed", "Total time"], [
                       [1, "A, B, idle", 3], [2, "A, B, idle", 6], [3, "A, B (heap empty -> stop!)", 8],
                   ]), "O(N log 26) = O(N)", "O(1) (<= 26 entries)", "Max-Heap has <= 26 elements.", "Also constructs an actual valid execution schedule.", stl=["priority_queue"], vis="heap"),
            ap_obj("a2", "Closed-Form Max-Frequency Frame Formula (`Supp.`)", "optimal", False, "Compute `max((int)tasks.size(), (maxFreq - 1) * (n + 1) + maxCount)` directly.",
                   "The `(maxFreq - 1)` gaps of size `n + 1` hold all tasks cleanly whenever `tasks.size() <= frameSlots`; otherwise excess tasks interleave into frames without any idle time!",
                   ["Find `maxFreq` across 26 letters and `maxCount` (how many letters hit `maxFreq`).", "Return `max((int)tasks.size(), (maxFreq - 1) * (n + 1) + maxCount)`."],
                   c246_o, "8\n6\n6",
                   make_trace("p246-a2-d1", "AAABBB, n=2", ["maxFreq", "maxCount", "frameSlots", "max(6, frame)"], [
                       [3, 2, "(3-1)*(2+1)+2 = 8", "max(6, 8) = 8"],
                   ]), "O(N)", "O(1)", "Two 26-letter passes, zero heap operations.", "Returns count only (use Heap simulation if interviewer asks for actual schedule).", vis="heap"),
        ],
        "Either simulate `(n + 1)`-wide Max-Heap rounds (`O(N)`) OR use `max(N, (maxFreq - 1)*(n + 1) + maxCount)` directly!",
        "CPU Task Scheduler with cooldown N.",
        ["Forgetting `max((int)tasks.size(), ...)` in formula when non-max tasks overflow idle slots (`AAABCD, n=1` gives formula `2*2 + 1 = 5 < 6`!)."],
        ["n == 0 -> tasks.size()", "Multiple tasks tied at `maxFreq`", "Idle slots exceeded by extra tasks"],
        "Present the Heap simulation first (constructive intuition), then show the 4-line math formula as O(1)-heap optimization!",
        "Max-Heap `(n + 1)` cycles OR `max(N, (maxFreq - 1)*(n + 1) + maxCount)`.",
        ["Added supplementary `O(N)` closed-form `leastIntervalMath` alongside source Max-Heap simulation cleanly."], [253]
    )

    # #247 Hands of Straights
    c247 = INC + """bool isNStraightHand(const vector<int>& hand, int groupSize) {
    if (groupSize <= 0 || (int)hand.size() % groupSize != 0) return false;
    map<int, int> freq;
    for (int card : hand) freq[card]++;
    for (auto& [start, cnt] : freq) {
        int need = cnt;
        if (need == 0) continue;
        for (int i = 0; i < groupSize; i++) {
            auto it = freq.find(start + i);
            if (it == freq.end() || it->second < need) return false;
            it->second -= need;
        }
    }
    return true;
}

int main() {
    cout << boolalpha << isNStraightHand({1,2,3,6,2,3,4,7,8}, 3) << "\\n";
    cout << boolalpha << isNStraightHand({1,2,3,4,5}, 4) << "\\n";
    return 0;
}"""
    std_problem(
        247, "Ordered Map Greedy", ["Smallest-Card Straight Grouping"],
        "Given integer array `hand` and `groupSize`, return whether all cards can be partitioned into groups of size `groupSize` where each group consists of consecutive integers.",
        "Card array `hand` and `groupSize`.", "`true` or `false`.",
        ["If `hand.size() % groupSize != 0`, impossible immediately", "ALWAYS start forming straights from the smallest remaining card `start` — it cannot extend downward, so ALL `count` copies of `start` MUST anchor straights `[start .. start + groupSize - 1]`!"],
        "`[1,2,3,6,2,3,4,7,8], 3 -> true`; `[1,2,3,4,5], 4 -> false`.",
        ["Tally frequencies inside an ordered `std::map<int, int>` (keys sorted ascending). Walk smallest-to-largest: if `start` has `count > 0`, batch-consume `count` copies of `start, start+1, ..., start+groupSize-1`, failing immediately if any card lacks frequency."],
        [ap_obj("a1", "Ordered Map Batch-Consume Greedy", "optimal", True, "Group from the minimum remaining card `start` in `std::map`, subtracting its full `count` across `groupSize` consecutive keys.",
                "Starting from the global minimum guarantees `start` has no smaller predecessor, uniquely forcing `start..start+groupSize-1`.",
                ["Check `hand.size() % groupSize == 0`.", "Build `map<int, int> freq`.", "For each `[start, count]` with `count > 0`: verify and subtract `count` from `start + i` for `i = 0..groupSize-1`."],
                c247, "true\nfalse",
                make_trace("p247-d1", "[1,2,3,6,2,3,4,7,8], k=3", ["start (count)", "Consume", "Map Left"], [
                    ["1 (1)", "1, 2, 3 -= 1", "2:1, 3:1, 4:1, 6:1, 7:1, 8:1"],
                    ["2 (1)", "2, 3, 4 -= 1", "6:1, 7:1, 8:1"],
                    ["6 (1)", "6, 7, 8 -= 1", "all zero -> true!"],
                ]), "O(N log N + N * groupSize) -> amortized O(N log N)? Wait: O(N log N) if skipping", "O(N)", "Wait: each card is subtracted at most once via `count`? Actually `for i = 0..groupSize-1` runs ONLY for distinct keys `start` with `count > 0` — up to `N / groupSize` groups => total inner steps <= `N`, each costing `O(log N)` map lookup = `O(N log N)`!", "A `priority_queue` over distinct sorted keys or `unordered_map` start-of-sequence approach drops time to `O(N)` expected.", stl=["map"], vis="heap")],
        "Start straights strictly at the smallest remaining key in `std::map`, batch-consuming `count` copies across `[start .. start + k - 1]`.",
        "Partition array into consecutive K-card groups.",
        ["Writing `if (freq[start + i] < count)` with `operator[]` — mutates/inserts missing keys into `std::map` while iterating! Use `freq.find(...)` cleanly."],
        ["groupSize == 1 -> always true", "hand.size() % groupSize != 0 -> false"],
        "Point out WHY batch-consuming `count` copies per `start` guarantees `total iterations <= N` (`O(N log N)` total, not `O(N * groupSize)`!).",
        "Sorted `map`: from each smallest non-zero card `start`, consume `count` across `[start..start+k-1]`.",
        ["Replaced `freq[start + i]` lookup with `freq.find(start + i)` to avoid inserting stray zero keys during map iteration, and removed Hinglish text."], [246]
    )

    # #248 Design Twitter
    c248 = INC + """class Twitter {
    unordered_map<int, vector<pair<int, int>>> tweets; // userId -> {(time, tweetId)}
    unordered_map<int, unordered_set<int>> following;
    int timer = 0;
public:
    void postTweet(int userId, int tweetId) {
        tweets[userId].push_back({timer++, tweetId});
    }
    void follow(int followerId, int followeeId) {
        if (followerId != followeeId) following[followerId].insert(followeeId);
    }
    void unfollow(int followerId, int followeeId) {
        following[followerId].erase(followeeId);
    }
    vector<int> getNewsFeed(int userId) {
        // Max-heap K-way merge over user's + followees' sorted (newest-at-back) tweet lists!
        using Entry = tuple<int, int, int, int>; // (timestamp, tweetId, listOwnerId, idxInVec)
        priority_queue<Entry> pq;
        auto pushLatest = [&](int uid) {
            auto it = tweets.find(uid);
            if (it != tweets.end() && !it->second.empty()) {
                int last = (int)it->second.size() - 1;
                auto [t, tid] = it->second[last];
                pq.push({t, tid, uid, last});
            }
        };
        pushLatest(userId);
        for (int f : following[userId]) pushLatest(f);
        vector<int> res;
        while (!pq.empty() && (int)res.size() < 10) {
            auto [t, tid, uid, idx] = pq.top();
            pq.pop();
            res.push_back(tid);
            if (idx > 0) {
                auto [nt, ntid] = tweets[uid][idx - 1];
                pq.push({nt, ntid, uid, idx - 1});
            }
        }
        return res;
    }
};

int main() {
    Twitter tw;
    tw.postTweet(1, 2); tw.postTweet(2, 6);
    for (int x : tw.getNewsFeed(1)) cout << x << " ";
    cout << "\\n";
    tw.follow(1, 2);
    for (int x : tw.getNewsFeed(1)) cout << x << " ";
    cout << "\\n";
    tw.unfollow(1, 2); tw.postTweet(1, 7);
    for (int x : tw.getNewsFeed(1)) cout << x << " ";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        248, "K-Way Heap Merge", ["K-Way Max-Heap Merge (Top 10 Recent)"],
        "Design a simplified Twitter supporting `postTweet`, `follow`, `unfollow`, and `getNewsFeed` (10 most recent tweet IDs from the user and followed users).",
        "Twitter API calls.", "10 most recent tweet IDs per `getNewsFeed`.",
        ["Guard `if (followerId != followeeId)` in `follow()` so self-following doesn't duplicate a user's own tweets in their feed!", "Since each user's tweet vector is ALREADY chronological (newest at back), running a K-way Max-Heap merge pulling at most 10 tweets avoids scanning every user's full tweet history!"],
        "`post(1,2), post(2,6)` -> `feed(1)=[2]`; `follow(1,2)` -> `feed(1)=[6, 2]`.",
        ["Instead of scanning ALL `T` historical tweets from every followee on each `getNewsFeed`, push only the latest tweet pointer `(time, tweetId, uid, idx)` per user (`<= F + 1` entries) into a Max-Heap and extract up to `10` recent tweets cleanly!"],
        [ap_obj("a1", "K-Way Max-Heap Merge Over Latest User Tweets (`O(F log F + 10 log F)`)", "optimal", True, "Push only the newest tweet index of `userId` and each followee into a Max-Heap, popping top 10 and stepping `idx - 1`.",
                "Only examines at most `F + 10` tweets total rather than all historical tweets across all followees.",
                ["`postTweet`: append `{timer++, tweetId}` to `tweets[userId]`.", "`follow`/`unfollow`: update `following[followerId]` (ignore self-follow).", "`getNewsFeed`: seed Max-Heap with back of `userId` + each followee, pop up to 10 pulling `idx - 1`."],
                c248, "2 \n6 2 \n7 2 ",
                make_trace("p248-d1", "tw operations", ["Op", "Feed(1) Top 10"], [
                    ["post(1,2), post(2,6)", "[2]"], ["follow(1,2)", "[6, 2]"], ["unfollow(1,2), post(1,7)", "[7, 2]"],
                ]), "post/follow/unfollow: O(1); getNewsFeed: O((F + 10) log F)", "O(Tweets + Edges)", "K-way merge touches only O(F) newest tweets instead of all T history.", "Even faster than scanning every tweet with a size-10 min-heap.", stl=["unordered_map", "unordered_set", "priority_queue"], vis="heap")],
        "Store `{timer++, tweetId}` chronologically per user, guard `followerId != followeeId`, and K-way Max-Heap merge just the back pointers up to 10.",
        "Design Twitter news feed (top 10 recent across K sorted streams).",
        ["Allowing `follow(1, 1)` (self-follow duplicates own tweets in feed!).", "Scanning all `O(TotalTweets)` history instead of just K latest pointers."],
        ["Self-follow (`followerId == followeeId`)", "Unfollow someone not followed", "User with 0 tweets"],
        "Mention why K-way merge from `.back()` scales cleanly to millions of historical tweets (`O(F log F)` vs `O(TotalTweets)`).",
        "Chronological per-user tweet lists + self-follow guard + K-way Max-Heap merge (cap 10).",
        ["Upgraded source full-tweet scan to K-way Max-Heap merge from each user's `.back()` (`O(F log F)` instead of scanning all historical tweets) and added self-follow guard."], [244]
    )

    # #249 Connect N Ropes with Minimum Cost
    c249_b = INC + """int minCostBrute(vector<int> arr) {
    int total = 0;
    while (arr.size() > 1) {
        sort(arr.begin(), arr.end());
        int cost = arr[0] + arr[1];
        total += cost;
        arr.erase(arr.begin(), arr.begin() + 2);
        arr.push_back(cost);
    }
    return total;
}

int main() {
    cout << minCostBrute({4, 3, 2, 6}) << "\\n";
    return 0;
}"""
    c249_o = INC + """long long minCostRopes(const vector<int>& arr) {
    if (arr.size() <= 1) return 0;
    priority_queue<long long, vector<long long>, greater<long long>> pq(arr.begin(), arr.end());
    long long res = 0;
    while (pq.size() > 1) {
        long long a = pq.top(); pq.pop();
        long long b = pq.top(); pq.pop();
        long long cost = a + b;
        res += cost;
        pq.push(cost);
    }
    return res;
}

int main() {
    cout << minCostRopes({4, 3, 2, 6}) << "\\n";
    cout << minCostRopes({5}) << "\\n";
    return 0;
}"""
    std_problem(
        249, "Greedy Heap Merging", ["Huffman / Min-Heap Optimal Merge"],
        "Given `N` rope lengths, connect all ropes into one where joining ropes of length `a` and `b` costs `a + b`. Return the minimum total connection cost.",
        "Integer rope lengths `arr`.", "Minimum total cost (`long long`).",
        ["Early merges get added repeatedly into later merges -> ALWAYS join the TWO SHORTEST ropes currently available (Huffman coding optimal merge tree)!", "Use `long long` for accumulated cost"],
        "`{4, 3, 2, 6} -> 29` (`(2+3)=5`, `(4+5)=9`, `(6+9)=15` -> `5+9+15 = 29`); `{5} -> 0`.",
        ["Put all rope lengths into a Min-Heap in `O(N)` heapify (`pq(arr.begin(), arr.end())`). Repeatedly pop the two smallest ropes, add `a + b` to total cost, and push `a + b` back until 1 rope remains."],
        [
            ap_obj("a1", "Repeated Sort Greedy", "brute", True, "Re-sort array every step and merge smallest two ropes.",
                   "Correct greedy order with unnecessary `O(N log N)` work per merge.", ["Sort, sum `arr[0]+arr[1]`, replace."],
                   c249_b, "29", make_trace("p249-a1-d1", "[4,3,2,6]", ["Sorted", "Merge", "Total"], [["[2,3,4,6]", "2+3=5", 5], ["[4,5,6]", "4+5=9", 14], ["[6,9]", "6+9=15", 29]]),
                   "O(N^2 log N)", "O(N)", "Sorts on each of N-1 merges.", "Quadratic for large N.", stl=["sort"], vis="heap"),
            ap_obj("a2", "Min-Heap Optimal Merge (`O(N log N)`)", "optimal", True, "Build Min-Heap via range constructor (`O(N)`), then pop 2 smallest and push `a + b` while `pq.size() > 1`.",
                   "Constructing `pq(arr.begin(), arr.end())` runs Floyd heapify in `O(N)`, followed by `N - 1` `O(log N)` extract/push steps.",
                   ["Guard `n <= 1 -> 0`.", "Construct `priority_queue<long long, ..., greater<>> pq(arr.begin(), arr.end())`.", "Loop `pq.size() > 1`: pop `a, b`, add `a+b` to `res`, push `a+b`."],
                   c249_o, "29\n0",
                   make_trace("p249-a2-d1", "[4, 3, 2, 6]", ["Step", "Popped", "Sum", "Heap After", "Total Cost"], [
                       [1, "2, 3", 5, "[4, 5, 6]", 5],
                       [2, "4, 5", 9, "[6, 9]", 14],
                       [3, "6, 9", 15, "[15]", 29],
                   ]), "O(N log N)", "O(N)", "N - 1 merges with O(log N) heap maintenance.", "Use `long long` because total sum scales as `O(N * maxLen)`.", stl=["priority_queue"], vis="heap"),
        ],
        "Pop the two shortest ropes (`a, b`) from a `long long` Min-Heap, add `a + b` to cost, push `a + b` back (`Huffman tree`).",
        "Minimum cost to merge N ropes / files.",
        ["Using `int` when summing large rope costs (overflows 32-bit easily) or forgetting `n == 1 -> 0`."],
        ["0 or 1 rope -> 0", "32-bit overflow on large inputs -> `long long`"],
        "Mention the exact mathematical equivalence to Huffman Coding (shallowest depth for heaviest/shortest early merges)!",
        "Min-Heap range construct + `while (pq.size() > 1)` pop 2 shortest, push sum.",
        ["Upgraded `res` and heap elements to `long long` cleanly and guarded `arr.size() <= 1`."], [251]
    )

    # #250 Kth Largest Element in a Stream of Running Integers
    c250 = INC + """class KthLargest {
    priority_queue<int, vector<int>, greater<int>> minHeap;
    int k;
public:
    KthLargest(int kVal, const vector<int>& nums) : k(kVal) {
        for (int x : nums) add(x);
    }
    int add(int val) {
        minHeap.push(val);
        if ((int)minHeap.size() > k) minHeap.pop();
        return minHeap.top();
    }
};

int main() {
    KthLargest kl(3, {1, 2, 3, 4});
    cout << kl.add(5) << " " << kl.add(2) << " " << kl.add(7) << "\\n";
    return 0;
}"""
    std_problem(
        250, "Top-K & Selection", ["Streaming Size-K Min-Heap"],
        "Design a streaming class `KthLargest(k, nums)` whose `add(val)` inserts `val` and returns the current `k`-th largest element in `O(log k)` time.",
        "Initial `k`, `nums`, and stream of `add(val)` calls.", "`k`-th largest after each `add`.",
        ["Keep strictly a **Min-Heap** of size `k` — its root holds the smallest of the top `k` items, which IS the `k`-th largest overall!"],
        "`k=3, {1,2,3,4}` -> `add(5)=3, add(2)=3, add(7)=4`.",
        ["Maintain a Min-Heap capped at capacity `k`: every `add(val)` pushes `val` and pops `top()` whenever `size() > k`, leaving the `k`-th largest instantly readable at `minHeap.top()` in `O(1)`."],
        [ap_obj("a1", "Size-`k` Streaming Min-Heap", "optimal", True, "Delegate constructor inserts to `add(x)`, which pushes into a Min-Heap and trims to size `k`.",
                "Never needs sorting or storing elements below the top `k`, bounding space strictly to `O(k)`.",
                ["Store `k` and a `greater<int>` Min-Heap.", "In `add(val)`: push `val`, `if (minHeap.size() > k) minHeap.pop()`, return `minHeap.top()`."],
                c250, "3 3 4",
                make_trace("p250-d1", "k=3, init {1,2,3,4}", ["Op", "Min-Heap (k<=3)", "Kth Largest"], [
                    ["init {1,2,3,4}", "[2, 3, 4]", 2], ["add(5)", "[3, 4, 5]", 3], ["add(2)", "[3, 4, 5]", 3], ["add(7)", "[4, 5, 7]", 4],
                ]), "Init: O(N log k); add(): O(log k)", "O(k)", "Heap stores at most `k + 1` ints temporarily.", "Assumes at least `k` items have been seen once `add` queries are scored.", stl=["priority_queue"], vis="heap")],
        "Cap a Min-Heap at size `k` — `minHeap.top()` is always the `k`-th largest element in O(log k) per `add`.",
        "Maintain K-th largest element over infinite data stream.",
        ["Accidentally using a Max-Heap (root gives 1st largest, forcing O(k log k) pops per query!)."],
        ["Initial `nums` has `k - 1` elements -> first `add()` reaches `k`"],
        "Notice reusing `add(x)` inside the constructor eliminates duplicate `push`/`if(size>k) pop` code!",
        "Min-Heap capped at size `k`; `add(val)` pushes + trims + returns `top()`.",
        ["Reused `add(x)` in constructor cleanly instead of duplicating heap push/trim loop."], [242]
    )

    # #251 Maximum Sum Combination
    c251_b = INC + """vector<int> maxCombBrute(const vector<int>& a, const vector<int>& b, int k) {
    vector<int> sums;
    for (int x : a) for (int y : b) sums.push_back(x + y);
    sort(sums.begin(), sums.end(), greater<int>());
    sums.resize(min((int)sums.size(), k));
    return sums;
}

int main() {
    auto r = maxCombBrute({7, 3}, {1, 6}, 2);
    cout << r[0] << " " << r[1] << "\\n";
    return 0;
}"""
    c251_o = INC + """vector<int> maxSumCombinations(vector<int> nums1, vector<int> nums2, int k) {
    int n = (int)nums1.size(), m = (int)nums2.size();
    if (n == 0 || m == 0 || k <= 0) return {};
    sort(nums1.begin(), nums1.end(), greater<int>());
    sort(nums2.begin(), nums2.end(), greater<int>());
    priority_queue<tuple<long long, int, int>> pq;
    set<pair<int, int>> vis;
    pq.push({(long long)nums1[0] + nums2[0], 0, 0});
    vis.insert({0, 0});
    vector<int> res;
    while (k-- > 0 && !pq.empty()) {
        auto [sum, i, j] = pq.top();
        pq.pop();
        res.push_back((int)sum);
        if (i + 1 < n && !vis.count({i + 1, j})) {
            pq.push({(long long)nums1[i + 1] + nums2[j], i + 1, j});
            vis.insert({i + 1, j});
        }
        if (j + 1 < m && !vis.count({i, j + 1})) {
            pq.push({(long long)nums1[i] + nums2[j + 1], i, j + 1});
            vis.insert({i, j + 1});
        }
    }
    return res;
}

int main() {
    auto r1 = maxSumCombinations({7, 3}, {1, 6}, 2);
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = maxSumCombinations({1, 4, 2, 3}, {2, 5, 1, 6}, 4);
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        251, "K-Way Heap Merge", ["Best-First Search Max-Heap (`(sum, i, j)`)"],
        "Given arrays `nums1`, `nums2` and integer `k`, return the top `k` largest pair sums `nums1[i] + nums2[j]` in descending order.",
        "Two arrays `nums1`, `nums2` and integer `k`.", "Top `k` descending sums.",
        ["Sort BOTH arrays descending first!", "Start at `(0, 0)`; whenever popping `(i, j)`, only `(i+1, j)` and `(i, j+1)` can be next-largest! Track `visited` index pairs so `(i+1, j+1)` isn't pushed twice!"],
        "`{7, 3}`, `{1, 6}`, `k=2` -> `13 9`; `{1,4,2,3}`, `{2,5,1,6}`, `k=4` -> `10 9 9 8`.",
        ["Sorting both arrays descending makes `nums1[i] + nums2[j]` monotonically non-increasing along rows `i` and columns `j`.", "Running Dijkstra-style Best-First Search with a Max-Heap from `(0, 0)` and a `visited` pair set yields the top `k` sums in `O(N log N + k log k)` without generating all `N * M` pairs!"],
        [
            ap_obj("a1", "Generate All `N * M` Sums & Sort", "brute", True, "Compute every `a + b` pair, sort descending, take top `k`.",
                   "Exhaustive enumeration.", ["Nested loops + `sort(..., greater<int>())`."],
                   c251_b, "13 9", make_trace("p251-a1-d1", "7,3 & 1,6", ["All sums", "Top 2"], [["[13,9,8,4]", "[13,9]"]]),
                   "O(NM log(NM))", "O(NM)", "Stores all pairs.", "TLE & MLE when `N, M = 10^5`.", stl=["sort"], vis="heap"),
            ap_obj("a2", "Descending Sort + Max-Heap Best-First Search", "optimal", True, "Sort both descending, push `(sum, 0, 0)`, pop `k` times while pushing unvisited `(i+1, j)` and `(i, j+1)`.",
                   "Any sum `(i', j')` is strictly <= its ancestors `(i'-1, j')` and `(i', j'-1)` once sorted descending, so BFS/heap visits sums in descending order.",
                   ["Sort `nums1` and `nums2` descending.", "Push `(nums1[0]+nums2[0], 0, 0)` into Max-Heap + `vis` set.", "Repeat `k` times: pop `(sum, i, j)`, push unvisited `(i+1, j)` and `(i, j+1)`."],
                   c251_o, "13 9\n10 9 9 8",
                   make_trace("p251-a2-d1", "sorted [7,3], [6,1], k=2", ["Iter", "Popped", "Pushed Neighbors", "Res"], [
                       [1, "(13, 0, 0)", "(9, 1, 0), (8, 0, 1)", "[13]"],
                       [2, "(9, 1, 0)", "(4, 1, 1)", "[13, 9] -> done"],
                   ]), "O(N log N + M log M + k log k)", "O(k)", "Heap and `vis` grow by at most `2k` items.", "Don't forget `visited` set — otherwise `(1, 1)` gets pushed from BOTH `(1, 0)` and `(0, 1)`!", stl=["priority_queue", "set", "sort"], vis="heap"),
        ],
        "Sort both descending; pop `(sum, i, j)` from Max-Heap and push unvisited `(i+1, j)` & `(i, j+1)` with a `vis` set!",
        "Top K maximum pair sums across two arrays.",
        ["Omitting the `visited` set (duplicates `(i+1, j+1)` via `(i+1, j)` and `(i, j+1)`!).", "Forgetting to check `!pq.empty()` if `k > n * m`."],
        ["k > n * m", "Duplicate values inside `nums1`/`nums2`"],
        "Point out the exact 2D sorted matrix analogy: this is literally finding the top K elements of a row-and-column-sorted matrix!",
        "Sort both descending + Max-Heap `(sum, i, j)` + `vis` set over `(i+1, j)` and `(i, j+1)`.",
        ["Added `n == 0 || m == 0 || k <= 0` guards and `long long` intermediate sum safety."], [244]
    )

    # #252 Find Median from Data Stream
    c252_b = INC + """class MedianFinderBrute {
    vector<int> nums;
public:
    void addNum(int num) { nums.push_back(num); }
    double findMedian() {
        sort(nums.begin(), nums.end());
        int n = (int)nums.size();
        if (n % 2 == 1) return nums[n / 2];
        return ((double)nums[n / 2 - 1] + nums[n / 2]) / 2.0;
    }
};

int main() {
    MedianFinderBrute mf;
    mf.addNum(1); mf.addNum(2); mf.addNum(3);
    cout << mf.findMedian() << "\\n";
    return 0;
}"""
    c252_o = INC + """class MedianFinder {
    priority_queue<int> maxHeap; // Smaller (left) half
    priority_queue<int, vector<int>, greater<int>> minHeap; // Larger (right) half
public:
    void addNum(int num) {
        maxHeap.push(num);
        minHeap.push(maxHeap.top());
        maxHeap.pop();
        if (minHeap.size() > maxHeap.size()) {
            maxHeap.push(minHeap.top());
            minHeap.pop();
        }
    }
    double findMedian() const {
        if (maxHeap.size() == minHeap.size()) {
            return ((double)maxHeap.top() + minHeap.top()) / 2.0;
        }
        return (double)maxHeap.top();
    }
};

int main() {
    MedianFinder mf;
    mf.addNum(1); mf.addNum(6);
    cout << mf.findMedian() << " ";
    mf.addNum(3);
    cout << mf.findMedian() << "\\n";
    return 0;
}"""
    std_problem(
        252, "Two-Heap Balance", ["Max-Heap (Left) + Min-Heap (Right)"],
        "Design a data structure `MedianFinder` supporting streaming `addNum(num)` and `findMedian()`.",
        "Stream of integers.", "Running median as a `double`.",
        ["Keep ALL elements in `maxHeap` `<=` ALL elements in `minHeap`", "Size invariant: `maxHeap.size() == minHeap.size()` OR `maxHeap.size() == minHeap.size() + 1` -> `addNum` takes 3 simple steps: push `maxHeap`, move top to `minHeap`, rebalance if `minHeap` is larger!"],
        "`add(1), add(6)` -> `3.5`; `add(3)` -> `3`.",
        ["Partition the sorted stream across two balanced heaps: a Max-Heap storing the smaller half (giving instant access to the middle's left side) and a Min-Heap storing the larger half.", "Routing every insertion through `maxHeap -> minHeap` (and back if `minHeap` grows larger) guarantees BOTH ordering and size balance invariants automatically!"],
        [
            ap_obj("a1", "Re-Sort Array on Query", "brute", True, "Append to vector on `addNum` and sort on `findMedian`.",
                   "Direct definition.", ["Store all elements; sort when queried."],
                   c252_b, "2", make_trace("p252-a1-d1", "1, 2, 3", ["sorted", "median"], [["[1,2,3]", 2]]),
                   "add: O(1); find: O(N log N)", "O(N)", "Trivial storage.", "TLE under frequent median queries (`O(N^2 log N)` total).", stl=["sort"], vis="heap"),
            ap_obj("a2", "Balanced Two-Heap Median (`O(log N)` add, `O(1)` find)", "optimal", True, "Route new item `maxHeap -> minHeap`, balancing `maxHeap.size() >= minHeap.size()`.",
                   "Passing through `maxHeap` then rebalancing enforces `maxHeap.top() <= minHeap.top()` AND `0 <= maxHeap.size() - minHeap.size() <= 1` without branching cases.",
                   ["`maxHeap.push(num);`", "`minHeap.push(maxHeap.top()); maxHeap.pop();`", "`if (minHeap.size() > maxHeap.size())` move `minHeap.top()` back to `maxHeap`.", "Even -> average of both tops; Odd -> `maxHeap.top()`."],
                   c252_o, "3.5 3",
                   make_trace("p252-a2-d1", "add 1, 6, 3", ["addNum", "maxHeap (left)", "minHeap (right)", "Median"], [
                       [1, "[1]", "[]", 1],
                       [6, "[1]", "[6]", "(1+6)/2 = 3.5"],
                       [3, "[3, 1]", "[6]", 3],
                   ]), "add: O(log N); findMedian: O(1)", "O(N)", "Each insert touches at most 3 `O(log N)` heap ops; median reads 1-2 roots in `O(1)`.", "Cast `(double)` BEFORE summing two `top()` values to avoid `int` overflow!", stl=["priority_queue"], vis="heap"),
        ],
        "`maxHeap` (smaller left) + `minHeap` (larger right): always push `max -> min`, then pull back to `max` if `min.size() > max.size()`.",
        "Running median from data stream.",
        ["Writing `(maxHeap.top() + minHeap.top()) / 2.0` (integer addition BEFORE `/ 2.0` overflows if both are `~2e9` — cast `(double)` first!).", "Manually writing `if (num <= maxHeap.top())` branches that miss edge cases when heaps are empty."],
        ["Even vs odd stream count", "Duplicate medians", "Negative numbers"],
        "Mention Sliding Window Median (LC 480) follow-up: use `std::multiset` or lazy-deletion hash heaps!",
        "Two balanced heaps: `max -> min -> rebalance` keeps `max.size() >= min.size()` in O(log N) / O(1).",
        ["Cast `(double)maxHeap.top() + minHeap.top()` before division to avoid 32-bit signed overflow on large values."], [242]
    )

    # #253 Top K Frequent Elements in an Array
    c253_b = INC + """vector<int> topKFreqSort(const vector<int>& arr, int k) {
    unordered_map<int, int> mp;
    for (int x : arr) mp[x]++;
    vector<pair<int, int>> items(mp.begin(), mp.end());
    sort(items.begin(), items.end(), [](const auto& a, const auto& b) {
        if (a.second != b.second) return a.second > b.second;
        return a.first > b.first;
    });
    vector<int> res;
    for (int i = 0; i < k && i < (int)items.size(); i++) res.push_back(items[i].first);
    return res;
}

int main() {
    auto r = topKFreqSort({3, 1, 4, 4, 5, 2, 6, 1}, 2);
    cout << r[0] << " " << r[1] << "\\n";
    return 0;
}"""
    c253_h = INC + """vector<int> topKFreqHeap(const vector<int>& arr, int k) {
    unordered_map<int, int> mp;
    for (int x : arr) mp[x]++;
    // Min-heap of {freq, value} naturally evicts smallest freq (and smallest value on tie!)
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
    for (auto [val, freq] : mp) {
        pq.push({freq, val});
        if ((int)pq.size() > k) pq.pop();
    }
    int m = (int)pq.size();
    vector<int> res(m);
    for (int i = m - 1; i >= 0; i--) {
        res[i] = pq.top().second;
        pq.pop();
    }
    return res;
}

int main() {
    auto r = topKFreqHeap({3, 1, 4, 4, 5, 2, 6, 1}, 2);
    cout << r[0] << " " << r[1] << "\\n";
    return 0;
}"""
    c253_o = INC + """vector<int> topKFreqBuckets(const vector<int>& arr, int k) {
    unordered_map<int, int> freq;
    int maxF = 0;
    for (int x : arr) maxF = max(maxF, ++freq[x]);
    vector<vector<int>> buckets(maxF + 1);
    for (auto [val, f] : freq) buckets[f].push_back(val);
    vector<int> res;
    for (int f = maxF; f >= 1 && (int)res.size() < k; f--) {
        if (buckets[f].empty()) continue;
        sort(buckets[f].begin(), buckets[f].end(), greater<int>());
        for (int x : buckets[f]) {
            res.push_back(x);
            if ((int)res.size() == k) break;
        }
    }
    return res;
}

int main() {
    auto r1 = topKFreqBuckets({3, 1, 4, 4, 5, 2, 6, 1}, 2);
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = topKFreqBuckets({7, 10, 11, 5, 2, 5, 5, 7, 11, 8, 9}, 4);
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        253, "Top-K & Selection", ["Size-K Min-Heap", "Bucket Sort by Frequency"],
        "Return the top `k` most frequent elements in `arr`; if two elements have equal frequency, prefer the **larger** integer value.",
        "Integer array `arr` and `k`.", "Top `k` elements ordered by frequency descending (tie: larger value first).",
        ["Min-Heap of `{freq, val}` with `greater<>` automatically pops BOTH smaller `freq` AND smaller `val` on ties, leaving larger values in descending pop-reverse order!", "Bucket Sort indexes `buckets[freq]` from `maxFreq` down to `1` (`O(N)` when ties don't force huge bucket sorts!)"],
        "`{3,1,4,4,5,2,6,1}, k=2 -> 4 1`; `{7,10,11,5,2,5,5,7,11,8,9}, k=4 -> 5 11 7 10`.",
        ["First tally frequencies via `unordered_map` in `O(N)`.", "Then either cap a `{freq, val}` Min-Heap at size `k` (`O(N + D log k)` time, `O(k)` heap) or place elements into frequency buckets `1..maxFreq` and sweep downward from `maxFreq` (`O(N)` when order within bucket isn't huge)."],
        [
            ap_obj("a1", "Frequency Map + Sort Distinct Items", "brute", True, "Collect `(val, freq)` pairs and sort descending by frequency (tie: value).",
                   "Simple comparator sort.", ["Sort `D` distinct entries."],
                   c253_b, "4 1", make_trace("p253-a1-d1", "3,1,4,4,5,2,6,1", ["Sorted freq", "Top 2"], [["(4,2),(1,2),...", "4, 1"]]),
                   "O(N + D log D)", "O(D)", "Sorts all D distinct items.", "Slower than `O(N + D log K)` when `K << D`.", stl=["unordered_map", "sort"], vis="heap"),
            ap_obj("a2", "Size-`k` `{freq, val}` Min-Heap", "optimal", True, "Maintain Min-Heap of `{freq, val}` of size `<= k`, popping lowest priority and reversing extracted elements.",
                   "`greater<pair<int,int>>` keeps larger `val` when `freq` ties and bounds heap operations to `O(D log k)`!",
                   ["Count `freq` in `unordered_map`.", "Push `{freq, val}` into `greater<>` heap; pop if `size > k`.", "Extract from heap in reverse into `res`."],
                   c253_h, "4 1", make_trace("p253-a2-d1", "[3,1,4,4,5,2,6,1], k=2", ["pq (k<=2)", "Pop reverse"], [["[(2,1), (2,4)]", "[4, 1]"]]),
                   "O(N + D log k)", "O(D)", "Optimal `O(D log k)` for general tie-breaking.", "Requires reversing extracted heap items.", stl=["unordered_map", "priority_queue"], vis="heap"),
            ap_obj("a3", "Frequency Bucket Sort (`maxFreq` Downward)", "optimal", True, "Group elements into `buckets[freq]` and harvest from `maxFreq` down to `1` (sorting ties descending).",
                   "Frequencies lie strictly in `[1..N]`, enabling linear bucket indexing.",
                   ["Find `maxF` while counting `freq`.", "Push values into `buckets[f]`.", "Sweep `f = maxF..1`, sort non-empty bucket descending if tie-breaking required, take `k`."],
                   c253_o, "4 1\n5 11 7 10",
                   make_trace("p253-a3-d1", "[3,1,4,4,5,2,6,1], k=2", ["Bucket f", "Elements", "Picked"], [
                       [2, "{1, 4} -> sort desc {4, 1}", "4, 1 (reached k=2 -> stop!)"],
                   ]), "O(N) without tie-sort; O(N log N) worst if all freq=1", "O(N)", "Linear when no tie-breaking sort needed (LC 347) or few ties at cutoff.", "Tie-break sort inside `buckets[1]` can cost `O(D log D)` if `k ~ D`.", stl=["unordered_map", "sort"], vis="heap"),
        ],
        "Size-k `{freq, val}` Min-Heap gives `O(N + D log k)` with automatic larger-value tie-breaking; Frequency Buckets run `O(N)` when ties don't dominate.",
        "Top K most frequent elements.",
        ["Putting `{val, freq}` instead of `{freq, val}` in `priority_queue` (sorts by `val` instead of `freq`!).", "Accessing `freq[i]` for `k > D` without bounds guard."],
        ["k >= distinct count D", "Equal frequencies (larger integer wins!)"],
        "Note in PDF #253 Approach 2: `O(n + k log k)` was understated — pushing `D` distinct entries into a size-`k` heap takes `O(N + D log k)`!",
        "Map freq -> size-k `{freq, val}` Min-Heap (`O(N + D log k)`) or Frequency Buckets.",
        ["Corrected Complexity Analysis from `O(n + k log k)` to `O(N + D log k)` (`D` pushes of cost `log k`) and guarded `k > D` cleanly."], [242]
    )


if __name__ == "__main__":
    HEAP_PATTERNS = [
        {"clue": "Implement heap or build heap / check heap", "technique": "Complete tree array `(i-1)/2, 2i+1, 2i+2`; bottom-up `heapifyDown` builds in tight `O(N)`.", "seenIn": "#238-#241"},
        {"clue": "Top K / K-th largest / K-sorted array", "technique": "Keep Min-Heap capped at size `K` (or `K+1` for nearly sorted) -> `O(N log K)`.", "seenIn": "#242, #243, #250, #253"},
        {"clue": "Merge K sorted lists / top K sums / news feed", "technique": "K-way frontier Min/Max-Heap holding 1 active node per stream + `visited` set for pair sums.", "seenIn": "#244, #248, #251"},
        {"clue": "Median from stream", "technique": "Max-Heap (left smaller half) + Min-Heap (right larger half) keeping sizes balanced.", "seenIn": "#252"},
        {"clue": "Minimum merge cost / cooldown scheduling", "technique": "Greedily merge two shortest (`minHeap`) or schedule highest-frequency tasks per `(n+1)` frame.", "seenIn": "#246, #249"},
    ]
    build_heaps()
    finalize_chapter(238, 253, "heaps", HEAP_PATTERNS, "Heaps")
