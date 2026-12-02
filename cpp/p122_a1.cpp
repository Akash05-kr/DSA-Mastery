#include <bits/stdc++.h>
using namespace std;

bool isPal(const string& s) {
    int l = 0, r = (int)s.size() - 1;
    while (l < r) if (s[l++] != s[r--]) return false;
    return true;
}

long long countRec(const string& s, string& cur, int idx) {
    if (idx == (int)s.size()) return (!cur.empty() && isPal(cur)) ? 1 : 0;
    cur.push_back(s[idx]);
    long long inc = countRec(s, cur, idx + 1);
    cur.pop_back();
    long long exc = countRec(s, cur, idx + 1);
    return inc + exc;
}

long long countPalSubseqBrute(const string& s) {
    string cur;
    return countRec(s, cur, 0);
}

int main() {
    cout << countPalSubseqBrute("aab") << "\n";
    cout << countPalSubseqBrute("abcd") << "\n";
    return 0;
}
