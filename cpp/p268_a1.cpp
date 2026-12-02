#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> mergeIntervals(vector<vector<int>> intervals) {
    if (intervals.empty()) return {};
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> merged;
    merged.push_back(intervals[0]);
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] <= merged.back()[1]) {
            merged.back()[1] = max(merged.back()[1], intervals[i][1]);
        } else {
            merged.push_back(intervals[i]);
        }
    }
    return merged;
}

int main() {
    auto r1 = mergeIntervals({{1, 3}, {2, 6}, {8, 10}, {15, 18}});
    for (size_t i = 0; i < r1.size(); i++) {
        cout << (i ? " " : "") << "[" << r1[i][0] << "," << r1[i][1] << "]";
    }
    cout << "\n";
    auto r2 = mergeIntervals({{1, 4}, {2, 3}});
    for (size_t i = 0; i < r2.size(); i++) {
        cout << (i ? " " : "") << "[" << r2[i][0] << "," << r2[i][1] << "]";
    }
    cout << "\n";
    return 0;
}
