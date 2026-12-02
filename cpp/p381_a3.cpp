#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minimumPathSum(const vector<vector<int>>& triangle, int n) {
        vector<int> front = triangle[n - 1], cur(n, 0);
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                cur[j] = triangle[i][j] + min(front[j], front[j + 1]);
            }
            front = cur;
        }
        return front[0];
    }
};

int main() {
    vector<vector<int>> triangle{{1}, {2, 3}, {3, 6, 7}, {8, 9, 6, 10}};
    Solution obj;
    cout << obj.minimumPathSum(triangle, triangle.size()) << "\n";
    return 0;
}
