#include <bits/stdc++.h>
using namespace std;

vector<int> replaceWithRank(const vector<int>& arr) {
    vector<int> sorted = arr;
    sort(sorted.begin(), sorted.end());
    unordered_map<int, int> rankMap;
    int r = 1;
    for (int x : sorted) {
        if (!rankMap.count(x)) rankMap[x] = r++;
    }
    vector<int> res;
    res.reserve(arr.size());
    for (int x : arr) res.push_back(rankMap[x]);
    return res;
}

int main() {
    auto r1 = replaceWithRank({20, 15, 26, 2, 98, 6});
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\n";
    auto r2 = replaceWithRank({1, 5, 8, 15, 8, 25, 9});
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
