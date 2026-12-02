#include <bits/stdc++.h>
using namespace std;

bool searchMatrixBrute(const vector<vector<int>>& mat, int target) {
    for (const auto& row : mat)
        for (int x : row)
            if (x == target) return true;
    return false;
}

int main() {
    vector<vector<int>> m = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    cout << searchMatrixBrute(m, 8) << " " << searchMatrixBrute(m, 13) << "\n";
    return 0;
}
