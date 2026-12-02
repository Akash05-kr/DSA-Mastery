#include <bits/stdc++.h>
using namespace std;

vector<int> topKFreqBuckets(const vector<int>& arr, int k) {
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
    cout << "\n";
    auto r2 = topKFreqBuckets({7, 10, 11, 5, 2, 5, 5, 7, 11, 8, 9}, 4);
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
