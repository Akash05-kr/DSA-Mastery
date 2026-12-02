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

// by value: sorting must not change the caller's list
vector<vector<int>> mergeIntervals(vector<vector<int>> intervals) {
    sort(intervals.begin(), intervals.end());  // by start, ties by end
    vector<vector<int>> merged;
    for (const auto& iv : intervals) {
        if (merged.empty() || merged.back()[1] < iv[0]) {
            merged.push_back(iv);  // no overlap with the last block: new block
        } else {
            // overlap (touching counts): extend the last block
            merged.back()[1] = max(merged.back()[1], iv[1]);
        }
    }
    return merged;
}

int main() {
    vector<vector<vector<int>>> tests = {{{1, 3}, {2, 6}, {8, 10}, {15, 18}}, {{1, 4}, {4, 5}}, {{1, 4}, {0, 4}}, {{1, 4}, {2, 3}}, {}, {{5, 7}},
        {{8, 10}, {1, 3}, {2, 6}, {15, 18}}, {{1, 10}, {2, 3}, {4, 5}, {6, 7}}, {{1, 2}, {5, 6}, {2, 5}}, {{-5, -2}, {-3, 0}, {3, 4}}};
    for (const auto& iv : tests) {
        vector<vector<int>> result = mergeIntervals(iv);
        sort(result.begin(), result.end());                  
        cout << showList(iv) << " -> " << showList(result) << "\n";
    }
    return 0;
}
