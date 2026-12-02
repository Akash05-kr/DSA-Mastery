#include <bits/stdc++.h>
using namespace std;

int lengthOfLongestSubstringBrute(const string& s) {
    int n = (int)s.size(), maxLen = 0;
    for (int i = 0; i < n; i++) {
        bool seen[256] = {false};
        for (int j = i; j < n; j++) {
            unsigned char ch = (unsigned char)s[j];
            if (seen[ch]) break;
            seen[ch] = true;
            maxLen = max(maxLen, j - i + 1);
        }
    }
    return maxLen;
}

int main() {
    cout << lengthOfLongestSubstringBrute("abcddabac") << "\n";
    return 0;
}
