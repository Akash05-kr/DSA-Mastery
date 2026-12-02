#include <bits/stdc++.h>
using namespace std;

int eraseOverlapBrute(vector<vector<int>> intervals) {
    int n = (int)intervals.size(), maxKeep = 0;
    for (int mask = 0; mask < (1 << n); mask++) {
        vector<vector<int>> sub;
        for (int i = 0; i < n; i++) if (mask & (1 << i)) sub.push_back(intervals[i]);
        sort(sub.begin(), sub.end());
        bool ok = true;
        for (int i = 1; i < (int)sub.size(); i++) {
            if (sub[i][0] < sub[i - 1][1]) { ok = false; break; }
        }
        if (ok) maxKeep = max(maxKeep, (int)sub.size());
    }
    return n - maxKeep;
}

int main() {
    cout << eraseOverlapBrute({{1, 2}, {2, 3}, {3, 4}, {1, 3}}) << "\n";
    return 0;
}
