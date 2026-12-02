#include <bits/stdc++.h>
using namespace std;

class MinHeap {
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
    cout << mh.getMin() << "\n";
    return 0;
}
