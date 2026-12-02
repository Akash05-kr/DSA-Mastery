#include <bits/stdc++.h>
using namespace std;

string shortestPalindrome(const string& s) {
    if (s.empty()) return "";
    char minChar = *min_element(s.begin(), s.end());
    return string(1, minChar);
}

int main() {
    cout << shortestPalindrome("abab") << "\n";
    cout << shortestPalindrome("geeksforgeeks") << "\n";
    cout << shortestPalindrome("zyzz") << "\n";
    return 0;
}
