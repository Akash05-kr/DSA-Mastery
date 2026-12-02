#include <bits/stdc++.h>
using namespace std;

bool isIsomorphic(const string& s, const string& t) {
    if (s.size() != t.size()) return false;
    int m1[256] = {0}, m2[256] = {0};
    for (size_t i = 0; i < s.size(); i++) {
        unsigned char c1 = (unsigned char)s[i];
        unsigned char c2 = (unsigned char)t[i];
        if (m1[c1] != m2[c2]) return false;
        m1[c1] = (int)i + 1;
        m2[c2] = (int)i + 1;
    }
    return true;
}

int main() {
    cout << isIsomorphic("paper", "title") << "\n";
    cout << isIsomorphic("foo", "bar") << "\n";
    cout << isIsomorphic("ab", "aa") << "\n";
    return 0;
}
