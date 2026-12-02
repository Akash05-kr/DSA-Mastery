#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> insertIntervalSort(vector<vector<int>> intervals, const vector<int>& newInt) {
    intervals.push_back(newInt);
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> res;
    res.push_back(intervals[0]);
    for (int i = 1; i < (int)intervals.size(); i++) {
        if (intervals[i][0] <= res.back()[1]) res.back()[1] = max(res.back()[1], intervals[i][1]);
        else res.push_back(intervals[i]);
    }
    return res;
}

int main() {
    for (const auto& iv : insertIntervalSort({{1,3},{4,5},{6,7},{8,10}}, {5,6})) {
        cout << "[" << iv[0] << "," << iv[1] << "] ";
    }
    cout << "\n";
    return 0;
}
