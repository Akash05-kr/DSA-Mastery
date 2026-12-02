#include <bits/stdc++.h>
using namespace std;

vector<int> maxSumCombinations(vector<int> nums1, vector<int> nums2, int k) {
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
    cout << "\n";
    auto r2 = maxSumCombinations({1, 4, 2, 3}, {2, 5, 1, 6}, 4);
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
