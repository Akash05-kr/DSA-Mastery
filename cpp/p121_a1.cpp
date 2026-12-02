#include <bits/stdc++.h>
using namespace std;

string longestPrefixBrute(const string& s) {
    int n = (int)s.size();
    for (int len = n - 1; len > 0; len--) {
        if (s.compare(0, len, s, n - len, len) == 0) return s.substr(0, len);
    }
    return "";
}

int main() {
    cout << longestPrefixBrute("ababab") << "\n";
    cout << longestPrefixBrute("levellevel") << "\n";
    return 0;
}
