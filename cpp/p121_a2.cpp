#include <bits/stdc++.h>
using namespace std;

string longestPrefix(const string& s) {
    int n = (int)s.size();
    if (n <= 1) return "";
    vector<int> lps(n, 0);
    int len = 0, i = 1;
    while (i < n) {
        if (s[i] == s[len]) {
            lps[i++] = ++len;
        } else if (len != 0) {
            len = lps[len - 1];
        } else {
            lps[i++] = 0;
        }
    }
    return s.substr(0, lps.back());
}

int main() {
    cout << longestPrefix("ababab") << "\n";
    cout << longestPrefix("levellevel") << "\n";
    cout << "[" << longestPrefix("a") << "]\n";
    return 0;
}
