#include <bits/stdc++.h>
using namespace std;

vector<int> topKFreqSort(const vector<int>& arr, int k) {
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
    cout << r[0] << " " << r[1] << "\n";
    return 0;
}
