#include <bits/stdc++.h>
using namespace std;

bool searchMatrixRowBS(const vector<vector<int>>& mat, int target) {
    for (const auto& row : mat) {
        if (binary_search(row.begin(), row.end(), target)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 4, 7, 11}, {2, 5, 8, 12}, {3, 6, 9, 16}, {10, 13, 14, 17}};
    cout << searchMatrixRowBS(m, 9) << " " << searchMatrixRowBS(m, 15) << "\n";
    return 0;
}
