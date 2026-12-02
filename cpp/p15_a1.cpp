#include <bits/stdc++.h>
using namespace std;

bool isPalindrome(const string& s, int l, int r) {
    if (l >= r) return true;  // all pairs matched (or nothing left to compare)
    if (s[l] != s[r]) return false;  // mismatch: stop immediately
    return isPalindrome(s, l + 1, r - 1);  // check the inner substring
}

int main() {
    vector<string> tests = {"madam", "abca", "", "a", "abba", "Madam"};
    cout << boolalpha;
    for (const string& s : tests)
        cout << "[" << s << "] -> " << isPalindrome(s, 0, (int)s.size() - 1) << "\n";
    return 0;
}
