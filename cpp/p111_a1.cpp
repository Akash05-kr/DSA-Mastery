#include <bits/stdc++.h>
using namespace std;

int expandCenter(const string& s, int l, int r) {
    int n = (int)s.size();
    while (l >= 0 && r < n && s[l] == s[r]) { l--; r++; }
    return r - l - 1;
}

string longestPalindrome(const string& s) {
    if (s.empty()) return "";
    int start = 0, bestLen = 1;
    for (int i = 0; i < (int)s.size(); i++) {
        int len = max(expandCenter(s, i, i), expandCenter(s, i, i + 1));
        if (len > bestLen) {
            bestLen = len;
            start = i - (len - 1) / 2;
        }
    }
    return s.substr(start, bestLen);
}

int main() {
    cout << longestPalindrome("babad") << "\n";
    cout << longestPalindrome("cbbd") << "\n";
    return 0;
}
