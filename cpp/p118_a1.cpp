#include <bits/stdc++.h>
using namespace std;

vector<int> computeZArray(const string& s) {
    int n = (int)s.size();
    vector<int> z(n, 0);
    int left = 0, right = 0;
    for (int i = 1; i < n; i++) {
        if (i <= right) z[i] = min(right - i + 1, z[i - left]);
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) z[i]++;
        if (i + z[i] - 1 > right) { left = i; right = i + z[i] - 1; }
    }
    return z;
}

vector<int> zFunctionSearch(const string& text, const string& pattern) {
    vector<int> res;
    if (pattern.empty() || pattern.size() > text.size()) return res;
    string combined = pattern + '' + text;
    vector<int> z = computeZArray(combined);
    int m = (int)pattern.size();
    for (int i = m + 1; i < (int)combined.size(); i++) {
        if (z[i] == m) res.push_back(i - m - 1);
    }
    return res;
}

int main() {
    for (int idx : zFunctionSearch("xyzabxyzabxyz", "xyz")) cout << idx << " ";
    cout << "\n";
    return 0;
}
