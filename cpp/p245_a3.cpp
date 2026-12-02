#include <bits/stdc++.h>
using namespace std;

vector<int> rankMinHeap(const vector<int>& arr) {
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
    cout << "\n";
    return 0;
}
