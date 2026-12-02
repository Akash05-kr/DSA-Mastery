#include <bits/stdc++.h>
using namespace std;

int medianBrute(const vector<vector<int>>& mat) {
    vector<int> all;
    for (const auto& r : mat)
        for (int x : r) all.push_back(x);
    if (all.empty()) return 0;
    sort(all.begin(), all.end());
    return all[all.size() / 2];
}

int main() {
    cout << medianBrute({{1, 4, 9}, {2, 5, 6}, {3, 8, 7}}) << "\n";
    cout << medianBrute({{1, 3, 5}, {2, 6, 9}, {3, 6, 9}}) << "\n";
    return 0;
}
