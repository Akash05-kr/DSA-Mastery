#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
string showList(const vector<vector<int>>& v) {
    if (v.empty()) return "(none)";
    string s;
    for (size_t i = 0; i < v.size(); i++) s += (i ? " " : "") + show(v[i]);
    return s;
}

// inclusive overlap
bool overlaps(int a0, int a1, int b0, int b1) { return !(a1 < b0 || b1 < a0); }

vector<vector<int>> mergeBrute(const vector<vector<int>>& intervals) {
    int n = (int)intervals.size();
    vector<vector<int>> ans;
    vector<int> used(n, 0);
    for (int i = 0; i < n; i++) {
        if (used[i]) continue;
        int L = intervals[i][0], R = intervals[i][1];
        used[i] = 1;
        bool changed = true;
        while (changed) {  // merging can create NEW overlaps, so rescan until stable
            changed = false;
            for (int j = 0; j < n; j++) {
                if (used[j]) continue;
                if (overlaps(L, R, intervals[j][0], intervals[j][1])) {
                    L = min(L, intervals[j][0]);
                    R = max(R, intervals[j][1]);
                    used[j] = 1;
                    changed = true;
                }
            }
        }
        ans.push_back({L, R});
    }
    return ans;
}

int main() {
    vector<vector<vector<int>>> tests = {{{1, 3}, {2, 6}, {8, 10}, {15, 18}}, {{1, 4}, {4, 5}}, {{1, 4}, {0, 4}}, {{1, 4}, {2, 3}}, {}, {{5, 7}},
        {{8, 10}, {1, 3}, {2, 6}, {15, 18}}, {{1, 10}, {2, 3}, {4, 5}, {6, 7}}, {{1, 2}, {5, 6}, {2, 5}}, {{-5, -2}, {-3, 0}, {3, 4}}};
    for (const auto& iv : tests) {
        vector<vector<int>> result = mergeBrute(iv);
        // groups come out in order of first appearance: sort for display
        sort(result.begin(), result.end());
        cout << showList(iv) << " -> " << showList(result) << "\n";
    }
    return 0;
}
