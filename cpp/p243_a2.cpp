#include <bits/stdc++.h>
using namespace std;

vector<int> sortNearlySorted(const vector<int>& arr, int k) {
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
    cout << "\n";
    auto r2 = sortNearlySorted({1, 4, 5, 2, 3, 6, 7, 8, 9, 10}, 2);
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
