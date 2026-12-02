#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> insertInterval(const vector<vector<int>>& intervals, vector<int> newInterval) {
    vector<vector<int>> res;
    int i = 0, n = (int)intervals.size();
    while (i < n && intervals[i][1] < newInterval[0]) res.push_back(intervals[i++]);
    while (i < n && intervals[i][0] <= newInterval[1]) {
        newInterval[0] = min(newInterval[0], intervals[i][0]);
        newInterval[1] = max(newInterval[1], intervals[i][1]);
        i++;
    }
    res.push_back(newInterval);
    while (i < n) res.push_back(intervals[i++]);
    return res;
}

int main() {
    auto r1 = insertInterval({{1,3},{4,5},{6,7},{8,10}}, {5,6});
    for (size_t i = 0; i < r1.size(); i++) {
        cout << (i ? " " : "") << "[" << r1[i][0] << "," << r1[i][1] << "]";
    }
    cout << "\n";
    auto r2 = insertInterval({}, {5,7});
    for (size_t i = 0; i < r2.size(); i++) {
        cout << (i ? " " : "") << "[" << r2[i][0] << "," << r2[i][1] << "]";
    }
    cout << "\n";
    return 0;
}
