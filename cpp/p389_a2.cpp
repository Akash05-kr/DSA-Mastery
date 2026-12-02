#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findContentChildren(vector<int>& student, vector<int>& cookie) {
        sort(student.begin(), student.end());
        sort(cookie.begin(), cookie.end());
        int n = student.size(), m = cookie.size();
        vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
        for (int i = n - 1; i >= 0; i--) {
            for (int j = m - 1; j >= 0; j--) {
                int skip = dp[i][j + 1];
                int take = (cookie[j] >= student[i]) ? 1 + dp[i + 1][j + 1] : 0;
                dp[i][j] = max(skip, take);
            }
        }
        return dp[0][0];
    }
};

int main() {
    vector<int> s{1, 2}, c{1, 2, 3};
    Solution obj;
    cout << obj.findContentChildren(s, c) << "\n";
    return 0;
}
