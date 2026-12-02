#include <bits/stdc++.h>
using namespace std;

bool isAnagramSort(string a, string b) {
    if (a.size() != b.size()) return false;
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());
    return a == b;
}

int main() {
    cout << isAnagramSort("CAT", "ACT") << "\n";
    cout << isAnagramSort("RULES", "LESRT") << "\n";
    return 0;
}
