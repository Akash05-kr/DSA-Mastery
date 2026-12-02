#include <bits/stdc++.h>
using namespace std;

class BinaryMinHeap {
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
    h.removeAt(0); cout << h.getMin() << "\n";
    return 0;
}
