#include <bits/stdc++.h>
using namespace std;

class MaxHeap {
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
    cout << xh.getMax() << "\n";
    return 0;
}
