#include <bits/stdc++.h>
using namespace std;

string minWindowBrute(const string& s, const string& p) {
    if (p.empty() || s.size() < p.size()) return "";
    int n = (int)s.size(), minLen = INT_MAX, startIdx = -1;
    for (int i = 0; i < n; i++) {
        int need[256] = {0}, missing = 0;
        for (unsigned char c : p) if (need[c]++ == 0) missing++;
        for (int j = i; j < n; j++) {
            unsigned char c = (unsigned char)s[j];
            if (--need[c] == 0) missing--;
            if (missing == 0) {
                if (j - i + 1 < minLen) { minLen = j - i + 1; startIdx = i; }
                break;
            }
        }
    }
    return startIdx == -1 ? "" : s.substr(startIdx, minLen);
}

int main() {
    cout << minWindowBrute("timetopractice", "toc") << "\n";
    return 0;
}
