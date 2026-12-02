#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numDistinct(const string& s, const string& t) {
        int n = s.size(), m = t.size();
        vector<unsigned long long> dp(m + 1, 0);
        dp[m] = 1;
        for (int i = n - 1; i >= 0; i--) {
            for (int j = 0; j < m; j++) {
                if (s[i] == t[j]) dp[j] += dp[j + 1];
            }
        }
        return (int)dp[0];
    }
};

int main() {
    Solution sol;
    cout << sol.numDistinct("rabbbit", "rabbit") << "\n";
    return 0;
}
