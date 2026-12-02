#include <bits/stdc++.h>
using namespace std;

string shortestPalindromeBrute(const string& s) {
    if (s.empty()) return "";
    int n = (int)s.size();
    string best;
    auto consider = [&](const string& cand) {
        if (cand.empty()) return;
        if (best.empty() || cand.size() < best.size() || (cand.size() == best.size() && cand < best))
            best = cand;
    };
    for (int i = 0; i < n; i++) {
        for (int parity = 0; parity < 2; parity++) {
            int l = i, r = i + parity;
            while (l >= 0 && r < n && s[l] == s[r]) {
                consider(s.substr(l, r - l + 1));
                l--; r++;
            }
        }
    }
    return best;
}

int main() {
    cout << shortestPalindromeBrute("abab") << "\n";
    cout << shortestPalindromeBrute("geeksforgeeks") << "\n";
    return 0;
}
