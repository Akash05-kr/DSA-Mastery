#include <bits/stdc++.h>
using namespace std;

bool validBruteRec(const string& s, int i, int open) {
    if (open < 0) return false;
    if (i == (int)s.size()) return open == 0;
    if (s[i] == '(') return validBruteRec(s, i + 1, open + 1);
    if (s[i] == ')') return validBruteRec(s, i + 1, open - 1);
    return validBruteRec(s, i + 1, open) ||
           validBruteRec(s, i + 1, open + 1) ||
           validBruteRec(s, i + 1, open - 1);
}

int main() {
    cout << (validBruteRec("(*))", 0, 0) ? "True" : "False") << "\n";
    cout << (validBruteRec("*(()", 0, 0) ? "True" : "False") << "\n";
    return 0;
}
