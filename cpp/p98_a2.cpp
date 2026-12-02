#include <bits/stdc++.h>
using namespace std;

int findMedian(const vector<vector<int>>& mat) {
    if (mat.empty() || mat[0].empty()) return 0;
    int rows = (int)mat.size(), cols = (int)mat[0].size();
    int low = mat[0][0], high = mat[0][cols - 1];
    for (int i = 1; i < rows; i++) {
        low = min(low, mat[i][0]);
        high = max(high, mat[i][cols - 1]);
    }
    int required = (rows * cols + 1) / 2;
    while (low < high) {
        int mid = low + (high - low) / 2;
        int count = 0;
        for (int i = 0; i < rows; i++) {
            count += (int)(upper_bound(mat[i].begin(), mat[i].end(), mid) - mat[i].begin());
        }
        if (count < required) low = mid + 1;
        else high = mid;
    }
    return low;
}

int main() {
    cout << findMedian({{1, 3, 5}, {2, 6, 9}, {3, 6, 9}}) << "\n";
    cout << findMedian({{1, 3, 8}, {2, 3, 4}, {1, 2, 5}}) << "\n";
    return 0;
}
