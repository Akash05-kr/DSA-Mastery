#include <bits/stdc++.h>
using namespace std;

bool wordBreak(const string& s, const vector<string>& wordDict) {
    int n = (int)s.size();
    unordered_set<string> dict(wordDict.begin(), wordDict.end());
    int maxLen = 0;
    for (const string& w : wordDict) maxLen = max(maxLen, (int)w.size());
    vector<bool> dp(n + 1, false);
    dp[0] = true;
    for (int i = 1; i <= n; i++) {
        for (int j = max(0, i - maxLen); j < i; j++) {
            if (dp[j] && dict.count(s.substr(j, i - j))) {
                dp[i] = true;
                break;
            }
        }
    }
    return dp[n];
}

int main() {
    cout << boolalpha << wordBreak("takeuforward", {"take", "forward", "you", "u"}) << "\n";
    cout << boolalpha << wordBreak("applepineapple", {"apple"}) << "\n";
    return 0;
}
