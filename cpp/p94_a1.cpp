#include <bits/stdc++.h>
using namespace std;

int rowWithMax1sBrute(const vector<vector<int>>& mat) {
    int maxCount = 0, rowIndex = -1;
    for (int i = 0; i < (int)mat.size(); i++) {
        int ones = 0;
        for (int x : mat[i]) ones += x;
        if (ones > maxCount) { maxCount = ones; rowIndex = i; }
    }
    return rowIndex;
}

int main() {
    cout << rowWithMax1sBrute({{1, 1, 1}, {0, 0, 1}, {0, 0, 0}}) << "\n";
    cout << rowWithMax1sBrute({{0, 0}, {0, 0}}) << "\n";
    return 0;
}
