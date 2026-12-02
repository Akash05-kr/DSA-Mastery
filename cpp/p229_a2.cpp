#include <bits/stdc++.h>
using namespace std;

int characterReplacement(const string& s, int k) {
    int freq[26] = {0};
    int left = 0, maxCount = 0, maxLen = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        maxCount = max(maxCount, ++freq[s[right] - 'A']);
        if ((right - left + 1) - maxCount > k) {
            freq[s[left] - 'A']--;
            left++;
        }
        maxLen = max(maxLen, right - left + 1);
    }
    return maxLen;
}

int main() {
    cout << characterReplacement("AABABBA", 1) << "\n";
    cout << characterReplacement("BAABAABBBAAA", 2) << "\n";
    return 0;
}
