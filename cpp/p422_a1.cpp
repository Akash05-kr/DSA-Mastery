#include <bits/stdc++.h>
using namespace std;

class Solution {
    bool isPalindrome(const string& s, int i, int j) {
        while (i < j) if (s[i++] != s[j--]) return false;
        return true;
    }
    int solve(const string& s, int start, vector<int>& dp) {
        int n = s.size();
        if (start == n || isPalindrome(s, start, n - 1)) return 0;
        if (dp[start] != -1) return dp[start];
        int mini = INT_MAX;
        for (int end = start; end < n; end++) {
            if (isPalindrome(s, start, end)) mini = min(mini, 1 + solve(s, end + 1, dp));
        }
        return dp[start] = mini;
    }
public:
    int minCut(const string& s) {
        vector<int> dp(s.size(), -1);
        return solve(s, 0, dp);
    }
};

int main() {
    Solution sol;
    cout << sol.minCut("aab") << "\n";
    return 0;
}
