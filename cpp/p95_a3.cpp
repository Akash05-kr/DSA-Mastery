#include <bits/stdc++.h>
using namespace std;

bool searchMatrix(const vector<vector<int>>& mat, int target) {
    if (mat.empty() || mat[0].empty()) return false;
    int n = (int)mat.size(), m = (int)mat[0].size();
    long long low = 0, high = 1LL * n * m - 1;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        int val = mat[mid / m][mid % m];
        if (val == target) return true;
        if (val < target) low = mid + 1;
        else high = mid - 1;
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    cout << searchMatrix(m, 8) << " " << searchMatrix(m, 13) << "\n";
    return 0;
}
