#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int uniquePaths(int m, int n) {
        vector<int> prev(n, 0);
        for (int i = 0; i < m; i++) {
            vector<int> temp(n, 0);
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0) { temp[j] = 1; continue; }
                int up = (i > 0) ? prev[j] : 0;
                int left = (j > 0) ? temp[j - 1] : 0;
                temp[j] = up + left;
            }
            prev.swap(temp);
        }
        return prev[n - 1];
    }
};

int main() {
    Solution sol;
    cout << sol.uniquePaths(3, 2) << "\n";
    return 0;
}
