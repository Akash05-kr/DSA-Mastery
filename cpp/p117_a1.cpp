#include <bits/stdc++.h>
using namespace std;

vector<int> rabinKarp(const string& text, const string& pattern) {
    vector<int> res;
    int n = (int)text.size(), m = (int)pattern.size();
    if (m == 0 || m > n) return res;
    const long long base = 256, mod = 1000000007LL;
    long long patHash = 0, winHash = 0, h = 1;
    for (int i = 0; i < m - 1; i++) h = (h * base) % mod;
    for (int i = 0; i < m; i++) {
        patHash = (patHash * base + (unsigned char)pattern[i]) % mod;
        winHash = (winHash * base + (unsigned char)text[i]) % mod;
    }
    for (int i = 0; i <= n - m; i++) {
        if (patHash == winHash) {
            if (text.compare(i, m, pattern) == 0) res.push_back(i);
        }
        if (i < n - m) {
            winHash = (winHash - (unsigned char)text[i] * h) % mod;
            if (winHash < 0) winHash += mod;
            winHash = (winHash * base + (unsigned char)text[i + m]) % mod;
        }
    }
    return res;
}

int main() {
    for (int idx : rabinKarp("ababcabcababc", "abc")) cout << idx << " ";
    cout << "\n";
    return 0;
}
