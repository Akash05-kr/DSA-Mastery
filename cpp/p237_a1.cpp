#include <bits/stdc++.h>
using namespace std;

string minWindowSubseqTwoPtr(const string& s1, const string& s2) {
    int n = (int)s1.size(), m = (int)s2.size();
    if (m == 0 || n < m) return "";
    string ans;
    int minLen = INT_MAX, i = 0;
    while (i < n) {
        int j = 0;
        while (i < n && j < m) {
            if (s1[i] == s2[j]) j++;
            i++;
        }
        if (j < m) break;
        int endIdx = i - 1;
        j = m - 1;
        while (j >= 0) {
            if (s1[endIdx] == s2[j]) j--;
            endIdx--;
        }
        int start = endIdx + 1;
        if (i - start < minLen) {
            minLen = i - start;
            ans = s1.substr(start, minLen);
        }
        i = start + 1; // Resume right after minimal start!
    }
    return ans;
}

int main() {
    cout << minWindowSubseqTwoPtr("abcdebdde", "bde") << "\n";
    return 0;
}
