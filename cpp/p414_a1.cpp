#include <bits/stdc++.h>
using namespace std;

class Solution {
    static bool compare(const string& s, const string& t) {
        return s.size() < t.size();
    }

    bool checkPossible(const string& s, const string& t) {
        if (s.size() != t.size() + 1) return false;
        size_t i = 0, j = 0;
        while (i < s.size()) {
            if (j < t.size() && s[i] == t[j]) {
                i++; j++;
            } else {
                i++;
            }
        }
        return i == s.size() && j == t.size();
    }

public:
    int longestStringChain(vector<string> words) {
        int n = words.size();
        sort(words.begin(), words.end(), compare);
        vector<int> dp(n, 1);
        int maxLen = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (checkPossible(words[i], words[j]) && dp[i] < dp[j] + 1) {
                    dp[i] = dp[j] + 1;
                }
            }
            maxLen = max(maxLen, dp[i]);
        }
        return maxLen;
    }
};

int main() {
    Solution sol;
    cout << sol.longestStringChain({"a", "ab", "abc", "abcd", "abcde"}) << "\n";
    return 0;
}
