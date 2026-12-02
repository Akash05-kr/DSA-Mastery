#include <bits/stdc++.h>
using namespace std;

int maxRowInCol(const vector<vector<int>>& mat, int col) {
    int best = 0;
    for (int i = 1; i < (int)mat.size(); i++) {
        if (mat[i][col] > mat[best][col]) best = i;
    }
    return best;
}

vector<int> findPeakGrid(const vector<vector<int>>& mat) {
    if (mat.empty() || mat[0].empty()) return {-1, -1};
    int m = (int)mat[0].size();
    int low = 0, high = m - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        int row = maxRowInCol(mat, mid);
        int left = (mid - 1 >= 0) ? mat[row][mid - 1] : INT_MIN;
        int right = (mid + 1 < m) ? mat[row][mid + 1] : INT_MIN;
        if (mat[row][mid] > left && mat[row][mid] > right) return {row, mid};
        if (left > mat[row][mid]) high = mid - 1;
        else low = mid + 1;
    }
    return {-1, -1};
}

int main() {
    auto r1 = findPeakGrid({{5, 10, 8}, {4, 25, 7}, {3, 9, 6}});
    auto r2 = findPeakGrid({{1, 2, 3}, {6, 5, 4}, {7, 8, 9}});
    cout << r1[0] << " " << r1[1] << "\n" << r2[0] << " " << r2[1] << "\n";
    return 0;
}
