#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minSumPath(int n, int m, const vector<vector<int>>& matrix) {
        vector<int> prev(m, 0);
        for (int i = 0; i < n; i++) {
            vector<int> temp(m, 0);
            for (int j = 0; j < m; j++) {
                if (i == 0 && j == 0) temp[j] = matrix[i][j];
                else {
                    int up = (i > 0) ? prev[j] : (int)1e9;
                    int left = (j > 0) ? temp[j - 1] : (int)1e9;
                    temp[j] = matrix[i][j] + min(up, left);
                }
            }
            prev = temp;
        }
        return prev[m - 1];
    }
};

int main() {
    vector<vector<int>> matrix{{5, 9, 6}, {11, 5, 2}};
    Solution obj;
    cout << obj.minSumPath(matrix.size(), matrix[0].size(), matrix) << "\n";
    return 0;
}
