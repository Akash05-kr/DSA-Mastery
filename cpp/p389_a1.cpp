#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(int i, int j, const vector<int>& student, const vector<int>& cookie, vector<vector<int>>& dp) {
        if (i == (int)student.size() || j == (int)cookie.size()) return 0;
        if (dp[i][j] != -1) return dp[i][j];
        int skip = solve(i, j + 1, student, cookie, dp);
        int take = (cookie[j] >= student[i]) ? 1 + solve(i + 1, j + 1, student, cookie, dp) : 0;
        return dp[i][j] = max(skip, take);
    }
public:
    int findContentChildren(vector<int>& student, vector<int>& cookie) {
        sort(student.begin(), student.end());
        sort(cookie.begin(), cookie.end());
        vector<vector<int>> dp(student.size(), vector<int>(cookie.size(), -1));
        return solve(0, 0, student, cookie, dp);
    }
};

int main() {
    vector<int> s{1, 2, 3}, c{1, 1};
    Solution obj;
    cout << obj.findContentChildren(s, c) << "\n";
    return 0;
}
