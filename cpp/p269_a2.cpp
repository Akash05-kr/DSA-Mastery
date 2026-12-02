#include <bits/stdc++.h>
using namespace std;

int eraseOverlapIntervals(vector<vector<int>> intervals) {
    int n = (int)intervals.size();
    if (n <= 1) return 0;
    sort(intervals.begin(), intervals.end(), [](const vector<int>& a, const vector<int>& b) {
        return a[1] < b[1];
    });
    int removals = 0, prevEnd = intervals[0][1];
    for (int i = 1; i < n; i++) {
        if (intervals[i][0] < prevEnd) removals++; // Overlap -> drop current (which ends later!)
        else prevEnd = intervals[i][1];
    }
    return removals;
}

int main() {
    cout << eraseOverlapIntervals({{1, 2}, {2, 3}, {3, 4}, {1, 3}}) << "\n";
    cout << eraseOverlapIntervals({{1, 3}, {2, 4}, {3, 5}, {1, 2}}) << "\n";
    return 0;
}
