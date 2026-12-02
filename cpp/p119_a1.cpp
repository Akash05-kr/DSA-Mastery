#include <bits/stdc++.h>
using namespace std;

vector<int> computeLPS(const string& pattern) {
    int m = (int)pattern.size();
    vector<int> lps(m, 0);
    int len = 0, i = 1;
    while (i < m) {
        if (pattern[i] == pattern[len]) {
            lps[i++] = ++len;
        } else if (len != 0) {
            len = lps[len - 1];
        } else {
            lps[i++] = 0;
        }
    }
    return lps;
}

vector<int> KMP(const string& text, const string& pattern) {
    vector<int> res;
    if (pattern.empty() || pattern.size() > text.size()) return res;
    vector<int> lps = computeLPS(pattern);
    int i = 0, j = 0, n = (int)text.size(), m = (int)pattern.size();
    while (i < n) {
        if (text[i] == pattern[j]) { i++; j++; }
        if (j == m) {
            res.push_back(i - j);
            j = lps[j - 1];
        } else if (i < n && text[i] != pattern[j]) {
            if (j != 0) j = lps[j - 1];
            else i++;
        }
    }
    return res;
}

int main() {
    auto r1 = KMP("abracadabra", "abra");
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\n";
    auto r2 = KMP("aaaaa", "aa");
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
