#include <bits/stdc++.h>
using namespace std;

vector<int> topKFreqHeap(const vector<int>& arr, int k) {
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
    cout << r[0] << " " << r[1] << "\n";
    return 0;
}
