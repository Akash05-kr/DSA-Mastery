#include <bits/stdc++.h>
using namespace std;

void maxHeapifyDown(vector<int>& arr, int i, int n) {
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
    cout << "\n";
    return 0;
}
