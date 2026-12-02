#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool wildcardMatching(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<bool> prev(m + 1, false), cur(m + 1, false);
        prev[0] = true;
        for (int i = 1; i <= n; i++) {
            cur[0] = prev[0] && (s1[i - 1] == '*');
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1] || s1[i - 1] == '?') cur[j] = prev[j - 1];
                else if (s1[i - 1] == '*') cur[j] = prev[j] || cur[j - 1];
                else cur[j] = false;
            }
            prev = cur;
        }
        return prev[m];
    }
};

int main() {
    Solution sol;
    cout << sol.wildcardMatching("*a*b", "aaab") << "\n";
    return 0;
}
