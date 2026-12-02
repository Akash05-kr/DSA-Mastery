#include <bits/stdc++.h>
using namespace std;

bool isPalindromeIter(const string& s) {
    int l = 0, r = (int)s.size() - 1;
    while (l < r) {
        if (s[l] != s[r]) return false;  // mismatch
        l++; r--;  // move inward
    }
    return true;
}

int main() {
    vector<string> tests = {"madam", "abca", "", "a", "abba", "Madam"};
    cout << boolalpha;
    for (const string& s : tests) cout << "[" << s << "] -> " << isPalindromeIter(s) << "\n";
    return 0;
}
