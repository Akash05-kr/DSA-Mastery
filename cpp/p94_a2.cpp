#include <bits/stdc++.h>
using namespace std;

int firstOne(const vector<int>& row) {
    int lo = 0, hi = (int)row.size() - 1, ans = (int)row.size();
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (row[mid] >= 1) { ans = mid; hi = mid - 1; }
        else lo = mid + 1;
    }
    return ans;
}

int rowWithMax1s(const vector<vector<int>>& mat) {
    int maxCount = 0, rowIndex = -1;
    for (int i = 0; i < (int)mat.size(); i++) {
        int m = (int)mat[i].size();
        int ones = m - firstOne(mat[i]);
        if (ones > maxCount) { maxCount = ones; rowIndex = i; }
    }
    return rowIndex;
}

int main() {
    cout << rowWithMax1s({{1, 1, 1}, {0, 0, 1}, {0, 0, 0}}) << "\n";
    cout << rowWithMax1s({{0, 0}, {0, 0}}) << "\n";
    return 0;
}
