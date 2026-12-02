#include <bits/stdc++.h>
using namespace std;

int lengthOfLongestSubstringKDistinct(const string& s, int k) {
    if (k <= 0 || s.empty()) return 0;
    unordered_map<char, int> freq;
    int left = 0, maxLen = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        freq[s[right]]++;
        if ((int)freq.size() > k) {
            freq[s[left]]--;
            if (freq[s[left]] == 0) freq.erase(s[left]);
            left++;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << lengthOfLongestSubstringKDistinct("aababbcaacc", 2) << "\n";
    cout << lengthOfLongestSubstringKDistinct("abcddefg", 3) << "\n";
    return 0;
}
