#include <bits/stdc++.h>
using namespace std;

int lengthOfLongestSubstring(const string& s) {
    int n = (int)s.size();
    int lastSeen[256];
    fill(begin(lastSeen), end(lastSeen), -1);
    int left = 0, maxLen = 0;
    for (int right = 0; right < n; right++) {
        unsigned char ch = (unsigned char)s[right];
        if (lastSeen[ch] != -1) {
            left = max(left, lastSeen[ch] + 1);
        }
        lastSeen[ch] = right;
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << lengthOfLongestSubstring("abcddabac") << "\n";
    cout << lengthOfLongestSubstring("aaabbbccc") << "\n";
    cout << lengthOfLongestSubstring("abba") << "\n";
    return 0;
}
