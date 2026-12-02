#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maximumChocolates(int n, int m, const vector<vector<int>>& grid) {
        vector<vector<int>> next(m, vector<int>(m, 0)), curr(m, vector<int>(m, 0));
        for (int j1 = 0; j1 < m; j1++) {
            for (int j2 = 0; j2 < m; j2++) {
                next[j1][j2] = (j1 == j2) ? grid[n - 1][j1] : grid[n - 1][j1] + grid[n - 1][j2];
            }
        }
        for (int i = n - 2; i >= 0; i--) {
            for (int j1 = 0; j1 < m; j1++) {
                for (int j2 = 0; j2 < m; j2++) {
                    int maxi = -1e9;
                    int val = (j1 == j2) ? grid[i][j1] : grid[i][j1] + grid[i][j2];
                    for (int dj1 = -1; dj1 <= 1; dj1++) {
                        for (int dj2 = -1; dj2 <= 1; dj2++) {
                            int nj1 = j1 + dj1, nj2 = j2 + dj2;
                            if (nj1 >= 0 && nj1 < m && nj2 >= 0 && nj2 < m) {
                                maxi = max(maxi, val + next[nj1][nj2]);
                            }
                        }
                    }
                    curr[j1][j2] = maxi;
                }
            }
            next = curr;
        }
        return next[0][m - 1];
    }
};

int main() {
    vector<vector<int>> grid{{2, 3, 1, 2}, {3, 4, 2, 2}, {5, 6, 3, 5}};
    Solution obj;
    cout << obj.maximumChocolates(grid.size(), grid[0].size(), grid) << "\n";
    return 0;
}
