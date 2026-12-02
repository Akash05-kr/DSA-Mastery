#include <bits/stdc++.h>
using namespace std;

int romanVal(char c) {
    switch (c) {
        case 'I': return 1; case 'V': return 5; case 'X': return 10;
        case 'L': return 50; case 'C': return 100; case 'D': return 500;
        case 'M': return 1000; default: return 0;
    }
}

int romanToInt(const string& s) {
    int res = 0, n = (int)s.size();
    for (int i = 0; i < n; i++) {
        int cur = romanVal(s[i]);
        if (i + 1 < n && cur < romanVal(s[i + 1])) res -= cur;
        else res += cur;
    }
    return res;
}

int main() {
    cout << romanToInt("LVIII") << "\n";
    cout << romanToInt("MCMXCIV") << "\n";
    return 0;
}
