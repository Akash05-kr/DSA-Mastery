#include <bits/stdc++.h>
using namespace std;

string toBin8(int x) {
    string s(8, '0');
    for (int i = 7; i >= 0; i--) s[7 - i] = ((x >> i) & 1) ? '1' : '0';
    return s;
}

int main() {
    int n = 13, i = 1;
    cout << "13 in binary: " << toBin8(n) << "\n";
    cout << "13 & 7  = " << (13 & 7) << "\n";
    cout << "13 | 7  = " << (13 | 7) << "\n";
    cout << "13 ^ 7  = " << (13 ^ 7) << "\n";
    cout << "Set bit 1 of 13:    " << (n | (1 << i)) << " (" << toBin8(n | (1 << i)) << ")\n";
    cout << "Clear bit 2 of 13:  " << (n & ~(1 << 2)) << " (" << toBin8(n & ~(1 << 2)) << ")\n";
    cout << "Toggle bit 0 of 13: " << (n ^ (1 << 0)) << " (" << toBin8(n ^ (1 << 0)) << ")\n";
    return 0;
}
