#include <bits/stdc++.h>
using namespace std;

int main() {
    string s = "abc";
    int n = (int)s.size();
    cout << "Substrings (contiguous, n*(n+1)/2 = 6): ";
    for (int i = 0; i < n; i++)
        for (int len = 1; len <= n - i; len++)
            cout << s.substr(i, len) << " ";
    cout << "\nNon-empty Subsequences (2^n - 1 = 7): ";
    for (int mask = 1; mask < (1 << n); mask++) {
        string sub;
        for (int i = 0; i < n; i++) if (mask & (1 << i)) sub += s[i];
        cout << sub << " ";
    }
    cout << "\n";
    return 0;
}
