#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestCommonSubstr(const string& str1, const string& str2) {
        int n = str1.size(), m = str2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        int ans = 0;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (str1[i - 1] == str2[j - 1]) {
                    cur[j] = 1 + prev[j - 1];
                    ans = max(ans, cur[j]);
                } else {
                    cur[j] = 0;
                }
            }
            prev = cur;
        }
        return ans;
    }
};

int main() {
    Solution sol;
    cout << sol.longestCommonSubstr("abcdxyz", "xyzabcd") << "\n";
    return 0;
}
