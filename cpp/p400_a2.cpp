#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minOperations(const string& s1, const string& s2) {
        int n = s1.size(), m = s2.size();
        vector<int> prev(m + 1, 0), cur(m + 1, 0);
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                if (s1[i - 1] == s2[j - 1]) cur[j] = 1 + prev[j - 1];
                else cur[j] = max(prev[j], cur[j - 1]);
            }
            prev = cur;
        }
        int lcs = prev[m];
        return (n - lcs) + (m - lcs);
    }
};

int main() {
    Solution obj;
    cout << obj.minOperations("heap", "pea") << "\n";
    return 0;
}
