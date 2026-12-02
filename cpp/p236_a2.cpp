#include <bits/stdc++.h>
using namespace std;

string smallestWindow(const string& s, const string& p) {
    int n = (int)s.size(), m = (int)p.size();
    if (m == 0 || n < m) return "";
    int countP[256] = {0}, countS[256] = {0};
    for (unsigned char c : p) countP[c]++;
    int left = 0, startIdx = -1, minLen = INT_MAX, matched = 0;
    for (int right = 0; right < n; right++) {
        unsigned char rc = (unsigned char)s[right];
        countS[rc]++;
        if (countP[rc] > 0 && countS[rc] <= countP[rc]) matched++;
        while (matched == m) {
            if (right - left + 1 < minLen) {
                minLen = right - left + 1;
                startIdx = left;
            }
            unsigned char lc = (unsigned char)s[left];
            countS[lc]--;
            if (countP[lc] > 0 && countS[lc] < countP[lc]) matched--;
            left++;
        }
    }
    return startIdx == -1 ? "" : s.substr(startIdx, minLen);
}

int main() {
    cout << smallestWindow("timetopractice", "toc") << "\n";
    cout << smallestWindow("zoomlazapzo", "oza") << "\n";
    cout << "[" << smallestWindow("abc", "z") << "]\n";
    return 0;
}
