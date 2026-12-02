#include <bits/stdc++.h>
using namespace std;

bool searchMatrixBetter(const vector<vector<int>>& mat, int target) {
    for (const auto& row : mat) {
        if (!row.empty() && row.front() <= target && target <= row.back()) {
            return binary_search(row.begin(), row.end(), target);
        }
    }
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    cout << searchMatrixBetter(m, 8) << " " << searchMatrixBetter(m, 13) << "\n";
    return 0;
}
