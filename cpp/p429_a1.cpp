#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countDistinctSubstrings(const string& s) {
        unordered_set<string> st;
        int n = s.size();
        for (int i = 0; i < n; i++) {
            string cur = "";
            for (int j = i; j < n; j++) {
                cur += s[j];
                st.insert(cur);
            }
        }
        return (int)st.size() + 1;
    }
};

int main() {
    Solution sol;
    cout << sol.countDistinctSubstrings("abab") << "\n";
    return 0;
}
